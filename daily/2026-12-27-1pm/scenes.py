import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"

def glasses(d, cx, cy, s, c):
    r = 95 * s
    for dx in (-150 * s, 150 * s):
        d.ellipse([cx + dx - r, cy - r, cx + dx + r, cy + r], outline=c, width=16)
    d.line([(cx - 55 * s, cy - 20 * s), (cx + 55 * s, cy - 20 * s)], fill=c, width=16)
    d.line([(cx - 245 * s, cy - 10 * s), (cx - 330 * s, cy - 40 * s)], fill=c, width=16)
    d.line([(cx + 245 * s, cy - 10 * s), (cx + 330 * s, cy - 40 * s)], fill=c, width=16)

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 690), "META GLASSES", F("anton", int(150 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.2 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 860 + 30 * (1 - q)), "HALTED", F("anton", 150), col(RED, 255 * q), spacing=6)
    g = eo(prog(lt, 1.4, 1.9))
    if g > 0:
        glasses(d, CX, 1080, g, col(WHITE, 255 * g))
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_court(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .4))
    d.rounded_rectangle([120, 440, 960, 1130], radius=28, fill=(8, 12, 20, 240), outline=col(CYAN, 200), width=4)
    text(d, (CX, 520), "AMSTERDAM DISTRICT COURT", F("bold", 44), col(CYAN, 255 * clamp(q)), spacing=2)
    text(d, (CX, 580), "THURSDAY  ·  24 DEC", F("bold", 36), col(GREY, 255 * clamp(q)), spacing=3)
    R = 175 * max(q, .02)
    d.ellipse([CX - R, 830 - R, CX + R, 830 + R], outline=col(RED, 255 * clamp(q)), width=14)
    text(d, (CX, 800), "HALT", F("anton", int(120 * max(q, .02))), col(RED, 255 * clamp(q)))
    text(d, (CX, 880), "SALES", F("bold", int(54 * max(q, .02))), col(WHITE, 255 * clamp(q)), spacing=4)
    p2 = eo(prog(lt, .8, 1.2))
    if p2 > 0:
        pill(d, CX, 1040, "NETHERLANDS", F("black", 52), col(WHITE, 255 * p2), col(MAG, 230 * p2))
    return {"warp": 1.0}

def s_privacy(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .45))
    sc = 0.4 + 0.6 * p
    pts = [(CX, 460), (CX + 210, 540), (CX + 180, 860), (CX, 1060), (CX - 180, 860), (CX - 210, 540)]
    pts = [(CX + (x - CX) * sc, 760 + (y - 760) * sc) for x, y in pts]
    d.polygon(pts, fill=(40, 8, 12, int(220 * p)), outline=col(RED, 255 * p))
    c = prog(lt, .5, 1.1)
    if c > 0:
        cr = [(CX, 580), (CX - 70, 720), (CX + 50, 820), (CX - 30, 960)]
        n = max(2, int(len(cr) * c))
        for i in range(1, min(n, len(cr))):
            d.line([cr[i - 1], cr[i]], fill=col(RED), width=12)
    t2 = eback(prog(lt, 1.1, 1.5))
    if t2 > 0:
        pill(d, CX, 1170, "UNACCEPTABLE RISK", F("black", int(50 * t2)), col(WHITE), col(RED))
    return {"warp": 1.0, "shake": (0, 0)}

def s_safe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 400), "PRIVACY SAFEGUARDS", F("anton", 92), col(WHITE, 255 * q), spacing=3)
    rows = [("RECORDING LIGHT", "effectiveness questioned"),
            ("OTHER PEOPLE'S PRIVACY", "not sufficiently protected"),
            ("SAFEGUARDS OVERALL", "not sufficiently effective")]
    for i, (lab, sub) in enumerate(rows):
        st = .5 + i * .6
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 530 + i * 200
        d.rounded_rectangle([110, y - 85, 970, y + 85], radius=24, fill=(30, 8, 12, int(230 * p)), outline=col(RED, 255 * p), width=4)
        d.text((160, y - 22), lab, font=F("black", 46), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((160, y + 34), sub, font=F("bold", 32), fill=col(GREY, 255 * p), anchor="lm")
        cross(d, 880, y, 40 * p, col(RED), w=16)
    return {"warp": .6, "tint": (40, 0, 0)}

def s_ai(d, fx, lt, dur, subs):
    bx = 610
    d.line([(bx, 430), (bx, 1100)], fill=col(RED, 230), width=14)
    c = eo(prog(lt, .6, 1.0))
    if c > 0: cross(d, bx, 765, 90 * c, col(RED), w=20)
    for i in range(3):
        st = .1 + i * .25
        p = eo(prog(lt, st, st + .8))
        x = lerp(140, 470, p)
        y = 560 + i * 200
        d.rounded_rectangle([x - 90, y - 60, x + 90, y + 60], radius=14, outline=col(CYAN, 255 * p), width=6)
        d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=col(CYAN, 200 * p))
    n0 = (CX + 230, 765)
    k = eo(prog(lt, 1.0, 1.6))
    for j in range(5):
        a = j / 5 * math.tau + .3
        nx, ny = n0[0] + math.cos(a) * 120 * k, n0[1] + math.sin(a) * 120 * k
        d.line([n0, (nx, ny)], fill=col(MAG, 200 * k), width=5)
        d.ellipse([nx - 16, ny - 16, nx + 16, ny + 16], fill=col(MAG, 255 * k))
    d.ellipse([n0[0] - 30, n0[1] - 30, n0[0] + 30, n0[1] + 30], fill=col(MAG, 255 * k))
    b = eback(prog(lt, 1.6, 2.0))
    if b > 0:
        pill(d, CX, 1160, "A.I. TRAINING  ✕", F("black", int(48 * b)), col(WHITE), col(MAG))
    return {"warp": 1.0}

def s_fines(d, fx, lt, dur, subs):
    v = int(100000 * eo(prog(lt, .1, 1.0)))
    text(d, (CX, 520), "€{:,}".format(v), F("anton", 170), col(GOLD))
    text(d, (CX, 660), "PER DAY", F("black", 60), col(WHITE, 255 * eo(prog(lt, .4, .8))), spacing=6)
    d.rounded_rectangle([110, 820, 970, 880], radius=30, outline=col(GREY, 200), width=4)
    f = eo(prog(lt, 1.0, 2.0))
    d.rounded_rectangle([110, 820, 110 + 860 * f, 880], radius=30, fill=col(RED, 230))
    text(d, (CX, 960), "CAP  €10,000,000", F("bold", 58), col(WHITE, 255 * eo(prog(lt, 1.6, 2.0))), spacing=2)
    t = eback(prog(lt, 2.2, 2.6))
    if t > 0:
        pill(d, CX, 1120, "STARTS JAN 18", F("black", int(54 * t)), col(DARK), col(GOLD))
    return {"warp": 1.0}

def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 400), "BROUGHT BY", F("anton", 96), col(WHITE, 255 * q), spacing=4)
    cards = [("CONSUMENTENBOND", "consumer group"), ("OFFLIMITS", "rights group"), ("THE FIREWALL", "rights group")]
    for i, (name, sub) in enumerate(cards):
        st = .5 + i * .45
        p = eo(prog(lt, st, st + .5))
        if p <= 0: continue
        x0 = 110 + (1 - p) * 500
        y = 540 + i * 200
        d.rounded_rectangle([x0, y - 80, x0 + 860, y + 80], radius=22, fill=(8, 12, 20, int(240 * p)), outline=col(CYAN, 255 * p), width=4)
        d.text((x0 + 50, y - 16), name, font=F("black", 52), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((x0 + 50, y + 38), sub.upper(), font=F("bold", 30), fill=col(CYAN, 255 * p), anchor="lm")
    return {"warp": .8}

def s_meta(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.line([(CX, 460), (CX, 460 + 620 * p)], fill=col(GOLD, 255 * p), width=8)
    text(d, (300, 620), "COURT", F("anton", 120), col(WHITE, 255 * eo(prog(lt, .2, .6))))
    text(d, (300, 740), "RULING", F("bold", 50), col(CYAN, 255 * eo(prog(lt, .3, .7))), spacing=4)
    text(d, (820, 620), "META", F("anton", 120), col(WHITE, 255 * eo(prog(lt, .4, .8))))
    text(d, (820, 740), "APPEAL", F("bold", 50), col(MAG, 255 * eo(prog(lt, .5, .9))), spacing=4)
    a = eo(prog(lt, 1.0, 1.6))
    if a > 0:
        arrow(d, 760, 900, 760 - 300 * a, 900, MAG, w=12, head=34)
    b = eback(prog(lt, 1.8, 2.3))
    if b > 0:
        pill(d, CX, 1080, "INCORRECT ASSESSMENT", F("black", int(46 * b)), col(WHITE), col(GREY, 200))
    return {"warp": 1.0}

def s_global(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 380), "GLOBAL BACKLASH", F("anton", 100), col(WHITE, 255 * q), spacing=3)
    rows = [("FRANCE", "probe into covert filming"),
            ("TEXAS & CALIFORNIA", "scrutiny of smart glasses"),
            ("PUNJAB, PAKISTAN", "temporary ban"),
            ("SOUTH KOREA", "new privacy guidelines"),
            ("NORWAY", "proposed limits in public")]
    for i, (lab, sub) in enumerate(rows):
        st = .5 + i * .35
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 500 + i * 130
        d.rounded_rectangle([110, y - 55, 970, y + 55], radius=20, fill=(8, 12, 20, int(235 * p)), outline=col(CYAN, 180 * p), width=3)
        pulse = 14 + 4 * math.sin(lt * 6 + i)
        d.ellipse([150 - pulse, y - pulse, 150 + pulse, y + pulse], fill=col(MAG, 255 * p))
        d.text((200, y - 14), lab, font=F("black", 40), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((200, y + 28), sub.upper(), font=F("bold", 26), fill=col(CYAN, 255 * p), anchor="lm")
    return {"warp": .8}

def s_matters(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.ellipse([CX - 130, 500, CX + 130, 760], outline=col(WHITE, 255 * p), width=10, fill=(10, 13, 24, 255))
    d.rounded_rectangle([CX - 250, 800, CX + 250, 1110], radius=120, outline=col(WHITE, 255 * p), width=10, fill=(10, 13, 24, 255))
    glasses(d, CX, 640, .55 * p, col(WHITE, 255 * p))
    rings(d, CX + 140, 610, lt, RED, n=2, rmax=170, period=1.4, w=4)
    blink = 1 if int(lt * 2) % 2 == 0 else .25
    pill(d, CX, 1200, "●  RECORDING", F("black", 52), col(WHITE, 255 * blink * p), col(RED, 230 * p))
    return {"warp": .9}

def s_ask(d, fx, lt, dur, subs):
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 650), "?", F("anton", int(480 * (0.6 + .4 * s))), col(CYAN), lt, amt=1.0)
    rings(d, CX, 650, lt, CYAN, n=3, rmax=430, period=1.8, w=4)
    p = eback(prog(lt, .9, 1.3))
    if p > 0:
        pill(d, CX, 1010, "WOULD YOU KNOW?", F("black", int(60 * p)), col(WHITE), col(MAG))
    q = eo(prog(lt, 1.6, 2.0))
    if q > 0:
        text(d, (CX, 1120), "THEY'RE RECORDING", F("anton", 88), col(GOLD, 255 * q), spacing=4)
    return {"warp": 1.2}

def s_sign(d, fx, lt, dur, subs):
    return sc_sign(d, fx, lt, dur, subs, SERIES)

V1S = {
    "hook": s_hook, "court": s_court, "privacy": s_privacy, "safe": s_safe,
    "ai": s_ai, "fines": s_fines, "who": s_who, "meta": s_meta,
    "global": s_global, "matters": s_matters, "ask": s_ask,
    "sign": s_sign,
}
V2S = {}
