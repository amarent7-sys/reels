import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
CARD = (14, 18, 32)

def card(d, x0, y0, x1, y1, p, c=CYAN, w=5, r=26):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=(CARD[0], CARD[1], CARD[2], int(245 * p)), outline=col(c, 255 * p), width=w)

def bank_card(d, x0, y0, x1, y1, p, c=CYAN, back=False):
    card(d, x0, y0, x1, y1, p, c, 6, 30)
    w = x1 - x0
    if not back:
        d.rounded_rectangle([x0 + w * .08, y0 + (y1 - y0) * .26, x0 + w * .26, y0 + (y1 - y0) * .46], radius=8, fill=col(GOLD, 235 * p))
        for i in range(4):
            xx = x0 + w * (.08 + i * .22)
            d.rounded_rectangle([xx, y0 + (y1 - y0) * .64, xx + w * .17, y0 + (y1 - y0) * .72], radius=6, fill=col(WHITE, 200 * p))
    else:
        d.rectangle([x0 + 8, y0 + (y1 - y0) * .16, x1 - 8, y0 + (y1 - y0) * .34], fill=col(GREY, 200 * p))

def v1_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  PAYMENT DATA BREACH  ", F("black", 46), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 720, lt, RED, n=4, rmax=500, period=1.2, w=5)
    bank_card(d, CX - 230, 590, CX + 230, 850, eback(prog(lt, 0, .4)), RED)
    s = eback(prog(lt, .2, .6))
    glitch_text(d, (CX, 1030), "ITALY", F("anton", int(250 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, 1.0, 1.5))
    text(d, (CX, 1215), "CARD DATA STOLEN", F("anton", 90), col(GOLD, 255 * q), spacing=6)
    sh = int(16 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def v1_what(d, fx, lt, dur, subs):
    pill(d, CX, 430, "PAYMENTS GIANT", F("bold", 44), col(WHITE), col(CYAN, 230))
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 650), "NEXI", F("anton", int(280 * s + 1)), col(WHITE))
    rows = [("TRANSACTION DATA", MAG), ("CARD DETAILS", RED)]
    for i, (t, c) in enumerate(rows):
        t0 = .8 + i * .9
        p = eo(prog(lt, t0, t0 + .5))
        y = 850 + i * 170
        x = 110 + (1 - p) * 700
        card(d, x, y, x + 860, y + 130, p, c, 6, 24)
        text(d, (x + 40, y + 65), t, F("anton", 62), col(WHITE, 255 * p), anchor="lm")
        pill(d, x + 740, y + 65, "STOLEN", F("black", 28), col(WHITE, 255 * p), col(RED, 230 * p), padx=16, pady=8)
    q = eo(prog(lt, 2.8, 3.3))
    text(d, (CX, 1240), "PER NEXI'S OWN NOTICE", F("bold", 36), col(GREY, 255 * q), spacing=3)
    return {"warp": 1.0}

def v1_found(d, fx, lt, dur, subs):
    pill(d, CX, 430, "DETECTED", F("bold", 44), col(WHITE), col(GOLD, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 190, 540, 890, 1040, p, GOLD)
    d.rectangle([190, 540, 890, 660], fill=col(RED, 235 * p))
    text(d, (CX, 600), "DECEMBER", F("anton", 80), col(WHITE, 255 * p), spacing=6)
    s = eback(prog(lt, .4, .9))
    text(d, (CX, 850), "10", F("anton", int(330 * s + 1)), col(WHITE, 255 * p))
    q = eo(prog(lt, 1.0, 1.5))
    text(d, (CX, 1130), "INTRUSION SPOTTED", F("black", 52), col(GOLD, 255 * q), spacing=3)
    return {"warp": 1.0}

def v1_told(d, fx, lt, dur, subs):
    pill(d, CX, 430, "PUBLIC NOTICE", F("bold", 44), col(WHITE), col(MAG, 230))
    x0, x1, y = 170, 910, 780
    ln = eo(prog(lt, 0, .8))
    d.line([(x0, y), (x0 + (x1 - x0) * ln, y)], fill=col(CYAN, 255), width=10)
    for lab, x, c in (("DEC 10", x0, GOLD), ("DEC 21", x1, RED)):
        q = eo(prog(lt, .2, .7))
        d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=col(c, 255 * q))
        text(d, (x, y + 90), lab, F("anton", 62), col(WHITE, 255 * q))
    n = int(11 * eo(prog(lt, .8, 2.0)))
    text(d, (CX, 1000), str(n), F("anton", 260), col(RED))
    q2 = eo(prog(lt, 1.6, 2.1))
    text(d, (CX, 1170), "DAYS LATER", F("black", 70), col(WHITE, 255 * q2), spacing=6)
    return {"warp": 1.0}

def v1_cvv(d, fx, lt, dur, subs):
    pill(d, CX, 430, "SECURITY CODE", F("bold", 44), col(WHITE), col(RED, 230))
    p = eo(prog(lt, 0, .5))
    bank_card(d, 140, 540, 940, 930, p, CYAN, back=True)
    # signature + CVV box
    d.rectangle([180, 760, 640, 830], fill=col(WHITE, 200 * p))
    bx = eback(prog(lt, .7, 1.2))
    d.rounded_rectangle([690, 750, 690 + 200 * bx, 840], radius=10, fill=col(RED, 240 * bx), outline=col(WHITE, 255 * bx), width=5)
    text(d, (790, 795), "CVV", F("anton", int(70 * bx + 1)), col(WHITE))
    q = eo(prog(lt, 1.4, 1.9))

    text(d, (CX, 1050), "LIMITED CASES", F("anton", 90), col(GOLD, 255 * q), spacing=4)
    q2 = eo(prog(lt, 2.2, 2.8))
    text(d, (CX, 1190), "CVV ALSO COMPROMISED", F("black", 46), col(RED, 255 * q2), spacing=3)
    return {"warp": 1.0}

def v1_contact(d, fx, lt, dur, subs):
    pill(d, CX, 430, "EVEN FEWER CASES", F("bold", 44), col(WHITE), col(MAG, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 200, 540, 880, 980, p, MAG)
    d.ellipse([CX - 90, 590, CX + 90, 770], outline=col(WHITE, 255 * p), width=10)
    d.ellipse([CX - 40, 630, CX + 40, 710], fill=col(WHITE, 255 * p))
    d.pieslice([CX - 120, 730, CX + 120, 970], 180, 360, fill=col(WHITE, 255 * p))
    for i, t in enumerate(("PHONE", "EMAIL")):
        q = eo(prog(lt, .8 + i * .6, 1.3 + i * .6))
        pill(d, 330 + i * 420, 1090, t, F("black", 44), col(WHITE, 255 * q), col(RED, 230 * q), padx=36, pady=14)
    q3 = eo(prog(lt, 2.2, 2.8))
    text(d, (CX, 1220), "CONTACT DETAILS TOO", F("anton", 76), col(GOLD, 255 * q3), spacing=4)
    return {"warp": 1.0}

def v1_contain(d, fx, lt, dur, subs):
    pill(d, CX, 430, "NEXI SAYS", F("bold", 44), col(WHITE), col(GREEN, 200))
    s = eback(prog(lt, 0, .6))
    cx, cy, r = CX, 720, 190 * s
    pts = [(cx - r, cy - r * .8), (cx + r, cy - r * .8), (cx + r, cy + r * .2), (cx, cy + r * 1.1), (cx - r, cy + r * .2)]
    d.polygon(pts, fill=col(CARD, 245), outline=col(GREEN), width=10)
    check(d, cx, cy, 80 * s, col(GREEN), w=22, p=eo(prog(lt, .5, 1.1)))
    text(d, (CX, 1000), "CONTAINED", F("anton", 120), col(GREEN, 255 * eo(prog(lt, 1.0, 1.5))), spacing=5)
    for i, t in enumerate(("AUTHORITIES", "CARD NETWORKS")):
        q = eo(prog(lt, 1.8 + i * .7, 2.3 + i * .7))
        pill(d, CX, 1130 + i * 100, "INFORMED: " + t, F("black", 40), col(WHITE, 255 * q), col(CYAN, 220 * q), padx=34, pady=12)
    return {"warp": 1.0}

def v1_auth(d, fx, lt, dur, subs):
    pill(d, CX, 430, "NEXI'S CLAIM", F("bold", 44), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 120, 540, 480, 900, p, RED)
    text(d, (300, 640), "STOLEN", F("black", 40), col(RED, 255 * p))
    text(d, (300, 720), "DATA", F("anton", 90), col(WHITE, 255 * p))
    ap = eo(prog(lt, .6, 1.2))
    arrow(d, 500, 720, 500 + 90 * ap, 720, col(GOLD, 255 * ap), w=12, head=30)
    # phone
    card(d, 610, 520, 960, 960, p, GREEN)
    d.rounded_rectangle([700, 580, 870, 650], radius=16, fill=col(GREEN, 230 * p))
    text(d, (785, 615), "APPROVE", F("black", 30), col(WHITE, 255 * p))
    text(d, (785, 740), "APP OR", F("bold", 40), col(WHITE, 255 * p))
    text(d, (785, 800), "BIOMETRIC", F("bold", 40), col(WHITE, 255 * p))
    cr = eo(prog(lt, 1.5, 2.0))
    cross(d, 545, 720, 60, col(RED, 255 * cr), w=18)
    q = eo(prog(lt, 2.2, 2.8))
    text(d, (CX, 1100), "DATA ALONE IS NOT ENOUGH", F("anton", 66), col(GOLD, 255 * q), spacing=3)
    q2 = eo(prog(lt, 3.0, 3.6))
    text(d, (CX, 1200), "FOR PAYMENTS NEEDING APPROVAL", F("bold", 36), col(GREY, 255 * q2), spacing=2)
    return {"warp": 1.0}

def v1_unk(d, fx, lt, dur, subs):
    pill(d, CX, 430, "UNKNOWN", F("bold", 44), col(WHITE), col(GOLD, 230))
    rings(d, CX, 760, lt, GOLD, n=3, rmax=420, period=1.5, w=5)
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 760), "?", F("anton", int(430 * s + 1)), col(GOLD))
    q = eo(prog(lt, .6, 1.1))
    text(d, (CX, 1030), "HOW MANY AFFECTED?", F("anton", 84), col(WHITE, 255 * q), spacing=3)
    q2 = eo(prog(lt, 1.4, 2.0))
    pill(d, CX, 1180, "NOT DISCLOSED", F("black", 56), col(WHITE, 255 * q2), col(RED, 235 * q2), padx=44, pady=16)
    return {"warp": 1.0}

def v1_safe1(d, fx, lt, dur, subs):
    pill(d, CX, 430, "STAY SAFE", F("bold", 44), col(WHITE), col(GREEN, 200))
    p = eo(prog(lt, 0, .5))
    card(d, 110, 520, 970, 1010, p, CYAN)
    rows = [("GROCERY", "-€42"), ("FUEL", "-€38"), ("???", "-€299"), ("CAFE", "-€6")]
    for i, (a, b) in enumerate(rows):
        t0 = .3 + i * .35
        q = eo(prog(lt, t0, t0 + .4))
        y = 600 + i * 100
        bad = (a == "???")
        if bad:
            fl = eo(prog(lt, 1.6, 2.0))
            d.rounded_rectangle([130, y - 40, 950, y + 40], radius=14, fill=col(RED, 90 * fl), outline=col(RED, 255 * fl), width=5)
        text(d, (170, y), a, F("anton", 48), col(WHITE, 255 * q), anchor="lm")
        text(d, (910, y), b, F("anton", 48), col(WHITE, 255 * q), anchor="rm")
    q2 = eo(prog(lt, 2.4, 2.9))
    pill(d, CX, 1120, "REPORT UNKNOWN CHARGES", F("black", 42), col(WHITE, 255 * q2), col(RED, 235 * q2), padx=36, pady=14)
    q3 = eo(prog(lt, 3.2, 3.7))
    text(d, (CX, 1230), "CALL YOUR BANK AT ONCE", F("black", 44), col(GOLD, 255 * q3), spacing=3)
    return {"warp": 1.0}

def v1_safe2(d, fx, lt, dur, subs):
    pill(d, CX, 430, "WATCH FOR SCAMS", F("bold", 44), col(WHITE), col(RED, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 110, 540, 970, 850, p, RED)
    text(d, (160, 605), "SMS: Nexi security alert", F("bold", 42), col(GREY, 255 * p), anchor="lm")
    text(d, (160, 695), "Confirm your card now:", F("bold", 46), col(WHITE, 255 * p), anchor="lm")
    text(d, (160, 785), "http://nexi-verify.example", F("mono", 40), col(RED, 255 * p), anchor="lm")
    cross(d, 890, 700, 46, col(RED, 255 * eo(prog(lt, 1.0, 1.4))), w=16)
    for i, t in enumerate(("DON'T CLICK LINKS", "DON'T SHARE CODES")):
        q = eo(prog(lt, 1.5 + i * .6, 2.0 + i * .6))
        pill(d, CX, 980 + i * 120, t, F("black", 52), col(WHITE, 255 * q), col(RED, 235 * q), padx=44, pady=16)
    q3 = eo(prog(lt, 3.0, 3.5))
    text(d, (CX, 1260), "NEXI TEXTS CAN BE FAKE", F("black", 40), col(GOLD, 255 * q3), spacing=3)
    return {"warp": 1.0}

def v1_ask(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, MAG, n=4, rmax=460, period=1.4, w=5)
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 760), "?", F("anton", int(420 * s + 1)), col(GOLD))
    q = eo(prog(lt, .5, 1.0))
    text(d, (CX, 1030), "CHECK YOUR STATEMENT", F("anton", 90), col(WHITE, 255 * q), spacing=3)
    q2 = eo(prog(lt, 1.0, 1.5))
    pill(d, CX - 190, 1190, "THIS WEEK", F("black", 52), col(WHITE, 255 * q2), col(GREEN, 220 * q2), padx=40)
    pill(d, CX + 190, 1190, "NOT SURE", F("black", 52), col(WHITE, 255 * q2), col(RED, 230 * q2), padx=40)
    return {"warp": 1.0}

V1S = {"hook": v1_hook, "what": v1_what, "found": v1_found, "told": v1_told, "cvv": v1_cvv, "contact": v1_contact,
       "contain": v1_contain, "auth": v1_auth, "unk": v1_unk, "safe1": v1_safe1, "safe2": v1_safe2, "ask": v1_ask,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
