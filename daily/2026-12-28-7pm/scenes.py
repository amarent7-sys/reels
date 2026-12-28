import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"

def phone(d, cx, cy, s, c, a=255):
    w, h = 190 * s, 340 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=30 * s, outline=col(c, a), width=max(2, int(9 * s)))
    d.line([(cx - 28 * s, cy + h / 2 - 26 * s), (cx + 28 * s, cy + h / 2 - 26 * s)], fill=col(c, a), width=max(2, int(6 * s)))

def card_icon(d, cx, cy, s, c, a=255):
    w, h = 220 * s, 140 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=18 * s, outline=col(c, a), width=max(2, int(8 * s)))
    d.rectangle([cx - w / 2, cy - h / 2 + 30 * s, cx + w / 2, cy - h / 2 + 52 * s], fill=col(c, a))

def atm(d, cx, cy, s, c, a=255):
    w, h = 190 * s, 250 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=16 * s, outline=col(c, a), width=max(2, int(8 * s)))
    d.rectangle([cx - w / 2 + 24 * s, cy - h / 2 + 26 * s, cx + w / 2 - 24 * s, cy - 10 * s], outline=col(c, a), width=max(2, int(5 * s)))
    d.rectangle([cx - 50 * s, cy + 40 * s, cx + 50 * s, cy + 56 * s], fill=col(c, a))

def shield(d, cx, cy, s, c, a=255, w=10):
    pts = [(cx - 110 * s, cy - 120 * s), (cx + 110 * s, cy - 120 * s), (cx + 110 * s, cy + 10 * s), (cx, cy + 130 * s), (cx - 110 * s, cy + 10 * s)]
    d.polygon(pts, outline=col(c, a), width=max(2, int(w * s)))

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  CYBER ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 780, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 700), "MAYBANK", F("anton", int(190 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.2 - lt * .3)
    q = eo(prog(lt, .8, 1.2))
    if q > 0:
        text(d, (CX, 880 + 30 * (1 - q)), "SINGAPORE", F("anton", 120), col(CYAN, 255 * q), spacing=8)
    g = eo(prog(lt, 1.3, 1.8))
    if g > 0:
        text(d, (CX, 1060), "CUSTOMERS HIT", F("anton", int(96 * g)), col(RED, 255 * g), spacing=6)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_detect(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([120, 440, 960, 1130], radius=28, fill=(8, 12, 20, int(240 * p)), outline=col(GOLD, 200 * p), width=4)
    text(d, (CX, 520), "UNUSUAL ACTIVITY", F("bold", 46), col(GOLD, 255 * p), spacing=3)
    text(d, (CX, 640), "24 DEC", F("anton", 170), col(WHITE, 255 * p), spacing=6)
    rows = [("TRANSFER", "FLAGGED"), ("TRANSFER", "FLAGGED"), ("TRANSFER", "FLAGGED")]
    for i, (a_, b_) in enumerate(rows):
        st = .5 + i * .4
        q = eo(prog(lt, st, st + .3))
        if q <= 0: continue
        y = 810 + i * 100
        d.rounded_rectangle([170, y - 40, 910, y + 40], radius=14, fill=(30, 12, 16, int(230 * q)), outline=col(RED, 255 * q), width=3)
        d.text((210, y), a_, font=F("bold", 38), fill=col(WHITE, 255 * q), anchor="lm")
        d.text((870, y), b_, font=F("black", 38), fill=col(RED, 255 * q), anchor="rm")
    return {"warp": 1.0, "tint": (40, 20, 0)}

def s_suspend(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    d.rounded_rectangle([140, 470, 940, 1000], radius=24, fill=(8, 12, 20, int(240 * p)), outline=col(CYAN, 200 * p), width=4)
    d.ellipse([170, 500, 190, 520], fill=col(RED, 255 * p)); d.ellipse([205, 500, 225, 520], fill=col(GOLD, 255 * p)); d.ellipse([240, 500, 260, 520], fill=col(GREEN, 255 * p))
    text(d, (CX, 640), "MAYBANK2U SG", F("anton", 100), col(WHITE, 255 * p), spacing=4)
    text(d, (CX, 740), "WEB BANKING", F("bold", 48), col(GREY, 255 * p), spacing=3)
    s = eback(prog(lt, .6, 1.0))
    if s > 0:
        d.rounded_rectangle([200, 820, 880, 940], radius=16, fill=col(RED, 230 * s))
        text(d, (CX, 880), "SUSPENDED", F("anton", int(90 * s)), col(WHITE, 255 * s), spacing=6)
    q = eo(prog(lt, 1.2, 1.6))
    if q > 0:
        pill(d, CX, 1110, "FROM 25 DECEMBER", F("black", 46), col(WHITE, 255 * q), col(MAG, 230 * q))
    return {"warp": .8}

def s_scale(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "CUSTOMERS AFFECTED", F("bold", 46), col(GREY, 255 * q), spacing=4)
    n = int(1160 * eo(prog(lt, .1, 1.4)))
    text(d, (CX, 600), f"{n:,}", F("anton", 260), col(WHITE), spacing=4)
    text(d, (CX, 740), "ABOUT", F("bold", 40), col(CYAN, 255 * q), spacing=6)
    # dot crowd
    r = random.Random(3)
    cnt = int(120 * eo(prog(lt, .3, 1.6)))
    for i in range(cnt):
        x = 140 + (i % 15) * 54; y = 870 + (i // 15) * 52
        hot = i % 9 == 0
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=col(RED if hot else CYAN, 220))
    return {"warp": 1.0}

def s_loss(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 410), "UNAUTHORISED TRANSFERS", F("bold", 44), col(RED, 255 * q), spacing=3)
    n = int(138 * eo(prog(lt, .1, 1.0)))
    text(d, (CX, 570), f"{n}", F("anton", 230), col(WHITE), spacing=4)
    text(d, (CX, 700), "ACCOUNT HOLDERS", F("bold", 44), col(GREY, 255 * q), spacing=4)
    m = eo(prog(lt, 1.6, 3.2))
    amt = int(227000 * m)
    p2 = eo(prog(lt, 1.4, 1.8))
    if p2 > 0:
        d.rounded_rectangle([110, 820, 970, 1100], radius=28, fill=(40, 10, 14, int(235 * p2)), outline=col(RED, 255 * p2), width=5)
        text(d, (CX, 930), f"S${amt:,}", F("anton", 150), col(WHITE, 255 * p2), spacing=4)
        text(d, (CX, 1040), "TOTAL TRANSFERRED", F("bold", 38), col(GOLD, 255 * p2), spacing=4)
    return {"warp": .8, "tint": (50, 0, 0)}

def s_still(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 430), "STILL WORKING", F("anton", 100), col(GREEN, 255 * q), spacing=6)
    items = [("MOBILE", phone, 230), ("CARDS", card_icon, 540), ("ATMs", atm, 850)]
    for i, (lab, fn, x) in enumerate(items):
        st = .3 + i * .45
        p = eback(prog(lt, st, st + .4))
        if p <= 0: continue
        fn(d, x, 800, .75 * p, CYAN, 255 * clamp(p))
        text(d, (x, 1010), lab, F("black", 44), col(WHITE, 255 * clamp(p)), spacing=3)
        check(d, x, 1110, 44 * clamp(p), col(GREEN, 255 * clamp(p)), w=14, p=prog(lt, st + .35, st + .75))
    return {"warp": .8}

def s_limits(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 430), "TRANSFER LIMIT", F("bold", 46), col(GREY, 255 * q), spacing=4)
    p = eio(prog(lt, .4, 1.5))
    val = int(lerp(5000, 800, p))
    text(d, (CX, 600), f"S${val:,}", F("anton", 200), col(WHITE if p < 1 else GOLD), spacing=4)
    # gauge bar
    d.rounded_rectangle([140, 790, 940, 850], radius=30, outline=col(CYAN, 255 * q), width=5)
    w = 800 * (val / 5000)
    d.rounded_rectangle([140, 790, 140 + max(60, w), 850], radius=30, fill=col(RED if p > .3 else CYAN, 230))
    text(d, (CX, 930), "WAS S$5,000", F("bold", 42), col(GREY, 255 * q), spacing=3)
    r = eo(prog(lt, 1.6, 2.0))
    if r > 0:
        pill(d, CX, 1070, "FAST · PAYNOW · SCAN & PAY", F("black", 36), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": .8}

def s_refund(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    shield(d, CX, 700, 1.7 * p, GREEN, 255 * p, w=12)
    check(d, CX, 710, 110, col(GREEN, 255 * p), w=26, p=prog(lt, .4, 1.1))
    q = eo(prog(lt, .9, 1.4))
    if q > 0:
        text(d, (CX, 1010), "REIMBURSEMENT", F("anton", 110), col(WHITE, 255 * q), spacing=4)
    r = eo(prog(lt, 1.4, 1.9))
    if r > 0:
        pill(d, CX, 1150, "PROMISED BY MAYBANK", F("black", 44), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": .6}

def s_cause(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 430), "CAUSE", F("bold", 48), col(GREY, 255 * q), spacing=6)
    glitch_text(d, (CX, 640), "NOT STATED", F("anton", 160), col(WHITE), lt, amt=.6)
    p = eo(prog(lt, .8, 1.2))
    for i, w in enumerate(["INVESTIGATION", "CONTAINMENT", "REMEDIATION"]):
        st = .9 + i * .4
        a = eo(prog(lt, st, st + .3))
        if a <= 0: continue
        y = 860 + i * 100
        d.rounded_rectangle([200, y - 38, 880, y + 38], radius=14, fill=(14, 18, 30, int(230 * a)), outline=col(CYAN, 255 * a), width=3)
        d.text((240, y), w, font=F("bold", 38), fill=col(WHITE, 255 * a), anchor="lm")
        dots = "." * (int(lt * 3) % 4)
        d.text((840, y), "ONGOING" if i == 0 else dots, font=F("black", 32), fill=col(GOLD, 255 * a), anchor="rm")
    return {"warp": .6}

def s_mas(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    text(d, (CX, 430), "MAS", F("anton", 150), col(CYAN, 255 * p), spacing=10)
    text(d, (CX, 540), "MONETARY AUTHORITY OF SINGAPORE", F("bold", 32), col(GREY, 255 * p), spacing=2)
    # radar
    cx, cy = CX, 840
    for r in (130, 220, 310):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col(CYAN, 120 * p), width=3)
    ang = lt * 3.2
    for k in range(18):
        a = ang - k * .06
        d.line([(cx, cy), (cx + 310 * math.cos(a), cy + 310 * math.sin(a))], fill=col(GREEN, 200 * (1 - k / 18) * p), width=6)
    for (bx, by) in [(cx + 120, cy - 80), (cx - 160, cy + 120), (cx + 40, cy + 200)]:
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=col(RED, 255 * p))
    q = eo(prog(lt, 1.0, 1.5))
    if q > 0:
        pill(d, CX, 1210, "CLOSELY MONITORING", F("black", 42), col(WHITE, 255 * q), col(MAG, 230 * q))
    return {"warp": .8}

def s_safe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    pill(d, CX, 400, "  STAY SAFE  ", F("black", 50), col(DARK), col(GREEN, 255 * q))
    items = ["PASSWORDS", "PINs", "ONE-TIME CODES"]
    for i, w in enumerate(items):
        st = .5 + i * .8
        a = eback(prog(lt, st, st + .4))
        if a <= 0: continue
        y = 600 + i * 190
        d.rounded_rectangle([130, y - 70, 950, y + 70], radius=26, fill=(14, 18, 30, int(235 * clamp(a))), outline=col(RED, 255 * clamp(a)), width=4)
        d.text((190, y), w, font=F("anton", 76), fill=col(WHITE, 255 * clamp(a)), anchor="lm")
        cross(d, 850, y, 38 * clamp(a), col(RED, 255 * clamp(a)), w=14)
    r = eo(prog(lt, 3.0, 3.5))
    if r > 0:
        text(d, (CX, 1210), "NEVER SHARE - EVEN WITH 'THE BANK'", F("bold", 38), col(GOLD, 255 * r), spacing=1)
    return {"warp": .8}

def s_fake(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([110, 440, 970, 1000], radius=34, fill=(10, 14, 26, int(240 * p)), outline=col(CYAN, 220 * p), width=5)
    text(d, (CX, 520), "INCOMING CALL", F("bold", 40), col(GREY, 255 * p), spacing=5)
    text(d, (CX, 630), "'BANK SUPPORT'", F("anton", 96), col(WHITE, 255 * p), spacing=4)
    q = eo(prog(lt, .6, 1.1))
    if q > 0:
        text(d, (CX, 770), "\"LET ME RESTORE", F("bold", 52), col(GOLD, 255 * q), spacing=2)
        text(d, (CX, 840), "YOUR ACCESS\"", F("bold", 52), col(GOLD, 255 * q), spacing=2)
    ring = int(lt * 5) % 2 == 0
    if ring:
        d.ellipse([CX - 55, 920 - 55, CX + 55, 920 + 55], outline=col(RED, 230), width=8)
    s_ = eback(prog(lt, 1.2, 1.6))
    if s_ > 0:
        d.rounded_rectangle([CX - 250, 905, CX + 250, 975], radius=35, fill=col(RED, 235 * clamp(s_)))
        text(d, (CX, 940), "SCAM RISK", F("black", int(44 * clamp(s_))), col(WHITE, 255 * clamp(s_)), spacing=4)
    r = eo(prog(lt, 1.7, 2.1))
    if r > 0:
        pill(d, CX, 1120, "HANG UP · CALL THE BANK YOURSELF", F("black", 34), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": .8}

def s_ask(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    phone(d, CX, 760, 1.6 * p, CYAN, 255 * p)
    ring = int(lt * 5) % 2 == 0
    if ring:
        for k in (1, 2):
            d.arc([CX - 180 - k * 40, 760 - 180 - k * 40, CX + 180 + k * 40, 760 + 180 + k * 40], 300, 340, fill=col(RED, 220), width=8)
            d.arc([CX - 180 - k * 40, 760 - 180 - k * 40, CX + 180 + k * 40, 760 + 180 + k * 40], 200, 240, fill=col(RED, 220), width=8)
    text(d, (CX, 740), "BANK?", F("anton", 90), col(WHITE, 255 * p), spacing=4)
    q = eo(prog(lt, .7, 1.2))
    if q > 0:
        text(d, (CX, 1170), "REAL OR FAKE?", F("anton", 110), col(GOLD, 255 * q), spacing=4)
    return {"warp": .8}

V1S = {
    "hook": s_hook, "detect": s_detect, "suspend": s_suspend, "scale": s_scale, "loss": s_loss,
    "still": s_still, "limits": s_limits, "refund": s_refund, "cause": s_cause, "mas": s_mas,
    "safe": s_safe, "fake": s_fake, "ask": s_ask,
    "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH"),
}
V2S = {}
