import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"

def card(d, x0, y0, x1, y1, p, outline=CYAN, fill=(14, 18, 32)):
    d.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=fill + (int(240 * p),), outline=col(outline, 255 * p), width=4)

def factory(d, cx, cy, s, c, lt, smoke=True):
    # simple factory silhouette
    x0 = cx - 260 * s; base = cy + 120 * s
    d.rectangle([x0, base - 170 * s, x0 + 520 * s, base], fill=col(c, 60), outline=col(c), width=5)
    for i in range(3):
        bx = x0 + 40 * s + i * 170 * s
        d.polygon([(bx, base - 170 * s), (bx + 80 * s, base - 260 * s), (bx + 80 * s, base - 170 * s)], fill=col(c, 90), outline=col(c))
    for i in range(4):
        wx = x0 + 50 * s + i * 120 * s
        d.rectangle([wx, base - 110 * s, wx + 70 * s, base - 50 * s], outline=col(c), width=3)
    d.rectangle([x0 + 440 * s, base - 330 * s, x0 + 490 * s, base - 170 * s], fill=col(c, 90), outline=col(c), width=4)
    if smoke:
        for i in range(5):
            p = ((lt * .5 + i / 5) % 1)
            r = (18 + 40 * p) * s
            d.ellipse([x0 + 465 * s - r + 25 * p * s, base - 340 * s - 200 * p * s - r, x0 + 465 * s + r + 25 * p * s, base - 340 * s - 200 * p * s + r], fill=col(GREY, 140 * (1 - p)))

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  CYBER ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 800, lt, RED, n=4, rmax=520, period=1.2, w=5)
    factory(d, CX, 800, 1.0, WHITE, lt, smoke=False)
    s = eback(prog(lt, .15, .5))
    glitch_text(d, (CX, 1100), "HACKED", F("anton", int(230 * (.6 + .4 * s))), col(RED), lt, amt=1.4 - lt * .3)
    sh = int(14 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (60, 0, 0)}

def s_news(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    text(d, (CX, 430), "PHOENIX CONTACT", F("anton", int(120 * p)), col(WHITE), spacing=4)
    text(d, (CX, 540), "INDUSTRIAL AUTOMATION", F("black", 46), col(CYAN, 255 * p), spacing=6)
    factory(d, CX, 800, .8, CYAN, lt, smoke=False)
    q = eo(prog(lt, 1.6, 2.2))
    if q > 0:
        y = 1060 + 40 * (1 - q)
        card(d, 140, y, 940, y + 170, q, RED, (30, 8, 12))
        text(d, (CX, y + 60), "CYBERATTACK ANNOUNCED", F("black", 52), col(RED, 255 * q))
        text(d, (CX, y + 120), "MONDAY  28 DEC", F("anton", 54), col(WHITE, 255 * q), spacing=4)
    return {"warp": 1.2}

def s_stolen(d, fx, lt, dur, subs):
    text(d, (CX, 420), "DATA STOLEN", F("anton", int(170 * eback(prog(lt, 0, .35)))), col(RED), spacing=4)
    # folder moving out to hacker
    p = eio(prog(lt, .4, 1.8))
    card(d, 110, 640, 460, 1000, 1, CYAN)
    for i in range(4):
        d.rectangle([160, 700 + i * 70, 410, 740 + i * 70], outline=col(CYAN, 180), width=3)
    text(d, (285, 1060), "COMPANY", F("black", 40), col(CYAN))
    card(d, 620, 640, 970, 1000, 1, RED, (30, 8, 12))
    d.ellipse([745, 690, 845, 790], outline=col(RED), width=6)
    d.polygon([(700, 960), (795, 810), (890, 960)], outline=col(RED), width=6)
    text(d, (795, 1060), "ATTACKER", F("black", 40), col(RED))
    for i in range(4):
        q = (p * 1.4 - i * .2)
        if 0 < q < 1:
            x = lerp(470, 610, q)
            d.rectangle([x - 22, 790 + i * 40 - 14, x + 22, 790 + i * 40 + 14], fill=col(GOLD))
    arrow(d, 470, 1160, 610, 1160, col(RED), w=12, head=34)
    return {"warp": 1.0, "tint": (50, 0, 0)}

def s_unknown(d, fx, lt, dur, subs):
    text(d, (CX, 420), "WHAT WAS TAKEN?", F("anton", int(130 * eback(prog(lt, 0, .35)))), col(WHITE), spacing=3)
    q = eo(prog(lt, .3, .8))
    card(d, 150, 560, 930, 1180, q, GOLD)
    r = random.Random(int(lt * 8))
    for i in range(6):
        y = 640 + i * 85
        d.rounded_rectangle([210, y, 210 + 520 * (0.5 + .5 * ((i * 37) % 10) / 10), y + 36], radius=10, fill=col(GREY, 90 * q))
    text(d, (CX, 850), "?", F("anton", int(420 + 20 * math.sin(lt * 5))), col(GOLD, 230 * q))
    pill(d, CX, 1230, "STILL BEING ASSESSED", F("black", 46), col(DARK), col(GOLD, 255 * eo(prog(lt, .9, 1.3))))
    return {"warp": .8}

def s_ransom(d, fx, lt, dur, subs):
    text(d, (CX, 410), "RANSOMWARE", F("anton", int(150 * eback(prog(lt, 0, .35)))), col(RED), spacing=4)
    text(d, (CX, 530), "PREPARATION SIGNS", F("black", 52), col(WHITE, 255 * eo(prog(lt, .3, .7))), spacing=6)
    # lock with timeline
    q = eo(prog(lt, .6, 1.2))
    cy = 860
    d.rounded_rectangle([CX - 170, cy - 40, CX + 170, cy + 200], radius=30, fill=col(RED, 90 * q), outline=col(RED, 255 * q), width=8)
    d.arc([CX - 110, cy - 190, CX + 110, cy + 20], 180, 360, fill=col(RED, 255 * q), width=24)
    d.ellipse([CX - 28, cy + 50, CX + 28, cy + 106], fill=col(WHITE, 255 * q))
    d.rectangle([CX - 10, cy + 90, CX + 10, cy + 150], fill=col(WHITE, 255 * q))
    # steps
    labs = ["BREAK IN", "STEAL", "ENCRYPT?"]
    for i, l in enumerate(labs):
        pi = eo(prog(lt, 1.4 + i * .5, 1.8 + i * .5))
        x = 220 + i * 320
        pill(d, x, 1210, l, F("black", 38), col(WHITE, 255 * pi), col(MAG if i < 2 else (80, 80, 100), 230 * pi))
    return {"warp": 1.4, "tint": (70, 0, 0)}

def s_offline(d, fx, lt, dur, subs):
    text(d, (CX, 410), "SYSTEMS OFFLINE", F("anton", int(140 * eback(prog(lt, 0, .35)))), col(ORANGE), spacing=3)
    for i in range(3):
        for j in range(3):
            x = 215 + j * 325; y = 600 + i * 210
            idx = i * 3 + j
            off = lt > .5 + idx * .22
            c = (90, 95, 115) if off else GREEN
            d.rounded_rectangle([x - 120, y - 70, x + 120, y + 70], radius=18, fill=col(c, 50), outline=col(c), width=4)
            d.ellipse([x - 90, y - 16, x - 62, y + 12], fill=col(c if not off else RED))
            d.rectangle([x - 40, y - 12, x + 90, y + 8], fill=col(c, 160))
            if off:
                cross(d, x + 70, y + 40, 12, col(RED), w=6)
    text(d, (CX, 1300), "CONTAINING THE INTRUSION", F("bold", 40), col(GREY, 255 * eo(prog(lt, 1.5, 2))), spacing=4)
    return {"warp": .8}

def s_nodata(d, fx, lt, dur, subs):
    text(d, (CX, 420), "CRITICAL DATA", F("anton", int(130 * eback(prog(lt, 0, .35)))), col(WHITE), spacing=3)
    # shield
    q = eo(prog(lt, .3, .9)); cx, cy = CX, 800
    pts = [(cx - 190, cy - 200), (cx, cy - 270), (cx + 190, cy - 200), (cx + 190, cy + 40), (cx, cy + 270), (cx - 190, cy + 40)]
    d.polygon(pts, fill=col(GREEN, 40 * q), outline=col(GREEN, 255 * q))
    d.line(pts + [pts[0]], fill=col(GREEN, 255 * q), width=8)
    check(d, cx, cy, 90, col(GREEN), w=22, p=prog(lt, .9, 1.5))
    pill(d, CX, 1180, "NO EVIDENCE OF THEFT  ·  FOR NOW", F("black", 40), col(DARK), col(GREEN, 255 * eo(prog(lt, 1.6, 2.1))))
    return {"warp": .9}

def s_products(d, fx, lt, dur, subs):
    text(d, (CX, 420), "INDUSTRIAL PRODUCTS", F("anton", int(110 * eback(prog(lt, 0, .35)))), col(WHITE), spacing=3)
    labs = ["CONTROL DEVICES", "AUTOMATION GEAR"]
    for i, l in enumerate(labs):
        p = eo(prog(lt, .4 + i * .6, .9 + i * .6)); y = 640 + i * 250
        card(d, 130, y, 950, y + 190, p, CYAN)
        d.ellipse([180, y + 55, 260, y + 135], outline=col(CYAN, 255 * p), width=6)
        d.line([(220, y + 95), (220, y + 60)], fill=col(CYAN, 255 * p), width=6)
        d.text((310, y + 95), l, font=F("black", 52), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((910, y + 95), "?", font=F("anton", 110), fill=col(GOLD, 255 * p), anchor="rm")
    pill(d, CX, 1210, "COMPROMISE NOT CONFIRMED", F("black", 40), col(DARK), col(GOLD, 255 * eo(prog(lt, 1.9, 2.4))))
    return {"warp": .8}

def s_disrupt(d, fx, lt, dur, subs):
    text(d, (CX, 420), "DISRUPTIONS", F("anton", int(150 * eback(prog(lt, 0, .35)))), col(ORANGE), spacing=4)
    days = ["MON", "TUE", "WED", "THU", "FRI"]
    for i, dd in enumerate(days):
        x = 140 + i * 200; p = eo(prog(lt, .4 + i * .25, .8 + i * .25))
        d.rounded_rectangle([x - 80, 700, x + 80, 1000], radius=22, fill=col(ORANGE, 70 * p), outline=col(ORANGE, 255 * p), width=5)
        d.text((x, 760), dd, font=F("black", 44), fill=col(WHITE, 255 * p), anchor="mm")
        d.text((x, 880), "!" , font=F("anton", 140), fill=col(ORANGE, 255 * p), anchor="mm")
    text(d, (CX, 1130), "EXPECTED THROUGH END OF WEEK", F("black", 42), col(WHITE, 255 * eo(prog(lt, 1.8, 2.3))), spacing=2)
    return {"warp": 1.0}

def s_nogroup(d, fx, lt, dur, subs):
    text(d, (CX, 420), "WHO DID IT?", F("anton", int(160 * eback(prog(lt, 0, .35)))), col(WHITE), spacing=4)
    q = eo(prog(lt, .3, .9)); cx, cy = CX, 800
    d.ellipse([cx - 110, cy - 220, cx + 110, cy], fill=col(GREY, 60 * q), outline=col(GREY, 255 * q), width=6)
    d.polygon([(cx - 230, cy + 220), (cx - 180, cy + 60), (cx + 180, cy + 60), (cx + 230, cy + 220)], fill=col(GREY, 60 * q), outline=col(GREY, 255 * q))
    text(d, (cx, cy - 110), "?", F("anton", 220), col(GOLD, 255 * q))
    for i, l in enumerate(["NO GROUP HAS CLAIMED IT", "ENTRY METHOD UNCLEAR"]):
        p = eo(prog(lt, 1.2 + i * .9, 1.7 + i * .9))
        pill(d, CX, 1130 + i * 100, l, F("black", 42), col(WHITE, 255 * p), col(MAG, 220 * p))
    return {"warp": .8}

def s_ripple(d, fx, lt, dur, subs):
    text(d, (CX, 410), "SUPPLY CHAIN RISK", F("anton", int(120 * eback(prog(lt, 0, .35)))), col(WHITE), spacing=3)
    cx, cy = CX, 860
    for ring, n in ((1, 6), (2, 10)):
        R = 160 * ring
        for i in range(n):
            a = i / n * math.tau + ring
            x, y = cx + R * math.cos(a), cy + R * .8 * math.sin(a)
            hit = lt > .6 + ring * .7
            d.line([(cx, cy), (x, y)], fill=col(RED if hit else GREY, 90), width=2)
            d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=col(RED if hit else CYAN, 200), outline=col(WHITE, 120), width=2)
    rings(d, cx, cy, lt, RED, n=3, rmax=480, period=1.4, w=5)
    d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=col(RED), outline=col(WHITE), width=5)
    text(d, (cx, cy), "SUPPLIER", F("black", 24), col(WHITE))
    text(d, (CX, 1260), "ONE BREACH · MANY CUSTOMERS", F("black", 44), col(GOLD, 255 * eo(prog(lt, 1.8, 2.3))), spacing=2)
    return {"warp": 1.2}

def s_tip1(d, fx, lt, dur, subs):
    pill(d, CX, 420, "  STAY SAFE  ", F("black", 56), col(DARK), col(GREEN))
    p = eo(prog(lt, .3, .8))
    card(d, 130, 560, 950, 900, p, CYAN)
    text(d, (CX, 640), "SUPPLIER INVOICE", F("black", 48), col(WHITE, 255 * p))
    d.text((190, 750), "Bank a/c:", font=F("bold", 44), fill=col(GREY, 255 * p), anchor="lm")
    chg = lt > 1.4
    d.text((520, 750), "NEW DETAILS" if chg else "same as before", font=F("black", 44), fill=col(RED if chg else WHITE, 255 * p), anchor="lm")
    if chg:
        d.text((CX, 840), "CHANGED!", font=F("anton", 60), fill=col(RED), anchor="mm")
    q = eo(prog(lt, 2.2, 2.8))
    d.ellipse([CX - 90, 1000, CX + 90, 1180], fill=col(GREEN, 60 * q), outline=col(GREEN, 255 * q), width=7)
    d.rounded_rectangle([CX - 40, 1050, CX + 40, 1135], radius=14, outline=col(GREEN, 255 * q), width=6)
    text(d, (CX, 1260), "VERIFY BY PHONE FIRST", F("black", 46), col(GREEN, 255 * q), spacing=2)
    return {"warp": .8}

def s_tip2(d, fx, lt, dur, subs):
    pill(d, CX, 420, "  WATCH OUT  ", F("black", 56), col(DARK), col(GOLD))
    p = eo(prog(lt, .3, .8))
    card(d, 130, 560, 950, 1060, p, MAG)
    text(d, (CX, 640), "NEW MESSAGE", F("black", 40), col(GREY, 255 * p), spacing=6)
    text(d, (CX, 740), "Phoenix Contact incident:", F("bold", 46), col(WHITE, 255 * p))
    text(d, (CX, 820), "click here to verify", F("bold", 46), col(WHITE, 255 * p))
    q = eo(prog(lt, 1.0, 1.5))
    d.rounded_rectangle([300, 900, 780, 1000], radius=24, fill=col(MAG, 230 * q))
    text(d, (CX, 950), "OPEN LINK", F("black", 44), col(WHITE, 255 * q))
    if lt > 1.5:
        a = .5 + .5 * math.sin(lt * 10)
        cross(d, 860, 600, 42, col(RED, 150 + 100 * a), w=14)
        text(d, (CX, 1200), "PHISHING?", F("anton", 110), col(RED, 255), spacing=4)
    return {"warp": 1.0}

def s_ask(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .4))
    text(d, (CX, 560), "IS YOUR", F("anton", int(150 * q)), col(WHITE), spacing=4)
    text(d, (CX, 740), "SUPPLY CHAIN", F("anton", int(170 * q)), col(CYAN), spacing=4)
    text(d, (CX, 930), "READY?", F("anton", int(190 * q)), col(GOLD), spacing=4)
    rings(d, CX, 760, lt, CYAN, n=3, rmax=500, period=1.6, w=4)
    return {"warp": 1.6}

V1S = {"hook": s_hook, "news": s_news, "stolen": s_stolen, "unknown": s_unknown, "ransom": s_ransom,
       "offline": s_offline, "nodata": s_nodata, "products": s_products, "disrupt": s_disrupt,
       "nogroup": s_nogroup, "ripple": s_ripple, "tip1": s_tip1, "tip2": s_tip2, "ask": s_ask,
       "sign": lambda *a: sc_sign(*a, SERIES)}
V2S = {}
