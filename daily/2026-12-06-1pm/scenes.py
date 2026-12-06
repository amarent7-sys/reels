import math, random
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"
PANEL = (14, 18, 32)


def sub(subs, i, dflt):
    return subs[i] if len(subs) > i else dflt


def chip(d, cx, cy, s, t, c=CYAN, a=255, label=None):
    h = s / 2
    for i in range(7):
        o = -h + s * (i + 1) / 8
        for (x1, y1, x2, y2) in ((cx + o, cy - h - s * .12, cx + o, cy - h), (cx + o, cy + h, cx + o, cy + h + s * .12),
                                 (cx - h - s * .12, cy + o, cx - h, cy + o), (cx + h, cy + o, cx + h + s * .12, cy + o)):
            d.line([(x1, y1), (x2, y2)], fill=col(GREY, a), width=max(3, int(s * .025)))
    d.rounded_rectangle([cx - h, cy - h, cx + h, cy + h], radius=s * .08, fill=(*PANEL, int(a * .95)), outline=col(c, a), width=max(3, int(s * .02)))
    g = s * .62; n = 6
    if g / n >= 4:
        for i in range(n):
            for j in range(n):
                lit = .5 + .5 * math.sin(t * 4 + i * 1.3 + j * .7)
                x = cx - g / 2 + g * i / n; y = cy - g / 2 + g * j / n
                m = max(1, min(3, g / n / 4))
                d.rectangle([x + m, y + m, x + g / n - m, y + g / n - m], fill=col(mix((30, 40, 70), c, lit), a))
    if label:
        pill(d, cx, cy, label, F("black", s * .16), col(DARK, a), col(c, a))


def clock(d, cx, cy, R, t_hand, c=WHITE, a=255):
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(*PANEL, int(240 * a / 255)), outline=col(c, a), width=8)
    for k in range(12):
        an = k / 12 * math.tau
        d.line([(cx + R * .82 * math.sin(an), cy - R * .82 * math.cos(an)), (cx + R * .94 * math.sin(an), cy - R * .94 * math.cos(an))], fill=col(GREY, a), width=6)
    am = t_hand * math.tau; ah = t_hand / 12 * math.tau + 5 / 12 * math.tau
    d.line([(cx, cy), (cx + R * .5 * math.sin(ah), cy - R * .5 * math.cos(ah))], fill=col(c, a), width=14)
    d.line([(cx, cy), (cx + R * .78 * math.sin(am), cy - R * .78 * math.cos(am))], fill=col(RED, a), width=8)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=col(c, a))


def stamp(d, cx, cy, s, p, c=RED):
    if p <= 0: return
    f = F("anton", int(88 * (2.2 - 1.2 * p)))
    w = d.textlength(s, font=f); b = d.textbbox((0, 0), s, font=f); h = b[3] - b[1]
    d.rounded_rectangle([cx - w / 2 - 30, cy - h / 2 - 34, cx + w / 2 + 30, cy + h / 2 + 34], radius=18, outline=col(c, 255 * p), width=10)
    d.text((cx, cy), s, font=f, fill=col(c, 255 * p), anchor="mm")


# 1 ─ hook: deadline clock ticks past, MISSED stamp
def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 380, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=500, period=1.2, w=5)
    clock(d, CX, 740, 230, .5 + eio(prog(lt, 0, 1.0)) * .12)
    glitch_text(d, (CX, 1060), "NVIDIA", F("anton", 150), col(GREEN), lt, amt=1.3)
    stamp(d, CX, 740, "DEADLINE MISSED", eback(prog(lt, .9, 1.25)))
    sh = int(18 * max(0, 1 - abs(lt - 1.1) / .4)) if lt > .9 else 0
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (60, 0, 0)}


# 2 ─ late: Form 10-Q, progress bar stalls, "NEEDS MORE TIME"
def s_late(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 380), "TO THE SEC  ·  FRIDAY, DEC 4", F("bold", 40), col(GREY, 255 * q), spacing=3)
    x0, y0 = 250, 470 + 60 * (1 - q)
    d.rounded_rectangle([x0, y0, x0 + 580, y0 + 560], radius=24, fill=(*PANEL, int(245 * q)), outline=col(CYAN, 255 * q), width=5)
    d.polygon([(x0 + 480, y0), (x0 + 580, y0 + 100), (x0 + 480, y0 + 100)], fill=col(CYAN, 120 * q))
    text(d, (x0 + 290, y0 + 110), "FORM 10-Q", F("anton", 96), col(WHITE, 255 * q), spacing=4)
    text(d, (x0 + 290, y0 + 200), "QUARTERLY REPORT", F("black", 40), col(GREY, 255 * q), spacing=3)
    for k in range(4):
        w = [420, 360, 400, 300][k] * eo(prog(lt, .3 + k * .15, .7 + k * .15))
        d.rounded_rectangle([x0 + 80, y0 + 270 + k * 50, x0 + 80 + w, y0 + 290 + k * 50], radius=10, fill=col((50, 60, 90), 255 * q))
    pb = min(.72, eo(prog(lt, .3, 2.0)) * .9)
    stall = lt > 2.0
    bx, by = 180, 1110
    d.rounded_rectangle([bx, by, bx + 720, by + 44], radius=22, outline=col(WHITE, 200 * q), width=4)
    c = ORANGE if stall and int(lt * 4) % 2 == 0 else CYAN
    d.rounded_rectangle([bx + 6, by + 6, bx + 6 + 708 * pb, by + 38], radius=16, fill=col(c, 230 * q))
    b = eback(prog(lt, sub(subs, 0, 0) + 1.6, sub(subs, 0, 0) + 2.0))
    if b > 0:
        pill(d, CX, 1230, "NEEDS MORE TIME", F("black", int(56 * b)), col(DARK), col(ORANGE))
    return {"warp": 0.8}


# 3 ─ weak: control checklist, items fail
def s_weak(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 390), "INTERNAL CONTROLS", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    rows = ["FINANCIAL REPORTING", "CONTROL ENVIRONMENT", "ESCALATION", "OVERSIGHT"]
    for i, r in enumerate(rows):
        st = .3 + i * .35
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 560 + i * 140
        d.rounded_rectangle([110 + 40 * (1 - p), y - 52, 970, y + 52], radius=22, fill=(*PANEL, int(240 * p)), outline=col((60, 70, 100), 255 * p), width=3)
        d.text((160, y), r, font=F("black", 46), fill=col(WHITE, 255 * p), anchor="lm")
        if i < 2 and lt > st + .6:
            cross(d, 900, y, 26, col(RED), w=12)
        elif lt > st + .6:
            d.text((900, y), "?", font=F("anton", 70), fill=col(ORANGE), anchor="mm")
    st2 = sub(subs, 0, 0) + 2.2
    b = eback(prog(lt, st2, st2 + .4))
    if b > 0:
        pill(d, CX, 1180, "MATERIAL WEAKNESSES", F("black", int(56 * b)), col(WHITE), col(RED))
    return {"warp": 0.7, "tint": (40, 0, 0)}


# 4 ─ tone: quote card + pyramid with cracked top
def s_tone(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    base, top = 1180, 760
    for i in range(4):
        p = eo(prog(lt, .1 + i * .2, .4 + i * .2))
        if p <= 0: continue
        y1 = base - i * 105; y0 = y1 - 95
        hw = 360 - i * 85
        c = RED if i == 3 else CYAN
        off = (6 * math.sin(lt * 30)) if (i == 3 and lt > 1.4) else 0
        d.rounded_rectangle([CX - hw + off, y0 + 30 * (1 - p), CX + hw + off, y1 + 30 * (1 - p)], radius=12,
                            fill=(*PANEL, int(240 * p)), outline=col(c, 255 * p), width=5)
        if i == 3 and lt > 1.4:
            d.line([(CX - 20, y0), (CX + 10, y0 + 40), (CX - 15, y0 + 60), (CX + 15, y1)], fill=col(RED), width=6)
            text(d, (CX + 220, y0 + 47), "TOP", F("black", 40), col(RED))
    d.rounded_rectangle([90, 340 + 40 * (1 - q), 990, 690 + 40 * (1 - q)], radius=30, fill=(*PANEL, int(245 * q)), outline=col(GOLD, 255 * q), width=5)
    text(d, (160, 420), "“", F("anton", 150), col(GOLD, 255 * q))
    for k, ln in enumerate(["FAILED TO SET AN", "APPROPRIATE TONE AT THE TOP"]):
        p = eo(prog(lt, .4 + k * .5, .8 + k * .5))
        if p > 0:
            f = fit_font(d, ln, "anton", 780, 72)
            text(d, (CX + 20, 450 + k * 100), ln, f, col(WHITE if k == 0 else GOLD, 255 * p), spacing=2)
    p2 = eo(prog(lt, 1.6, 2.0))
    text(d, (CX, 640), "— NVIDIA FILING", F("black", 34), col(GREY, 255 * p2), spacing=3)
    return {"warp": 0.9}


# 5 ─ probe: magnifier sweeping a case file
def s_probe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 390), "BOARD INVESTIGATION", F("anton", 96), col(WHITE, 255 * q), spacing=3)
    x0, y0 = 170, 520
    d.rounded_rectangle([x0, y0 - 40, x0 + 260, y0 + 20], radius=14, fill=col(GOLD, 200 * q))
    d.rounded_rectangle([x0, y0, x0 + 740, y0 + 540], radius=20, fill=(*PANEL, int(245 * q)), outline=col(GOLD, 255 * q), width=5)
    lines = [("SUBJECT", "CEO JENSEN HUANG", WHITE), ("BY", "OUTSIDE COUNSEL", CYAN), ("HIRED BY", "NVIDIA BOARD", CYAN)]
    for i, (k, v, c) in enumerate(lines):
        p = eo(prog(lt, .3 + i * .4, .7 + i * .4))
        if p <= 0: continue
        y = y0 + 110 + i * 150
        d.text((x0 + 50, y - 30), k, font=F("bold", 32), fill=col(GREY, 255 * p), anchor="lm")
        d.text((x0 + 50 + 30 * (1 - p), y + 25), v, font=fit_font(d, v, "anton", 640, 72), fill=col(c, 255 * p), anchor="lm")
    a = lt * 1.6
    mx, my = 860 + 40 * math.cos(a), y0 + 500 + 30 * math.sin(a * 1.3)
    d.ellipse([mx - 80, my - 80, mx + 80, my + 80], outline=col(WHITE), width=10)
    d.ellipse([mx - 70, my - 70, mx + 70, my + 70], fill=col(CYAN, 40))
    d.line([(mx + 56, my + 56), (mx + 130, my + 130)], fill=col(WHITE), width=18)
    return {"warp": 0.8}


# 6 ─ china: chip travelling a dashed path toward a question mark
def s_china(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 390), "THE QUESTION", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    x0, x1, y = 200, 880, 760
    for k in range(18):
        xx = x0 + (x1 - x0) * k / 18
        if (k + int(lt * 6)) % 2 == 0:
            d.line([(xx, y), (xx + 22, y)], fill=col(ORANGE, 220 * q), width=8)
    p = eio(prog(lt, .5, 2.6))
    cx = lerp(x0 + 40, x1 - 210, p)
    chip(d, cx, y, 150, lt, GREEN, 255 * q, "AI")
    b = eback(prog(lt, 1.0, 1.4))
    if b > 0:
        d.rounded_rectangle([x1 - 40, y - 140, x1 + 160, y + 140], radius=26, outline=col(RED), width=6)
        text(d, (x1 + 60, y - 10), "?", F("anton", int(200 * b)), col(RED))
        text(d, (x1 + 60, y + 190), "CHINA", F("black", 50), col(RED))
    st = sub(subs, 0, 0) + 2.4
    b2 = eback(prog(lt, st, st + .4))
    if b2 > 0:
        pill(d, CX, 1160, "ILLEGALLY DIVERTED?", F("black", int(60 * b2)), col(WHITE), col(RED))
    return {"warp": 1.0, "tint": (40, 10, 0)}


# 7 ─ taiwan: shipping crates with scan beam
def s_taiwan(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 390), "RE-EVALUATING", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    text(d, (CX, 490), "SHIPMENTS IN TAIWAN", F("black", 52), col(CYAN, 255 * q), spacing=4)
    for i in range(3):
        for j in range(2):
            p = eback(prog(lt, .2 + (i + j * 3) * .12, .5 + (i + j * 3) * .12))
            if p <= 0: continue
            x = 200 + i * 240; yb = 1100 - j * 200
            s = 90 * p
            d.rectangle([x - s, yb - 2 * s * .9, x + s, yb], fill=(*PANEL, 245), outline=col(GOLD), width=5)
            d.line([(x - s, yb - s * .9), (x + s, yb - s * .9)], fill=col(GOLD, 160), width=3)
            text(d, (x, yb - s * .45), "CONTROLLED", F("bold", max(10, int(22 * p))), col(GOLD))
    sx = 100 + (lt * 380) % 880
    d.rectangle([sx - 6, 640, sx + 6, 1120], fill=col(CYAN, 220))
    d.rectangle([sx - 60, 640, sx, 1120], fill=col(CYAN, 40))
    return {"warp": 0.7}


# 8 ─ senate: columns + question marks
def s_senate(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 390), "SENATE HEARING", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    pill(d, CX, 500, "THURSDAY, DEC 3", F("black", 40), col(DARK, 255 * q), col(GOLD, 255 * q))
    d.polygon([(160, 700), (CX, 590), (920, 700)], fill=col(GREY, 200 * q))
    for k in range(5):
        x = 210 + k * 165
        h = 360 * eo(prog(lt, .1 + k * .08, .5 + k * .08))
        d.rectangle([x - 28, 720, x + 28, 720 + h], fill=col(GREY, 170))
    d.rectangle([140, 1090, 940, 1120], fill=col(GREY, 200 * q))
    r = random.Random(3)
    for i in range(7):
        st = .6 + i * .25
        p = prog(lt, st, st + 1.4)
        if p <= 0 or p >= 1: continue
        x = 220 + r.random() * 640
        y = 1000 - 360 * eo(p)
        text(d, (x, y), "?", F("anton", 90), col(RED if i % 2 else GOLD, 255 * (1 - p * .7)))
    return {"warp": 0.8}


# 9 ─ stock: crashing line chart + counter
def s_stock(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 390), "NVIDIA SHARES · FRIDAY", F("bold", 42), col(GREY, 255 * q), spacing=3)
    x0, x1, y0, y1 = 140, 940, 620, 1150
    d.line([(x0, y1), (x1, y1)], fill=col(GREY, 200 * q), width=3)
    r = random.Random(9)
    pts = []
    n = 40
    for i in range(n + 1):
        x = i / n
        base = 0.25 + 0.6 * eio(clamp((x - .35) / .65))
        yv = y0 + (y1 - y0) * (base + .04 * math.sin(i * 1.7) + .03 * r.random())
        pts.append((lerp(x0, x1, x), yv))
    p = eo(prog(lt, .2, 1.8))
    m = max(2, int(len(pts) * p))
    d.line(pts[:m], fill=col(RED), width=10, joint="curve")
    hx, hy = pts[m - 1]
    d.ellipse([hx - 16, hy - 16, hx + 16, hy + 16], fill=col(WHITE))
    v = 7.8 * eo(prog(lt, .2, 1.8))
    glitch_text(d, (CX, 520), f"-{v:.1f}%", F("anton", 180), col(RED), lt, amt=.6)
    sh = int(10 * prog(lt, 1.6, 1.8) * max(0, 1 - (lt - 1.8) / .4)) if lt > 1.6 else 0
    rr = random.Random(int(lt * 30))
    return {"shake": (rr.randint(-sh, sh), rr.randint(-sh, sh)), "warp": 0.6, "tint": (60, 0, 0)}


# 10 ─ why: central AI chip radiating to uses
def s_why(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 390), "WHY IT MATTERS", F("anton", 110), col(WHITE, 255 * q), spacing=4)
    cy = 820
    chip(d, CX, cy, 240 * (0.6 + .4 * eback(prog(lt, .1, .6))), lt, GREEN, 255, "AI")
    outs = [("DATA CENTRES", 230, 590, CYAN), ("CHATBOTS", 850, 590, MAG), ("RESEARCH", 230, 1100, GOLD), ("ROBOTICS", 850, 1100, WHITE)]
    for i, (name, x, y, c) in enumerate(outs):
        st = .5 + i * .3
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        ex = lerp(CX, x, p); ey = lerp(cy, y, p)
        d.line([(CX, cy), (ex, ey)], fill=col(c, 180), width=6)
        k = (lt * 1.2 + i * .3) % 1
        d.ellipse([lerp(CX, ex, k) - 10, lerp(cy, ey, k) - 10, lerp(CX, ex, k) + 10, lerp(cy, ey, k) + 10], fill=col(GOLD))
        pill(d, ex, ey, name, F("black", 40), col(DARK), col(c))
    return {"warp": 1.4}


# 11 ─ trust: confidence gauge swings to red
def s_trust(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 390), "INVESTORS NOTICE", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    cx, cy, R = CX, 960, 340
    segs = [(GREEN, 180, 240), (GOLD, 240, 300), (RED, 300, 360)]
    for c, a0, a1 in segs:
        d.arc([cx - R, cy - R, cx + R, cy + R], a0, a1, fill=col(c, 230 * q), width=46)
    p = eio(prog(lt, .6, 2.6))
    ang = math.radians(200 + 140 * p + 3 * math.sin(lt * 12) * p)
    d.line([(cx, cy), (cx + (R - 60) * math.cos(ang), cy + (R - 60) * math.sin(ang))], fill=col(WHITE), width=14)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=col(WHITE))
    text(d, (cx, cy + 90), "CONFIDENCE", F("black", 52), col(GREY, 255 * q), spacing=4)
    return {"warp": 0.8}


# 12 ─ next: watch list
def s_next(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 390), "WHAT TO WATCH", F("anton", 110), col(WHITE, 255 * q), spacing=4)
    items = [("1", "WHEN THE 10-Q IS FILED", CYAN), ("2", "WHAT IT REVEALS", GOLD)]
    for i, (n, s, c) in enumerate(items):
        st = .3 + i * sub(subs, 0, 0) + i * 1.2
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 640 + i * 280
        d.rounded_rectangle([90, y - 110, 990, y + 110], radius=28, fill=(*PANEL, int(240 * p)), outline=col(c, 255 * p), width=4)
        d.ellipse([130, y - 60, 250, y + 60], fill=col(c, 255 * p))
        text(d, (190, y), n, F("anton", 80), col(DARK, 255 * p))
        d.text((290 + 30 * (1 - p), y), s, font=fit_font(d, s, "black", 660, 54), fill=col(WHITE, 255 * p), anchor="lm")
    a = lt * 5
    for k in range(8):
        an = a + k / 8 * math.tau
        d.ellipse([CX + 60 * math.cos(an) - 9, 1180 + 60 * math.sin(an) - 9, CX + 60 * math.cos(an) + 9, 1180 + 60 * math.sin(an) + 9],
                  fill=col(CYAN, 255 * (k + 1) / 8))
    return {"warp": 1.0}


# 13 ─ outro: balance scale leadership vs chips
def s_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 400), "LEADERSHIP", F("anton", int(120 * q)), col(GOLD), spacing=4)
    text(d, (CX, 520), "VS CHIPS?", F("anton", int(120 * q)), col(CYAN), spacing=4)
    tilt = .12 * math.sin(lt * 2.2)
    px, py = CX, 700
    d.line([(px, py), (px, 1000)], fill=col(GREY), width=10)
    d.polygon([(px - 90, 1010), (px + 90, 1010), (px, 960)], fill=col(GREY))
    L = 330
    lx, ly = px - L * math.cos(tilt), py - L * math.sin(tilt)
    rx, ry = px + L * math.cos(tilt), py + L * math.sin(tilt)
    d.line([(lx, ly), (rx, ry)], fill=col(WHITE), width=10)
    for (x, y, c, lab) in ((lx, ly, GOLD, "PEOPLE"), (rx, ry, CYAN, "CHIPS")):
        d.line([(x, y), (x - 70, y + 140)], fill=col(GREY), width=4)
        d.line([(x, y), (x + 70, y + 140)], fill=col(GREY), width=4)
        d.chord([x - 110, y + 80, x + 110, y + 200], 0, 180, fill=col(c, 220))
        text(d, (x, y + 230), lab, F("black", 44), col(c))
    p = eo(prog(lt, 1.2, 1.6))
    if p > 0:
        dots = int(lt * 3) % 4
        pill(d, CX, 1220, "COMMENT" + "." * dots + " " * (3 - dots), F("black", 54), col(WHITE, 255 * p), col(MAG, 240 * p))
    return {"warp": 1.0}


V1S = {"hook": s_hook, "late": s_late, "weak": s_weak, "tone": s_tone, "probe": s_probe, "china": s_china,
       "taiwan": s_taiwan, "senate": s_senate, "stock": s_stock, "why": s_why, "trust": s_trust, "next": s_next,
       "outro": s_outro, "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
