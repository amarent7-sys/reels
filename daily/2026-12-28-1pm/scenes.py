import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"

def chip(d, cx, cy, s, c):
    r = 110 * s
    if r < 2: return
    d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=16, outline=c, width=12)
    for i in (-1, 0, 1):
        for sx in (-1, 1):
            x = cx + sx * r
            y = cy + i * r * .55
            d.line([(x, y), (x + sx * 42 * s, y)], fill=c, width=8)

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, CYAN, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 690), "SINGAPORE", F("anton", int(170 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.2 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 860 + 30 * (1 - q)), "CHARGES", F("anton", 150), col(RED, 255 * q), spacing=6)
    g = eo(prog(lt, 1.4, 1.9))
    if g > 0:
        chip(d, CX, 1080, g, col(CYAN, 255 * g))
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_charged(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    d.rounded_rectangle([120, 440, 960, 1130], radius=28, fill=(8, 12, 20, 240), outline=col(CYAN, 200), width=4)
    text(d, (CX, 520), "SINGAPORE COURT", F("bold", 44), col(CYAN, 255 * clamp(q)), spacing=2)
    text(d, (CX, 580), "MONDAY  ·  28 DEC", F("bold", 36), col(GREY, 255 * clamp(q)), spacing=3)
    n = int(len("MEGASPEED") * clamp(prog(lt, .3, 1.0)) + .999)
    text(d, (CX, 720), "MEGASPEED"[:n], F("anton", 110), col(WHITE), spacing=4)
    text(d, (CX, 810), "CLOUD COMPUTING FIRM", F("bold", 36), col(GREY, 255 * clamp(prog(lt, .6, 1.0))), spacing=2)
    t2 = eback(prog(lt, 1.1, 1.5))
    if t2 > 0:
        pill(d, CX, 1000, "CHARGED", F("black", int(70 * t2)), col(WHITE), col(RED))
    return {"warp": 1.0}

def s_alleged(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 400), "ALLEGED PURCHASES", F("anton", 92), col(WHITE, 255 * q), spacing=3)
    rows = ["NVIDIA CHIPS", "SERVER HARDWARE", "CLOUD CAPACITY"]
    for i, lab in enumerate(rows):
        st = .4 + i * .45
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 560 + i * 170
        d.rounded_rectangle([110, y - 70, 970, y + 70], radius=22, fill=(20, 14, 30, int(230 * p)), outline=col(MAG, 255 * p), width=4)
        d.text((160, y), lab, font=F("black", 48), fill=col(WHITE, 255 * p), anchor="lm")
        chip(d, 860, y, 0.45 * p, col(CYAN, 255 * p))
    s = eback(prog(lt, 1.7, 2.1))
    if s > 0:
        pill(d, CX, 1110, "FRAUD ALLEGED", F("black", int(54 * s)), col(WHITE), col(RED))
    return {"warp": .6, "tint": (40, 0, 0)}

def s_probe(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    a = (250, 800); b = (830, 800)
    d.ellipse([a[0] - 110, a[1] - 110, a[0] + 110, a[1] + 110], outline=col(CYAN, 255 * p), width=10)
    d.ellipse([b[0] - 110, b[1] - 110, b[0] + 110, b[1] + 110], outline=col(MAG, 255 * p), width=10)
    text(d, (a[0], a[1]), "SG", F("anton", 90), col(WHITE, 255 * p))
    text(d, (b[0], b[1]), "US", F("anton", 90), col(WHITE, 255 * p))
    text(d, (a[0], 960), "SINGAPORE", F("bold", 34), col(GREY, 255 * p), spacing=2)
    text(d, (b[0], 960), "WASHINGTON", F("bold", 34), col(GREY, 255 * p), spacing=2)
    c = prog(lt, .6, 1.4)
    if c > 0:
        arrow(d, a[0] + 120, 760, a[0] + 120 + (b[0] - a[0] - 240) * eo(c), 760, col(GOLD), w=10, head=28)
    q = eo(prog(lt, 1.5, 1.9))
    if q > 0:
        pill(d, CX, 1140, "NVIDIA CHIP EXPORTS", F("black", int(48 * q)), col(WHITE, 255 * q), col(MAG, 230 * q))
    return {"warp": 1.0}

def s_law(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([160, 470, 920, 1110], radius=20, fill=(14, 18, 30, int(240 * p)), outline=col(GOLD, 255 * p), width=4)
    text(d, (CX, 540), "LAW", F("anton", 96), col(GOLD, 255 * p), spacing=4)
    lines = ["PROCEEDS OF", "SERIOUS CRIMES", "CONVERTING OR", "TRANSFERRING"]
    for i, ln in enumerate(lines):
        st = .4 + i * .3
        q = eo(prog(lt, st, st + .3))
        if q <= 0: continue
        text(d, (CX, 660 + i * 110), ln, F("bold", 60), col(WHITE, 255 * q), spacing=3)
    return {"warp": 1.0}

def s_penalty(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .45))
    text(d, (CX, 520), "MAXIMUM FINE", F("bold", 48), col(GREY, 255 * clamp(q)), spacing=3)
    text(d, (CX, 680), "S$1M", F("anton", int(230 * max(q, .02))), col(GOLD, 255 * clamp(q)))
    p2 = eo(prog(lt, .9, 1.3))
    if p2 > 0:
        text(d, (CX, 850), "OR TWICE THE PROCEEDS", F("bold", 50), col(WHITE, 255 * p2), spacing=3)
    p3 = eo(prog(lt, 1.5, 1.9))
    if p3 > 0:
        pill(d, CX, 1040, "WHICHEVER IS HIGHER", F("black", 50), col(WHITE, 255 * p3), col(MAG, 230 * p3))
    return {"warp": 1.0}

def s_denial(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    d.rounded_rectangle([130, 500, 950, 1000], radius=26, fill=(8, 12, 20, int(235 * p)), outline=col(CYAN, 200 * p), width=4)
    text(d, (CX, 580), "EXPORT CONTROLS", F("bold", 50), col(CYAN, 255 * p), spacing=2)
    text(d, (CX, 700), "VIOLATED?", F("anton", 100), col(WHITE, 255 * p), spacing=4)
    s = eback(prog(lt, .8, 1.2))
    if s > 0:
        cross(d, CX, 880, 90 * s, col(RED), w=22)
    q = eo(prog(lt, 1.3, 1.7))
    if q > 0:
        text(d, (CX, 1100), "MEGASPEED DENIES IT", F("bold", 44), col(GREY, 255 * q), spacing=2)
    return {"warp": .6}

def s_congress(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 470), "CONGRESS PASSED", F("bold", 48), col(GREY, 255 * clamp(q)), spacing=3)
    text(d, (CX, 560), "AI CHIP EXPORT CURBS", F("anton", 86), col(WHITE, 255 * clamp(q)), spacing=3)
    b = eo(prog(lt, .6, 1.4))
    W_ = 760
    d.rounded_rectangle([160, 760, 160 + W_, 820], radius=12, fill=col(CYAN, 255 * b * .9))
    text(d, (160 + 20, 790), "HOUSE  331", F("black", 40), col(DARK, 255 * b), anchor="lm")
    text(d, (160, 880), "AGAINST  0", F("black", 40), col(RED, 255 * b), anchor="lm")
    p2 = eo(prog(lt, 1.5, 1.9))
    if p2 > 0:
        pill(d, CX, 1080, "PENDING TRUMP'S SIGNATURE", F("black", 40), col(WHITE, 255 * p2), col(MAG, 230 * p2))
    return {"warp": 1.0}

def s_matters(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    for i in range(4):
        for j in range(3):
            x = 300 + i * 160; y = 600 + j * 170
            chip(d, x, y, 0.5 * p, col(CYAN, 255 * p))
    q = eo(prog(lt, .9, 1.4))
    if q > 0:
        arrow(d, 700, 760, 880, 760, col(GOLD, 255 * q), w=10, head=28)
        text(d, (CX + 80, 1050), "WHERE CHIPS GO", F("bold", 44), col(GOLD, 255 * q), spacing=2)
    rq = eo(prog(lt, 1.6, 2.0))
    if rq > 0:
        pill(d, CX, 1140, "DECIDES WHO BUILDS AI", F("black", 46), col(WHITE, 255 * rq), col(MAG, 230 * rq))
    return {"warp": 1.0}

def s_nuance(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 560), "CHARGES", F("anton", 120), col(WHITE, 255 * q), spacing=4)
    text(d, (CX, 720), "AND ALLEGATIONS", F("bold", 50), col(GREY, 255 * q), spacing=3)
    s = eo(prog(lt, .8, 1.2))
    if s > 0:
        text(d, (CX, 900), "CONVICTIONS", F("anton", 100), col(RED, 255 * s), spacing=4)
        d.line([(160, 900), (160 + 800 * s, 900)], fill=col(RED), width=12)
    r = eo(prog(lt, 1.5, 1.9))
    if r > 0:
        text(d, (CX, 1080), "CASE IS FAR FROM OVER", F("bold", 46), col(GOLD, 255 * r), spacing=2)
    return {"warp": .6}

def s_ask(d, fx, lt, dur, subs):
    nodes = ["FACTORY", "SHIP", "BUYER"]
    xs = [220, 540, 860]
    for i, (x, lab) in enumerate(zip(xs, nodes)):
        p = eo(prog(lt, .2 + i * .25, .5 + i * .25))
        d.ellipse([x - 70, 800 - 70, x + 70, 800 + 70], outline=col(CYAN, 255 * p), width=10)
        text(d, (x, 920), lab, F("bold", 36), col(GREY, 255 * p), spacing=2)
    d.line([(220, 800), (860, 800)], fill=col(CYAN, 120), width=6)
    t = prog(lt, 1.0, 2.6)
    dx = 220 + 640 * eio(t)
    d.ellipse([dx - 18, 800 - 18, dx + 18, 800 + 18], fill=col(GOLD))
    q = eo(prog(lt, 2.4, 2.9))
    if q > 0:
        text(d, (CX, 1080), "TRACK EVERY CHIP?", F("anton", 96), col(WHITE, 255 * q), spacing=4)
    return {"warp": .8}

def s_sign(d, fx, lt, dur, subs):
    return sc_sign(d, fx, lt, dur, subs, SERIES)

V1S = {
    "hook": s_hook, "charged": s_charged, "alleged": s_alleged, "probe": s_probe,
    "law": s_law, "penalty": s_penalty, "denial": s_denial, "congress": s_congress,
    "matters": s_matters, "nuance": s_nuance, "ask": s_ask, "sign": s_sign,
}
V2S = {}
