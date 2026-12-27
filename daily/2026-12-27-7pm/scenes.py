import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
CARD = (14, 18, 32)

def card(d, x0, y0, x1, y1, p, c=CYAN, w=5, r=26):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=(CARD[0], CARD[1], CARD[2], int(245 * p)), outline=col(c, 255 * p), width=w)

def head(d, cx, cy, r, c, p=1.0, scan=None):
    """generic abstract head (no real likeness)"""
    d.ellipse([cx - r, cy - r * 1.15, cx + r, cy + r * 1.15], outline=col(c, 255 * p), width=8, fill=(CARD[0], CARD[1], CARD[2], int(230 * p)))
    d.pieslice([cx - r * 1.5, cy + r * .9, cx + r * 1.5, cy + r * 3.2], 180, 360, outline=col(c, 255 * p), width=8)
    for dx in (-.35, .35):
        d.ellipse([cx + dx * r - 12, cy - r * .2 - 12, cx + dx * r + 12, cy - r * .2 + 12], fill=col(c, 255 * p))
    d.line([(cx - r * .35, cy + r * .45), (cx + r * .35, cy + r * .45)], fill=col(c, 255 * p), width=7)
    if scan is not None:
        y = cy - r * 1.15 + (r * 2.3) * scan
        d.line([(cx - r * 1.2, y), (cx + r * 1.2, y)], fill=col(GREEN, 255 * p), width=6)

def phone(d, x0, y0, x1, y1, p, c=CYAN):
    card(d, x0, y0, x1, y1, p, c, 7, 48)
    d.rounded_rectangle([(x0 + x1) / 2 - 60, y0 + 18, (x0 + x1) / 2 + 60, y0 + 34], radius=8, fill=col(c, 200 * p))

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  DEEPFAKE ALERT  ", F("black", 46), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=500, period=1.2, w=5)
    p = eback(prog(lt, 0, .5))
    head(d, CX, 690, 125 * p + 1, CYAN, p, scan=(lt * .9) % 1)
    s = eback(prog(lt, .2, .6))
    glitch_text(d, (CX, 1060), "FAKE F.B.I.", F("anton", int(210 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, 1.0, 1.5))
    text(d, (CX, 1215), "MADE WITH A.I.", F("anton", 90), col(GOLD, 255 * q), spacing=6)
    sh = int(14 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_raid(d, fx, lt, dur, subs):
    pill(d, CX, 430, "N.B.I. RAID", F("bold", 44), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 120, 520, 520, 900, p, GOLD)
    d.rectangle([120, 520, 520, 610], fill=col(RED, 235 * p))
    text(d, (320, 565), "DECEMBER", F("anton", 56), col(WHITE, 255 * p), spacing=4)
    s = eback(prog(lt, .3, .8))
    text(d, (320, 760), "22", F("anton", int(240 * s + 1)), col(WHITE, 255 * p))
    # building
    bp = eo(prog(lt, .6, 1.2))
    d.rectangle([600, 700 + 200 * (1 - bp), 960, 900], fill=(CARD[0], CARD[1], CARD[2], 245), outline=col(MAG, 255 * bp), width=6)
    for r_ in range(3):
        for c_ in range(3):
            lit = int(lt * 5 + r_ + c_) % 2 == 0
            d.rectangle([635 + c_ * 105, 740 + r_ * 55, 705 + c_ * 105, 770 + r_ * 55], fill=col(RED if lit else GREY, 220 * bp))
    text(d, (780, 650), "SCAM HUB", F("anton", 58), col(MAG, 255 * bp), spacing=3)
    q = eo(prog(lt, 1.8, 2.3))
    text(d, (CX, 1020), "ANGELES CITY, PAMPANGA", F("anton", 62), col(WHITE, 255 * q), spacing=3)
    text(d, (CX, 1100), "PHILIPPINES", F("black", 46), col(GOLD, 255 * q), spacing=8)
    q2 = eo(prog(lt, 4.2, 4.8))
    pill(d, CX, 1230, "ALLEGED A.I. DEEPFAKE POSING", F("black", 38), col(WHITE, 255 * q2), col(RED, 230 * q2), padx=30, pady=12)
    return {"warp": 1.0}

def s_set(d, fx, lt, dur, subs):
    pill(d, CX, 430, "THE FAKE OFFICE", F("bold", 44), col(WHITE), col(MAG, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 90, 520, 990, 1080, p, CYAN)
    # flag (generic stripes + canton)
    fp = eo(prog(lt, .4, .9))
    fx0, fy0 = 150, 580
    for i in range(7):
        d.rectangle([fx0, fy0 + i * 22, fx0 + 260 * fp, fy0 + i * 22 + 22], fill=col(RED if i % 2 == 0 else WHITE, 235 * fp))
    d.rectangle([fx0, fy0, fx0 + 110 * fp, fy0 + 88], fill=col((40, 60, 160), 255 * fp))
    text(d, (fx0 + 130, 790), "U.S. FLAGS", F("black", 34), col(WHITE, 255 * fp))
    # badge
    bp = eback(prog(lt, 1.2, 1.7))
    cx_, cy_ = 620, 650
    pts = [(cx_ + 90 * bp * math.cos(math.pi * 2 * k / 10 - math.pi / 2) * (1 if k % 2 == 0 else .5),
            cy_ + 90 * bp * math.sin(math.pi * 2 * k / 10 - math.pi / 2) * (1 if k % 2 == 0 else .5)) for k in range(10)]
    d.polygon(pts, fill=col(GOLD, 240 * bp))
    text(d, (cx_, 790), "FAKE BADGES", F("black", 34), col(WHITE, 255 * bp))
    # photo frames
    for i in range(3):
        t0 = 2.2 + i * .5
        q = eo(prog(lt, t0, t0 + .4))
        x = 190 + i * 250
        d.rectangle([x, 850, x + 190, 1010], outline=col(GREY, 255 * q), width=6, fill=(30, 36, 60, int(240 * q)))
        d.ellipse([x + 65, 880, x + 125, 940], outline=col(GREY, 255 * q), width=5)
        d.arc([x + 35, 950, x + 155, 1060], 180, 360, fill=col(GREY, 255 * q), width=5)
    q3 = eo(prog(lt, 3.6, 4.1))
    text(d, (CX, 1160), "PHOTOS OF SUPPOSED OFFICIALS", F("black", 38), col(GOLD, 255 * q3), spacing=2)
    st = eback(prog(lt, 4.5, 5.0))
    if st > 0:
        pill(d, CX, 1250, "STAGED TO LOOK REAL", F("black", int(44 * max(st, .01))), col(WHITE), col(RED, 235), padx=34, pady=12)
    return {"warp": 1.0}

def s_call(d, fx, lt, dur, subs):
    pill(d, CX, 430, "THE PHONE CALL", F("bold", 44), col(WHITE), col(RED, 230))
    p = eo(prog(lt, 0, .5))
    phone(d, 270, 490, 810, 1130, p, CYAN)
    msgs = [("\"You broke the law\"", RED, 0.8), ("\"Pay now, or face prosecution\"", GOLD, 2.2)]
    for i, (m, c, t0) in enumerate(msgs):
        q = eback(prog(lt, t0, t0 + .5))
        y = 640 + i * 190
        x0 = 300 + (1 - q) * 300
        d.rounded_rectangle([x0, y, x0 + 480, y + 140], radius=28, fill=col(c, 235 * q))
        text(d, (x0 + 240, y + 70), m, F("black", 32), col(WHITE if c == RED else DARK, 255 * q))
    q2 = eo(prog(lt, 3.4, 3.9))
    text(d, (CX, 1190), "AS DESCRIBED BY AUTHORITIES", F("bold", 36), col(GREY, 255 * q2), spacing=3)
    return {"warp": 1.0}

def s_face(d, fx, lt, dur, subs):
    pill(d, CX, 430, "NBI DIRECTOR: MELVIN MATIBAG", F("bold", 38), col(WHITE), col(CYAN, 230))
    p = eo(prog(lt, 0, .5))
    head(d, 330, 760, 120, CYAN, p)
    text(d, (330, 1050), "REAL", F("anton", 60), col(CYAN, 255 * p), spacing=4)
    mp = eo(prog(lt, .8, 1.4))
    arrow(d, 480, 760, 480 + 120 * mp, 760, col(GOLD, 255 * mp), w=12, head=30)
    fp = eo(prog(lt, 1.2, 1.8))
    head(d, 750, 760, 120, MAG, fp, scan=(lt * 1.1) % 1)
    r = random.Random(int(lt * 12))
    for _ in range(int(8 * fp)):
        yy = r.randint(650, 890); xx = 750 + r.randint(-120, 120)
        d.rectangle([xx, yy, xx + r.randint(20, 80), yy + 5], fill=col(MAG, 200))
    text(d, (750, 1050), "DEEPFAKE", F("anton", 60), col(MAG, 255 * fp), spacing=4)
    q = eo(prog(lt, 2.6, 3.2))
    text(d, (CX, 1150), "FACES VIA DEEPFAKE TECHNOLOGY", F("anton", 54), col(WHITE, 255 * q), spacing=2)
    q2 = eo(prog(lt, 3.4, 3.9))
    text(d, (CX, 1235), "PER THE N.B.I. DIRECTOR", F("bold", 36), col(GREY, 255 * q2), spacing=3)
    return {"warp": 1.0}

def s_rescued(d, fx, lt, dur, subs):
    pill(d, CX, 430, "RESCUED", F("bold", 44), col(WHITE), col(GREEN, 200))
    n = int(22 * eo(prog(lt, 0, 1.2)))
    text(d, (CX, 650), str(n), F("anton", 330), col(WHITE))
    for i in range(22):
        t0 = .4 + i * .04
        q = eback(prog(lt, t0, t0 + .3))
        x = 150 + (i % 11) * 78; y = 880 + (i // 11) * 80
        c = CYAN if i < 14 else GOLD
        d.ellipse([x - 24 * q, y - 24 * q, x + 24 * q, y + 24 * q], fill=col(c, 240))
    q1 = eo(prog(lt, 1.6, 2.1))
    pill(d, 300, 1110, "14 FILIPINOS", F("black", 44), col(DARK, 255 * q1), col(CYAN, 240 * q1), padx=30, pady=12)
    q2 = eo(prog(lt, 2.8, 3.3))
    pill(d, 750, 1110, "8 FOREIGNERS", F("black", 44), col(DARK, 255 * q2), col(GOLD, 240 * q2), padx=30, pady=12)
    return {"warp": 1.0}

def s_arrest(d, fx, lt, dur, subs):
    pill(d, CX, 430, "ARRESTED", F("bold", 44), col(WHITE), col(RED, 230))
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 650), "6", F("anton", int(380 * s + 1)), col(WHITE))
    for i in range(6):
        t0 = .5 + i * .15
        q = eback(prog(lt, t0, t0 + .35))
        x = 215 + i * 130
        head(d, x, 905, 40 * q + 1, RED, q)
    q1 = eo(prog(lt, 1.6, 2.1))
    text(d, (CX, 1090), "TAIWANESE NATIONALS", F("anton", 66), col(WHITE, 255 * q1), spacing=3)
    q2 = eo(prog(lt, 2.8, 3.3))
    pill(d, CX, 1200, "POSSIBLE ANTI-TRAFFICKING CHARGES", F("black", 36), col(WHITE, 255 * q2), col(MAG, 230 * q2), padx=30, pady=12)
    return {"warp": 1.0}

def s_lured(d, fx, lt, dur, subs):
    pill(d, CX, 430, "TRAPPED WORKERS", F("bold", 44), col(WHITE), col(MAG, 230))
    p = eo(prog(lt, 0, .5))
    card(d, 120, 520, 560, 900, p, CYAN)
    text(d, (340, 590), "JOB OFFER", F("anton", 60), col(WHITE, 255 * p), spacing=3)
    text(d, (340, 690), "Customer service", F("bold", 36), col(GREY, 255 * p))
    text(d, (340, 750), "Virtual assistant", F("bold", 36), col(GREY, 255 * p))
    pill(d, 340, 840, "APPLY NOW", F("black", 34), col(DARK, 255 * p), col(GREEN, 240 * p), padx=30, pady=10)
    # passport
    pp = eo(prog(lt, 1.6, 2.2))
    d.rounded_rectangle([650, 540, 940, 900], radius=20, fill=col((20, 40, 90), 245 * pp), outline=col(GOLD, 255 * pp), width=6)
    d.ellipse([740, 620, 850, 730], outline=col(GOLD, 255 * pp), width=6)
    text(d, (795, 800), "PASSPORT", F("black", 36), col(GOLD, 255 * pp), spacing=2)
    lk = eo(prog(lt, 2.8, 3.3))
    if lk > 0:
        d.line([(650, 900), (650 + 290 * lk, 540)], fill=col(RED, 255), width=12)
        d.line([(650, 540), (650 + 290 * lk, 900)], fill=col(RED, 255), width=12)
    q = eo(prog(lt, 3.4, 3.9))
    text(d, (CX, 1060), "PASSPORTS TAKEN", F("anton", 90), col(RED, 255 * q), spacing=4)
    q2 = eo(prog(lt, 4.0, 4.5))
    text(d, (CX, 1160), "ACCORDING TO WORKERS", F("bold", 38), col(GREY, 255 * q2), spacing=3)
    return {"warp": 1.0}

def s_unk(d, fx, lt, dur, subs):
    pill(d, CX, 430, "UNKNOWN", F("bold", 44), col(WHITE), col(GOLD, 230))
    rings(d, CX, 760, lt, GOLD, n=3, rmax=420, period=1.5, w=5)
    s = eback(prog(lt, 0, .5))
    text(d, (CX, 760), "?", F("anton", int(430 * s + 1)), col(GOLD))
    q = eo(prog(lt, .6, 1.1))
    text(d, (CX, 1030), "HOW MUCH WAS LOST?", F("anton", 84), col(WHITE, 255 * q), spacing=3)
    q2 = eo(prog(lt, 1.2, 1.8))
    pill(d, CX, 1180, "NOT DISCLOSED", F("black", 56), col(WHITE, 255 * q2), col(RED, 235 * q2), padx=44, pady=16)
    return {"warp": 1.0}

def s_safe1(d, fx, lt, dur, subs):
    pill(d, CX, 430, "STAY SAFE", F("bold", 44), col(WHITE), col(GREEN, 200))
    p = eo(prog(lt, 0, .5))
    phone(d, 300, 500, 780, 1010, p, CYAN)
    text(d, (540, 650), "\"OFFICER\"", F("anton", 70), col(WHITE, 255 * p), spacing=3)
    q = eo(prog(lt, .8, 1.3))
    pill(d, CX, 790, "PAY NOW", F("black", 56), col(WHITE, 255 * q), col(RED, 240 * q), padx=50, pady=16)
    cr = eo(prog(lt, 1.8, 2.3))
    cross(d, CX, 790, 150, col(RED, 255 * cr), w=22)
    q2 = eo(prog(lt, 2.6, 3.1))
    text(d, (CX, 1110), "REAL POLICE NEVER", F("anton", 70), col(WHITE, 255 * q2), spacing=3)
    text(d, (CX, 1200), "DEMAND PAYMENT BY PHONE", F("anton", 62), col(GOLD, 255 * q2), spacing=2)
    return {"warp": 1.0}

def s_safe2(d, fx, lt, dur, subs):
    pill(d, CX, 430, "WHAT TO DO", F("bold", 44), col(WHITE), col(GREEN, 200))
    rows = [("HANG UP", CYAN), ("CALL THE OFFICIAL NUMBER", GOLD), ("NEVER PAY OR SHARE CODES", GREEN)]
    for i, (t, c) in enumerate(rows):
        t0 = .3 + i * 1.6
        p = eo(prog(lt, t0, t0 + .5))
        y = 540 + i * 210
        x = 90 + (1 - p) * 700
        card(d, x, y, x + 900, y + 160, p, c, 6, 24)
        text(d, (x + 90, y + 80), str(i + 1), F("anton", 90), col(c, 255 * p))
        f = fit_font(d, t, "anton", 700, 62)
        text(d, (x + 170, y + 80), t, f, col(WHITE, 255 * p), anchor="lm")
        check(d, x + 850, y + 80, 34, col(c, 255 * eo(prog(lt, t0 + .5, t0 + .9))), w=12, p=eo(prog(lt, t0 + .5, t0 + .9)))
    return {"warp": 1.0}

def s_ask(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, MAG, n=4, rmax=460, period=1.4, w=5)
    s = eback(prog(lt, 0, .5))
    head(d, CX, 720, 115 * s + 1, MAG, s, scan=(lt * .9) % 1)
    q = eo(prog(lt, .5, 1.0))
    text(d, (CX, 1060), "REAL OR DEEPFAKE?", F("anton", 90), col(WHITE, 255 * q), spacing=3)
    q2 = eo(prog(lt, 1.0, 1.5))
    pill(d, CX - 190, 1200, "VERIFY", F("black", 52), col(WHITE, 255 * q2), col(GREEN, 220 * q2), padx=40)
    pill(d, CX + 190, 1200, "NEVER PAY", F("black", 52), col(WHITE, 255 * q2), col(RED, 230 * q2), padx=40)
    return {"warp": 1.0}

V1S = {"hook": s_hook, "raid": s_raid, "set": s_set, "call": s_call, "face": s_face, "rescued": s_rescued,
       "arrest": s_arrest, "lured": s_lured, "unk": s_unk, "safe1": s_safe1, "safe2": s_safe2, "ask": s_ask,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
