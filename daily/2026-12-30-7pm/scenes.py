import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"

def card(d, x0, y0, x1, y1, p, c=CYAN, fill=(8, 12, 20), r=24):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill + (int(240 * p),), outline=col(c, 220 * p), width=4)

def row(d, y, label, q, c=CYAN, right=None, rc=RED):
    if q <= 0: return
    d.rounded_rectangle([130, y - 44, 950, y + 44], radius=16, fill=(14, 18, 30, int(235 * q)), outline=col(c, 255 * q), width=3)
    d.text((170, y), label, font=F("bold", 40), fill=col(WHITE, 255 * q), anchor="lm")
    if right: d.text((910, y), right, font=F("black", 34), fill=col(rc, 255 * q), anchor="rm")

def key(d, cx_, cy_, c, s=1.0, a=255):
    d.ellipse([cx_ - 60 * s, cy_ - 22 * s, cx_ - 20 * s, cy_ + 18 * s], outline=col(c, a), width=8)
    d.line([(cx_ - 20 * s, cy_ - 2 * s), (cx_ + 60 * s, cy_ - 2 * s)], fill=col(c, a), width=8)
    d.line([(cx_ + 40 * s, cy_ - 2 * s), (cx_ + 40 * s, cy_ + 20 * s)], fill=col(c, a), width=8)

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  CYBER ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 780, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 720), "GOOGLE", F("anton", int(230 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.2 - lt * .3)
    g = eo(prog(lt, .6, 1.0))
    if g > 0: text(d, (CX, 930), "HACKED", F("anton", int(150 * g)), col(RED, 255 * g), spacing=6)
    sh = int(16 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_what(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, 130, 450, 950, 1080, p)
    text(d, (CX, 530), "GOOGLE CONFIRMED", F("bold", 46), col(GREY, 255 * p), spacing=4)
    for i, lab in enumerate(["GEMINI 4", "MODEL CODE"]):
        q = eo(prog(lt, .3 + i * .4, .7 + i * .4))
        text(d, (CX, 650 + i * 120), lab, F("anton", 100), col(WHITE if i == 0 else CYAN, 255 * q), spacing=4)
    # code lines being copied out
    for i in range(4):
        y = 880 + i * 36
        w = 300 + (i * 97) % 220
        d.rounded_rectangle([230, y - 9, 230 + w, y + 9], radius=8, fill=col(CYAN, 110 * p))
    s = eback(prog(lt, 1.2, 1.7))
    if s > 0:
        d.rounded_rectangle([250, 1000, 830, 1070], radius=14, fill=col(RED, 235 * s))
        text(d, (CX, 1035), "STOLEN", F("anton", int(52 * s)), col(WHITE, 255 * s), spacing=6)
    r = eo(prog(lt, 1.9, 2.3))
    if r > 0: pill(d, CX, 1170, "ANNOUNCED TUESDAY 29 DEC", F("black", 38), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": 1.0, "tint": (40, 0, 0)}

def s_when(d, fx, lt, dur, subs):
    text(d, (CX, 420), "THE BREAK-IN", F("bold", 46), col(GREY, 255 * eo(prog(lt, 0, .3))), spacing=6)
    for i, (day, lab, x) in enumerate([("24", "CHRISTMAS EVE", 290), ("25", "CHRISTMAS DAY", 790)]):
        q = eback(prog(lt, .2 + i * .8, .7 + i * .8))
        if q <= 0: continue
        card(d, x - 215, 520, x + 215, 1040, clamp(q), c=RED if i else GOLD, fill=(14, 18, 30))
        d.rounded_rectangle([x - 215, 520, x + 215, 610], radius=24, fill=col(RED if i else GOLD, 235))
        text(d, (x, 565), "DEC", F("anton", 56), col((10, 13, 24)), spacing=6)
        text(d, (x, 800), day, F("anton", int(280 * clamp(q))), col(WHITE))
        text(d, (x, 975), lab, F("black", 34), col(CYAN), spacing=2)
    return {"warp": .8, "tint": (30, 0, 0)}

def s_how(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    text(d, (CX, 420), "ENTRY POINT", F("bold", 46), col(GREY, 255 * p), spacing=6)
    # employee badge
    card(d, 280, 500, 800, 900, p, c=CYAN, fill=(14, 18, 30))
    d.rounded_rectangle([470, 525, 610, 545], radius=10, fill=col(GREY, 200 * p))
    d.ellipse([480, 590, 600, 710], outline=col(WHITE, 255 * p), width=8)
    d.arc([440, 720, 640, 880], 180, 360, fill=col(WHITE, 255 * p), width=8)
    text(d, (CX, 840), "EMPLOYEE", F("bold", 34), col(CYAN, 255 * p), spacing=4)
    k = eo(prog(lt, .6, 1.1))
    if k > 0:
        key(d, CX - 20, 985, RED, 1.6, 255 * k)
        text(d, (CX, 1095), "CREDENTIAL", F("anton", 70), col(RED, 255 * k), spacing=6)
    r = eo(prog(lt, 1.4, 1.8))
    if r > 0: pill(d, CX, 1210, "VULNERABILITY  ·  EXPLOITED", F("black", 36), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": 1.0, "tint": (30, 0, 0)}

def s_where(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    text(d, (CX, 420), "THE TARGET", F("bold", 46), col(GREY, 255 * p), spacing=6)
    # cloud
    cy_ = 700
    for (dx, dy, r) in [(-130, 30, 100), (0, -30, 140), (140, 20, 110), (-30, 60, 110)]:
        d.ellipse([CX + dx - r, cy_ + dy - r, CX + dx + r, cy_ + dy + r], fill=(14, 18, 30, int(240 * p)), outline=col(CYAN, 255 * p), width=6)
    d.rectangle([CX - 230, cy_ + 20, CX + 250, cy_ + 120], fill=(14, 18, 30, int(240 * p)))
    text(d, (CX, cy_ + 20), "TEST", F("anton", 90), col(WHITE, 255 * p), spacing=6)
    for i in range(3):
        q = eo(prog(lt, .5 + i * .3, .8 + i * .3))
        if q > 0:
            y = 940 + i * 80
            d.rounded_rectangle([260, y - 28, 820, y + 28], radius=12, outline=col(CYAN, 220 * q), width=3)
            d.ellipse([285, y - 9, 303, y + 9], fill=col(RED if i == 1 and int(lt * 4) % 2 else GREEN, 255 * q))
            text(d, (570, y), "GEMINI MODEL", F("bold", 32), col(WHITE, 255 * q), spacing=3)
    r = eo(prog(lt, 1.6, 2.0))
    if r > 0: pill(d, CX, 1230, "STANDALONE CLOUD ENVIRONMENT", F("black", 34), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": .9}

def s_which(d, fx, lt, dur, subs):
    text(d, (CX, 420), "TWO MODELS", F("bold", 46), col(GREY, 255 * eo(prog(lt, 0, .3))), spacing=6)
    for i, (a_, b_, c) in enumerate([("GEMINI 4", "HYDROGEN", CYAN), ("GEMINI 4", "CARBON", GOLD)]):
        q = eback(prog(lt, .2 + i * .8, .7 + i * .8))
        if q <= 0: continue
        y = 640 + i * 300
        card(d, 130, y - 120, 950, y + 120, clamp(q), c=c)
        text(d, (CX, y - 50), a_, F("bold", 44), col(GREY, 255), spacing=5)
        text(d, (CX, y + 40), b_, F("anton", int(120 * clamp(q))), col(c), spacing=5)
    r = eo(prog(lt, 2.2, 2.6))
    if r > 0: pill(d, CX, 1210, "BOTH ALREADY WIDELY AVAILABLE", F("black", 36), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": .8}

def s_clean(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 410), "GOOGLE SAYS: NO SIGN OF", F("bold", 44), col(GOLD, 255 * q), spacing=3)
    for i, lab in enumerate(["MODEL TAMPERING", "CUSTOMER DATA ACCESS", "USER DATA ACCESS", "TRAINING DATA ACCESS"]):
        st = .4 + i * .8
        a = eo(prog(lt, st, st + .3))
        if a <= 0: continue
        y = 560 + i * 150
        d.rounded_rectangle([110, y - 55, 970, y + 55], radius=18, fill=(14, 18, 30, int(235 * a)), outline=col(GREEN, 255 * a), width=4)
        check(d, 190, y, 34 * a, col(GREEN, 255 * a), w=12, p=prog(lt, st + .2, st + .6))
        d.text((250, y), lab, font=F("bold", 38), fill=col(WHITE, 255 * a), anchor="lm")
    return {"warp": .8}

def s_unrel(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    text(d, (CX, 440), "UNRELEASED MODELS", F("anton", 84), col(WHITE, 255 * p), spacing=4)
    card(d, 220, 560, 860, 1000, p, c=GREEN, fill=(10, 20, 18))
    # shield
    sx, sy = CX, 780
    pts = [(sx, sy - 170), (sx + 150, sy - 110), (sx + 130, sy + 60), (sx, sy + 170), (sx - 130, sy + 60), (sx - 150, sy - 110)]
    d.polygon(pts, fill=col(GREEN, 70 * p), outline=col(GREEN, 255 * p))
    d.line(pts + [pts[0]], fill=col(GREEN, 255 * p), width=8)
    check(d, sx, sy, 70, col(GREEN, 255 * p), w=18, p=prog(lt, .5, 1.1))
    r = eo(prog(lt, 1.2, 1.6))
    if r > 0: pill(d, CX, 1130, "NO ACCESS FOUND", F("black", 44), col(WHITE, 255 * r), col(GREEN, 230 * r))
    return {"warp": .8}

def s_unk(d, fx, lt, dur, subs):
    for i, (lab, x, sub) in enumerate([("WHAT WAS TAKEN", 290, "NOT SPECIFIED"), ("ATTACKER", 790, "UNKNOWN")]):
        q = eback(prog(lt, .1 + i * .6, .6 + i * .6))
        if q <= 0: continue
        d.rounded_rectangle([x - 215, 520, x + 215, 1000], radius=26, fill=(14, 18, 30, 235), outline=col(GOLD, 255), width=4)
        text(d, (x, 620), lab, F("black", 36), col(GREY), spacing=2)
        text(d, (x, 780), "?", F("anton", int(280 * clamp(q))), col(GOLD))
        text(d, (x, 960), sub, F("bold", 34), col(WHITE), spacing=2)
    return {"warp": .6}

def s_law(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    text(d, (CX, 420), "GOOGLE'S RESPONSE", F("bold", 46), col(GREY, 255 * p), spacing=5)
    for i, (lab, c) in enumerate([("ATTACKER BLOCKED", GREEN), ("LAW ENFORCEMENT ALERTED", CYAN)]):
        st = .3 + i * 1.0
        a = eo(prog(lt, st, st + .35))
        if a <= 0: continue
        y = 640 + i * 230
        d.rounded_rectangle([110, y - 85, 970, y + 85], radius=22, fill=(14, 18, 30, int(235 * a)), outline=col(c, 255 * a), width=5)
        check(d, 210, y, 44 * a, col(c, 255 * a), w=14, p=prog(lt, st + .2, st + .7))
        d.text((290, y), lab, font=F("anton", 52), fill=col(WHITE, 255 * a), anchor="lm")
    r = eo(prog(lt, 2.0, 2.4))
    if r > 0: pill(d, CX, 1130, "INVESTIGATION ONGOING", F("black", 40), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": .8}

def s_tips(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "STAY SAFE", F("anton", 84), col(GOLD, 255 * q), spacing=6)
    for i, (lab, c) in enumerate([("ONE WEAK LOGIN = OPEN DOOR", RED), ("TURN ON MULTI-FACTOR SIGN-IN", GREEN), ("LIMIT ACCESS TO TEST SYSTEMS", GREEN)]):
        st = .4 + i * 1.3
        a = eo(prog(lt, st, st + .3))
        if a <= 0: continue
        y = 620 + i * 200
        d.rounded_rectangle([90, y - 70, 990, y + 70], radius=20, fill=(14, 18, 30, int(235 * a)), outline=col(c, 255 * a), width=4)
        if c == GREEN: check(d, 160, y, 32 * a, col(GREEN, 255 * a), w=12, p=prog(lt, st + .2, st + .6))
        else: cross(d, 160, y, 30 * a, col(RED, 255 * a), w=12)
        d.text((225, y), lab, font=F("bold", 36), fill=col(WHITE, 255 * a), anchor="lm")
    return {"warp": .8}

def s_ask(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 430), "ACCESS CONTROL", F("bold", 48), col(GREY, 255 * q), spacing=5)
    for i in range(5):
        a = i * math.tau / 5 + lt * 1.2
        key(d, CX + 250 * math.cos(a), 800 + 250 * math.sin(a), CYAN if i else RED, .9, 255 * q)
    d.ellipse([CX - 70, 730, CX + 70, 870], outline=col(GOLD, 255 * q), width=8)
    text(d, (CX, 800), "?", F("anton", 110), col(GOLD, 255 * q))
    r = eo(prog(lt, .5, .9))
    if r > 0: text(d, (CX, 1190), "WHO HOLDS YOUR KEYS?", F("anton", 64), col(GOLD, 255 * r), spacing=3)
    return {"warp": 1.0}

V1S = {"hook": s_hook, "what": s_what, "when": s_when, "how": s_how, "where": s_where, "which": s_which,
       "clean": s_clean, "unrel": s_unrel, "unk": s_unk, "law": s_law, "tips": s_tips, "ask": s_ask,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
