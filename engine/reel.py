"""Faceless Reel engine: spec JSON -> 1080x1920 30fps MP4 with AI voice, animated scenes, word captions.
Usage: python engine/reel.py specs/<id>.json videos/   Env: KOKORO_DIR, FONT_DIR, VOICE"""
import json, math, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30

F = os.environ.get("FONT_DIR", "/usr/share/fonts/opentype/inter/").rstrip("/") + "/"
def font(w, s): return ImageFont.truetype(F + {"b": "InterDisplay-Black.otf", "x": "InterDisplay-ExtraBold.otf",
                                               "s": "Inter-SemiBold.otf", "m": "Inter-Medium.otf"}[w], s)
FONTS = {}
def fnt(w, s):
    k = (w, s)
    if k not in FONTS: FONTS[k] = font(w, s)
    return FONTS[k]

BG1, BG2 = (10, 10, 18), (24, 14, 40)
PINK, ORANGE, PURPLE = (225, 48, 108), (247, 119, 55), (131, 58, 180)
GREEN, RED, WHITE, GREY, YEL = (46, 204, 113), (255, 69, 58), (255, 255, 255), (150, 150, 170), (255, 214, 10)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def pop(x):  # overshoot
    x = max(0, min(1, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t
def mix(c1, c2, t): return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))

# background gradient, built once
_bg = Image.new("RGB", (1, H))
for y in range(H): _bg.putpixel((0, y), mix(BG1, BG2, y / H))
BG = _bg.resize((W, H))

def ctext(d, cx, y, s, f, fill, anchor="mm"): d.text((cx, y), s, font=f, fill=fill, anchor=anchor)

def card(d, box, r=36, fill=(32, 30, 48), outline=None, width=4):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def grad_bar(img, box, r=30):
    x0, y0, x1, y1 = [int(v) for v in box]
    g = Image.new("RGB", (max(1, x1 - x0), 1))
    for x in range(g.width): t = x / max(1, g.width - 1); g.putpixel((x, 0), mix(PURPLE, PINK, t * 2) if t < .5 else mix(PINK, ORANGE, t * 2 - 1))
    g = g.resize((x1 - x0, y1 - y0))
    m = Image.new("L", g.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, g.width - 1, g.height - 1), r, fill=255)
    img.paste(g, (x0, y0), m)

def scaled_paste(img, layer, s, cx, cy):
    if s <= 0.01: return
    l = layer.resize((max(1, int(layer.width * s)), max(1, int(layer.height * s))), Image.LANCZOS)
    img.alpha_composite(l, (int(cx - l.width / 2), int(cy - l.height / 2)))

def label(text, size, color=WHITE, w="b", pad=40, bg=None):
    f = fnt(w, size); bb = f.getbbox(text)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    L = Image.new("RGBA", (tw + pad * 2, th + pad * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if bg: d.rounded_rectangle((0, 0, L.width - 1, L.height - 1), 28, fill=bg)
    d.text((pad - bb[0], pad - bb[1]), text, font=f, fill=color)
    return L

def phone_profile(img, d, t, name, bio_lines, hl=None):
    x0, x1, y0, y1 = 170, 910, GY - 380, GY + 360
    card(d, (x0, y0, x1, y1), r=50, fill=(18, 18, 26), outline=(70, 66, 96), width=4)
    d.ellipse((x0 + 50, y0 + 60, x0 + 230, y0 + 240), outline=PINK, width=8); d.ellipse((x0 + 66, y0 + 76, x0 + 214, y0 + 224), fill=(90, 84, 120))
    for k, (n, l) in enumerate([("48", "posts"), ("1.2k", "followers"), ("310", "following")]):
        cx = x0 + 330 + k * 150; ctext(d, cx, y0 + 130, n, fnt("x", 42), WHITE); ctext(d, cx, y0 + 180, l, fnt("m", 26), GREY)
    ny = y0 + 300
    if hl == "name": d.rounded_rectangle((x0 + 36, ny - 10, x1 - 36, ny + 66), 14, outline=YEL, width=4)
    d.text((x0 + 56, ny), name, font=fnt("x", 44), fill=WHITE)
    by = ny + 90
    if hl == "bio": d.rounded_rectangle((x0 + 36, by - 12, x1 - 36, by + 16 + 52 * max(1, len(bio_lines))), 14, outline=YEL, width=4)
    for k, ln in enumerate(bio_lines): d.text((x0 + 56, by + k * 52), ln, font=fnt("m", 36), fill=(215, 215, 225))
    grad_bar(img, (x0 + 50, y1 - 130, x1 - 50, y1 - 50), r=20); ctext(d, (x0 + x1) // 2, y1 - 90, "Follow", fnt("x", 38), WHITE)

def typed(s, t, rate=16): return s[:max(0, int(t * rate))]

# ---------------- captions ----------------
CAP_Y, CAP_MAXW = 1270, 760  # inside safe zone, clear of right rail
def caption(d, words, t):
    # show the current line's words, groups of up to 4, highlight the spoken word
    cur = [i for i, w in enumerate(words) if w["s"] <= t] or [0]
    i = cur[-1]
    ln = [k for k, w in enumerate(words) if w["li"] == words[i]["li"]]
    pos = i - ln[0]; n = len(ln); per = 4 if n > 5 else n
    g0 = ln[0] + (pos // per) * per; grp = words[g0:min(g0 + per, ln[-1] + 1)]
    f = fnt("b", 70); sp = 22
    ws = [f.getlength(w["w"]) for w in grp]
    rows, row, rw = [], [], 0
    for k, w in enumerate(ws):
        if row and rw + sp + w > CAP_MAXW: rows.append(row); row, rw = [], 0
        row.append(k); rw += (sp if rw else 0) + w
    rows.append(row)
    for r, row in enumerate(rows):
        tot = sum(ws[k] for k in row) + sp * (len(row) - 1); x = 460 - tot / 2
        y = CAP_Y + r * 92 - (len(rows) - 1) * 46
        for k in row:
            w = grp[k]; on = w["s"] <= t < w["e"] + .05 or (g0 + k == i)
            txt = w["w"]
            if on:
                d.rounded_rectangle((x - 12, y - 52, x + ws[k] + 12, y + 46), 16, fill=PINK)
            for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4)):
                d.text((x + ox, y + oy), txt, font=f, fill=(0, 0, 0), anchor="lm")
            d.text((x, y), txt, font=f, fill=WHITE if on or w["s"] <= t else (200, 200, 210), anchor="lm")
            x += ws[k] + sp

GY = 700
COL = {"red": RED, "green": GREEN, "yel": YEL, "pink": PINK, "white": WHITE}
PANEL = (30, 28, 46)

def sc_field(img, d, t, dur, a):
    ctext(d, 540, GY - 260, a["label"], fnt("x", 44), GREY)
    txt = a["from"] if not a["to"] or t < .35 else (a["to"] if a["to"] == a["from"] else a["from"] + typed(a["to"][len(a["from"]):], t - .35, 22))
    bad = a.get("bad")
    card(d, (110, GY - 190, 970, GY - 30), r=30, fill=PANEL, outline=RED if bad else (YEL if a["to"] and not bad else (90, 84, 120)), width=6)
    d.text((150, GY - 110), txt + ("|" if int(t * 3) % 2 else ""), font=fnt("x", 60), fill=WHITE, anchor="lm")
    if a.get("count"):
        n = len(txt); frac = n / 30
        d.rounded_rectangle((110, GY + 30, 970, GY + 60), 15, fill=(50, 46, 70))
        if frac > .02:
            grad_bar(img, (110, GY + 30, 110 + 860 * min(1, frac), GY + 60), r=15)
        ctext(d, 540, GY + 140, f"{n}/30 USED", fnt("b", 72), RED if n < 12 else GREEN)
    if bad: scaled_paste(img, label("✗", 120, RED, pad=6), pop((t - .3) / .3), 930, GY - 200)

def sc_search(img, d, t, dur, a):
    card(d, (110, GY - 300, 970, GY - 170), r=65, fill=(44, 42, 62))
    d.ellipse((160, GY - 265, 210, GY - 215), outline=GREY, width=6); d.line((203, GY - 222, 225, GY - 200), fill=GREY, width=8)
    d.text((250, GY - 235), typed(a["q"], t, 20), font=fnt("s", 50), fill=WHITE, anchor="lm")
    for k in range(3):
        al = ease((t - .9 - k * .2) / .3)
        if al <= 0: continue
        y = GY - 110 + k * 170
        card(d, (110, y, 970, y + 140), r=28, fill=PANEL, outline=YEL if k == 0 else None, width=4)
        d.ellipse((140, y + 25, 230, y + 115), fill=(90, 84, 120))
        d.text((260, y + 45), a.get("results", ["Name | Cyber Tips", "Name | Security Daily", "Name | Hack Facts"])[k], font=fnt("x", 42), fill=WHITE, anchor="lm")
        d.text((260, y + 98), a.get("sub", "name field match"), font=fnt("m", 30), fill=GREY, anchor="lm")

def sc_big(img, d, t, dur, a):
    c = COL.get(a.get("c"), WHITE)
    f = 300 if len(a["l1"]) <= 3 else (200 if len(a["l1"]) <= 5 else 150)
    scaled_paste(img, label(a["l1"], f, c, pad=10), pop(t / .4), 540, GY - 110)
    if t > .2: ctext(d, 540, GY + 150, a["l2"], fnt("b", 62 if len(a["l2"]) < 18 else 48), WHITE)

def sc_list(img, d, t, dur, a):
    items = a["items"]; n = len(items)
    top = GY - 70 * n - 30
    for k, it in enumerate(items):
        al = ease((t - k * min(.35, dur / max(1, n) * .7)) / .3) if n > 1 else ease(t / .3)
        if al <= 0: continue
        y = top + k * 150 + int((1 - al) * 40)
        card(d, (130, y, 950, y + 120), r=28, fill=PANEL)
        d.ellipse((165, y + 30, 225, y + 90), fill=PINK); ctext(d, 195, y + 60, "✓", fnt("b", 40), WHITE)
        d.text((260, y + 60), it, font=fnt("x", 52), fill=WHITE, anchor="lm")

def sc_compare(img, d, t, dur, a):
    for i, (txt, ok) in enumerate([(a["bad"], False), (a["good"], True)]):
        al = ease((t - i * .45) / .3)
        if al <= 0: continue
        y = GY - 260 + i * 330 + int((1 - al) * 50)
        col = GREEN if ok else RED
        card(d, (130, y, 950, y + 240), r=36, fill=PANEL, outline=col, width=6)
        ctext(d, 540, y + 120, txt, fnt("b", 80 if len(txt) < 14 else 62), col if ok else GREY)
        if not ok and t > .4: d.line((170, y + 125, lerp(170, 910, ease((t - .4) / .3)), y + 125), fill=RED, width=12)
        scaled_paste(img, label("✓" if ok else "✗", 110, col, pad=6), pop((t - i * .45 - .2) / .3), 930, y + 10)

def sc_profile(img, d, t, dur, a):
    bio = [typed(b[6:], t, 34) if b.startswith("@type:") else b for b in a["bio"]]
    phone_profile(img, d, t, "Your Name | Cyber Tips", bio, hl=a.get("hl"))

def sc_delete(img, d, t, dur, a):
    for k, it in enumerate(a["items"]):
        y = GY - 240 + k * 170; s = 1 - ease((t - .3 - k * .25) / .25)
        if s <= .02: continue
        L = Image.new("RGBA", (760, 130), (0, 0, 0, 0)); dd = ImageDraw.Draw(L)
        dd.rounded_rectangle((0, 0, 759, 129), 28, fill=(*PANEL, 255), outline=(*RED, 255), width=5)
        dd.text((380, 65), it, font=fnt("x", 52), fill=GREY, anchor="mm")
        scaled_paste(img, L, s, 540, y + 65)
    if t > .9: ctext(d, 540, GY + 290, "DELETED", fnt("b", 80), RED)

def sc_timer(img, d, t, dur, a):
    total = a["from"]; left = max(0, total - total * t / max(dur, .1)) if total > 5 else max(0, total - t)
    s = int(math.ceil(left)) if total <= 5 else int(left)
    txt = f"{s // 60:02d}:{s % 60:02d}" if total >= 60 else f"0:0{s}"
    R0 = 290; cx, cy = 540, GY - 40
    d.ellipse((cx - R0, cy - R0, cx + R0, cy + R0), outline=(50, 46, 70), width=30)
    frac = min(1, t / max(dur, .1)) if total > 5 else min(1, t / 2)
    d.arc((cx - R0, cy - R0, cx + R0, cy + R0), -90, -90 + 360 * (1 - frac), fill=PINK, width=30)
    ctext(d, cx, cy, txt, fnt("b", 130), YEL)

def sc_follow(img, d, t, dur, a):
    s = 1 + .06 * math.sin(t * 9)
    L = Image.new("RGBA", (640, 190), (0, 0, 0, 0)); grad_bar(L, (0, 0, 640, 190), r=95)
    ImageDraw.Draw(L).text((320, 95), "Follow" if t < dur * .55 else "Following ✓", font=fnt("b", 72), fill=WHITE, anchor="mm")
    scaled_paste(img, L, s * pop(t / .35), 540, GY - 40)
    ctext(d, 540, GY + 220, a["sub"], fnt("x", 56), YEL)

def tile(d, cx, cy, k, on, mixed):
    cols = [PINK, (52, 152, 219), GREEN, YEL, ORANGE, PURPLE, (26, 188, 156), RED, (149, 165, 166)]
    c = cols[k % 9] if mixed else PINK
    card(d, (cx - 115, cy - 115, cx + 115, cy + 115), r=24, fill=PANEL, outline=c if on else (60, 56, 80), width=6)
    words = ["TECH", "FOOD", "GYM", "TRAVEL", "MEMES", "CARS", "MUSIC", "NEWS", "PETS"]
    ctext(d, cx, cy, words[k % 9] if mixed else "▶", fnt("b", 44 if mixed else 90), c if on else (80, 76, 100))

def sc_grid(img, d, t, dur, a):
    mixed = a["mixed"]
    for k in range(9):
        on = t > k * .12
        tile(d, 290 + (k % 3) * 250, GY - 220 + (k // 3) * 240, k, on, mixed)
    if t > 1.2:
        ctext(d, 540, GY + 470, "9 TOPICS = 0 FOLLOWS" if mixed else "1 TOPIC = FOLLOWS", fnt("b", 56), RED if mixed else GREEN)

def sc_calendar(img, d, t, dur, a, n=7, start=3):
    for k in range(n):
        cols = 4 if n == 7 else 5
        cx, cy = 190 + (k % cols) * (233 if cols == 4 else 175), GY - 140 + (k // cols) * 300
        filled = t > .2 + k * (dur - .5) / n
        w = 100 if cols == 4 else 75
        card(d, (cx - w, cy - 120, cx + w, cy + 120), r=24, fill=PANEL, outline=PINK if filled else (70, 66, 96), width=5)
        ctext(d, cx, cy - 70, f"DAY {k + start}", fnt("s", 28 if cols == 4 else 24), GREY)
        if filled: ctext(d, cx, cy + 20, "▶", fnt("b", 80), PINK)

def sc_calendar10(img, d, t, dur, a): sc_calendar(img, d, t, dur, a, n=10, start=1)

def sc_clock(img, d, t, dur, a):
    cx, cy, Rr = 540, GY - 40, 280
    d.ellipse((cx - Rr, cy - Rr, cx + Rr, cy + Rr), fill=PANEL, outline=PINK, width=14)
    for h in range(12):
        an = math.radians(h * 30); d.line((cx + 230 * math.sin(an), cy - 230 * math.cos(an), cx + 255 * math.sin(an), cy - 255 * math.cos(an)), fill=GREY, width=8)
    an = math.radians(t * 720); d.line((cx, cy, cx + 200 * math.sin(an), cy - 200 * math.cos(an)), fill=YEL, width=14)
    d.line((cx, cy, cx + 130 * math.sin(an / 12 + 2), cy - 130 * math.cos(an / 12 + 2)), fill=WHITE, width=18)
    ctext(d, cx, cy + 380, "SAME TIME · DAILY", fnt("b", 56), YEL)

def sc_comments(img, d, t, dur, a):
    msgs = [("@riya.makes", "this helped so much"), ("@coach.dev", "what about bios?"), ("@sam_edits", "saving this!")]
    for k, (u, m) in enumerate(msgs):
        al = ease((t - .1 - k * .35) / .3)
        if al <= 0: continue
        y = GY - 260 + k * 190 + int((1 - al) * 60)
        card(d, (110, y, 820, y + 140), r=30, fill=(36, 34, 54))
        d.text((150, y + 22), u, font=fnt("s", 30), fill=GREY); d.text((150, y + 64), m, font=fnt("m", 40), fill=WHITE)
        if t > .3 + k * .35:
            d.rounded_rectangle((830, y + 40, 970, y + 100), 30, fill=PINK); ctext(d, 900, y + 70, "Reply", fnt("x", 28), WHITE)

def sc_chat(img, d, t, dur, a):
    card(d, (110, GY - 260, 800, GY - 110), r=34, fill=(36, 34, 54)); d.text((150, GY - 185), a["q"], font=fnt("m", 44), fill=WHITE, anchor="lm")
    al = ease((t - .5) / .3)
    if al > 0:
        y = GY - 40 + int((1 - al) * 50)
        L = Image.new("RGBA", (820, 150), (0, 0, 0, 0)); grad_bar(L, (0, 0, 820, 150), r=34)
        ImageDraw.Draw(L).text((40, 75), a["r"], font=fnt("x", 42), fill=WHITE, anchor="lm")
        img.alpha_composite(L, (150, y))
    if t > 1.1: ctext(d, 540, GY + 260, "+1 COMMENT", fnt("b", 70), GREEN)

def sc_chart(img, d, t, dur, a):
    data = [("Reel 3", 9), ("Reel 7", 41), ("Reel 5", 14), ("Reel 9", 22), ("Reel 4", 6)]
    srt = ease((t - .3) / .5) if a.get("sorted") else 0
    order = sorted(range(5), key=lambda i: -data[i][1])
    ctext(d, 540, GY - 360, "SORT BY: FOLLOWS" if a.get("sorted") else "INSIGHTS", fnt("x", 46), YEL if a.get("sorted") else GREY)
    grow = ease(t / .6) if not a.get("sorted") else 1
    for i, (n, v) in enumerate(data):
        slot = lerp(i, order.index(i), srt); y = GY - 260 + slot * 130
        top = order.index(i) == 0 and srt > .9
        d.text((130, y + 12), n, font=fnt("s", 38), fill=WHITE)
        bw = 560 * (v / 41) * grow
        if top: grad_bar(img, (330, y, 330 + max(bw, 40), y + 80), r=20)
        else: d.rounded_rectangle((330, y, 330 + max(bw, 20), y + 80), 20, fill=(70, 66, 96))
        ctext(d, 340 + bw + 70, y + 40, f"+{int(v * grow)}", fnt("x", 40), GREEN if top else GREY)
        if top and a.get("crown"): scaled_paste(img, label("★", 90, YEL, pad=6), pop(t / .3), 90, y + 40)

def sc_loop(img, d, t, dur, a):
    cx, cy, Rr = 540, GY - 60, 230; ang = t * 360
    d.arc((cx - Rr, cy - Rr, cx + Rr, cy + Rr), ang, ang + 290, fill=PINK, width=34)
    an = math.radians(ang + 290); hx, hy = cx + Rr * math.cos(an), cy + Rr * math.sin(an); tg = an + math.pi / 2
    d.polygon([(hx + 60 * math.cos(tg), hy + 60 * math.sin(tg)), (hx + 45 * math.cos(an), hy + 45 * math.sin(an)), (hx - 45 * math.cos(an), hy - 45 * math.sin(an))], fill=PINK)
    ctext(d, cx, cy, a.get("center", "Reel 7"), fnt("b", 80 if len(a.get("center", "Reel 7")) < 8 else 60), WHITE); ctext(d, cx, cy + 300, a.get("sub", "NEW HOOK · NEW ANGLE"), fnt("x", 52), YEL)

def sc_save(img, d, t, dur, a):
    cx, cy = 540, GY - 60; s = pop(t / .4); filled = t > dur * .45
    L = Image.new("RGBA", (300, 380), (0, 0, 0, 0)); dd = ImageDraw.Draw(L)
    pts = [(20, 20), (280, 20), (280, 360), (150, 250), (20, 360)]
    if filled: dd.polygon(pts, fill=(*YEL, 255))
    dd.line(pts + [pts[0]], fill=(*WHITE, 255), width=18, joint="curve")
    scaled_paste(img, L, s, cx, cy)
    ctext(d, cx, cy + 320, "SAVE THE SERIES", fnt("b", 64), YEL if filled else WHITE)

def sc_link(img, d, t, dur, a):
    card(d, (110, GY - 330, 970, GY - 90), r=34, fill=(36, 34, 54))
    d.text((150, GY - 290), a.get("from", "Your Bank Security"), font=fnt("x", 40), fill=WHITE)
    d.text((150, GY - 235), a.get("msg", "Verify your account in 24 hours"), font=fnt("m", 36), fill=(215, 215, 225))
    press = t > .5
    bx = (150, GY - 175, 520, GY - 115)
    d.rounded_rectangle(bx, 30, fill=(52, 152, 219) if not press else (40, 110, 170)); ctext(d, 335, GY - 145, "Verify now", fnt("x", 34), WHITE)
    if press:
        al = ease((t - .5) / .3); y = GY - 40 + int((1 - al) * 40)
        card(d, (110, y, 970, y + 220), r=30, fill=PANEL, outline=RED, width=6)
        ctext(d, 540, y + 60, "LINK GOES TO", fnt("s", 34), GREY)
        ctext(d, 540, y + 140, a["url"], fnt("b", 54), RED)
        scaled_paste(img, label("✗", 110, RED, pad=6), pop((t - .7) / .3), 940, y)

SC = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}

def frame(T, tim, ep):
    img = BG.copy().convert("RGBA")
    lines = tim["lines"]
    li = max([k for k, l in enumerate(lines) if l["start"] <= T + 1e-6] or [0])
    l = lines[li]; nxt = lines[li + 1]["start"] if li + 1 < len(lines) else tim["duration"]
    lt, dur = max(0, T - l["start"]), nxt - l["start"]
    gx = 540 + 300 * math.sin(T * .7)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((gx - 380, GY - 420, gx + 380, GY + 340), fill=(*PURPLE, 60))
    img.alpha_composite(glow); d = ImageDraw.Draw(img)
    b = ep["beats"][li]; SC[b["s"]](img, d, lt, dur, b["a"])
    if lt < .08: img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(70 * (1 - lt / .08)))))
    d = ImageDraw.Draw(img)
    img.alpha_composite(label(ep["badge"], 40, WHITE, "x", pad=24, bg=(*PINK, 255)), (110, 260))
    sl = label(("PART " if "/" in ep["series"] else "") + ep["series"], 34, WHITE, "x", pad=20, bg=(60, 56, 90, 255)); img.alpha_composite(sl, (850 - sl.width, 266))
    d.rounded_rectangle((110, 1400, 850, 1414), 7, fill=(50, 46, 70))
    grad_bar(img, (110, 1400, 110 + max(20, 740 * T / tim["duration"]), 1414), r=7)
    caption(d, tim["words"], T)
    return img.convert("RGB")

def tts(beats, kdir, voice):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(kdir, "kokoro.onnx"), os.path.join(kdir, "voices.bin"))
    sr = 24000; out = [np.zeros(int(sr * .15), np.float32)]; T = .15; tim = {"lines": [], "words": []}
    for i, b in enumerate(beats):
        ln = b["t"]; say = b.get("say", ln)
        a, sr = k.create(say, voice=voice, speed=1.12, lang="en-us")
        a = a.astype(np.float32); nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 480]
        d = len(a) / sr
        tim["lines"].append({"start": round(T, 3), "end": round(T + d, 3), "text": ln})
        ws = ln.split(); wt = [len(w) + 2 for w in ws]; acc = T
        for w, c in zip(ws, wt):
            dd = d * c / sum(wt); tim["words"].append({"w": w, "s": round(acc, 3), "e": round(acc + dd, 3)}); acc += dd
        gap = .16 if i < len(beats) - 1 else .6
        out += [a, np.zeros(int(sr * gap), np.float32)]; T += d + gap
    tim["duration"] = round(T, 3)
    return np.concatenate(out), sr, tim


def beat_bed(D, path):
    sr = 48000; n = int(sr * D); out = np.zeros(n, np.float32); b = 60 / 115; t = np.arange(int(sr * .35)) / sr
    kick = (np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9)).astype(np.float32)
    rng = np.random.default_rng(1); ht = np.arange(int(sr * .05)) / sr; hat = (rng.standard_normal(len(ht)) * np.exp(-ht * 90) * .25).astype(np.float32)
    pt = np.arange(n) / sr
    pad = (.05 * (np.sin(2 * np.pi * 110 * pt) + .6 * np.sin(2 * np.pi * 164.8 * pt) + .5 * np.sin(2 * np.pi * 220.5 * pt)) * (.6 + .4 * np.sin(2 * np.pi * pt / (4 * b)))).astype(np.float32)
    k = 0
    while k * b < D:
        i = int(k * b * sr); out[i:i + len(kick)] += kick[:n - i] * .8
        j = int((k + .5) * b * sr)
        if j < n: out[j:j + len(hat)] += hat[:n - j]
        k += 1
    out += pad; out /= np.abs(out).max(); f = int(sr * 1.5); out[-f:] *= np.linspace(1, 0, f)
    sf.write(path, out * .5, sr)


def main(spec_path, outdir):
    ep = json.load(open(spec_path)); os.makedirs(outdir, exist_ok=True)
    final = os.path.join(outdir, ep["id"] + ".mp4")
    tmp = tempfile.mkdtemp()
    audio, sr, tim = tts(ep["beats"], os.environ.get("KOKORO_DIR", "."), os.environ.get("VOICE", "am_michael"))
    sf.write(f"{tmp}/v.wav", audio, sr)
    global CAP_Y
    CAP_Y = 1270
    for w in tim["words"]: w["li"] = max(k for k, l in enumerate(tim["lines"]) if l["start"] <= w["s"] + 1e-3)
    n = int(math.ceil(tim["duration"] * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"{tmp}/video.mp4"], stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(frame(k / FPS, tim, ep).tobytes())
    p.stdin.close(); assert p.wait() == 0
    beat_bed(tim["duration"], f"{tmp}/beat.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{tmp}/v.wav", "-af", "aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000", "-ar", "48000", f"{tmp}/vn.wav"], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{tmp}/video.mp4", "-i", f"{tmp}/vn.wav", "-i", f"{tmp}/beat.wav", "-filter_complex",
                    "[1:a]asplit=2[v][sc];[2:a]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];[v][md]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{tmp}/final.mp4"], check=True)
    os.replace(f"{tmp}/final.mp4", final)
    print("wrote", final, tim["duration"], "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
