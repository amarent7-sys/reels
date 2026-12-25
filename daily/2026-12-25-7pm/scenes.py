import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
CARD = (14, 18, 32)

def card(d, x0, y0, x1, y1, p, c=CYAN, w=5, r=26):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=(CARD[0], CARD[1], CARD[2], int(245 * p)), outline=col(c, 255 * p), width=w)

def med_cross(d, cx, cy, s, c, p=1.0):
    t = s * .36
    d.rounded_rectangle([cx - t, cy - s, cx + t, cy + s], radius=10, fill=col(c, 255 * p))
    d.rounded_rectangle([cx - s, cy - t, cx + s, cy + t], radius=10, fill=col(c, 255 * p))

def v1_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  DATA BREACH  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 720, lt, RED, n=4, rmax=500, period=1.2, w=5)
    card(d, CX - 190, 590, CX + 190, 850, eback(prog(lt, 0, .4)), RED, 8, 34)
    med_cross(d, CX, 720, 110 * eback(prog(lt, .1, .5)), RED)
    s = eback(prog(lt, .2, .6))
    glitch_text(d, (CX, 1030), "SINGAPORE", F("anton", int(210 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, 1.0, 1.5))
    text(d, (CX, 1215), "HEALTH DATA HIT", F("anton", 90), col(GOLD, 255 * q), spacing=6)
    sh = int(16 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def v1_what(d, fx, lt, dur, subs):
    pill(d, CX, 430, "NHG HEALTH", F("bold", 44), col(WHITE), col(CYAN, 230))
    n = int(1100000 * eo(prog(lt, .1, 2.0)))
    text(d, (CX, 720), f"{n:,}", F("anton", 230), col(RED))
    q = eo(prog(lt, .6, 1.1))
    text(d, (CX, 910), "PEOPLE AFFECTED", F("black", 68), col(WHITE, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.5, 2.0))
    pill(d, CX, 1060, "ABOUT 1.1 MILLION", F("black", 50), col(WHITE, 255 * q2), col(RED, 230 * q2), padx=40, pady=16)
    q3 = eo(prog(lt, 2.4, 2.9))
    text(d, (CX, 1200), "SINGAPORE PUBLIC HEALTHCARE GROUP", F("bold", 36), col(GREY, 255 * q3), spacing=2)
    return {"warp": 1.0}

def v1_when(d, fx, lt, dur, subs):
    pill(d, CX, 430, "DISCOVERED", F("bold", 44), col(WHITE), col(GOLD, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 190, 540, 890, 1040, p, GOLD)
    d.rectangle([190, 540, 890, 660], fill=col(RED, 235 * p))
    text(d, (CX, 600), "DECEMBER", F("anton", 80), col(WHITE, 255 * p), spacing=6)
    s = eback(prog(lt, .4, .9))
    text(d, (CX, 850), "22", F("anton", int(330 * s + 1)), col(WHITE, 255 * p))
    q = eo(prog(lt, 1.0, 1.5))
    text(d, (CX, 1130), "CAUGHT IN A THREAT CHECK", F("black", 46), col(GOLD, 255 * q), spacing=3)
    return {"warp": 1.0}

def v1_how(d, fx, lt, dur, subs):
    pill(d, CX, 430, "3 INTRUSIONS", F("bold", 44), col(WHITE), col(RED, 230))
    # timeline Aug -> Sep
    x0, x1, y = 160, 920, 800
    ln = eo(prog(lt, 0, .6))
    d.line([(x0, y), (x0 + (x1 - x0) * ln, y)], fill=col(CYAN, 255), width=10)
    for lab, x in (("AUGUST", 260), ("SEPTEMBER", 820)):
        q = eo(prog(lt, .3, .8))
        text(d, (x, y + 90), lab, F("anton", 58), col(WHITE, 255 * q))
        d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=col(CYAN, 255 * q))
    hits = [(260, .8), (430, 1.5), (820, 2.2)]
    for i, (x, t0) in enumerate(hits):
        e = eback(prog(lt, t0, t0 + .45))
        r = 54 * e
        d.ellipse([x - r, y - 190 - r, x + r, y - 190 + r], fill=col(RED, 240), outline=col(WHITE), width=5)
        text(d, (x, y - 190), str(i + 1), F("anton", int(62 * e + 1)), col(WHITE))
        d.line([(x, y - 190 + r), (x, y - 14)], fill=col(RED, 255 * e), width=6)
    q = eo(prog(lt, 2.4, 2.9))
    text(d, (CX, 1130), "ATTACKER GOT IN 3 TIMES", F("black", 54), col(GOLD, 255 * q), spacing=3)
    return {"warp": 1.0}

def v1_entry(d, fx, lt, dur, subs):
    pill(d, CX, 430, "THE WAY IN", F("bold", 44), col(WHITE), col(MAG, 230))
    p1 = eo(prog(lt, 0, .5))
    card(d, 110, 560, 970, 760, p1, GOLD)
    text(d, (160, 660), "FEEDBACK SURVEY APP", F("anton", 68), col(WHITE, 255 * p1), anchor="lm")
    ap = eo(prog(lt, 1.0, 1.7))
    arrow(d, CX, 790, CX, 790 + 150 * ap, col(RED, 255 * ap), w=14, head=38)
    text(d, (CX + 230, 880), "ATTACKER", F("black", 36), col(RED, 255 * ap), anchor="lm")
    p2 = eo(prog(lt, 1.8, 2.4))
    card(d, 110, 990, 970, 1190, p2, CYAN)
    text(d, (160, 1090), "CUSTOMER DATABASE (CRM)", F("anton", 62), col(WHITE, 255 * p2), anchor="lm")
    return {"warp": 1.0}

def v1_data(d, fx, lt, dur, subs):
    pill(d, CX, 430, "WHAT WAS EXPOSED", F("bold", 44), col(WHITE), col(RED, 230))
    rows = ["NAMES", "CONTACT DETAILS", "NATIONAL ID (NRIC)", "AGES", "CHRONIC DISEASE CODES"]
    for i, s in enumerate(rows):
        a = .3 + i * .85
        p = eo(prog(lt, a, a + .45))
        x = 120 + (1 - p) * 700
        y = 530 + i * 140
        card(d, x, y, x + 840, y + 112, p, RED if i in (2, 4) else MAG, 5, 22)
        text(d, (x + 40, y + 56), s, F("anton", 54), col(WHITE, 255 * p), anchor="lm")
    return {"warp": 1.0}

def v1_notexp(d, fx, lt, dur, subs):
    pill(d, CX, 430, "NHG SAYS", F("bold", 44), col(WHITE), col(GREEN, 200))
    items = ["MEDICAL RECORDS", "BANK DETAILS"]
    for i, s in enumerate(items):
        t0 = .2 + i * 1.0
        p = eo(prog(lt, t0, t0 + .5))
        y = 560 + i * 280
        card(d, 110, y, 970, y + 230, p, GREEN, 6)
        text(d, (160, y + 85), s, F("anton", 74), col(WHITE, 255 * p), anchor="lm")
        text(d, (160, y + 170), "NOT EXPOSED", F("black", 40), col(GREEN, 255 * p), anchor="lm")
        check(d, 880, y + 115, 48, col(GREEN, 255 * p), w=16, p=eo(prog(lt, t0 + .4, t0 + .9)))
    q = eo(prog(lt, 2.4, 2.9))
    text(d, (CX, 1190), "CRM IS SEPARATE FROM CLINICAL SYSTEMS", F("bold", 34), col(GREY, 255 * q), spacing=2)
    return {"warp": 1.0}

def v1_minister(d, fx, lt, dur, subs):
    pill(d, CX, 430, "HEALTH MINISTER", F("bold", 44), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 110, 540, 970, 1010, p, CYAN)
    items = ["DATA ALTERED?", "DATA TAKEN?"]
    for i, s in enumerate(items):
        t0 = .5 + i * .9
        q = eo(prog(lt, t0, t0 + .5))
        y = 650 + i * 170
        text(d, (170, y), s, F("anton", 70), col(WHITE, 255 * q), anchor="lm")
        pill(d, 830, y, "NO EVIDENCE", F("black", 30), col(WHITE, 255 * q), col(GREEN, 220 * q), padx=18, pady=10)
    q2 = eo(prog(lt, 2.4, 3.0))
    text(d, (CX, 1130), "SO FAR", F("anton", 120), col(GOLD, 255 * q2), spacing=6)
    q3 = eo(prog(lt, 3.2, 3.8))
    text(d, (CX, 1230), "INVESTIGATION ONGOING", F("black", 44), col(GREY, 255 * q3), spacing=3)
    return {"warp": 1.0}

def v1_ai(d, fx, lt, dur, subs):
    pill(d, CX, 430, "AI SUSPECTED", F("bold", 44), col(WHITE), col(MAG, 230))
    s = eback(prog(lt, 0, .6))
    cx, cy = CX, 760
    r = 150 * s
    d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=30, fill=col(CARD, 245), outline=col(MAG), width=8)
    for k in range(-2, 3):
        for sgn in (-1, 1):
            d.line([(cx + k * 55, cy + sgn * r), (cx + k * 55, cy + sgn * (r + 40))], fill=col(CYAN, 255 * s), width=8)
            d.line([(cx + sgn * r, cy + k * 55), (cx + sgn * (r + 40), cy + k * 55)], fill=col(CYAN, 255 * s), width=8)
    text(d, (cx, cy), "A.I.", F("anton", int(130 * s + 1)), col(WHITE))
    q = eo(prog(lt, .8, 1.3))
    text(d, (CX, 1060), "AI TOOLS USED?", F("anton", 96), col(GOLD, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.5, 2.1))
    pill(d, CX, 1200, "MINISTER'S SUSPICION", F("black", 44), col(WHITE, 255 * q2), col(CYAN, 230 * q2), padx=36, pady=14)
    q3 = eo(prog(lt, 2.4, 3.0))
    pill(d, CX, 1300, "NOT CONFIRMED", F("black", 44), col(WHITE, 255 * q3), col(RED, 235 * q3), padx=36, pady=14)
    return {"warp": 1.0}

def v1_warn(d, fx, lt, dur, subs):
    pill(d, CX, 430, "THE WARNING", F("bold", 44), col(WHITE), col(RED, 230))
    # brick wall
    bw, bh = 130, 64
    br = random.Random(5)
    brk = eo(prog(lt, 2.2, 3.2))
    for row in range(5):
        for c in range(7):
            x = 70 + c * bw + (bw // 2 if row % 2 else 0)
            y = 530 + row * bh
            if x + bw > 1030: continue
            a = eo(prog(lt, .05 * (row * 7 + c) * .2, .05 * (row * 7 + c) * .2 + .4))
            off = brk * (14 + br.randint(0, 40)) * (1 if 2 <= c <= 4 and row >= 1 else 0)
            d.rectangle([x, y + off, x + bw - 6, y + bh - 6 + off], fill=col(GOLD, 200 * a), outline=col(WHITE, 160 * a), width=2)
    text(d, (CX, 975), "BUILT OVER MONTHS", F("black", 52), col(GREY, 255 * eo(prog(lt, 1.0, 1.5))), spacing=4)
    q = eo(prog(lt, 1.7, 2.2))
    pill(d, 330, 1100, "1 ATTACKER", F("anton", 56), col(WHITE, 255 * q), col(RED, 235 * q), padx=36, pady=14)
    pill(d, 720, 1100, "+ A.I. TOOL", F("anton", 56), col(WHITE, 255 * q), col(MAG, 235 * q), padx=36, pady=14)
    q2 = eo(prog(lt, 3.2, 3.8))
    text(d, (CX, 1230), "CAN BREACH IT", F("anton", 100), col(RED, 255 * q2), spacing=4)
    return {"warp": 1.0}

def v1_safe1(d, fx, lt, dur, subs):
    pill(d, CX, 430, "STAY SAFE", F("bold", 44), col(WHITE), col(GREEN, 200))
    p = eo(prog(lt, 0, .5))
    card(d, 110, 540, 970, 860, p, RED)
    text(d, (160, 610), "SMS: NHG notice", F("bold", 44), col(GREY, 255 * p), anchor="lm")
    text(d, (160, 700), "Your data is at risk.", F("bold", 48), col(WHITE, 255 * p), anchor="lm")
    text(d, (160, 785), "Tap to verify now", F("mono", 44), col(RED, 255 * p), anchor="lm")
    cross(d, 890, 700, 46, col(RED, 255 * eo(prog(lt, 1.0, 1.4))), w=16)
    q = eo(prog(lt, 1.4, 1.9))
    pill(d, CX, 980, "FAKE CALLS", F("black", 50), col(WHITE, 255 * q), col(RED, 235 * q), padx=40, pady=16)
    q2 = eo(prog(lt, 1.9, 2.4))
    pill(d, CX, 1090, "FAKE MESSAGES", F("black", 50), col(WHITE, 255 * q2), col(RED, 235 * q2), padx=40, pady=16)
    q3 = eo(prog(lt, 2.4, 2.9))
    text(d, (CX, 1210), "IDENTITY FRAUD RISK", F("black", 44), col(GOLD, 255 * q3), spacing=3)
    return {"warp": 1.0}

def v1_safe2(d, fx, lt, dur, subs):
    pill(d, CX, 430, "VERIFY FIRST", F("bold", 44), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 110, 540, 970, 780, p, CYAN)
    text(d, (160, 610), "OFFICIAL WEBSITE", F("anton", 70), col(WHITE, 255 * p), anchor="lm")
    text(d, (160, 710), "find the contact details there", F("bold", 40), col(GREY, 255 * p), anchor="lm")
    ap = eo(prog(lt, .8, 1.4))
    arrow(d, CX, 810, CX, 810 + 110 * ap, col(GREEN, 255 * ap), w=12, head=34)
    p2 = eo(prog(lt, 1.3, 1.9))
    card(d, 110, 960, 970, 1180, p2, GREEN)
    text(d, (160, 1040), "CONTACT THEM YOURSELF", F("anton", 64), col(WHITE, 255 * p2), anchor="lm")
    text(d, (160, 1120), "not the number in the message", F("bold", 38), col(GREY, 255 * p2), anchor="lm")
    check(d, 890, 1070, 48, col(GREEN, 255 * p2), w=16, p=eo(prog(lt, 2.0, 2.6)))
    return {"warp": 1.0}

def v1_ask(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, MAG, n=4, rmax=460, period=1.4, w=5)
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 760), "?", F("anton", int(420 * s + 1)), col(GOLD))
    q = eo(prog(lt, .5, 1.0))
    text(d, (CX, 1030), "SPOT THE FAKE?", F("anton", 110), col(WHITE, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.0, 1.5))
    pill(d, CX - 190, 1190, "YES", F("black", 60), col(WHITE, 255 * q2), col(GREEN, 220 * q2), padx=50)
    pill(d, CX + 190, 1190, "NOT SURE", F("black", 60), col(WHITE, 255 * q2), col(RED, 230 * q2), padx=40)
    return {"warp": 1.0}

V1S = {"hook": v1_hook, "what": v1_what, "when": v1_when, "how": v1_how, "entry": v1_entry, "data": v1_data,
       "notexp": v1_notexp, "minister": v1_minister, "ai": v1_ai, "warn": v1_warn, "safe1": v1_safe1,
       "safe2": v1_safe2, "ask": v1_ask, "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
