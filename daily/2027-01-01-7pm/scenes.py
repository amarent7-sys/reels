import math
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"


def _card(d, x0, y0, x1, y1, c, p=1.0, fill=(18, 22, 40)):
    d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=col(fill, 240 * p), outline=col(c, 255 * p), width=5)


def _avatar(d, cx, cy, r, c, p=1.0):
    d.ellipse([cx - r * .42, cy - r * .9, cx + r * .42, cy - r * .06], fill=col(c, 255 * p))
    d.pieslice([cx - r * .8, cy + r * .02, cx + r * .8, cy + r * 1.7], 180, 360, fill=col(c, 255 * p))


def _db(d, cx, top, w, c, p=1.0):
    for i in range(3):
        y = top + i * 86
        d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + 70], radius=20, fill=col((18, 26, 46), 245 * p),
                            outline=col(c, 255 * p), width=5)
        d.ellipse([cx + w / 2 - 54, y + 25, cx + w / 2 - 34, y + 45], fill=col(c, 255 * p))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREACH ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    glitch_text(d, (CX, 740), "ZOHO", F("anton", 260), col(WHITE), lt, amt=1.3 - lt * .3)
    q = eo(prog(lt, 0.8, 1.2))
    if q > 0:
        text(d, (CX, 960 + 30 * (1 - q)), "2 EMPLOYEES", F("anton", 120), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.2, 1.6))
    if q2 > 0:
        text(d, (CX, 1090), "TRICKED", F("anton", 120), col(GOLD, 255 * q2), spacing=6)
    sh = int(14 * max(0, 1 - lt / 1.0))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (50, 0, 0)}


def s_what(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    _card(d, 220, 520, 860, 900, CYAN, p)
    text(d, (CX, 590), "SECURITY NOTICE", F("bold", 46), col(GREY, 255 * p), spacing=4)
    text(d, (CX, 700), "DEC", F("anton", 90), col(WHITE, 255 * p), spacing=8)
    n = int(30 * eo(prog(lt, .3, 1.0)))
    text(d, (CX, 830), str(n), F("anton", 190), col(GOLD, 255 * p), spacing=4)
    q = eback(prog(lt, 1.4, 1.9))
    if q > 0:
        pill(d, CX, 1040, "SOCIAL ENGINEERING", F("black", 54), col(WHITE, 255 * min(1, q)), col(MAG, 240 * min(1, q)))
    q2 = eo(prog(lt, 2.2, 2.7))
    if q2 > 0:
        text(d, (CX, 1150), "CONFIRMED BY ZOHO", F("bold", 46), col(CYAN, 255 * q2), spacing=3)
    return {"warp": 1.0}


def s_accts(d, fx, lt, dur, subs):
    for i in range(2):
        p = eback(prog(lt, 0.2 + i * 0.5, 0.7 + i * 0.5))
        if p <= 0:
            continue
        pp = min(1, p)
        cx = 330 + i * 420
        _card(d, cx - 190, 560, cx + 190, 1000, RED if lt > 1.6 + i * .3 else CYAN, pp)
        _avatar(d, cx, 740, 120, (130, 150, 190), pp)
        text(d, (cx, 940), f"ACCOUNT {i + 1}", F("bold", 40), col(WHITE, 255 * pp), spacing=2)
        q = prog(lt, 1.6 + i * .3, 2.0 + i * .3)
        if q > 0:
            cross(d, cx + 130, 600, 34 * q, col(RED, 255 * q), w=14)
    q = eo(prog(lt, 2.2, 2.7))
    if q > 0:
        pill(d, CX, 1130, "TAKEN OVER", F("black", 64), col(WHITE, 255 * q), col(RED, 240 * q))
    return {"warp": 1.0}


def s_copy(d, fx, lt, dur, subs):
    text(d, (CX, 440), "CUSTOMER RECORDS", F("bold", 50), col(GREY), spacing=4)
    p = eo(prog(lt, 0, .4))
    _db(d, 330, 540, 380, CYAN, p)
    a = prog(lt, 0.8, 1.6)
    if a > 0:
        arrow(d, 540, 680, 540 + 200 * eo(a), 680, col(GOLD, 255 * a), w=10, head=30)
    q = eback(prog(lt, 1.4, 1.9))
    if q > 0:
        qq = min(1, q)
        _card(d, 720, 590, 960, 850, RED, qq)
        for i in range(4):
            d.rounded_rectangle([750, 640 + i * 46, 930 - (i % 2) * 40, 660 + i * 46], radius=8, fill=col(GREY, 170 * qq))
        text(d, (840, 900), "COPIED", F("anton", 64), col(RED, 255 * qq), spacing=4)
    q2 = eo(prog(lt, 2.4, 2.9))
    if q2 > 0:
        pill(d, CX, 1120, "VIA ONE HIJACKED ACCOUNT", F("bold", 42), col(WHITE, 255 * q2), col(MAG, 230 * q2))
    return {"warp": 1.0}


def s_data(d, fx, lt, dur, subs):
    text(d, (CX, 450), "MAY INCLUDE", F("bold", 52), col(GREY), spacing=6)
    items = ["NAMES", "JOB TITLES", "EMAILS", "PHONE NUMBERS", "COMPANY ADDRESSES"]
    for i, n in enumerate(items):
        p = eback(prog(lt, 0.2 + i * 0.5, 0.6 + i * 0.5))
        if p <= 0:
            continue
        pp = min(1, p)
        y = 560 + i * 120
        pill(d, CX, y, n, F("anton", 74), col(WHITE, 255 * pp), col((30, 20, 50), 240 * pp), padx=44, pady=16,
             outline=col(CYAN if i % 2 == 0 else MAG, 255 * pp))
    return {"warp": 1.0}


def s_bill(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    _card(d, 200, 520, 880, 1010, GOLD, p)
    text(d, (CX, 590), "BILLING FILE", F("bold", 44), col(GREY, 255 * p), spacing=4)
    items = ["SUBSCRIPTION", "INVOICE", "PAYMENT", "CONTRACT"]
    for i, n in enumerate(items):
        q = eback(prog(lt, 0.3 + i * 0.5, 0.7 + i * 0.5))
        if q <= 0:
            continue
        qq = min(1, q)
        y = 690 + i * 90
        text(d, (CX - 40, y), n, F("anton", 70), col(WHITE, 255 * qq), spacing=4)
        d.ellipse([790, y - 14, 818, y + 14], fill=col(GOLD, 255 * qq))
    q = eo(prog(lt, 2.4, 2.9))
    if q > 0:
        pill(d, CX, 1130, "MAY ALSO BE EXPOSED", F("bold", 46), col(WHITE, 255 * q), col(RED, 230 * q))
    return {"warp": 1.0}


def s_safe(d, fx, lt, dur, subs):
    text(d, (CX, 440), "ZOHO SAYS NOT EXPOSED", F("bold", 48), col(GREY), spacing=3)
    items = ["PASSWORDS", "CARD NUMBERS", "BANK DETAILS", "APP DATA"]
    for i, n in enumerate(items):
        p = eback(prog(lt, 0.2 + i * 0.6, 0.6 + i * 0.6))
        if p <= 0:
            continue
        pp = min(1, p)
        y = 590 + i * 150
        _card(d, 170, y - 55, 910, y + 55, GREEN, pp)
        text(d, (CX - 50, y), n, F("anton", 70), col(WHITE, 255 * pp), spacing=4)
        check(d, 800, y, 34, col(GREEN, 255 * pp), w=12, p=prog(lt, 0.5 + i * 0.6, 0.9 + i * 0.6))
    return {"warp": 1.0}


def s_unk(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, GOLD, n=3, rmax=460, period=1.8, w=4)
    s = eback(prog(lt, 0, .6))
    text(d, (CX, 740), "?", F("anton", int(560 * max(.01, s))), col(GOLD), spacing=2)
    q = eo(prog(lt, 0.8, 1.3))
    if q > 0:
        text(d, (CX, 1070), "CUSTOMERS AFFECTED", F("anton", 70), col(WHITE, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.4, 1.9))
    if q2 > 0:
        pill(d, CX, 1170, "NOT STATED", F("black", 56), col(WHITE, 255 * q2), col(RED, 230 * q2))
    return {"warp": 1.0}


def s_risk(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    _card(d, 200, 470, 880, 1050, GREY, p)
    text(d, (CX, 540), "INVOICE", F("anton", 90), col(WHITE, 255 * p), spacing=8)
    for i in range(3):
        d.rounded_rectangle([270, 620 + i * 44, 810 - i * 60, 638 + i * 44], radius=8, fill=col(GREY, 150 * p))
    q = eo(prog(lt, 0.8, 1.3))
    if q > 0:
        text(d, (CX, 810), "PAY TO: NEW ACCOUNT", F("bold", 48), col(GOLD, 255 * q), spacing=2)
    s = eback(prog(lt, 1.6, 2.1))
    if s > 0:
        pill(d, CX, 940, "FAKE", F("black", int(120 * min(1, s))), col(WHITE), col(RED, 255 * min(1, s)), padx=50, pady=16)
    q3 = eo(prog(lt, 2.4, 2.9))
    if q3 > 0:
        text(d, (CX, 1150), "REAL DETAILS, FAKE REQUEST", F("bold", 44), col(MAG, 255 * q3), spacing=2)
    return {"warp": 1.0}


def s_s1(d, fx, lt, dur, subs):
    pill(d, CX, 440, "STAY SAFE 1", F("bold", 46), col(DARK), col(CYAN, 240))
    _card(d, 200, 560, 880, 740, GREEN, eo(prog(lt, 0, .4)))
    text(d, (CX, 650), "YOUR USUAL ACCOUNT", F("anton", 66), col(WHITE), spacing=3)
    a = prog(lt, 0.6, 1.2)
    if a > 0:
        arrow(d, CX, 770, CX, 770 + 90 * eo(a), col(GOLD, 255 * a), w=10, head=28)
    q = eback(prog(lt, 1.2, 1.7))
    if q > 0:
        qq = min(1, q)
        _card(d, 200, 900, 880, 1080, RED, qq)
        text(d, (CX - 60, 990), "DIFFERENT ACCOUNT", F("anton", 56), col(WHITE, 255 * qq), spacing=3)
        cross(d, 830, 990, 30 * qq, col(RED, 255 * qq), w=14)
    q2 = eo(prog(lt, 1.9, 2.4))
    if q2 > 0:
        text(d, (CX, 1180), "IGNORE IT", F("anton", 90), col(GOLD, 255 * q2), spacing=6)
    return {"warp": 1.0}


def s_s2(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    _card(d, 270, 440, 810, 1130, CYAN, p)
    text(d, (CX, 520), "INCOMING CALL", F("bold", 42), col(GREY, 255 * p), spacing=3)
    pulse = 1 + .08 * math.sin(lt * 8)
    r = 70 * pulse
    d.ellipse([CX - r, 640 - r, CX + r, 640 + r], fill=col(GREEN, 230 * p))
    for i, n in enumerate(["PASSWORD?", "ONE-TIME CODE?"]):
        q = eback(prog(lt, 0.6 + i * 0.7, 1.0 + i * 0.7))
        if q <= 0:
            continue
        qq = min(1, q)
        y = 820 + i * 120
        text(d, (CX - 50, y), n, F("anton", 52), col(WHITE, 255 * qq), spacing=2)
        cross(d, 760, y, 24 * qq, col(RED, 255 * qq), w=12)
    q3 = eo(prog(lt, 2.2, 2.7))
    if q3 > 0:
        pill(d, CX, 1200, "ZOHO NEVER ASKS", F("black", 48), col(DARK, 255 * q3), col(GOLD, 240 * q3))
    return {"warp": 1.0}


def s_s3(d, fx, lt, dur, subs):
    pill(d, CX, 440, "VERIFY FIRST", F("bold", 46), col(DARK), col(CYAN, 240))
    keys = "123456789*0#"
    for i, k in enumerate(keys):
        p = eback(prog(lt, 0.1 + i * 0.07, 0.5 + i * 0.07))
        if p <= 0:
            continue
        pp = min(1, p)
        x = 300 + (i % 3) * 240
        y = 600 + (i // 3) * 140
        d.ellipse([x - 55, y - 55, x + 55, y + 55], fill=col((18, 22, 40), 240 * pp), outline=col(CYAN, 255 * pp), width=4)
        text(d, (x, y), k, F("anton", 70), col(WHITE, 255 * pp))
    q = eo(prog(lt, 1.3, 1.8))
    if q > 0:
        text(d, (CX, 1220), "A NUMBER YOU LOOKED UP", F("bold", 46), col(GOLD, 255 * q), spacing=2)
    check(d, 880, 560, 44, col(GREEN), w=14, p=prog(lt, 1.6, 2.1))
    return {"warp": 1.0}


def s_q(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, CYAN, n=3, rmax=480, period=2.0, w=4)
    q1 = eo(prog(lt, 0, .4))
    text(d, (CX, 540), "WOULD YOUR", F("anton", 130), col(WHITE, 255 * q1), spacing=6)
    s = eback(prog(lt, 0.4, 0.9))
    if s > 0:
        text(d, (CX, 740), "FINANCE TEAM", F("anton", int(120 * s)), col(CYAN), spacing=4)
    q2 = eback(prog(lt, 1.0, 1.5))
    if q2 > 0:
        text(d, (CX, 930), "SPOT IT?", F("anton", int(200 * q2)), col(GOLD), spacing=6)
    return {"warp": 1.5}


V1S = {
    "hook": s_hook,
    "what": s_what,
    "accts": s_accts,
    "copy": s_copy,
    "data": s_data,
    "bill": s_bill,
    "safe": s_safe,
    "unk": s_unk,
    "risk": s_risk,
    "s1": s_s1,
    "s2": s_s2,
    "s3": s_s3,
    "q": s_q,
    "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH"),
}
V2S = {}
