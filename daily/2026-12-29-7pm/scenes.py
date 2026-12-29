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

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  CYBER ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 780, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 700), "CITRIX", F("anton", int(220 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.2 - lt * .3)
    q = eo(prog(lt, .7, 1.1))
    if q > 0: text(d, (CX, 890 + 30 * (1 - q)), "CLOUD", F("anton", 130), col(CYAN, 255 * q), spacing=8)
    g = eo(prog(lt, 1.1, 1.5))
    if g > 0: text(d, (CX, 1060), "HACKED", F("anton", int(120 * g)), col(RED, 255 * g), spacing=6)
    sh = int(16 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_what(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, 150, 450, 930, 1060, p)
    text(d, (CX, 530), "ENDPOINT MANAGEMENT", F("bold", 44), col(GREY, 255 * p), spacing=3)
    text(d, (CX, 610), "CLOUD SERVICE", F("anton", 90), col(WHITE, 255 * p), spacing=4)
    for i in range(3):
        y = 720 + i * 70
        d.rounded_rectangle([260, y - 24, 820, y + 24], radius=10, outline=col(CYAN, 200 * p), width=3)
        d.ellipse([285, y - 8, 301, y + 8], fill=col(RED if i == 1 and int(lt * 4) % 2 else GREEN, 255 * p))
    s = eback(prog(lt, .7, 1.1))
    if s > 0:
        d.rounded_rectangle([230, 940, 850, 1030], radius=14, fill=col(RED, 235 * s))
        text(d, (CX, 985), "INTRUDER  ·  24 DEC", F("anton", int(58 * s)), col(WHITE, 255 * s), spacing=4)
    r = eo(prog(lt, 1.6, 2.0))
    if r > 0: pill(d, CX, 1130, "DISCLOSED MON 28 DEC", F("black", 40), col(WHITE, 255 * r), col(MAG, 230 * r))
    return {"warp": 1.0, "tint": (40, 0, 0)}

def s_disc(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, 170, 470, 910, 1050, p, c=GOLD)
    d.rounded_rectangle([170, 470, 910, 580], radius=24, fill=col(GOLD, 230 * p))
    text(d, (CX, 525), "MONDAY", F("anton", 70), col((10, 13, 24), 255 * p), spacing=8)
    n = eback(prog(lt, .3, .8))
    if n > 0: text(d, (CX, 780), "28", F("anton", int(300 * n)), col(WHITE), spacing=4)
    text(d, (CX, 960), "DECEMBER", F("black", 56), col(CYAN, 255 * p), spacing=8)
    q = eo(prog(lt, .9, 1.3))
    if q > 0: pill(d, CX, 1150, "BREACH DISCLOSED", F("black", 44), col(WHITE, 255 * q), col(MAG, 230 * q))
    return {"warp": .8}

def s_flaw(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .35))
    text(d, (CX, 420), "ENTRY POINT", F("bold", 46), col(GREY, 255 * p), spacing=6)
    card(d, 90, 500, 990, 700, p, c=RED, fill=(30, 10, 14))
    text(d, (CX, 600), "CVE-2026-90436", F("anton", 108), col(WHITE, 255 * p), spacing=3)
    q = eo(prog(lt, .5, .9))
    text(d, (CX, 800), "APACHE AXIS 1.x", F("anton", 90), col(CYAN, 255 * q), spacing=5)
    # open padlock
    lx, ly = CX, 1040
    sh = eo(prog(lt, 1.0, 1.5))
    d.rounded_rectangle([lx - 70, ly - 20, lx + 70, ly + 90], radius=14, fill=col(RED, 255 * sh))
    d.arc([lx - 46, ly - 110 - 30 * sh, lx + 46, ly + 20 - 30 * sh], 180, 360, fill=col(WHITE, 255 * sh), width=14)
    d.line([(lx + 46, ly - 45 - 30 * sh), (lx + 46, ly - 20)], fill=col(WHITE, 255 * sh), width=14)
    return {"warp": 1.0, "tint": (40, 0, 0)}

def s_time(d, fx, lt, dur, subs):
    y0, y1 = 460, 1180
    pl = eo(prog(lt, 0, 1.0))
    d.line([(200, y0), (200, y0 + (y1 - y0) * pl)], fill=col(CYAN), width=8)
    items = [("6 NOV", "FLAW MADE PUBLIC", CYAN, 560), ("18 NOV", "CISA: EXPLOITED", GOLD, 830), ("24 DEC", "CITRIX BREACHED", RED, 1100)]
    for i, (dt, lab, c, y) in enumerate(items):
        st = .3 + i * .9
        q = eo(prog(lt, st, st + .35))
        if q <= 0: continue
        d.ellipse([200 - 26, y - 26, 200 + 26, y + 26], fill=col(c, 255 * q))
        text(d, (330, y - 30), dt, F("anton", 80), col(WHITE, 255 * q), anchor="lm", spacing=3)
        text(d, (330, y + 40), lab, F("bold", 38), col(c, 255 * q), anchor="lm", spacing=2)
    return {"warp": .8}

def s_path(d, fx, lt, dur, subs):
    steps = ["ONE SERVER", "CUSTOMER DATABASES", "BACKUPS", "SERVICE CREDENTIALS"]
    for i, lab in enumerate(steps):
        st = .1 + i * .75
        q = eo(prog(lt, st, st + .35))
        if q <= 0: continue
        y = 520 + i * 200
        c = RED if i == 3 else CYAN
        d.rounded_rectangle([140, y - 60, 940, y + 60], radius=22, fill=(14, 18, 30, int(235 * q)), outline=col(c, 255 * q), width=5)
        text(d, (CX, y), lab, F("anton", 62), col(WHITE, 255 * q), spacing=3)
        if i < 3: arrow(d, CX, y + 70, CX, y + 140, col(RED, 255 * q), w=10, head=26) if eo(prog(lt, st + .35, st + .6)) > 0 else None
    return {"warp": 1.0}

def s_data(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "DATA COPIED", F("anton", 90), col(RED, 255 * q), spacing=6)
    for i, lab in enumerate(["NAMES", "EMAILS", "PHONE NUMBERS", "DEVICE LOCATION HISTORY"]):
        row(d, 590 + i * 150, lab, eo(prog(lt, .3 + i * .6, .6 + i * .6)), right="COPIED")
    return {"warp": .8, "tint": (40, 0, 0)}

def s_keys(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "CREDENTIALS & KEYS", F("bold", 46), col(GREY, 255 * q), spacing=4)
    for i in range(9):
        cx_ = 250 + (i % 3) * 290; cy_ = 540 + (i // 3) * 170
        flip = eo(prog(lt, .4 + i * .12, .7 + i * .12))
        c = mix(CYAN, RED, flip)
        d.rounded_rectangle([cx_ - 100, cy_ - 70, cx_ + 100, cy_ + 70], radius=18, fill=(14, 18, 30, 235), outline=col(c, 255), width=4)
        d.ellipse([cx_ - 60, cy_ - 22, cx_ - 20, cy_ + 18], outline=col(c), width=8)
        d.line([(cx_ - 20, cy_ - 2), (cx_ + 60, cy_ - 2)], fill=col(c), width=8)
        d.line([(cx_ + 40, cy_ - 2), (cx_ + 40, cy_ + 20)], fill=col(c), width=8)
    s = eback(prog(lt, 1.6, 2.1))
    if s > 0: text(d, (CX, 1060), "ALL TREATED AS EXPOSED", F("anton", int(66 * s)), col(RED, 255 * s), spacing=3)
    e = eo(prog(lt, 2.4, 2.8))
    if e > 0: pill(d, CX, 1170, "EVEN ENCRYPTED ONES", F("black", 40), col(WHITE, 255 * e), col(MAG, 230 * e))
    return {"warp": .8, "tint": (30, 0, 0)}

def s_unk(d, fx, lt, dur, subs):
    for i, (lab, x) in enumerate([("CUSTOMERS HIT", 290), ("ATTACKER", 790)]):
        q = eback(prog(lt, .1 + i * .6, .6 + i * .6))
        if q <= 0: continue
        d.rounded_rectangle([x - 215, 520, x + 215, 1000], radius=26, fill=(14, 18, 30, 235), outline=col(GOLD, 255), width=4)
        text(d, (x, 620), lab, F("black", 40), col(GREY), spacing=3)
        text(d, (x, 780), "?", F("anton", int(280 * clamp(q))), col(GOLD))
        text(d, (x, 960), "NOT DISCLOSED" if i == 0 else "UNKNOWN", F("bold", 34), col(WHITE), spacing=2)
    return {"warp": .6}

def s_safe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "IF YOUR COMPANY USES IT", F("bold", 44), col(GOLD, 255 * q), spacing=3)
    for i, lab in enumerate(["ROTATE KEYS", "RENEW CERTIFICATES", "RESET DIRECTORY LOGINS", "CHANGE VPN & WI-FI PASSWORDS"]):
        st = .3 + i * .9
        a = eo(prog(lt, st, st + .3))
        if a <= 0: continue
        y = 580 + i * 160
        d.rounded_rectangle([110, y - 55, 970, y + 55], radius=18, fill=(14, 18, 30, int(235 * a)), outline=col(GREEN, 255 * a), width=4)
        check(d, 190, y, 34 * a, col(GREEN, 255 * a), w=12, p=prog(lt, st + .2, st + .6))
        d.text((250, y), lab, font=F("bold", 38), fill=col(WHITE, 255 * a), anchor="lm")
    return {"warp": .8}

def s_phish(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    card(d, 110, 460, 970, 1060, p, c=RED, fill=(20, 10, 14))
    d.text((150, 520), "FROM:  IT-SUPPORT@????", font=F("mono", 34), fill=col(GREY, 255 * p), anchor="lm")
    d.line([(150, 565), (930, 565)], fill=col(GREY, 120 * p), width=2)
    q = eo(prog(lt, .4, .8))
    text(d, (CX, 660), "HELLO, [YOUR NAME]", F("anton", 70), col(WHITE, 255 * q), spacing=3)
    text(d, (CX, 760), "ACTION NEEDED NOW", F("bold", 44), col(GOLD, 255 * q), spacing=3)
    d.rounded_rectangle([300, 850, 780, 940], radius=16, fill=col(CYAN, 220 * q))
    text(d, (CX, 895), "VERIFY ACCOUNT", F("black", 44), col((10, 13, 24), 255 * q), spacing=3)
    s = eback(prog(lt, 1.0, 1.4))
    if s > 0: pill(d, CX, 1160, "PHISHING ALERT", F("black", int(52 * s)), col(WHITE), col(RED, 240))
    return {"warp": 1.0, "tint": (30, 0, 0)}

def s_ask(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 430), "TIME TO PATCH", F("bold", 48), col(GREY, 255 * q), spacing=5)
    cx_, cy_ = CX, 780
    d.ellipse([cx_ - 230, cy_ - 230, cx_ + 230, cy_ + 230], outline=col(CYAN, 255 * q), width=10)
    for k in range(12):
        a = k * math.tau / 12
        d.line([(cx_ + 200 * math.cos(a), cy_ + 200 * math.sin(a)), (cx_ + 225 * math.cos(a), cy_ + 225 * math.sin(a))], fill=col(CYAN), width=6)
    a = lt * 5 - math.pi / 2
    d.line([(cx_, cy_), (cx_ + 190 * math.cos(a), cy_ + 190 * math.sin(a))], fill=col(RED), width=12)
    d.line([(cx_, cy_), (cx_ + 110 * math.cos(a / 12), cy_ + 110 * math.sin(a / 12))], fill=col(WHITE), width=14)
    d.ellipse([cx_ - 16, cy_ - 16, cx_ + 16, cy_ + 16], fill=col(WHITE))
    r = eo(prog(lt, .5, .9))
    if r > 0: text(d, (CX, 1130), "HOW FAST DO YOU PATCH?", F("anton", 64), col(GOLD, 255 * r), spacing=3)
    return {"warp": 1.0}

V1S = {"hook": s_hook, "what": s_what, "disc": s_disc, "flaw": s_flaw, "time": s_time, "path": s_path, "data": s_data,
       "keys": s_keys, "unk": s_unk, "safe": s_safe, "phish": s_phish, "ask": s_ask,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
