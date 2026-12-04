import math, random
from engine import *
from kit import sc_sign, curve_draw, CX

SERIES = "WEEK IN TECH  ·  NOV 29 - DEC 4"
BTC = (247, 147, 26)

# ---------------- helpers ----------------
def wrap(d, s, f, maxw):
    lines, cur = [], ""
    for w in s.split(" "):
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=f) > maxw: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    return lines

def card(d, x0, y0, x1, y1, c, p=1.0, fill=(14, 18, 32), r=28, w=4):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=(fill[0], fill[1], fill[2], int(240 * p)), outline=col(c, 255 * p), width=w)

def para(d, x, y, s, f, c, maxw, lh, a=255, anchor="lm"):
    for i, ln in enumerate(wrap(d, s, f, maxw)):
        d.text((x, y + i * lh), ln, font=f, fill=col(c, a), anchor=anchor)

def stagger(lt, i, start=0.2, gap=0.35, dur=0.35):
    return eo(prog(lt, start + i * gap, start + i * gap + dur))

def shake(lt, amt=16, t0=0.0, t1=0.8):
    sh = int(amt * clamp(1 - (lt - t0) / (t1 - t0))) if lt >= t0 else 0
    r = random.Random(int(lt * 30))
    return (r.randint(-sh, sh), r.randint(-sh, sh)) if sh else (0, 0)

# icons (centered at cx, cy, size s)
def ic_chip(d, cx, cy, s, c, t=0):
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=s * .18, fill=col((12, 16, 30)), outline=col(c), width=8)
    d.rounded_rectangle([cx - s * .5, cy - s * .5, cx + s * .5, cy + s * .5], radius=s * .1, fill=col(c, 200))
    for k in range(5):
        o = -s * .7 + k * s * .35
        for (x1, y1, x2, y2) in ((cx + o, cy - s, cx + o, cy - s * 1.35), (cx + o, cy + s, cx + o, cy + s * 1.35),
                                 (cx - s, cy + o, cx - s * 1.35, cy + o), (cx + s, cy + o, cx + s * 1.35, cy + o)):
            d.line([(x1, y1), (x2, y2)], fill=col(c), width=8)
    text(d, (cx, cy), "GPU", F("anton", s * .42), col(DARK))

def ic_pause(d, cx, cy, s, c, t=0):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col(c), width=12)
    d.rectangle([cx - s * .38, cy - s * .45, cx - s * .12, cy + s * .45], fill=col(c))
    d.rectangle([cx + s * .12, cy - s * .45, cx + s * .38, cy + s * .45], fill=col(c))

def ic_siren(d, cx, cy, s, c, t=0):
    on = int(t * 6) % 2 == 0
    d.pieslice([cx - s, cy - s * 1.1, cx + s, cy + s * .9], 180, 360, fill=col(c if on else (120, 20, 20)))
    d.rectangle([cx - s * 1.2, cy - s * .1, cx + s * 1.2, cy + s * .25], fill=col((60, 66, 90)))
    if on:
        for a in (-150, -120, -60, -30):
            r1, r2 = s * 1.25, s * 1.6
            ra = math.radians(a)
            d.line([(cx + r1 * math.cos(ra), cy + r1 * math.sin(ra)), (cx + r2 * math.cos(ra), cy + r2 * math.sin(ra))], fill=col(c), width=10)

def ic_lock(d, cx, cy, s, c, t=0):
    d.arc([cx - s * .6, cy - s * 1.2, cx + s * .6, cy], 180, 360, fill=col(c), width=int(s * .2))
    d.line([(cx - s * .6, cy - s * .6), (cx - s * .6, cy - s * .1)], fill=col(c), width=int(s * .2))
    d.line([(cx + s * .6, cy - s * .6), (cx + s * .6, cy - s * .1)], fill=col(c), width=int(s * .2))
    d.rounded_rectangle([cx - s, cy - s * .2, cx + s, cy + s * 1.1], radius=s * .15, fill=col(c))
    d.ellipse([cx - s * .16, cy + s * .2, cx + s * .16, cy + s * .52], fill=col(DARK))
    d.rectangle([cx - s * .07, cy + s * .45, cx + s * .07, cy + s * .8], fill=col(DARK))

def ic_cloud(d, cx, cy, s, c, t=0):
    for (dx, dy, r) in ((-.55, .15, .45), (0, -.15, .62), (.55, .15, .45)):
        d.ellipse([cx + dx * s - r * s, cy + dy * s - r * s, cx + dx * s + r * s, cy + dy * s + r * s], fill=col(c))
    d.rectangle([cx - s * .55, cy + s * .1, cx + s * .55, cy + s * .6], fill=col(c))

def ic_bubble(d, cx, cy, s, c, t=0):
    d.rounded_rectangle([cx - s * 1.2, cy - s * .8, cx + s * 1.2, cy + s * .6], radius=s * .35, fill=col(c))
    d.polygon([(cx - s * .5, cy + s * .55), (cx - s * .9, cy + s * 1.1), (cx - s * .1, cy + s * .55)], fill=col(c))
    for k in range(3):
        d.rounded_rectangle([cx - s * .8, cy - s * .5 + k * s * .32, cx + s * (.8 - .3 * (k == 2)), cy - s * .36 + k * s * .32], radius=6, fill=col(DARK))

def title_scene(d, lt, num, title, c, icon):
    s = eback(prog(lt, 0, .35))
    pill(d, CX, 420, f"STORY {num}", F("anton", 64), col(DARK), col(c), padx=40, pady=12)
    rings(d, CX, 760, lt, c, n=3, rmax=380, period=1.4, w=4)
    icon(d, CX, 760, 150 * max(s, .05), c, lt)
    q = eo(prog(lt, .2, .55))
    lines = title.split("\n")
    for i, ln in enumerate(lines):
        text(d, (CX, 1060 + i * 120 + 40 * (1 - q)), ln, F("anton", 120), col(WHITE, 255 * q), spacing=4)
    return {"warp": 3.0, "shake": shake(lt, 12, 0, .5)}

def quote_scene(d, lt, dur, quote, who, c, head=None, typing=True):
    if head: text(d, (CX, 400), head, F("black", 50), col(c), spacing=4)
    p = eo(prog(lt, 0, .35))
    card(d, 80, 480, 1000, 1180, c, p)
    text(d, (170, 600), "“", F("anton", 220), col(c, 200 * p))
    n = int(len(quote) * prog(lt, .3, min(dur * .7, .3 + len(quote) / 22))) if typing else len(quote)
    para(d, 150, 700, quote[:n], F("bold", 66), WHITE, 780, 86, 255 * p)
    q = eo(prog(lt, .6, 1.0))
    d.text((150, 1110), "— " + who, font=F("black", 46), fill=col(c, 255 * q), anchor="lm")

# ---------------- intro ----------------
def s_hook(d, fx, lt, dur, subs):
    items = [("SUPERINTELLIGENCE", "WARNINGS", MAG, 0.0), ("SENATE", "GRILLING", CYAN, dur * .36), ("$15M", "RANSOM", RED, dur * .64)]
    for i, (a, b, c, st) in enumerate(items):
        p = eback(prog(lt, st, st + .3))
        if p <= 0: continue
        y = 480 + i * 270
        x = CX + (1 - p) * (600 if i % 2 else -600)
        card(d, x - 440, y - 110, x + 440, y + 110, c, min(1, p))
        text(d, (x, y - 30), a, F("anton", 92 if len(a) < 12 else 74), col(WHITE))
        text(d, (x, y + 52), b, F("black", 46), col(c), spacing=6)
    rings(d, CX, 760, lt, RED, n=3, rmax=560, period=1.1, w=4)
    st = max([s for *_, s in items if s <= lt] or [0])
    return {"warp": 3.5, "shake": shake(lt - st, 16, 0, .4), "tint": (40, 0, 20)}

def s_intro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .4))
    text(d, (CX, 520), "THIS WEEK", F("anton", int(170 * q)), col(WHITE), spacing=6)
    text(d, (CX, 690), "IN TECH", F("anton", int(170 * q)), col(CYAN), spacing=6)
    p = eo(prog(lt, .6, 1.0))
    pill(d, CX, 860, "NOV 29  –  DEC 4, 2026", F("black", 50), col(DARK, 255 * p), col(GOLD, 255 * p), padx=34)
    # countdown clock
    p2 = eo(prog(lt, 2.0, 2.4))
    if p2 > 0:
        rem = 300 - int(prog(lt, 2.4, dur) * 20)
        card(d, CX - 300, 980, CX + 300, 1200, MAG, p2)
        text(d, (CX, 1040), "UNDER", F("black", 44), col(GREY, 255 * p2), spacing=6)
        text(d, (CX, 1130), f"{rem // 60}:{rem % 60:02d}", F("anton", 120), col(WHITE, 255 * p2))
    return {"warp": 2.0}

MENU = [("NVIDIA IN THE HOT SEAT", CYAN), ("AI LABS HIT THE BRAKES", MAG), ("BRITAIN SOUNDS THE ALARM", GOLD),
        ("FOXCONN RANSOM NOTE", RED), ("CLAUDE COMES ON-PREM", GREEN), ("SIRI GETS A NEWSROOM", ORANGE)]
def s_menu(d, fx, lt, dur, subs):
    for i, (t, c) in enumerate(MENU):
        p = eo(prog(lt, i * .12, i * .12 + .3))
        y = 400 + i * 140; x = 90 + 300 * (1 - p)
        card(d, x, y, x + 900, y + 110, c, p, r=22)
        pill(d, x + 70, y + 55, f"0{i + 1}", F("anton", 52), col(DARK, 255 * p), col(c, 255 * p), padx=18, pady=6)
        d.text((x + 150, y + 55), t, font=F("black", 50), fill=col(WHITE, 255 * p), anchor="lm")
    return {"warp": 4.0}

# ---------------- 1. Nvidia ----------------
def s_nv1(d, fx, lt, dur, subs): return title_scene(d, lt, "01", "NVIDIA IN\nTHE HOT SEAT", CYAN, ic_chip)

def s_nv2(d, fx, lt, dur, subs):
    cx, cy, R = CX, 760, 330
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col(CYAN, 150), width=4)
    d.ellipse([cx - R * .45, cy - R, cx + R * .45, cy + R], outline=col(CYAN, 90), width=3)
    for k in (-0.5, 0, 0.5):
        yy = cy + k * R; hw = math.sqrt(max(0, R * R - (k * R) ** 2))
        d.line([(cx - hw, yy), (cx + hw, yy)], fill=col(CYAN, 90), width=3)
    r = random.Random(5)
    n_on = int(60 * prog(lt, .5, 4))
    for i in range(60):
        a = r.random() * math.tau; rr = R * math.sqrt(r.random()) * .92
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        if i < n_on:
            ph = (lt * 2 + i * .37) % 1
            d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=col(GREEN))
            d.ellipse([x - 7 - 22 * ph, y - 7 - 22 * ph, x + 7 + 22 * ph, y + 7 + 22 * ph], outline=col(GREEN, 255 * (1 - ph)), width=3)
    pill(d, CX, 360, "FLEET INTELLIGENCE", F("black", 50), col(DARK), col(CYAN), padx=34)
    t2 = subs[1] if len(subs) > 1 else dur * .66
    q = eback(prog(lt, t2, t2 + .4))
    if q > 0:
        v = int(100000 * eo(prog(lt, t2, t2 + 1.6)))
        card(d, 140, 1130, 940, 1290, GREEN, min(q, 1))
        text(d, (CX, 1185), f"{v:,}+", F("anton", 90), col(WHITE))
        text(d, (CX, 1255), "DATA CENTER GPUs TRACKED", F("black", 38), col(GREEN), spacing=3)
    else:
        text(d, (CX, 1180), "EVERY GPU, LOCATED", F("black", 54), col(WHITE, 255 * eo(prog(lt, 1, 1.4))), spacing=3)
    return {"warp": 1.0}

def s_nv3(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, CX - 300, 380, CX + 300, 540, CYAN, p)
    text(d, (CX, 430), "JENSEN HUANG", F("anton", 70), col(WHITE, 255 * p))
    text(d, (CX, 500), "CEO", F("black", 40), col(CYAN, 255 * p), spacing=6)
    roles = [("CHIEF", "COMPLIANCE", "OFFICER", GOLD, 0.8), ("CHIEF", "SECURITY", "OFFICER", MAG, 2.2), ("NATIONAL", "SECURITY", "TEAM", RED, 3.6)]
    for i, (a, b, c2, c, st) in enumerate(roles):
        q = eo(prog(lt, st, st + .4))
        if q <= 0: continue
        x = 200 + i * 340
        d.line([(CX, 540), (CX, 640), (x, 640), (x, 700 + 0 * q)], fill=col(c, 255 * q), width=5)
        card(d, x - 150, 700, x + 150, 960, c, q, r=22)
        text(d, (x, 770), a, F("black", 38), col(WHITE, 255 * q))
        text(d, (x, 830), b, F("black", 38), col(c, 255 * q))
        text(d, (x, 890), c2, F("black", 38), col(WHITE, 255 * q))
        pill(d, x, 1010, "NEW", F("black", 34), col(DARK, 255 * q), col(c, 255 * q), padx=18, pady=6)
    q = eo(prog(lt, 4.6, 5.0))
    text(d, (CX, 1170), "REPORTING STRAIGHT TO THE CEO", F("black", 46), col(GREY, 255 * q), spacing=2)
    return {"warp": 0.8}

def s_nv4(d, fx, lt, dur, subs):
    p = eback(prog(lt, 0, .35))
    pill(d, CX, 400, "  THURSDAY · DEC 3  ", F("black", 46), col(WHITE), col(RED))
    text(d, (CX, 540), "SENATE BANKING", F("anton", int(120 * p)), col(WHITE), spacing=3)
    text(d, (CX, 670), "COMMITTEE", F("anton", int(120 * p)), col(CYAN), spacing=3)
    # clock
    cx, cy, R = CX, 950, 190
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col(GOLD), width=10)
    hrs = 4 * eio(prog(lt, .8, dur - .3))
    a = math.radians(-90 + hrs * 360 / 12 * 3)
    d.line([(cx, cy), (cx + R * .8 * math.cos(a), cy + R * .8 * math.sin(a))], fill=col(WHITE), width=10)
    d.pieslice([cx - R + 14, cy - R + 14, cx + R - 14, cy + R - 14], -90, -90 + hrs * 90, fill=col(GOLD, 70))
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=col(WHITE))
    text(d, (CX, 1210), f"~{hrs:.1f} HOURS", F("anton", 80), col(GOLD))
    return {"warp": 0.8}

def s_nv5(d, fx, lt, dur, subs):
    nodes = [(CX, 450, "NVIDIA", "USA", CYAN), (CX, 780, "MEGASPEED", "SINGAPORE", GOLD), (CX, 1110, "CHINA?", "", RED)]
    for i, (x, y, a, b, c) in enumerate(nodes):
        q = stagger(lt, i, .1, .8)
        if q <= 0: continue
        card(d, x - 300, y - 95, x + 300, y + 95, c, q)
        text(d, (x, y - (18 if b else 0)), a, F("anton", 90), col(WHITE, 255 * q))
        if b: text(d, (x, y + 52), b, F("black", 36), col(c, 255 * q), spacing=6)
        if i > 0 and q > .5:
            y0, y1 = nodes[i - 1][1] + 95, y - 95
            for k in range(6):
                yy = lerp(y0, y1, ((lt * 1.2 + k / 6) % 1))
                d.ellipse([x - 9, yy - 9, x + 9, yy + 9], fill=col(nodes[i - 1][4]))
    if lt > 2.0 and int(lt * 3) % 2 == 0:
        text(d, (CX + 370, 1110), "?", F("anton", 160), col(RED))
    return {"warp": 1.0}

def s_nv6(d, fx, lt, dur, subs):
    quote_scene(d, lt, dur, "I take full responsibility for these mistakes, and I am deeply sorry.", "JENSEN HUANG, UNDER OATH", CYAN, head="THE APOLOGY")
    q = eback(prog(lt, dur * .55, dur * .55 + .35))
    if q > 0:
        pill(d, CX, 1250, "DENIES MEGASPEED DIVERTED CHIPS", F("black", int(44 * max(q, .05))), col(DARK), col(GOLD))
    return {"warp": 0.6}

def s_nv7(d, fx, lt, dur, subs):
    quote_scene(d, lt, dur, "Computers are being smuggled with our chips in it.", "JENSEN HUANG", RED, head="THE ADMISSION")
    return {"warp": 0.6, "tint": (50, 0, 0)}

def s_nv8(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    card(d, 80, 380, 1000, 680, MAG, p)
    d.text((140, 450), "SEN. ELIZABETH WARREN", font=F("black", 44), fill=col(MAG, 255 * p), anchor="lm")
    para(d, 140, 540, "“A huge national security scandal”", F("anton", 76), WHITE, 800, 90, 255 * p)
    t2 = subs[1] if len(subs) > 1 else dur * .45
    q = eo(prog(lt, t2 - .2, t2 + .2))
    if q > 0:
        card(d, 80, 760, 1000, 1000, CYAN, q)
        text(d, (CX, 830), "SUBPOENA APPROVED", F("black", 44), col(CYAN, 255 * q), spacing=4)
        text(d, (CX, 920), "HOWARD LUTNICK", F("anton", 96), col(WHITE, 255 * q))
        s = eback(prog(lt, t2 + .8, t2 + 1.2))
        if s > 0:
            pill(d, CX, 1110, "COMMERCE SECRETARY", F("black", int(44 * s)), col(DARK), col(GOLD), padx=30)
    return {"warp": 0.8, "shake": shake(lt - t2, 10, 0, .4) if lt > t2 else (0, 0)}

# ---------------- 2. AI labs ----------------
def s_an1(d, fx, lt, dur, subs): return title_scene(d, lt, "02", "AI LABS HIT\nTHE BRAKES", MAG, ic_pause)

def s_an2(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "ANTHROPIC", F("anton", 110), col(WHITE, 255 * p), spacing=6)
    text(d, (CX, 500), "NEXT-MODEL PRETRAINING", F("black", 46), col(MAG, 255 * p), spacing=3)
    months = ["NOV", "DEC", "JAN"]
    for i, m in enumerate(months):
        x = 220 + i * 320
        card(d, x - 130, 620, x + 130, 840, [GREY, GREY, GREEN][i], p, r=22)
        text(d, (x, 730), m, F("anton", 96), col(WHITE, 255 * p))
    m = eio(prog(lt, 2.5, 6.5))
    x = 220 + 640 * m
    d.polygon([(x - 30, 900), (x + 30, 900), (x, 860)], fill=col(GOLD))
    d.line([(220, 920), (x, 920)], fill=col(GOLD), width=8)
    wk = int(6 * m)
    pill(d, CX, 1040, f"DELAYED  +{wk} WEEKS" + ("  (AT LEAST)" if m > .98 else ""), F("black", 50), col(DARK), col(GOLD), padx=34)
    q = eo(prog(lt, 6.6, 7.0))
    text(d, (CX, 1180), "DARIO AMODEI · CEO", F("black", 44), col(GREY, 255 * q), spacing=4)
    return {"warp": 0.8}

def s_an3(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    pill(d, CX, 420, "NO INCIDENT", F("black", 52), col(WHITE, 255 * p), col((60, 66, 90), 255 * p), padx=36)
    cross(d, CX + 220, 420, 22 * p, col(RED), w=10)
    cx, cy, s = CX, 780, 1 + .04 * math.sin(lt * 6)
    pts = [(cx, cy - 230 * s), (cx + 200 * s, cy - 150 * s), (cx + 175 * s, cy + 70 * s), (cx, cy + 230 * s), (cx - 175 * s, cy + 70 * s), (cx - 200 * s, cy - 150 * s)]
    q = eback(prog(lt, .5, 1.0))
    if q > 0:
        d.polygon(pts, fill=(10, 30, 24, 230))
        d.line(pts + [pts[0]], fill=col(GREEN), width=10)
        check(d, cx, cy, 90, col(GREEN), w=22, p=prog(lt, .9, 1.6))
    q2 = eo(prog(lt, 1.6, 2.0))
    text(d, (CX, 1110), "A HIGHER STANDARD", F("anton", 100), col(WHITE, 255 * q2), spacing=3)
    text(d, (CX, 1220), "OF SAFETY", F("anton", 100), col(GREEN, 255 * q2), spacing=3)
    return {"warp": 0.6}

def s_an4(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, 140, 380, 940, 760, WHITE, p, fill=(20, 24, 40))
    r = random.Random(2)
    off = (lt * 60) % 46
    for k in range(9):
        y = 420 + k * 46 - off
        if 400 < y < 740:
            w = 600 * (0.6 + .4 * r.random())
            d.rounded_rectangle([200, y, 200 + w, y + 18], radius=9, fill=col(GREY, 140))
    words = int(4000 * eo(prog(lt, .3, 2.5)))
    pill(d, CX, 760, f"{words:,} WORDS", F("anton", 64), col(DARK), col(GOLD), padx=36, pady=10)
    asks = [("MANDATORY TESTING", "of powerful models", 3.2), ("BLOCK MODELS", "that cross danger lines without safeguards", 5.6)]
    for i, (a, b, st) in enumerate(asks):
        q = eo(prog(lt, st, st + .4))
        if q <= 0: continue
        y = 900 + i * 190
        card(d, 90 + 100 * (1 - q), y, 990, y + 160, MAG, q, r=22)
        d.ellipse([130, y + 40, 210, y + 120], fill=col(MAG, 255 * q))
        check(d, 170, y + 82, 22, col(DARK), w=10, p=prog(lt, st + .2, st + .6))
        d.text((240, y + 55), a, font=F("black", 50), fill=col(WHITE, 255 * q), anchor="lm")
        d.text((240, y + 115), b, font=F("semi", 36), fill=col(GREY, 255 * q), anchor="lm")
    return {"warp": 0.7}

def s_oa1(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    text(d, (CX, 380), "OPENAI", F("anton", 110), col(WHITE, 255 * p), spacing=8)
    text(d, (CX, 470), "SAM ALTMAN · GREG BROCKMAN", F("black", 40), col(CYAN, 255 * p), spacing=3)
    x0, y0, x1, y1 = 140, 1180, 940, 600
    d.line([(x0, y0), (x1 + 20, y0)], fill=col(GREY), width=4); d.line([(x0, y0), (x0, y1 - 30)], fill=col(GREY), width=4)
    hp = eio(prog(lt, .5, 3.5))
    d.line([(x0, y0 - 120), (lerp(x0, x1, hp), y0 - 120 - 80 * hp)], fill=col(CYAN), width=10)
    if hp > .1: d.text((lerp(x0, x1, hp) - 10, y0 - 170 - 80 * hp), "PEOPLE", font=F("black", 36), fill=col(CYAN), anchor="rm")
    cap_y = 760
    q = eo(prog(lt, 3.0, 3.5))
    if q > 0:
        for x in range(x0, x1, 40): d.line([(x, cap_y), (x + 22, cap_y)], fill=col(RED, 255 * q), width=6)
        pill(d, 790, cap_y - 50, "SHARED LIMIT", F("black", 36), col(WHITE, 255 * q), col(RED, 255 * q))
    ap = eio(prog(lt, .8, 4.5))
    pts = []
    for i in range(int(80 * ap) + 1):
        x = i / 80
        y = (math.exp(6 * x) - 1) / (math.exp(6) - 1)
        yy = lerp(y0 - 20, 560, y)
        if q > 0: yy = max(yy, cap_y + 12)
        pts.append((lerp(x0, x1, x), yy))
    for i in range(1, len(pts)): d.line([pts[i - 1], pts[i]], fill=col(MAG), width=12)
    if pts: d.text((pts[-1][0] - 10, pts[-1][1] + 40), "AI", font=F("anton", 56), fill=col(MAG), anchor="rm")
    return {"warp": 0.9}

def s_oa2(d, fx, lt, dur, subs):
    text(d, (CX, 400), "UNLOCK ONLY WITH", F("black", 50), col(WHITE), spacing=4)
    text(d, (CX, 480), "PROVEN SAFEGUARDS", F("anton", 90), col(GREEN), spacing=3)
    for i in range(4):
        x = 140 + i * 210; y = 1150 - i * 150
        lit = prog(lt, .6 + i * .9, 1.0 + i * .9)
        d.rectangle([x, y, x + 200, 1200], fill=col(mix((40, 46, 70), GREEN, lit * .6)))
        d.rectangle([x, y, x + 200, y + 12], fill=col(GREEN if lit > .5 else GREY))
        text(d, (x + 100, y - 40), f"LEVEL {i + 1}", F("black", 32), col(WHITE))
        if lit < 1:
            ic_lock(d, x + 100, y - 140, 34, GREY)
        else:
            check(d, x + 100, y - 120, 34, col(GREEN), w=12)
    return {"warp": 0.8}

# ---------------- 3. UK ----------------
def s_uk1(d, fx, lt, dur, subs): return title_scene(d, lt, "03", "BRITAIN SOUNDS\nTHE ALARM", GOLD, ic_siren)

def s_uk2(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    text(d, (CX, 390), "UK PRIME MINISTER", F("black", 44), col(GOLD, 255 * p), spacing=4)
    text(d, (CX, 480), "ANDY BURNHAM", F("anton", 110), col(WHITE, 255 * p), spacing=4)
    rows = [("AI CAPABILITY", MAG, .95), ("HUMAN OVERSIGHT", CYAN, .62)]
    for i, (lab, c, v) in enumerate(rows):
        y = 680 + i * 220
        d.text((120, y), lab, font=F("black", 48), fill=col(WHITE), anchor="lm")
        d.rounded_rectangle([120, y + 50, 960, y + 120], radius=35, fill=(30, 36, 56, 255))
        g = eio(prog(lt, .8, dur - 1)) * v
        if g > .03: d.rounded_rectangle([120, y + 50, 120 + 840 * g, y + 120], radius=35, fill=col(c))
    q = eback(prog(lt, dur - 1.6, dur - 1.2))
    if q > 0: pill(d, CX, 1200, "OUTPACING CONTROL?", F("black", int(54 * q)), col(WHITE), col(RED))
    return {"warp": 1.4}

def s_uk3(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, 120, 360, 960, 520, GOLD, p)
    text(d, (CX, 415), "LETTER FROM THE", F("black", 38), col(GREY, 255 * p), spacing=4)
    text(d, (CX, 470), "AI SECURITY INSTITUTE", F("anton", 70), col(WHITE, 255 * p), spacing=2)
    cx, cy, R = CX, 830, 220
    a = lt * 220
    d.arc([cx - R, cy - R, cx + R, cy + R], a, a + 300, fill=col(MAG), width=16)
    ex = cx + R * math.cos(math.radians(a + 300)); ey = cy + R * math.sin(math.radians(a + 300))
    d.ellipse([ex - 26, ey - 26, ex + 26, ey + 26], fill=col(MAG))
    text(d, (cx, cy), "AI", F("anton", 150), col(WHITE))
    q = eo(prog(lt, 2.5, 3.0))
    text(d, (CX, 1130), "SELF-IMPROVING AI", F("anton", 90), col(MAG, 255 * q), spacing=3)
    text(d, (CX, 1230), "“COME A LOT CLOSER”", F("black", 52), col(WHITE, 255 * q), spacing=3)
    return {"warp": 1.0}

def s_uk4(d, fx, lt, dur, subs):
    text(d, (CX, 390), "AI-ASSISTED CYBER ATTACKS", F("black", 46), col(RED), spacing=2)
    text(d, (CX, 450), "BRITAIN", F("black", 36), col(GREY), spacing=8)
    base = 1150; segs = 6; seg_h = 80
    # stacked bar: previous six months
    for k in range(segs):
        q = prog(lt, .3 + k * .25, .5 + k * .25)
        if q <= 0: continue
        y = base - (k + 1) * seg_h
        if q * seg_h > 8: d.rectangle([180, y + (1 - q) * seg_h, 460, y + seg_h - 6], fill=col(mix(CYAN, (40, 90, 160), k / 6)))
    text(d, (320, base + 50), "PREVIOUS", F("black", 40), col(CYAN))
    text(d, (320, base + 100), "6 MONTHS", F("black", 40), col(CYAN))
    h = (segs * seg_h + 90) * eo(prog(lt, 2.2, 3.4))
    if h > 8: d.rectangle([620, base - h, 900, base - 6], fill=col(RED))
    text(d, (760, base + 50), "NOVEMBER", F("black", 40), col(RED))
    text(d, (760, base + 100), "ALONE", F("black", 40), col(RED))
    if h > 300 and int(lt * 4) % 2 == 0:
        text(d, (760, base - h - 50), "▲", F("black", 60), col(RED))
    return {"warp": 1.0, "tint": (40, 0, 0)}

def s_uk5(d, fx, lt, dur, subs):
    cx, cy, R = CX, 760, 260
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col(CYAN, 180), width=5)
    d.ellipse([cx - R * .5, cy - R, cx + R * .5, cy + R], outline=col(CYAN, 100), width=3)
    d.line([(cx - R, cy), (cx + R, cy)], fill=col(CYAN, 100), width=3)
    for i in range(20):
        a = i / 20 * math.tau + lt * .6
        q = prog(lt, .2 + i * .08, .4 + i * .08)
        x, y = cx + (R + 70) * math.cos(a), cy + (R + 70) * math.sin(a) * .9
        if q > 0: d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=col(GOLD, 255 * q))
    text(d, (cx, cy), "G20", F("anton", 170), col(WHITE))
    q = eo(prog(lt, 1.5, 1.9))
    text(d, (CX, 1150), "GLOBAL AI AGREEMENT", F("anton", 86), col(GOLD, 255 * q), spacing=2)
    pill(d, CX, 1260, "UK G20 PRESIDENCY · 2027", F("black", 42), col(DARK, 255 * q), col(CYAN, 255 * q), padx=30)
    return {"warp": 1.0}

# ---------------- 4. Foxconn ----------------
def s_fx1(d, fx, lt, dur, subs):
    o = title_scene(d, lt, "04", "FOXCONN\nRANSOM NOTE", RED, ic_lock)
    o["tint"] = (60, 0, 0); return o

FILES = ["JOB CANDIDATE RECORDS", "FACTORY ACCESS RECORDS", "SUPPLIER RECORDS", "EMPLOYEE VEHICLE RECORDS"]
def s_fx2(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([70, 370, 1010, 1220], radius=24, fill=(8, 10, 16, int(245 * p)), outline=col(RED, 200 * p), width=3)
    d.rectangle([70, 370, 1010, 450], fill=col((60, 8, 14), 255 * p))
    glitch_text(d, (CX, 410), "WHITEARMOR  //  LEAK SITE", F("mono", 40), col(RED, 255 * p), lt, .8)
    text(d, (CX, 520), "CLAIMED: FOXCONN", F("black", 58), col(WHITE, 255 * p), spacing=3)
    for i, f in enumerate(FILES):
        q = eo(prog(lt, 1.2 + i * .9, 1.6 + i * .9))
        if q <= 0: continue
        y = 640 + i * 130
        d.text((130, y), "■", font=F("mono", 40), fill=col(RED, 255 * q), anchor="lm")
        d.text((190, y), f, font=F("mono", 40), fill=col(WHITE, 255 * q), anchor="lm")
        bar = eo(prog(lt, 1.4 + i * .9, 2.4 + i * .9))
        d.rectangle([190, y + 36, 190 + 760 * bar, y + 46], fill=col(RED, 200))
    q = eo(prog(lt, dur - 1.6, dur - 1.2))
    text(d, (CX, 1170), "CLAIM NOT INDEPENDENTLY VERIFIED", F("bold", 34), col(GREY, 255 * q), spacing=2)
    return {"warp": 0.5, "tint": (40, 0, 0)}

def s_fx3(d, fx, lt, dur, subs):
    v = int(15000000 * eo(prog(lt, 0, 2.0)))
    text(d, (CX, 420), "RANSOM DEMAND", F("black", 52), col(RED), spacing=6)
    text(d, (CX, 600), f"${v:,}", F("anton", 150), col(BTC))
    d.ellipse([CX - 90, 720, CX + 90, 900], fill=col(BTC))
    text(d, (CX, 812), "B", F("anton", 130), col(WHITE))
    q = eback(prog(lt, 2.0, 2.4))
    if q > 0:
        card(d, 160, 970, 920, 1240, RED, min(1, q))
        text(d, (CX, 1030), "DEADLINE", F("black", 46), col(RED), spacing=6)
        text(d, (CX, 1140), "DECEMBER 19", F("anton", 110), col(WHITE))
    return {"warp": 1.2, "shake": shake(lt, 12, 0, .6), "tint": (40, 10, 0)}

def s_fx4(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "FOXCONN'S RESPONSE", F("anton", 90), col(WHITE, 255 * p), spacing=3)
    items = [("ATTACK CONFIRMED", GOLD, .6, False), ("SERVERS SECURED", GREEN, 2.0, True), ("OPERATIONS NORMAL", GREEN, 3.6, True)]
    for i, (lab, c, st, ok) in enumerate(items):
        q = eo(prog(lt, st, st + .4))
        if q <= 0: continue
        y = 560 + i * 200
        card(d, 110 + 80 * (1 - q), y, 970, y + 160, c, q, r=24)
        d.ellipse([150, y + 35, 240, y + 125], fill=col(c, 255 * q))
        if ok: check(d, 195, y + 82, 26, col(DARK), w=11, p=prog(lt, st + .2, st + .6))
        else: text(d, (195, y + 80), "!", F("anton", 70), col(DARK))
        d.text((280, y + 80), lab, font=F("black", 56), fill=col(WHITE, 255 * q), anchor="lm")
    return {"warp": 0.7}

# ---------------- 5. AWS ----------------
def s_aw1(d, fx, lt, dur, subs): return title_scene(d, lt, "05", "CLAUDE COMES\nON-PREM", GREEN, ic_cloud)

def rack(d, x, y, w, h, t, c=GREEN):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=col((18, 22, 36)), outline=col(GREY), width=4)
    n = 6
    for k in range(n):
        yy = y + 20 + k * (h - 40) / n
        d.rounded_rectangle([x + 20, yy, x + w - 20, yy + (h - 40) / n - 12], radius=6, fill=col((30, 36, 56)))
        for j in range(3):
            on = (int(t * 8 + k * 3 + j * 5) % 7) < 4
            d.ellipse([x + w - 50 - j * 26, yy + 14, x + w - 36 - j * 26, yy + 28], fill=col(c if on else (40, 60, 50)))

def s_aw2(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    pill(d, CX, 380, "AWS re:INVENT", F("black", 48), col(DARK, 255 * p), col(ORANGE, 255 * p), padx=34)
    m = eio(prog(lt, .8, 3.0))
    cy = lerp(560, 860, m); s = lerp(110, 70, m)
    rack(d, CX - 220, 760, 440, 420, lt)
    ic_cloud(d, CX, cy, s, CYAN)
    text(d, (CX, cy + s * .25), "CLAUDE", F("anton", int(s * .55)), col(DARK))
    q = eback(prog(lt, 3.2, 3.6))
    if q > 0:
        pill(d, CX, 1250, "YOUR OWN DATA CENTER", F("black", int(52 * q)), col(DARK), col(GREEN), padx=34)
    q2 = eback(prog(lt, 5.5, 5.9))
    if q2 > 0:
        pill(d, CX + 280, 520, "FIRST TIME", F("anton", int(56 * q2)), col(WHITE), col(MAG), padx=26)
    return {"warp": 0.9}

def s_aw3(d, fx, lt, dur, subs):
    rack(d, 120, 420, 380, 640, lt)
    ic_lock(d, 310, 1170, 60, GOLD)
    items = [("AWS INSTALLS", "the hardware", .4), ("AWS RUNS", "it on site", 1.8), ("YOU KEEP", "your data in-house", 3.4)]
    for i, (a, b, st) in enumerate(items):
        q = eo(prog(lt, st, st + .4))
        if q <= 0: continue
        y = 450 + i * 230
        card(d, 560 + 60 * (1 - q), y, 1010, y + 190, GREEN, q, r=22)
        text(d, (785, y + 70), a, F("black", 48), col(WHITE, 255 * q))
        text(d, (785, y + 135), b, F("semi", 38), col(GREY, 255 * q))
    q = eo(prog(lt, 5.2, 5.6))
    pill(d, CX, 1280, "FOR REGULATED INDUSTRIES", F("black", 46), col(DARK, 255 * q), col(GOLD, 255 * q), padx=30)
    return {"warp": 0.7}

# ---------------- 6. Apple ----------------
def s_ap1(d, fx, lt, dur, subs): return title_scene(d, lt, "06", "SIRI GETS\nA NEWSROOM", ORANGE, ic_bubble)

OUTLETS = ["ASSOCIATED PRESS", "BBC", "CNN", "THE GUARDIAN", "WASHINGTON POST", "AXIOS", "THE ATLANTIC", "USA TODAY", "LA TIMES"]
def s_ap2(d, fx, lt, dur, subs):
    n = int(21 * eo(prog(lt, .2, 4.0)))
    text(d, (CX, 470), f"{n}", F("anton", 220), col(ORANGE))
    text(d, (CX, 620), "NEWS ORGANISATIONS", F("black", 52), col(WHITE), spacing=4)
    r = random.Random(4)
    for i, o in enumerate(OUTLETS):
        q = eback(prog(lt, .8 + i * .45, 1.1 + i * .45))
        if q <= 0: continue
        x = [300, 780][i % 2] + (r.random() - .5) * 80
        y = 740 + (i // 2) * 120
        pill(d, x, y, o, F("black", int(42 * min(q, 1.2))), col(WHITE), col((40, 46, 70)), outline=col(ORANGE), padx=24, pady=10)
    if lt > 5.0:
        q = eo(prog(lt, 5.0, 5.4))
        pill(d, CX, 1300, "+ MORE", F("black", 40), col(DARK, 255 * q), col(ORANGE, 255 * q))
    return {"warp": 1.0}

def s_ap3(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([420, 400, 1000, 540], radius=40, fill=col(CYAN, 255 * p))
    d.text((460, 470), "What happened today?", font=F("bold", 44), fill=col(DARK, 255 * p), anchor="lm")
    q = eo(prog(lt, .8, 1.2))
    if q > 0:
        d.rounded_rectangle([80, 600, 860, 1000], radius=40, fill=(30, 36, 56, int(250 * q)))
        text(d, (170, 660), "SIRI", F("black", 38), col(ORANGE, 255 * q), anchor="lm")
        dots = int(lt * 3) % 4 if lt < 1.8 else 0
        if lt < 1.8:
            text(d, (180, 760), "." * (dots + 1), F("anton", 80), col(WHITE, 255 * q), anchor="lm")
        else:
            k = prog(lt, 1.8, 3.2)
            for j in range(3):
                w = [620, 560, 440][j] * clamp(k * 3 - j)
                if w > 0: d.rounded_rectangle([130, 730 + j * 60, 130 + w, 760 + j * 60], radius=15, fill=col(GREY, 200))
            q2 = eback(prog(lt, 3.2, 3.6))
            if q2 > 0:
                pill(d, 330, 935, "SOURCE: NEWS PARTNER  ↗", F("black", int(34 * q2)), col(DARK), col(ORANGE), padx=20, pady=8)
    q3 = eo(prog(lt, 4.0, 4.4))
    text(d, (CX, 1160), "MORE ACCURATE,", F("anton", 86), col(WHITE, 255 * q3), spacing=2)
    text(d, (CX, 1260), "UP-TO-DATE ANSWERS", F("anton", 86), col(ORANGE, 255 * q3), spacing=2)
    return {"warp": 0.8}

# ---------------- wrap-up ----------------
def s_wr1(d, fx, lt, dur, subs):
    s = eback(prog(lt, 0, .35))
    text(d, (CX, 760), "?", F("anton", int(460 * s)), col(GOLD))
    text(d, (CX, 1120), "WHAT DOES THIS", F("anton", 90), col(WHITE), spacing=3)
    text(d, (CX, 1220), "WEEK TELL US", F("anton", 90), col(CYAN), spacing=3)
    return {"warp": 3.0}

def s_wr2(d, fx, lt, dur, subs):
    cols = [("BUILDERS", "WANT SPEED LIMITS", MAG, ic_pause, 0.2), ("GOVERNMENTS", "WRITING THE RULES", GOLD, ic_siren, 2.6), ("ATTACKERS", "ALREADY USING AI", RED, ic_lock, 5.0)]
    for i, (a, b, c, ic, st) in enumerate(cols):
        q = eo(prog(lt, st, st + .4))
        if q <= 0: continue
        y = 380 + i * 300
        card(d, 90 + 120 * (1 - q), y, 990, y + 260, c, q)
        ic(d, 230, y + 130, 62, c, lt)
        d.text((360, y + 100), a, font=F("anton", 80), fill=col(WHITE, 255 * q), anchor="lm")
        d.text((360, y + 185), b, font=F("black", 42), fill=col(c, 255 * q), anchor="lm")
    return {"warp": 1.0}

def s_wr3(d, fx, lt, dur, subs):
    text(d, (CX, 400), "DO THIS WEEK", F("anton", 110), col(GREEN), spacing=6)
    items = [("TURN ON 2FA", "on email, bank and social", 1.4), ("VERIFY URGENT PAYMENTS", "call back on a known number", 3.6), ("DOUBT “TOO REAL”", "voices and videos", 6.2)]
    for i, (a, b, st) in enumerate(items):
        q = eo(prog(lt, st, st + .4))
        if q <= 0: continue
        y = 540 + i * 230
        card(d, 90, y, 990, y + 190, GREEN, q, r=24)
        d.ellipse([130, y + 50, 220, y + 140], fill=col(GREEN, 255 * q))
        check(d, 175, y + 97, 26, col(DARK), w=11, p=prog(lt, st + .2, st + .6))
        d.text((260, y + 72), a, font=F("black", 52), fill=col(WHITE, 255 * q), anchor="lm")
        d.text((260, y + 140), b, font=F("semi", 38), fill=col(GREY, 255 * q), anchor="lm")
    return {"warp": 0.8}

def s_wr4(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "WHICH STORY", F("anton", 110), col(WHITE, 255 * p), spacing=3)
    text(d, (CX, 520), "SURPRISED YOU?", F("anton", 110), col(GOLD, 255 * p), spacing=3)
    for i, (t, c) in enumerate(MENU):
        q = eback(prog(lt, .4 + i * .15, .7 + i * .15))
        if q <= 0: continue
        x = 200 + (i % 3) * 340; y = 720 + (i // 3) * 190
        d.ellipse([x - 70 * q, y - 70 * q, x + 70 * q, y + 70 * q], fill=col(c))
        text(d, (x, y), f"{i + 1}", F("anton", int(90 * q)), col(DARK))
    q = eback(prog(lt, 2.0, 2.4))
    if q > 0:
        d.rounded_rectangle([210, 1090, 870, 1230], radius=40, fill=col(MAG))
        d.polygon([(300, 1225), (270, 1290), (360, 1225)], fill=col(MAG))
        text(d, (CX, 1160), "COMMENT BELOW", F("black", int(56 * q)), col(WHITE), spacing=3)
    return {"warp": 1.2}

V1S = {"hook": s_hook, "intro": s_intro, "menu": s_menu,
       "nv1": s_nv1, "nv2": s_nv2, "nv3": s_nv3, "nv4": s_nv4, "nv5": s_nv5, "nv6": s_nv6, "nv7": s_nv7, "nv8": s_nv8,
       "an1": s_an1, "an2": s_an2, "an3": s_an3, "an4": s_an4, "oa1": s_oa1, "oa2": s_oa2,
       "uk1": s_uk1, "uk2": s_uk2, "uk3": s_uk3, "uk4": s_uk4, "uk5": s_uk5,
       "fx1": s_fx1, "fx2": s_fx2, "fx3": s_fx3, "fx4": s_fx4,
       "aw1": s_aw1, "aw2": s_aw2, "aw3": s_aw3,
       "ap1": s_ap1, "ap2": s_ap2, "ap3": s_ap3,
       "wr1": s_wr1, "wr2": s_wr2, "wr3": s_wr3, "wr4": s_wr4,
       "sign": lambda *a: sc_sign(*a, "WEEK IN TECH")}
V2S = {}
