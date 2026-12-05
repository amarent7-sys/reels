import math, random
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"


def chip(d, cx, cy, s, t, c=CYAN, a=255, label=None):
    """A glowing microchip: body, pins and an animated die grid."""
    h = s / 2
    for i in range(7):
        o = -h + s * (i + 1) / 8
        for (x1, y1, x2, y2) in ((cx + o, cy - h - s * .12, cx + o, cy - h), (cx + o, cy + h, cx + o, cy + h + s * .12),
                                 (cx - h - s * .12, cy + o, cx - h, cy + o), (cx + h, cy + o, cx + h + s * .12, cy + o)):
            d.line([(x1, y1), (x2, y2)], fill=col(GREY, a), width=max(3, int(s * .025)))
    d.rounded_rectangle([cx - h, cy - h, cx + h, cy + h], radius=s * .08, fill=(14, 18, 32, int(a * .95)), outline=col(c, a), width=max(3, int(s * .02)))
    g = s * .62; n = 6
    if g / n < 4: n = 0
    for i in range(n):
        for j in range(n):
            lit = .5 + .5 * math.sin(t * 4 + i * 1.3 + j * .7)
            x = cx - g / 2 + g * i / n; y = cy - g / 2 + g * j / n
            m = max(1, min(3, g / n / 4))
            d.rectangle([x + m, y + m, x + g / n - m, y + g / n - m], fill=col(mix((30, 40, 70), c, lit), a))
    if label:
        pill(d, cx, cy, label, F("black", s * .16), col(DARK, a), col(c, a))


def factory(d, x, base, w, h, p, c=CYAN, lit=1.0):
    """Saw-tooth fab building that rises with p (0..1)."""
    hh = h * p
    if hh <= 2: return
    top = base - hh
    d.rectangle([x, top, x + w, base], fill=(14, 18, 32, 245), outline=col(c), width=4)
    teeth = 4
    for i in range(teeth):
        x0 = x + w * i / teeth; x1 = x + w * (i + 1) / teeth
        d.polygon([(x0, top), (x1, top), (x1, top - 50 * p)], fill=col(c, 200))
    for r in range(3):
        for k in range(4):
            wx = x + 20 + k * (w - 40) / 4; wy = top + 30 + r * (hh - 50) / 3
            if wy + 22 < base - 10:
                d.rectangle([wx, wy, wx + (w - 40) / 4 - 16, wy + 22], fill=col(GOLD, 200 * lit))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 400, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, GOLD, n=4, rmax=520, period=1.2, w=5)
    v = int(100 * eo(prog(lt, 0, .9)))
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 700), f"+${v}B", F("anton", int(260 * (0.6 + .4 * s))), col(GOLD), lt, amt=1.4 - lt * .4)
    q = eo(prog(lt, 1.1, 1.5))
    if q > 0:
        text(d, (CX, 930 + 40 * (1 - q)), "JUST FOR CHIPS", F("anton", 120), col(CYAN, 255 * q), spacing=6)
        chip(d, CX, 1150, 150, lt, CYAN, 255 * q)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (50, 30, 0)}


def s_fab(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 380), "PHOENIX, ARIZONA  ·  DEC 4", F("bold", 40), col(GREY, 255 * q), spacing=3)
    base = 1120
    d.line([(80, base), (1000, base)], fill=col(GREY, 255 * q), width=4)
    for i in range(4):
        factory(d, 90 + i * 180, base, 160, 230 + 20 * i, eo(prog(lt, .2 + i * .25, .6 + i * .25)), CYAN)
        pill(d, 170 + i * 180, base + 50, f"FAB {i + 1}", F("bold", 30), col(WHITE, 255 * eo(prog(lt, .4 + i * .25, .7 + i * .25))), col((30, 40, 70)))
    st = 1.6
    p = eio(prog(lt, st, st + 1.6))
    if lt > st:
        x = 820
        for k in range(8):  # blueprint grid for the new fab
            d.line([(x + k * 22, base - 340 * p), (x + k * 22, base)], fill=col(GOLD, 90), width=2)
        factory(d, x, base, 170, 340, p, GOLD, lit=.4)
        b = eback(prog(lt, st + .8, st + 1.2))
        if b > 0:
            pill(d, 905, base - 440, "FAB 5", F("black", int(52 * b)), col(DARK), col(GOLD))
    q2 = eo(prog(lt, 3.2, 3.6))
    if q2 > 0:
        text(d, (CX, 520), "GROUNDBREAKING", F("anton", 110), col(WHITE, 255 * q2), spacing=6)
    return {"warp": 0.8}


def s_wei(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    y0 = 430 + 80 * (1 - q)
    d.rounded_rectangle([90, y0, 990, y0 + 700], radius=34, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=4)
    text(d, (CX, y0 + 80), "TSMC CEO", F("bold", 44), col(GREY, 255 * q), spacing=6)
    text(d, (CX, y0 + 160), "C.C. WEI", F("anton", 110), col(WHITE, 255 * q), spacing=6)
    d.line([(200, y0 + 240), (880, y0 + 240)], fill=col((50, 60, 90), 255 * q), width=3)
    b = eback(prog(lt, .9, 1.4))
    if b > 0:
        v = int(100 * eo(prog(lt, .9, 2.2)))
        text(d, (CX, y0 + 420), f"+${v}B", F("anton", int(230 * b)), col(GOLD))
    q2 = eo(prog(lt, 2.0, 2.4))
    if q2 > 0:
        text(d, (CX, y0 + 610), "MORE FOR ARIZONA", F("black", 58), col(CYAN, 255 * q2), spacing=4)
    return {"warp": 1.0}


def s_total(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 390), "ARIZONA TOTAL, PER TRUMP", F("bold", 42), col(GREY, 255 * q), spacing=3)
    base, x0, x1 = 1160, 260, 820
    top = 560; scale = (base - top) / 365
    p1 = eo(prog(lt, .3, 1.3))
    h1 = 265 * scale * p1
    d.rectangle([x0 - 120, base - h1, x0 + 120, base], fill=col(CYAN, 200))
    text(d, (x0, base - h1 - 60), "$265B", F("anton", 80), col(CYAN, 255 * p1))
    text(d, (x0, base + 50), "BEFORE", F("black", 44), col(WHITE, 255 * p1))
    p2 = eio(prog(lt, 1.6, 3.4))
    if lt > 1.6:
        d.rectangle([x1 - 120, base - 265 * scale, x1 + 120, base], fill=col(CYAN, 200))
        hh = 100 * scale * p2
        d.rectangle([x1 - 120, base - 265 * scale - hh, x1 + 120, base - 265 * scale], fill=col(GOLD, 240))
        if p2 > .1:
            text(d, (x1, base - 265 * scale - hh / 2), "+100", F("anton", 64), col(DARK))
        v = 265 + int(100 * p2)
        text(d, (x1, base - 265 * scale - hh - 60), f"${v}B", F("anton", 80), col(GOLD))
        text(d, (x1, base + 50), "NOW", F("black", 44), col(WHITE))
        arrow(d, x0 + 150, base - h1 - 40, x1 - 150, base - 265 * scale - hh - 40, col(WHITE, 200), w=8, head=28)
    return {"warp": 0.6 + 2 * p2}


def s_quote(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    y0 = 470 + 60 * (1 - q)
    d.rounded_rectangle([80, y0, 1000, y0 + 640], radius=34, fill=(14, 18, 32, int(245 * q)), outline=col(GOLD, 255 * q), width=5)
    text(d, (180, y0 + 90), "“", F("anton", 220), col(GOLD, 255 * q))
    lines = ["SINGLE LARGEST", "INDUSTRIAL", "INVESTMENT IN", "AMERICAN HISTORY"]
    for i, ln in enumerate(lines):
        p = eo(prog(lt, .3 + i * .45, .7 + i * .45))
        if p > 0:
            text(d, (CX + 40 * (1 - p), y0 + 170 + i * 100), ln, F("anton", 92), col(WHITE if i % 2 == 0 else GOLD, 255 * p), spacing=3)
    p2 = eo(prog(lt, 2.4, 2.8))
    if p2 > 0:
        text(d, (CX, y0 + 590), "— PRESIDENT TRUMP", F("black", 44), col(GREY, 255 * p2), spacing=3)
    return {"warp": 1.2}


def s_catch(d, fx, lt, dur, subs):
    a = .5 + .5 * math.sin(lt * 10)
    d.rectangle([0, 0, W, H], outline=col(ORANGE, 120 + 120 * a), width=26)
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 470), "BUT...", F("anton", int(170 * q)), col(ORANGE), spacing=6)
    p = eo(prog(lt, .5, 1.0))
    bx, by, bw, bh = 160, 700, 760, 140
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=30, outline=col(WHITE, 255 * p), width=5)
    known = bw * .55 * p
    d.rounded_rectangle([bx + 8, by + 8, bx + 8 + known, by + bh - 8], radius=24, fill=col(CYAN, 200 * p))
    for k in range(10):  # hatched "uncertain" part
        xx = bx + 8 + bw * .55 + k * 34
        if xx < bx + bw - 20 and p > .9:
            d.line([(xx, by + bh - 12), (xx + 30, by + 12)], fill=col(ORANGE, 220), width=6)
    if p > .9:
        d.text((bx + 30, by + bh + 50), "NEW?", font=F("black", 44), fill=col(CYAN), anchor="lm")
        d.text((bx + bw - 30, by + bh + 50), "OLD PLEDGES?", font=F("black", 44), fill=col(ORANGE), anchor="rm")
    b = eback(prog(lt, 1.2, 1.6))
    if b > 0:
        text(d, (CX, 1130), "?", F("anton", int(200 * b)), col(ORANGE))
    return {"warp": 0.5, "tint": (60, 30, 0)}


def s_why(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 400), "WHY IT MATTERS", F("anton", 110), col(WHITE, 255 * q), spacing=4)
    cy = 800
    chip(d, CX, cy, 230 * (0.6 + .4 * eback(prog(lt, .1, .6))), lt, CYAN, 255, "AI")
    custs = [("NVIDIA", 200, 600, GREEN), ("APPLE", 880, 600, WHITE), ("AMD", CX, 1160, MAG)]
    for i, (name, x, y, c) in enumerate(custs):
        st = (subs[1] if len(subs) > 1 else 1.6) + .3 + i * .45
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        ex = lerp(CX, x, p); ey = lerp(cy, y, p)
        d.line([(CX, cy), (ex, ey)], fill=col(c, 180), width=6)
        k = (lt * 1.2 + i * .3) % 1
        d.ellipse([lerp(CX, ex, k) - 10, lerp(cy, ey, k) - 10, lerp(CX, ex, k) + 10, lerp(cy, ey, k) + 10], fill=col(GOLD))
        pill(d, ex, ey, name, F("black", 50), col(DARK), col(c))
    return {"warp": 1.4}


def s_history(d, fx, lt, dur, subs):
    x0, y0, x1, y1 = 150, 1150, 950, 500
    q = eo(prog(lt, 0, .4))
    d.line([(x0, y0), (x1 + 20, y0)], fill=col(GREY, 255 * q), width=4)
    d.line([(x0, y0), (x0, y1 - 40)], fill=col(GREY, 255 * q), width=4)
    p = eio(prog(lt, .4, dur - .4))
    hx, hy = curve_draw(d, x0, y0, x1, y1, p, k=4, colA=CYAN, colB=GOLD, width=12, t=lt)
    b = eback(prog(lt, .2, .6))
    pill(d, x0 + 120, y0 - 80, "2020 · $12B", F("black", int(44 * max(b, .01))), col(DARK), col(CYAN))
    if p > .97:
        b2 = eback(prog(lt, dur - .6, dur - .2))
        pill(d, x1 - 150, y1 - 110, "2026 · $365B PLAN", F("black", int(48 * max(b2, .01))), col(DARK), col(GOLD))
    text(d, (CX, 400), "ONE FACTORY", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    d.text((x1 + 10, y0 + 45), "PLANNED INVESTMENT", font=F("bold", 30), fill=col(GREY, 255 * q), anchor="rm")
    return {"warp": 0.6 + 2 * p}


def s_now(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "STATUS", F("anton", 110), col(WHITE, 255 * q), spacing=6)
    rows = [("FAB 1", "MASS PRODUCTION", GREEN, 0.3, True), ("FAB 2", "DUE 2027", GOLD, subs[1] if len(subs) > 1 else 2.6, False)]
    for i, (lab, st_txt, c, st, done) in enumerate(rows):
        p = eo(prog(lt, st, st + .45))
        if p <= 0: continue
        y = 640 + i * 330
        d.rounded_rectangle([90, y - 120, 990, y + 120], radius=28, fill=(14, 18, 32, int(240 * p)), outline=col(c, 255 * p), width=4)
        d.text((140, y - 45), lab, font=F("anton", 90), fill=col(c, 255 * p), anchor="lm")
        d.text((140, y + 55), st_txt, font=F("black", 50), fill=col(WHITE, 255 * p), anchor="lm")
        if done:
            check(d, 900, y, 44, col(GREEN), w=14, p=prog(lt, st + .3, st + .9))
        else:
            bp = eio(prog(lt, st + .2, dur))
            d.rounded_rectangle([640, y - 18, 940, y + 18], radius=18, outline=col(GOLD), width=3)
            d.rounded_rectangle([644, y - 14, 644 + 292 * bp * .7, y + 14], radius=14, fill=col(GOLD))
    return {"warp": 0.8}


def s_jobs(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    v = int(18000 * eo(prog(lt, .1, 1.8)))
    text(d, (CX, 520), f"~{v:,}", F("anton", 210), col(GOLD, 255 * q))
    text(d, (CX, 690), "DIRECT TSMC JOBS", F("black", 60), col(WHITE, 255 * q), spacing=4)
    n = int(40 * prog(lt, .2, 1.8))
    for i in range(n):
        r, c = divmod(i, 10)
        x = 150 + c * 87; y = 840 + r * 105
        d.ellipse([x - 16, y - 40, x + 16, y - 8], fill=col(CYAN))
        d.rounded_rectangle([x - 28, y - 2, x + 28, y + 46], radius=18, fill=col(CYAN, 200))
    return {"warp": 1.0}


def s_world(d, fx, lt, dur, subs):
    cx, cy, R = CX, 780, 300
    q = eo(prog(lt, 0, .4))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col(CYAN, 200 * q), width=5)
    for k in (-.6, -.3, 0, .3, .6):
        d.line([(cx - R * math.sqrt(1 - k * k), cy + R * k), (cx + R * math.sqrt(1 - k * k), cy + R * k)], fill=col(CYAN, 90 * q), width=2)
    for k in range(4):
        w = R * abs(math.cos(lt * .8 + k * .8))
        d.ellipse([cx - w, cy - R, cx + w, cy + R], outline=col(CYAN, 90 * q), width=2)
    r = random.Random(5)
    for i in range(9):
        a = r.random() * math.tau; rr = r.random() * R * .8
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * .9
        p = eback(prog(lt, .2 + i * .1, .5 + i * .1))
        if p > 0: chip(d, x, y, max(12, 46 * p), lt, GOLD)
    st = subs[0] + 1.3 if subs else 1.3
    b = eback(prog(lt, st, st + .4))
    if b > 0:
        pill(d, CX, 1180, "INCLUDING INDIA", F("black", int(56 * b)), col(DARK), col(GOLD))
    p2 = eo(prog(lt, st + .6, dur))
    yb = 470 - 60 * p2
    d.line([(160, yb), (920, yb)], fill=col(MAG), width=10)
    arrow(d, 960, yb + 80, 960, yb - 10, col(MAG), w=10, head=30)
    d.text((160, yb - 40), "THE BAR", font=F("black", 44), fill=col(MAG), anchor="lm")
    return {"warp": 1.2}


def s_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 480), "CHIPS =", F("anton", int(140 * q)), col(WHITE), spacing=4)
    text(d, (CX, 650), "THE NEW OIL?", F("anton", int(140 * q)), col(GOLD), spacing=4)
    p = eo(prog(lt, .9, 1.3))
    if p > 0:
        y = 860 + 40 * (1 - p)
        d.rounded_rectangle([170, y, 910, y + 260], radius=40, fill=(14, 18, 32, int(245 * p)), outline=col(MAG, 255 * p), width=5)
        d.polygon([(260, y + 258), (330, y + 258), (240, y + 330)], fill=col(MAG, 255 * p))
        dots = int(lt * 3) % 4
        text(d, (CX, y + 130), "COMMENT" + "." * dots, F("black", 70), col(WHITE, 255 * p), spacing=3)
    return {"warp": 1.0}


V1S = {"hook": s_hook, "fab": s_fab, "wei": s_wei, "total": s_total, "quote": s_quote, "catch": s_catch,
       "why": s_why, "history": s_history, "now": s_now, "jobs": s_jobs, "world": s_world, "outro": s_outro,
       "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
