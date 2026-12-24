import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"

def v1_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, CYAN, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 700), "CHIP WAR", F("anton", int(230 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 900 + 40 * (1 - q)), "CONGRESS MOVES", F("anton", 120), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.7, 2.1))
    if q2 > 0:
        text(d, (CX, 1050), "ON AI CHIPS", F("black", 62), col(GOLD, 255 * q2), spacing=4)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def v1_news1(d, fx, lt, dur, subs):
    pill(d, CX, 430, "HOUSE VOTE", F("bold", 44), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0.1, 1.2))
    n = int(331 * p)
    text(d, (CX - 190, 640), f"{n}", F("anton", 260), col(CYAN))
    q = eo(prog(lt, .6, 1.0))
    text(d, (CX + 230, 640), "0", F("anton", 260), col(MAG, 255 * q))
    yes = 820 * eo(prog(lt, .4, 1.5))
    d.rounded_rectangle([130, 900, 130 + yes, 960], radius=18, fill=col(CYAN))
    text(d, (140, 1010), "YES", F("bold", 48), col(WHITE, 255 * eo(prog(lt, .5, .9))), anchor="lm")
    text(d, (940, 1010), "NO", F("bold", 48), col(MAG, 255 * eo(prog(lt, .9, 1.3))), anchor="rm")
    return {"warp": 1.0}

def v1_news2(d, fx, lt, dur, subs):
    pill(d, CX, 430, "PASSED BOTH CHAMBERS", F("bold", 44), col(WHITE), col(CYAN, 230))
    for i, (lab, a) in enumerate([("HOUSE", .2), ("SENATE", 1.0)]):
        y = 560 + i * 230
        p = eo(prog(lt, a - .1, a + .3))
        d.rounded_rectangle([120, y, 960, y + 170], radius=28, fill=(14, 18, 32, int(240 * p)), outline=col(CYAN, 255 * p), width=5)
        text(d, (200, y + 85), lab, F("anton", 110), col(WHITE, 255 * p), anchor="lm")
        check(d, 860, y + 85, 52, col(GREEN, 255 * p), w=14, p=eo(prog(lt, a + .2, a + .7)))
    q = eo(prog(lt, 1.6, 2.0))
    text(d, (CX, 1060), "SAME PACKAGE", F("black", 64), col(GOLD, 255 * q), spacing=4)
    return {"warp": 1.0}

def v1_news3(d, fx, lt, dur, subs):
    pill(d, CX, 430, "NEXT STEP", F("bold", 44), col(WHITE), col(MAG, 230))
    p1 = eo(prog(lt, 0, .5))
    d.rounded_rectangle([130, 620, 420, 860], radius=22, fill=(14, 18, 32, int(245 * p1)), outline=col(CYAN, 255 * p1), width=5)
    text(d, (275, 740), "BILL", F("anton", 96), col(WHITE, 255 * p1))
    ap = eo(prog(lt, .5, 1.0))
    arrow(d, 440, 740, 440 + 180 * ap, 740, col(CYAN, 255 * ap), w=12, head=34)
    p2 = eo(prog(lt, .9, 1.4))
    d.rounded_rectangle([640, 620, 950, 860], radius=22, fill=(14, 18, 32, int(245 * p2)), outline=col(GOLD, 255 * p2), width=5)
    text(d, (795, 740), "PRESIDENT", F("bold", 50), col(WHITE, 255 * p2))
    p3 = eo(prog(lt, 1.6, 2.1))
    text(d, (CX, 1010), "SIGN?", F("anton", 120), col(GREEN, 255 * p3), spacing=4)
    text(d, (CX, 1120), "OR VETO", F("black", 58), col(RED, 255 * p3), spacing=4)
    return {"warp": 1.0}

def v1_law(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .6))
    d.rounded_rectangle([CX - 150, 560, CX + 150, 860], radius=26, fill=(14, 18, 32, int(245 * p)), outline=col(CYAN, 255 * p), width=8)
    text(d, (CX, 710), "A.I. CHIP", F("bold", 60), col(WHITE, 255 * p))
    for i in range(5):
        x = CX - 150 + (i + .5) * 60
        e = eo(prog(lt, .2 + i * .05, .6 + i * .05))
        d.line([(x, 560), (x, 560 - 60 * e)], fill=col(CYAN, 255 * e), width=8)
        d.line([(x, 860), (x, 860 + 60 * e)], fill=col(CYAN, 255 * e), width=8)
    bar = eo(prog(lt, .7, 1.4))
    y = 960 + (1 - bar) * -300
    d.rounded_rectangle([CX - 360, y, CX + 360, y + 40], radius=12, fill=col(RED, 255 * bar))
    text(d, (CX, 1080), "CHINA", F("anton", 130), col(GOLD, 255 * eo(prog(lt, 1.3, 1.8))), spacing=6)
    return {"warp": 1.0}

def v1_market(d, fx, lt, dur, subs):
    pill(d, CX, 430, "CHIP STOCKS", F("bold", 44), col(WHITE), col(MAG, 230))
    base = 860
    for i, (name, x) in enumerate([("NVIDIA", 340), ("AMD", 640)]):
        shrink = eo(prog(lt, .4 + i * .2, 1.4 + i * .2))
        h = 380 - 230 * shrink
        top = base - h
        d.rounded_rectangle([x - 70, top, x + 70, base], radius=14, fill=col(CYAN, 220))
        text(d, (x, 920), name, F("bold", 52), col(WHITE, 255 * eo(prog(lt, .8, 1.2))))
    text(d, (CX, 1060), "SLIDE", F("anton", 150), col(RED, 255 * eo(prog(lt, 1.4, 1.9))), spacing=4)
    return {"warp": 1.0}

def v1_china(d, fx, lt, dur, subs):
    pill(d, CX, 430, "BEIJING", F("bold", 48), col(WHITE), col(MAG, 240))
    a = 0.55 + 0.45 * (math.sin(lt * 7) > 0)
    p = eo(prog(lt, 0, .5))
    pts = [(CX, 520), (CX - 250, 860), (CX + 250, 860)]
    d.polygon(pts, outline=col(GOLD, 255 * a * p), fill=(40, 30, 10, int(200 * p)), width=14)
    text(d, (CX, 740), "!", F("anton", 240), col(GOLD, 255 * p))
    text(d, (CX, 960), "COUNTERMEASURES", F("anton", 88), col(WHITE, 255 * eo(prog(lt, .8, 1.3))), spacing=3)
    return {"warp": 1.0}

def v1_why(d, fx, lt, dur, subs):
    for r in range(3):
        for c in range(6):
            i = r * 6 + c
            e = eo(prog(lt, i * .08, i * .08 + .3))
            x = 190 + c * 140; y = 500 + r * 140
            d.rounded_rectangle([x - 55, y - 55, x + 55, y + 55], radius=18, fill=col(CYAN if (i % 3) else MAG, 230 * e), outline=col(WHITE, 90 * e), width=3)
    text(d, (CX, 1020), "A.I. TOOLS", F("black", 80), col(GOLD, 255 * eo(prog(lt, 1.2, 1.7))), spacing=4)
    return {"warp": 1.0}

def v1_means(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([340, 430, 740, 1180], radius=60, outline=col(CYAN, 255 * p), width=8, fill=(14, 18, 32, int(230 * p)))
    for i in range(6):
        c, r = i % 2, i // 2
        x = 400 + c * 170; y = 500 + r * 150
        e = eback(prog(lt, .3 + i * .15, .6 + i * .15))
        d.rounded_rectangle([x, y, x + 120, y + 120], radius=24, fill=col(MAG if i % 2 else CYAN, 255 * e))
    q = eo(prog(lt, 1.4, 1.9))
    pill(d, CX, 1080, "SPEED  \u00b7  PRICE", F("bold", 46), col(WHITE, 255 * q), col(MAG, 230 * q))
    return {"warp": 1.0}

def v1_ask(d, fx, lt, dur, subs):
    rings(d, CX, 640, lt, CYAN, n=3, rmax=300, period=1.8, w=4)
    p = eback(prog(lt, 0, .5))
    text(d, (CX, 640), "?", F("anton", int(360 * p)), col(CYAN, 255 * min(1, p)))
    q1 = eo(prog(lt, .8, 1.2))
    pill(d, CX, 1000, "TOO TIGHT?", F("bold", 50), col(WHITE, 255 * q1), col(MAG, 230 * q1))
    q2 = eo(prog(lt, 1.4, 1.8))
    pill(d, CX, 1120, "TOO LOOSE?", F("bold", 50), col(WHITE, 255 * q2), col(CYAN, 230 * q2))
    return {"warp": 1.0}

V1S = {"hook": v1_hook, "news1": v1_news1, "news2": v1_news2, "news3": v1_news3, "law": v1_law,
       "market": v1_market, "china": v1_china, "why": v1_why, "means": v1_means, "ask": v1_ask,
       "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
