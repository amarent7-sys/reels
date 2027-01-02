import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"
CARD = (18, 24, 44)

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 720), "ANTHROPIC", F("anton", int(200 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 900 + 40 * (1 - q)), "ADMITTED IT SHARED", F("anton", 110), col(CYAN, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.7, 2.1))
    if q2 > 0:
        text(d, (CX, 1050), "YOUR CHAT TITLES", F("black", 70), col(GOLD, 255 * q2), spacing=4)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_what(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    x0, y0, x1, y1 = 100, 520, 500, 980
    d.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=col(CARD, 255 * p), outline=col(CYAN, 255 * p), width=4)
    text(d, (300, 575), "HELP CENTER", F("bold", 40), col(GREY, 255 * p))
    for i in range(5):
        q = eo(prog(lt, .3 + i * .12, .6 + i * .12))
        w = 320 if i % 2 == 0 else 240
        d.rounded_rectangle([x0 + 40, 650 + i * 60, x0 + 40 + int(w * q), 690 + i * 60], radius=12, fill=col(WHITE, 200 * q))
    a = eo(prog(lt, .8, 1.2))
    arrow(d, 530, 750, 530 + 120 * a, 750, MAG, w=10, head=30)
    s2 = eback(prog(lt, 1.1, 1.5))
    d.rounded_rectangle([670, 600, 1000, 900], radius=28, fill=col(CARD, 255 * min(1, s2)), outline=col(GOLD, 255 * min(1, s2)), width=4)
    text(d, (835, 710), "SIFT", F("anton", 110), col(GOLD, 255 * min(1, s2)))
    text(d, (835, 820), "FRAUD VENDOR", F("bold", 42), col(WHITE, 255 * min(1, s2)))
    q3 = eo(prog(lt, 1.6, 2.0))
    text(d, (CX, 1060), "TITLES SENT TO A THIRD PARTY", F("black", 50), col(CYAN, 255 * q3), spacing=2)
    return {"warp": 0.4}

def s_why(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 600), "SHOULD NEVER", F("anton", 150), col(WHITE, 255 * q), spacing=6)
    text(d, (CX, 780), "HAVE BEEN SENT", F("anton", 150), col(WHITE, 255 * q), spacing=6)
    c = eback(prog(lt, .6, 1.1))
    if c > 0:
        cross(d, CX, 1000, max(2, 150 * min(c, 1.2)), RED, w=26)
    q2 = eo(prog(lt, 1.3, 1.7))
    text(d, (CX, 1160), "SIFT DID NOT NEED IT", F("black", 52), col(GOLD, 255 * q2), spacing=3)
    return {"warp": 0.6, "shake": (0, 0)}

def s_scope(d, fx, lt, dur, subs):
    x0, x1, y = 120, 960, 800
    p = eo(prog(lt, 0, .8))
    d.line([(x0, y), (x0 + (x1 - x0) * p, y)], fill=col(CYAN), width=10)
    for i, lab in enumerate(["JUN 2024", "DEC 2026"]):
        xx = x0 if i == 0 else x1
        dq = eo(prog(lt, .7 + i * .2, .9 + i * .2))
        d.ellipse([xx - 16, y - 16, xx + 16, y + 16], fill=col(GOLD, 255 * dq))
        text(d, (xx, y + 70), lab, F("bold", 44), col(WHITE, 255 * dq))
    text(d, (CX, 560), "CLAUDE WEB + DESKTOP", F("anton", 96), col(CYAN, 255 * eo(prog(lt, .1, .5))))
    q = eo(prog(lt, 1.2, 1.7))
    pill(d, CX, 1000, "ALL PLANS", F("black", 60), col(WHITE, 255 * q), col(MAG, 230 * q))
    return {"warp": 0.5}

def s_titles(d, fx, lt, dur, subs):
    items = ["Trip planning", "Tax question", "Project notes", "Draft my letter", "Family dinner ideas"]
    for i, it in enumerate(items):
        q = eo(prog(lt, i * .12, i * .12 + .4))
        y = 430 + i * 120
        hl = (i == 3)
        bg = (60, 20, 50) if hl else (30, 40, 70)
        d.rounded_rectangle([140, y, 940, y + 96], radius=24, fill=col(bg, 235 * q), outline=col(MAG if hl else GREY, 200 * q), width=3)
        text(d, (190, y + 48), it, F("bold", 44), col(WHITE, 255 * q), anchor="lm")
    q2 = eo(prog(lt, 1.4, 1.9))
    pill(d, CX, 1130, "WORD FOR WORD", F("black", 56), col(WHITE, 255 * q2), col(MAG, 230 * q2))
    return {"warp": 0.4}

def s_full(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    d.rounded_rectangle([CX - 180, 560, CX + 180, 800], radius=30, fill=col(CARD, 255 * p), outline=col(CYAN, 255 * p), width=5)
    text(d, (CX, 680), "CHATS", F("anton", 110), col(WHITE, 255 * p))
    c = eback(prog(lt, .5, 1.0))
    if c > 0:
        cross(d, CX, 680, max(2, 230 * min(c, 1.2)), RED, w=22)
    text(d, (CX, 950), "FULL CONVERSATIONS", F("black", 64), col(CYAN, 255 * eo(prog(lt, .9, 1.3))))
    text(d, (CX, 1060), "NOT SHARED", F("black", 90), col(GREEN, 255 * eo(prog(lt, 1.2, 1.6))))
    return {"warp": 0.5}

def s_loc(d, fx, lt, dur, subs):
    rings(d, CX, 740, lt, GOLD, n=4, rmax=420, period=1.8, w=4)
    q = eback(prog(lt, 0, .5))
    rr = max(4, 34 * min(q, 1.2))
    d.ellipse([CX - rr, 740 - rr, CX + rr, 740 + rr], fill=col(GOLD))
    text(d, (CX, 1000), "MOBILE LOCATION", F("anton", 100), col(WHITE, 255 * eo(prog(lt, .4, .8))))
    text(d, (CX, 1110), "ONLY IF ACCESS WAS ON", F("black", 56), col(GOLD, 255 * eo(prog(lt, 1.0, 1.4))))
    return {"warp": 0.5}

def s_sift(d, fx, lt, dur, subs):
    q1 = eo(prog(lt, 0, .4)); q2 = eo(prog(lt, .4, .8)); q3 = eo(prog(lt, .8, 1.2))
    d.rounded_rectangle([90, 700, 360, 900], radius=26, fill=col(CARD, 255 * q1), outline=col(CYAN, 255 * q1), width=4)
    text(d, (225, 800), "CLAUDE", F("bold", 52), col(WHITE, 255 * q1))
    arrow(d, 400, 800, 400 + 240 * q2, 800, MAG, w=10, head=30)
    d.rounded_rectangle([660, 700, 990, 900], radius=26, fill=col(CARD, 255 * q3), outline=col(GOLD, 255 * q3), width=4)
    text(d, (825, 800), "SIFT", F("anton", 90), col(GOLD, 255 * q3))
    if q2 > .9:
        for i in range(3):
            t = (lt * 1.5 + i * .33) % 1
            x = 400 + 240 * t
            d.ellipse([x - 12, 788, x + 12, 812], fill=col(WHITE, 255 * (1 - abs(t - .5) * 2)))
    text(d, (CX, 1010), "FRAUD-PREVENTION VENDOR", F("black", 52), col(GREY, 255 * eo(prog(lt, 1.2, 1.6))))
    return {"warp": 0.4}

def s_fix(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, 1.0))
    text(d, (CX, 620), "DELETING DATA", F("anton", 110), col(WHITE, 255 * eo(prog(lt, 0, .4))))
    d.rounded_rectangle([140, 760, 940, 820], radius=30, fill=col((30, 40, 70), 255), outline=col(CYAN, 255), width=3)
    d.rounded_rectangle([144, 764, 144 + int(792 * p), 816], radius=26, fill=col(CYAN, 255))
    c = eback(prog(lt, 1.1, 1.6))
    if c > 0:
        check(d, CX, 980, max(2, 120 * min(c, 1.1)), GREEN, w=22)
    text(d, (CX, 1130), "HOW MANY USERS? NOT SAID", F("black", 56), col(GOLD, 255 * eo(prog(lt, 1.5, 2.0))))
    return {"warp": 0.4}

def s_do(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .5))
    rings(d, CX, 800, lt, CYAN, n=2, rmax=420, period=2.0, w=3)
    text(d, (CX, 800), "WHAT TO DO", F("anton", 180), col(CYAN, 255 * q), spacing=6)
    return {"warp": 0.4}

def s_safe(d, fx, lt, dur, subs):
    items = ["UPDATE THE CLAUDE APP", "NO SECRETS IN TITLES"]
    for i, it in enumerate(items):
        q = eo(prog(lt, i * .6, i * .6 + .5))
        y = 620 + i * 200
        d.rounded_rectangle([120, y, 960, y + 150], radius=28, fill=col(CARD, 240 * q), outline=col(GREEN, 200 * q), width=4)
        check(d, 230, y + 75, max(2, 50 * q), GREEN, w=12)
        text(d, (300, y + 75), it, F("bold", 44), col(WHITE, 255 * q), anchor="lm")
    return {"warp": 0.4}

def s_q(d, fx, lt, dur, subs):
    a = eo(prog(lt, 0, .5))
    text(d, (CX, 720), "DO YOU TRUST", F("anton", 130), col(WHITE, 255 * a))
    text(d, (CX, 880), "AI APPS WITH", F("anton", 130), col(WHITE, 255 * a))
    text(d, (CX, 1040), "PRIVATE CHATS?", F("anton", 130), col(MAG, 255 * eo(prog(lt, .6, 1.1))))
    return {"warp": 0.4}

def s_sign(d, fx, lt, dur, subs):
    return sc_sign(d, fx, lt, dur, subs, "AI & TECH DAILY")

V1S = {
    "hook": s_hook, "what": s_what, "why": s_why, "scope": s_scope,
    "titles": s_titles, "full": s_full, "loc": s_loc, "sift": s_sift,
    "fix": s_fix, "do": s_do, "safe": s_safe, "q": s_q, "sign": s_sign,
}
V2S = {}
