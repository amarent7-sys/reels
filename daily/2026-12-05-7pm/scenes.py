import math, random
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
PANEL = (14, 18, 32)


def tablet(d, cx, cy, w, h, a=255, c=CYAN, alarm=0.0, t=0.0, label=None, fs=None):
    """Rugged tablet: bezel, screen that can flash red with a warning."""
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=w * .08, fill=(20, 24, 40, int(a)), outline=col(c, a), width=max(3, int(w * .02)))
    m = w * .07
    scr = mix((10, 20, 40), (120, 0, 20), alarm * (.6 + .4 * (math.sin(t * 14) > 0)))
    d.rounded_rectangle([cx - w / 2 + m, cy - h / 2 + m, cx + w / 2 - m, cy + h / 2 - m], radius=w * .04, fill=col(scr, a))
    d.ellipse([cx - 6, cy + h / 2 - m / 2 - 6, cx + 6, cy + h / 2 - m / 2 + 6], fill=col(GREY, a))
    if alarm > 0:
        tri = [(cx, cy - h * .28), (cx - w * .22, cy + h * .08), (cx + w * .22, cy + h * .08)]
        d.polygon(tri, outline=col(GOLD, a * alarm), width=max(3, int(w * .025)))
        text(d, (cx, cy - h * .06), "!", F("anton", int(h * .2)), col(GOLD, a * alarm))
        if label:
            text(d, (cx, cy + h * .25), label, F("black", fs or int(w * .09)), col(WHITE, a * alarm))


def phone(d, cx, cy, s, a=255, c=CYAN):
    w, h = s * .55, s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=w * .14, fill=(20, 24, 40, int(a)), outline=col(c, a), width=5)
    d.rounded_rectangle([cx - w / 2 + 16, cy - h / 2 + 40, cx + w / 2 - 16, cy + h / 2 - 40], radius=w * .06, fill=(10, 16, 34, int(a)))
    d.rounded_rectangle([cx - 40, cy - h / 2 + 16, cx + 40, cy - h / 2 + 26], radius=5, fill=col(GREY, a))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 375, "  THREAT ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 850, lt, RED, n=4, rmax=520, period=1.1, w=5)
    s = eback(prog(lt, 0, .4))
    tablet(d, CX, 850, 520 * (.6 + .4 * s), 680 * (.6 + .4 * s), 255, CYAN, alarm=prog(lt, .25, .5), t=lt)
    q = eo(prog(lt, .4, .8))
    if q > 0:
        glitch_text(d, (CX, 1040), "BOMB THREAT", F("anton", int(96 * q)), col(WHITE), lt, amt=1.5)
    sh = int(18 * max(0, 1 - lt / 1.4))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (70, 0, 0)}


def s_where(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "INMATE TABLETS", F("anton", 104), col(WHITE, 255 * q), spacing=5)
    text(d, (CX, 490), "JAILS IN 3 US STATES", F("bold", 42), col(GREY, 255 * q), spacing=3)
    states = ["TEXAS", "OKLAHOMA", "IOWA"]
    for i, stn in enumerate(states):
        st = 1.2 + i * .6
        p = eback(prog(lt, st, st + .45))
        if p <= 0: continue
        x = 200 + i * 340
        y = 830
        tablet(d, x, y, 230 * p, 300 * p, 255, CYAN, alarm=prog(lt, st + .3, st + .6), t=lt + i)
        pill(d, x, 1080, stn, F("black", int(44 * max(p, .05))), col(DARK), col(RED))
    return {"warp": 0.8, "tint": (40, 0, 10)}


def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    y0 = 430
    d.rounded_rectangle([80, y0, 1000, y0 + 560], radius=26, fill=(8, 12, 22, int(245 * q)), outline=col(GREEN, 255 * q), width=4)
    for i, c in enumerate((RED, GOLD, GREEN)):
        d.ellipse([120 + i * 44, y0 + 26, 148 + i * 44, y0 + 54], fill=col(c, 255 * q))
    lines = ["> incoming claim ...", "> group: HANDALA", "> linked to: IRAN"]
    fm = F("mono", 52)
    for i, ln in enumerate(lines):
        st = .3 + i * .7
        n = int(len(ln) * prog(lt, st, st + .6))
        if n <= 0: continue
        c = GREEN if i == 0 else (WHITE if i == 1 else GOLD)
        d.text((130, y0 + 130 + i * 110), ln[:n], font=fm, fill=col(c), anchor="lm")
        if n < len(ln) and int(lt * 6) % 2 == 0:
            x = 130 + d.textlength(ln[:n], font=fm)
            d.rectangle([x + 4, y0 + 105 + i * 110, x + 30, y0 + 155 + i * 110], fill=col(GREEN))
    b = eback(prog(lt, 2.4, 2.8))
    if b > 0:
        pill(d, CX, 1110, "CLAIMED RESPONSIBILITY", F("black", int(54 * b)), col(WHITE), col(RED))
    return {"warp": 1.0}


def s_data(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    v = int(130 * eo(prog(lt, .1, 1.8)))
    text(d, (CX, 600), f"~{v} GB", F("anton", 230), col(GOLD, 255 * q))
    text(d, (CX, 430), "DATA THE GROUP SHARED", F("bold", 44), col(GREY, 255 * q), spacing=3)
    bx, by, bw, bh = 140, 800, 800, 70
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=35, outline=col(WHITE, 200 * q), width=4)
    p = eo(prog(lt, .1, 1.8))
    if p > .02:
        d.rounded_rectangle([bx + 8, by + 8, bx + 8 + (bw - 16) * p, by + bh - 8], radius=27, fill=col(GOLD, 230))
    r = random.Random(3)
    for i in range(14):  # packets flying right
        k = (lt * .9 + r.random()) % 1
        y = by + bh + 70 + r.random() * 150
        d.rectangle([bx + bw * k, y, bx + bw * k + 26, y + 18], fill=col(CYAN, 220 * (1 - k)))
    b = eback(prog(lt, 1.6, 2.0))
    if b > 0:
        pill(d, CX, 1150, "SENT TO REUTERS AS PROOF", F("black", int(50 * b)), col(DARK), col(CYAN))
    return {"warp": 2.2}


def s_inside(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 390), "WHAT'S INSIDE", F("anton", 100), col(WHITE, 255 * q), spacing=5)
    rows = [(.4, "BOOKING PHOTOS", "", CYAN), (1.4, "~1,300", "CALL RECORDINGS", GOLD), (3.2, "~1,000", "TEXT CHATS", MAG)]
    for i, (st, big, small, c) in enumerate(rows):
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 600 + i * 230
        x0 = 90 + 60 * (1 - p)
        d.rounded_rectangle([x0, y - 95, x0 + 900, y + 95], radius=26, fill=(*PANEL, int(240 * p)), outline=col(c, 255 * p), width=4)
        ix = x0 + 110
        if i == 0:  # photo frame icon
            d.rounded_rectangle([ix - 60, y - 50, ix + 60, y + 50], radius=10, outline=col(c, 255 * p), width=5)
            d.ellipse([ix - 18, y - 36, ix + 18, y], fill=col(c, 255 * p))
            d.pieslice([ix - 40, y + 4, ix + 40, y + 70], 180, 360, fill=col(c, 255 * p))
            d.text((x0 + 230, y), big, font=F("black", 64), fill=col(WHITE, 255 * p), anchor="lm")
        else:
            if i == 1:  # waveform
                for k in range(9):
                    hh = 12 + 38 * abs(math.sin(lt * 7 + k * .9))
                    d.rounded_rectangle([ix - 60 + k * 14, y - hh, ix - 52 + k * 14, y + hh], radius=4, fill=col(c, 255 * p))
            else:  # chat bubble
                d.rounded_rectangle([ix - 62, y - 46, ix + 62, y + 30], radius=22, fill=col(c, 255 * p))
                d.polygon([(ix - 30, y + 28), (ix - 6, y + 28), (ix - 40, y + 58)], fill=col(c, 255 * p))
                for k in range(3):
                    d.ellipse([ix - 34 + k * 28, y - 16, ix - 18 + k * 28, y], fill=col(DARK, 255 * p))
            d.text((x0 + 230, y - 28), big, font=F("anton", 84), fill=col(c, 255 * p), anchor="lm")
            d.text((x0 + 230, y + 50), small, font=F("black", 44), fill=col(WHITE, 255 * p), anchor="lm")
    return {"warp": 0.8}


def s_warrants(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    v = int(1644 * eo(prog(lt, .2, 2.0)))
    text(d, (CX, 470), f"{v:,}", F("anton", 220), col(RED, 255 * q))
    text(d, (CX, 640), "ACTIVE WARRANTS", F("black", 64), col(WHITE, 255 * q), spacing=4)
    text(d, (CX, 715), "ON ONE SHERIFF'S LIST", F("bold", 38), col(GREY, 255 * q), spacing=3)
    x0, y0, w, rh = 120, 790, 840, 52
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 6 * rh + 20], radius=18, fill=(*PANEL, int(240 * q)), outline=col(GREY, 200 * q), width=3)
    off = (lt * 90) % rh
    cols_ = [0, .30, .55, .80]
    for r in range(7):
        y = y0 + 14 + r * rh - off
        if y < y0 + 6 or y + rh - 14 > y0 + 6 * rh + 16: continue
        for k, cx_ in enumerate(cols_):
            ww = w * (.22 if k == 0 else .18)
            d.rounded_rectangle([x0 + 24 + w * cx_, y + 10, x0 + 24 + w * cx_ + ww, y + rh - 14], radius=8,
                                fill=col(RED if k == 0 else (60, 70, 100), 220 * q))
    text(d, (x0 + w - 70, y0 - 2), "", F("bold", 20), col(GREY))
    return {"warp": 0.7, "tint": (40, 0, 0)}


def server(d, cx, cy, w, h, c, a=255, hit=0.0, t=0.0):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=18, fill=(*PANEL, int(245 * a / 255)), outline=col(mix(c, RED, hit), a), width=5)
    n = 4
    for i in range(n):
        y = cy - h / 2 + 22 + i * (h - 40) / n
        d.rounded_rectangle([cx - w / 2 + 20, y, cx + w / 2 - 20, y + (h - 40) / n - 12], radius=8, outline=col((60, 70, 100), a), width=3)
        blink = (math.sin(t * 9 + i * 2) > 0)
        d.ellipse([cx + w / 2 - 50, y + 10, cx + w / 2 - 34, y + 26], fill=col(RED if (hit > .5 and blink) else GREEN, a))


def s_vendor(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "THE CLAIMED WAY IN", F("bold", 46), col(GREY, 255 * q), spacing=4)
    hit = prog(lt, 1.6, 2.0)
    server(d, CX, 760, 380, 380, CYAN, 255 * q, hit, lt)
    p = eio(prog(lt, .6, 1.7))
    if p > 0:
        pill(d, 200, 540, "HANDALA", F("black", 40), col(WHITE), col(RED))
        x2, y2 = lerp(200, CX - 200, p), lerp(590, 700, p)
        arrow(d, 200, 590, x2, y2, col(RED), w=8, head=26)
    if hit > 0:
        for k in range(5):  # crack lines
            a = k * 1.3 + .4
            d.line([(CX, 760), (CX + 160 * hit * math.cos(a), 760 + 160 * hit * math.sin(a))], fill=col(RED, 230), width=5)
    b = eback(prog(lt, 1.0, 1.4))
    if b > 0:
        text(d, (CX, 1030), "PRODIGY SOLUTIONS", F("anton", int(96 * b)), col(WHITE), spacing=3)
        text(d, (CX, 1120), "JAIL TECH SUPPLIER", F("black", int(46 * b)), col(CYAN), spacing=4)
    return {"warp": 0.9, "shake": (int(8 * (1 - hit)) if 0 < hit < 1 else 0, 0)}


def s_ceo(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    y0 = 480 + 60 * (1 - q)
    d.rounded_rectangle([80, y0, 1000, y0 + 600], radius=34, fill=(*PANEL, int(245 * q)), outline=col(GOLD, 255 * q), width=5)
    text(d, (180, y0 + 90), "“", F("anton", 220), col(GOLD, 255 * q))
    lines = ["WE CAN NEITHER", "CONFIRM NOR DENY", "WHETHER A BREACH", "OCCURRED"]
    for i, ln in enumerate(lines):
        p = eo(prog(lt, .3 + i * .5, .7 + i * .5))
        if p > 0:
            text(d, (CX + 40 * (1 - p), y0 + 170 + i * 100), ln, F("anton", 88), col(WHITE if i % 2 == 0 else GOLD, 255 * p), spacing=3)
    p2 = eo(prog(lt, 2.4, 2.8))
    if p2 > 0:
        text(d, (CX, y0 + 560), "— PRODIGY CEO, TO REUTERS", F("black", 40), col(GREY, 255 * p2), spacing=3)
    return {"warp": 1.0}


def s_supply(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 400), "SUPPLY CHAIN", F("anton", 120), col(ORANGE, 255 * q), spacing=6)
    text(d, (CX, 510), "ATTACK", F("anton", 90), col(WHITE, 255 * q), spacing=10)
    cx, cy = CX, 860
    n = 6
    for i in range(n):
        a = -math.pi / 2 + (i + .5) * math.tau / n
        x, y = cx + 330 * math.cos(a), cy + 250 * math.sin(a)
        st = 1.2 + i * .25
        hit = prog(lt, st, st + .3)
        p = eo(prog(lt, .3, .7))
        d.line([(cx, cy), (lerp(cx, x, p), lerp(cy, y, p))], fill=col(mix((60, 70, 100), RED, hit), 220), width=6)
        if hit > 0 and hit < 1:
            k = hit
            d.ellipse([lerp(cx, x, k) - 12, lerp(cy, y, k) - 12, lerp(cx, x, k) + 12, lerp(cy, y, k) + 12], fill=col(RED))
        if p > .9:
            c = mix(CYAN, RED, hit)
            d.rounded_rectangle([x - 62, y - 44, x + 62, y + 44], radius=14, fill=(*PANEL, 245), outline=col(c), width=4)
            d.text((x, y), "JAIL", font=F("black", 32), fill=col(c), anchor="mm")
    server(d, cx, cy, 170, 170, GOLD, 255 * q, prog(lt, .9, 1.2), lt)
    b = eo(prog(lt, 2.6, 3.0))
    if b > 0:
        text(d, (CX, 1200), "1 VENDOR  →  MANY VICTIMS", F("black", 54), col(WHITE, 255 * b), spacing=2)
    return {"warp": 1.2, "tint": (40, 10, 0)}


def s_fbi(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "UNDER INVESTIGATION", F("anton", 92), col(WHITE, 255 * q), spacing=4)
    r = random.Random(9)
    for i in range(40):  # data field
        x = 140 + (i % 8) * 110; y = 600 + (i // 8) * 90
        d.rounded_rectangle([x, y, x + 80, y + 50], radius=8, fill=col((40, 50, 80), 200 * q))
    a = lt * 1.6
    mx, my = CX + 260 * math.sin(a), 780 + 120 * math.sin(a * 1.7)
    d.ellipse([mx - 110, my - 110, mx + 110, my + 110], outline=col(CYAN), width=14)
    d.ellipse([mx - 96, my - 96, mx + 96, my + 96], fill=col(CYAN, 50))
    d.line([(mx + 78, my + 78), (mx + 170, my + 170)], fill=col(CYAN), width=26)
    b = eback(prog(lt, .6, 1.0))
    if b > 0:
        pill(d, CX, 1150, "FBI INVESTIGATING", F("black", int(60 * b)), col(DARK), col(GOLD))
    p = eo(prog(lt, 1.2, 1.6))
    if p > 0:
        text(d, (CX, 1240), "PER OKLAHOMA OFFICIALS", F("bold", 36), col(GREY, 255 * p), spacing=3)
    return {"warp": 0.8}


def s_safe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 390), "YOUR LESSON", F("anton", 100), col(GREEN, 255 * q), spacing=6)
    ring = math.sin(lt * 30) * 6 * (lt % 1.2 < .6)
    phone(d, 290 + ring, 820, 620, 255 * q, RED)
    text(d, (290 + ring, 640), "INCOMING", F("black", 34), col(GREY, 255 * q))
    text(d, (290 + ring, 720), "UNKNOWN", F("black", 44), col(WHITE, 255 * q))
    rings(d, 290, 900, lt, RED, n=2, rmax=90, period=1.0, w=4)
    d.ellipse([250 + ring, 1000, 330 + ring, 1080], fill=col(GREEN, 255 * q))
    items = ["YOUR NAME", "YOUR ADDRESS", "YOUR BIRTHDATE"]
    for i, it in enumerate(items):
        st = 1.0 + i * .5
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 600 + i * 150
        x0 = 590 + 40 * (1 - p)
        d.rounded_rectangle([x0, y - 50, x0 + 400, y + 50], radius=24, fill=(*PANEL, int(240 * p)), outline=col(GOLD, 255 * p), width=4)
        d.text((x0 + 30, y), it, font=F("black", 40), fill=col(WHITE, 255 * p), anchor="lm")
    b = eback(prog(lt, 2.8, 3.2))
    if b > 0:
        pill(d, CX, 1200, "  SCAM CALL  ", F("black", int(58 * b)), col(WHITE), col(RED))
    return {"warp": 0.7}


def s_verify(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    # step 1: hang up
    p1 = eback(prog(lt, .1, .45))
    d.ellipse([CX - 300 - 110, 700 - 110, CX - 300 + 110, 700 + 110], fill=col(RED, 255 * q))
    cross(d, CX - 300, 700, 50 * max(p1, .01), col(WHITE), w=16)
    text(d, (CX - 300, 880), "HANG UP", F("black", 50), col(WHITE, 255 * q))
    arrow(d, CX - 150, 700, CX + 150, 700, col(GREY, 255 * eo(prog(lt, .6, 1.0))), w=10, head=32)
    p2 = eback(prog(lt, .9, 1.3))
    if p2 > 0:
        d.ellipse([CX + 300 - 110 * p2, 700 - 110 * p2, CX + 300 + 110 * p2, 700 + 110 * p2], fill=col(GREEN))
        check(d, CX + 300, 700, 50, col(DARK), w=16, p=prog(lt, 1.1, 1.6))
        text(d, (CX + 300, 880), "CALL BACK", F("black", 50), col(WHITE))
    b = eo(prog(lt, 1.4, 1.8))
    if b > 0:
        pill(d, CX, 1080, "OFFICIAL NUMBER ONLY", F("black", 54), col(DARK, 255 * b), col(GREEN, 255 * b))
    text(d, (CX, 440), "STAY SAFE", F("anton", 110), col(GREEN, 255 * q), spacing=6)
    return {"warp": 0.8}


def s_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 480), "DO YOU TRUST", F("anton", int(120 * q)), col(WHITE), spacing=4)
    text(d, (CX, 630), "YOUR VENDORS?", F("anton", int(120 * q)), col(ORANGE), spacing=4)
    p = eo(prog(lt, .6, 1.0))
    if p > 0:
        y = 840 + 40 * (1 - p)
        d.rounded_rectangle([170, y, 910, y + 260], radius=40, fill=(*PANEL, int(245 * p)), outline=col(MAG, 255 * p), width=5)
        d.polygon([(260, y + 258), (330, y + 258), (240, y + 330)], fill=col(MAG, 255 * p))
        dots = int(lt * 3) % 4
        text(d, (CX, y + 130), "COMMENT" + "." * dots, F("black", 70), col(WHITE, 255 * p), spacing=3)
    return {"warp": 1.0}


V1S = {"hook": s_hook, "where": s_where, "who": s_who, "data": s_data, "inside": s_inside, "warrants": s_warrants,
       "vendor": s_vendor, "ceo": s_ceo, "supply": s_supply, "fbi": s_fbi, "safe": s_safe, "verify": s_verify,
       "outro": s_outro, "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
