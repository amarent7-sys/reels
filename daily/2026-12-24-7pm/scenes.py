import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
CARD = (14, 18, 32)

def card(d, x0, y0, x1, y1, p, c=CYAN, w=5, r=26):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=(CARD[0], CARD[1], CARD[2], int(245 * p)), outline=col(c, 255 * p), width=w)

def envelope(d, cx, cy, w, h, p, c):
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    card(d, x0, y0, x1, y1, p, c, 8, 18)
    d.line([(x0 + 8, y0 + 8), (cx, cy + h * .08), (x1 - 8, y0 + 8)], fill=col(c, 255 * p), width=8, joint="curve")

def v1_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREACH CLAIM  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 720, lt, RED, n=4, rmax=500, period=1.2, w=5)
    envelope(d, CX, 720, 480, 290, eback(prog(lt, 0, .4)), RED)
    s = eback(prog(lt, .2, .6))
    glitch_text(d, (CX, 1030), "USPS", F("anton", int(230 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, 1.0, 1.5))
    text(d, (CX, 1215), "HACKERS CLAIM", F("anton", 90), col(GOLD, 255 * q), spacing=6)
    sh = int(16 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def v1_claim(d, fx, lt, dur, subs):
    pill(d, CX, 430, "THE CLAIM", F("bold", 44), col(WHITE), col(MAG, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 130, 520, 950, 1020, p, MAG)
    d.rectangle([130, 520, 950, 590], fill=col(MAG, 235 * p))
    text(d, (170, 556), "> the_cabal.leak", F("mono", 40), col(WHITE, 255 * p), anchor="lm")
    lines = ["extortion group", "posted claim", "target: USPS"]
    for i, s in enumerate(lines):
        n = int(len(s) * clamp(prog(lt, .5 + i * .7, 1.1 + i * .7)) + .5)
        text(d, (170, 680 + i * 90), "$ " + s[:n] + ("_" if int(lt * 3) % 2 == 0 and n < len(s) else ""), F("mono", 46), col(CYAN, 255 * p), anchor="lm")
    q = eback(prog(lt, 2.4, 2.9))
    pill(d, CX, 1160, "DEC 19", F("anton", 120), col(WHITE), col(RED, 255 * q), padx=70, pady=22)
    return {"warp": 1.0}

def v1_contain(d, fx, lt, dur, subs):
    pill(d, CX, 430, "USPS RESPONSE", F("bold", 44), col(WHITE), col(CYAN, 230))
    p1 = eo(prog(lt, 0, .5))
    card(d, 130, 540, 950, 760, p1, GOLD)
    text(d, (CX, 650), "SUSPICIOUS ACTIVITY", F("anton", 78), col(GOLD, 255 * p1))
    ap = eo(prog(lt, .8, 1.4))
    arrow(d, CX, 790, CX, 790 + 120 * ap, col(CYAN, 255 * ap), w=12, head=34)
    p2 = eo(prog(lt, 1.4, 2.0))
    card(d, 130, 960, 950, 1180, p2, GREEN)
    text(d, (CX + 70, 1070), "CONTAINED", F("anton", 100), col(GREEN, 255 * p2))
    check(d, 255, 1070, 52, col(GREEN, 255 * p2), w=16, p=eo(prog(lt, 1.8, 2.4)))
    return {"warp": 1.0}

def v1_data(d, fx, lt, dur, subs):
    pill(d, CX, 430, "CLAIMED DATA", F("bold", 44), col(WHITE), col(MAG, 230))
    rows = ["EMPLOYEE DIRECTORY", "POSTAGE RECORDS", "CUSTOMER ADDRESSES"]
    for i, s in enumerate(rows):
        a = .3 + i * .9
        p = eo(prog(lt, a, a + .5))
        x = 130 + (1 - p) * 700
        card(d, x, 540 + i * 210, x + 820, 710 + i * 210, p, MAG if i != 1 else CYAN)
        text(d, (x + 50, 625 + i * 210), s, F("anton", 62), col(WHITE, 255 * p), anchor="lm")
        pill(d, x + 700, 625 + i * 210 + 0, "CLAIM", F("bold", 28), col(WHITE, 255 * p), col(RED, 230 * p), padx=16, pady=8)
    return {"warp": 1.0}

def v1_pw(d, fx, lt, dur, subs):
    pill(d, CX, 430, "PLAIN TEXT PASSWORDS", F("bold", 44), col(WHITE), col(RED, 230))
    n = int(5700 * eo(prog(lt, .1, 1.8)))
    text(d, (CX, 700), f"{n:,}", F("anton", 300), col(RED))
    text(d, (CX, 880), "PASSWORDS (CLAIMED)", F("black", 56), col(WHITE, 255 * eo(prog(lt, .6, 1.0))), spacing=3)
    q = eo(prog(lt, 1.4, 1.9))
    card(d, 190, 990, 890, 1130, q, GOLD)
    text(d, (230, 1060), "pass: ", F("mono", 54), col(GREY, 255 * q), anchor="lm")
    text(d, (410, 1060), "readable.as.is", F("mono", 54), col(GOLD, 255 * q), anchor="lm")
    return {"warp": 1.0}

def v1_unver(d, fx, lt, dur, subs):
    pill(d, CX, 430, "REALITY CHECK", F("bold", 44), col(WHITE), col(CYAN, 230))
    q = eback(prog(lt, 0, .6))
    text(d, (CX, 700), "?", F("anton", int(420 * q + 1)), col(GOLD, 255 * q))
    p = eo(prog(lt, .6, 1.1))
    card(d, 120, 930, 960, 1120, p, RED, 8)
    text(d, (CX, 1025), "UNVERIFIED", F("anton", 140), col(RED, 255 * p), spacing=6)
    text(d, (CX, 1200), "CLAIM  \u2260  PROOF", F("black", 58), col(WHITE, 255 * eo(prog(lt, 1.2, 1.7))), spacing=4)
    return {"warp": 1.0}

def v1_usps(d, fx, lt, dur, subs):
    pill(d, CX, 430, "USPS STATEMENT", F("bold", 44), col(WHITE), col(GREEN, 200))
    items = [("WIDESPREAD ATTACK", "NO SIGN YET", GOLD), ("SYSTEMS", "OPERATIONAL", GREEN)]
    for i, (a, b, c) in enumerate(items):
        t0 = .2 + i * 1.2
        p = eo(prog(lt, t0, t0 + .5))
        y = 560 + i * 330
        card(d, 110, y, 970, y + 270, p, c, 6)
        text(d, (CX, y + 80), a, F("bold", 52), col(GREY, 255 * p))
        text(d, (CX, y + 175), b, F("anton", 120), col(c, 255 * p), spacing=4)
        blink = 1 if int(lt * 3) % 2 == 0 else .4
        d.ellipse([150, y + 25, 180, y + 55], fill=col(c, 255 * p * blink))
    return {"warp": 1.0}

def v1_unknown(d, fx, lt, dur, subs):
    pill(d, CX, 430, "OPEN QUESTION", F("bold", 44), col(WHITE), col(MAG, 230))
    p = eo(prog(lt, 0, .6))
    cx, cy = CX - 40, 750
    r = 150
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col(CYAN, 255 * p), width=22)
    d.line([(cx + r * .72, cy + r * .72), (cx + r * 1.5, cy + r * 1.5)], fill=col(CYAN, 255 * p), width=30)
    text(d, (cx, cy), "?", F("anton", 220), col(GOLD, 255 * p))
    q = eo(prog(lt, .7, 1.2))
    text(d, (CX, 1060), "DATA STOLEN?", F("anton", 130), col(WHITE, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.1, 1.6))
    pill(d, CX, 1200, "NOT CONFIRMED", F("black", 56), col(WHITE, 255 * q2), col(RED, 235 * q2), padx=44, pady=18)
    return {"warp": 1.0}

def v1_why(d, fx, lt, dur, subs):
    pill(d, CX, 430, "WHY IT MATTERS", F("bold", 44), col(WHITE), col(RED, 230))
    p1 = eo(prog(lt, 0, .5))
    card(d, 120, 560, 960, 790, p1, RED)
    text(d, (160, 620), "PLAIN TEXT", F("bold", 40), col(RED, 255 * p1), anchor="lm")
    text(d, (160, 710), "mypassword123", F("mono", 70), col(WHITE, 255 * p1), anchor="lm")
    cross(d, 880, 675, 38, col(RED, 255 * eo(prog(lt, .8, 1.2))), w=16)
    p2 = eo(prog(lt, 1.2, 1.7))
    card(d, 120, 850, 960, 1080, p2, GREEN)
    text(d, (160, 910), "HASHED", F("bold", 40), col(GREEN, 255 * p2), anchor="lm")
    text(d, (160, 1000), "9f8e#Qx2$7aLp0", F("mono", 70), col(WHITE, 255 * p2), anchor="lm")
    check(d, 880, 965, 40, col(GREEN, 255 * p2), w=16, p=eo(prog(lt, 1.9, 2.4)))
    q = eo(prog(lt, 2.4, 2.9))
    text(d, (CX, 1190), "NO CRACKING NEEDED", F("black", 56), col(GOLD, 255 * q), spacing=3)
    return {"warp": 1.0}

def v1_cabal(d, fx, lt, dur, subs):
    pill(d, CX, 430, "SAME GROUP, MORE CLAIMS", F("bold", 44), col(WHITE), col(MAG, 230))
    cx, cy = CX, 820
    p0 = eback(prog(lt, 0, .5))
    nodes = [("DOORDASH", 200, 600), ("NESTLE", 880, 600), ("USPS", CX, 1130)]
    for i, (n, x, y) in enumerate(nodes):
        e = eo(prog(lt, .5 + i * .5, 1.0 + i * .5))
        d.line([(cx, cy), (cx + (x - cx) * e, cy + (y - cy) * e)], fill=col(RED, 200 * e), width=6)
        if e > .8:
            card(d, x - 150, y - 55, x + 150, y + 55, e, GOLD, 5, 22)
            text(d, (x, y), n, F("anton", 60), col(WHITE, 255 * e))
    r = 130 * p0
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col(CARD, 245), outline=col(MAG), width=8)
    text(d, (cx, cy), "THE CABAL", F("anton", int(52 * p0 + 1)), col(WHITE))
    text(d, (CX, 1260), "ALL CLAIMS", F("black", 46), col(GREY, 255 * eo(prog(lt, 2.2, 2.7))), spacing=4)
    return {"warp": 1.0}

def v1_safe1(d, fx, lt, dur, subs):
    pill(d, CX, 430, "STAY SAFE", F("bold", 44), col(WHITE), col(GREEN, 200))
    items = ["UNIQUE PASSWORD", "TWO-FACTOR LOGIN"]
    for i, s in enumerate(items):
        t0 = .2 + i * 1.3
        p = eo(prog(lt, t0, t0 + .5))
        y = 560 + i * 300
        card(d, 110, y, 970, y + 240, p, GREEN, 6)
        text(d, (180, y + 120), s, F("anton", 78), col(WHITE, 255 * p), anchor="lm")
        check(d, 880, y + 120, 48, col(GREEN, 255 * p), w=16, p=eo(prog(lt, t0 + .4, t0 + .9)))
    q = eo(prog(lt, 2.6, 3.1))
    text(d, (CX, 1220), "EVERY ACCOUNT", F("black", 56), col(GOLD, 255 * q), spacing=4)
    return {"warp": 1.0}

def v1_safe2(d, fx, lt, dur, subs):
    pill(d, CX, 430, "PARCEL TIP", F("bold", 44), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 110, 540, 970, 800, p, RED)
    text(d, (160, 610), "SMS: Parcel held!", F("bold", 44), col(GREY, 255 * p), anchor="lm")
    text(d, (160, 700), "http://track-now.link", F("mono", 48), col(RED, 255 * p), anchor="lm")
    cross(d, 880, 700, 50, col(RED, 255 * eo(prog(lt, 1.0, 1.4))), w=18)
    p2 = eo(prog(lt, 1.6, 2.1))
    card(d, 110, 900, 970, 1160, p2, GREEN)
    text(d, (160, 970), "OFFICIAL SITE", F("anton", 76), col(WHITE, 255 * p2), anchor="lm")
    text(d, (160, 1080), "type the address yourself", F("bold", 40), col(GREY, 255 * p2), anchor="lm")
    check(d, 880, 1030, 50, col(GREEN, 255 * p2), w=18, p=eo(prog(lt, 2.2, 2.8)))
    return {"warp": 1.0}

def v1_ask(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, MAG, n=4, rmax=460, period=1.4, w=5)
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 760), "?", F("anton", int(420 * s + 1)), col(GOLD))
    q = eo(prog(lt, .5, 1.0))
    text(d, (CX, 1030), "REUSE PASSWORDS?", F("anton", 100), col(WHITE, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.1, 1.6))
    pill(d, CX - 190, 1190, "YES", F("black", 60), col(WHITE, 255 * q2), col(RED, 230 * q2), padx=50)
    pill(d, CX + 190, 1190, "NO", F("black", 60), col(WHITE, 255 * q2), col(GREEN, 220 * q2), padx=60)
    return {"warp": 1.0}

V1S = {"hook": v1_hook, "claim": v1_claim, "contain": v1_contain, "data": v1_data, "pw": v1_pw, "unver": v1_unver,
       "usps": v1_usps, "unknown": v1_unknown, "why": v1_why, "cabal": v1_cabal, "safe1": v1_safe1, "safe2": v1_safe2,
       "ask": v1_ask, "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
