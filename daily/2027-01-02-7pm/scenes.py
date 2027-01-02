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
    glitch_text(d, (CX, 740), "TEXAS", F("anton", 260), col(WHITE), lt, amt=1.3 - lt * .3)
    q = eo(prog(lt, 0.6, 1.0))
    if q > 0:
        text(d, (CX, 960 + 30 * (1 - q)), "HEALTH SYSTEM", F("anton", 110), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.0, 1.4))
    if q2 > 0:
        text(d, (CX, 1090), "BREACHED", F("anton", 120), col(GOLD, 255 * q2), spacing=6)
    sh = int(14 * max(0, 1 - lt / 1.0))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (50, 0, 0)}


def s_what(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    _card(d, 160, 480, 920, 960, CYAN, p)
    text(d, (CX, 550), "TEXAS ATTORNEY GENERAL", F("bold", 44), col(GREY, 255 * p), spacing=3)
    text(d, (CX, 620), "BREACH REPORT", F("bold", 44), col(GREY, 255 * p), spacing=3)
    text(d, (CX, 730), "BAYLOR SCOTT", F("anton", 100), col(WHITE, 255 * p), spacing=4)
    text(d, (CX, 840), "& WHITE HEALTH", F("anton", 100), col(WHITE, 255 * p), spacing=4)
    q = eback(prog(lt, 1.2, 1.7))
    if q > 0:
        text(d, (CX, 1060), "DEC", F("anton", 80), col(GOLD, 255 * min(1, q)), spacing=8)
        n = int(30 * eo(prog(lt, 1.3, 2.0)))
        text(d, (CX, 1170), str(n), F("anton", 150), col(GOLD, 255 * min(1, q)), spacing=4)
    return {"warp": 1.0}


def s_when(d, fx, lt, dur, subs):
    text(d, (CX, 450), "NOVEMBER 2026", F("bold", 52), col(GREY), spacing=6)
    p = eo(prog(lt, 0, .5))
    x0, x1 = 160, 920
    d.rounded_rectangle([x0, 700, x1, 716], radius=8, fill=col(GREY, 120 * p))
    for i, n in enumerate(range(6, 13)):
        x = x0 + 30 + i * (x1 - x0 - 60) / 6
        hot = 7 <= n <= 11
        d.ellipse([x - 12, 708 - 12, x + 12, 708 + 12], fill=col(RED if hot else GREY, 255 * p))
        text(d, (x, 780), str(n), F("bold", 40), col(WHITE if hot else GREY, 255 * p))
    w = eo(prog(lt, 0.6, 1.8))
    xa = x0 + 30 + (1) * (x1 - x0 - 60) / 6
    xb = x0 + 30 + (5) * (x1 - x0 - 60) / 6
    if w > 0:
        d.rounded_rectangle([xa - 24, 640, xa + (xb - xa + 48) * w, 690], radius=22, fill=col(RED, 90 * p), outline=col(RED, 255), width=5)
    q = eo(prog(lt, 1.8, 2.3))
    if q > 0:
        pill(d, CX, 960, "UNAUTHORIZED ACCESS", F("black", 62), col(WHITE, 255 * q), col(RED, 240 * q))
        text(d, (CX, 1100), "NOV 7 - NOV 11", F("anton", 110), col(GOLD, 255 * q), spacing=6)
    return {"warp": 1.0}


def s_count(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, RED, n=3, rmax=460, period=1.4, w=4)
    text(d, (CX, 470), "TEXANS IN THE REPORT", F("bold", 50), col(GREY), spacing=4)
    n = int(7972996 * eo(prog(lt, 0.1, 1.3)))
    text(d, (CX, 760), f"{n:,}", F("anton", 190), col(WHITE), spacing=2)
    q = eo(prog(lt, 1.3, 1.7))
    if q > 0:
        pill(d, CX, 1000, "NEARLY 8 MILLION", F("black", 70), col(WHITE, 255 * q), col(RED, 240 * q))
    return {"warp": 1.5}


def s_data(d, fx, lt, dur, subs):
    text(d, (CX, 450), "MAY INCLUDE", F("bold", 52), col(GREY), spacing=6)
    items = ["NAMES", "BIRTH DATES", "CONTACT DETAILS", "SOCIAL SECURITY NO."]
    for i, n in enumerate(items):
        p = eback(prog(lt, 0.2 + i * 0.7, 0.6 + i * 0.7))
        if p <= 0:
            continue
        pp = min(1, p)
        y = 590 + i * 140
        pill(d, CX, y, n, F("anton", 70), col(WHITE, 255 * pp), col((60, 15, 30) if i == 3 else (30, 20, 50), 240 * pp),
             padx=44, pady=16, outline=col(RED if i == 3 else (CYAN if i % 2 == 0 else MAG), 255 * pp))
    return {"warp": 1.0}


def s_safe(d, fx, lt, dur, subs):
    text(d, (CX, 450), "HEALTH SYSTEM SAYS", F("bold", 50), col(GREY), spacing=4)
    p = eo(prog(lt, 0.2, .7))
    _card(d, 170, 540, 910, 900, GREEN, p)
    text(d, (CX, 640), "ELECTRONIC", F("anton", 90), col(WHITE, 255 * p), spacing=4)
    text(d, (CX, 750), "HEALTH RECORDS", F("anton", 90), col(WHITE, 255 * p), spacing=4)
    check(d, CX, 1060, 70, col(GREEN), w=20, p=prog(lt, 1.0, 1.6))
    q = eo(prog(lt, 1.6, 2.1))
    if q > 0:
        text(d, (CX, 1190), "NOT ACCESSED", F("anton", 90), col(GREEN, 255 * q), spacing=5)
    return {"warp": 1.0}


def s_unk(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, GOLD, n=3, rmax=460, period=1.8, w=4)
    s = eback(prog(lt, 0, .6))
    text(d, (CX, 740), "?", F("anton", int(560 * max(.01, s))), col(GOLD), spacing=2)
    q = eo(prog(lt, 0.8, 1.3))
    if q > 0:
        text(d, (CX, 1070), "ATTACKER", F("anton", 80), col(WHITE, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.4, 1.9))
    if q2 > 0:
        pill(d, CX, 1180, "NO GROUP HAS CLAIMED IT", F("black", 46), col(WHITE, 255 * q2), col(RED, 230 * q2))
    return {"warp": 1.0}


def s_risk(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    _card(d, 180, 480, 900, 900, GREY, p)
    text(d, (CX, 560), "SOCIAL SECURITY NO.", F("bold", 48), col(GREY, 255 * p), spacing=3)
    digits = "XXX-XX-1234"
    for i, ch in enumerate(digits):
        text(d, (270 + i * 54, 690), ch, F("mono", 80), col(WHITE, 255 * p))
    q = eo(prog(lt, 0.8, 1.3))
    if q > 0:
        pill(d, CX, 820, "IT DOES NOT CHANGE", F("black", 48), col(WHITE, 255 * q), col(RED, 230 * q))
    s = eback(prog(lt, 1.6, 2.2))
    if s > 0:
        text(d, (CX, 1060), "USEFUL", F("anton", int(150 * min(1, s))), col(GOLD), spacing=6)
        text(d, (CX, 1200), "TO CRIMINALS FOR LIFE", F("bold", 50), col(MAG, 255 * min(1, s)), spacing=3)
    return {"warp": 1.0}


def s_s1(d, fx, lt, dur, subs):
    pill(d, CX, 440, "STAY SAFE 1", F("bold", 46), col(DARK), col(CYAN, 240))
    p = eback(prog(lt, 0.1, .6))
    pp = min(1, max(0, p))
    _card(d, 240, 540, 840, 900, CYAN, pp)
    d.polygon([(240, 540), (840, 540), (540, 760)], outline=col(CYAN, 255 * pp), width=5)
    text(d, (CX, 850), "READ YOUR LETTER", F("anton", 60), col(WHITE, 255 * pp), spacing=3)
    q = eback(prog(lt, 1.6, 2.2))
    if q > 0:
        qq = min(1, q)
        _card(d, 180, 1000, 900, 1220, GREEN, qq)
        text(d, (CX, 1070), "FREE CREDIT MONITORING", F("anton", 60), col(WHITE, 255 * qq), spacing=3)
        text(d, (CX, 1150), "IF YOUR SSN WAS INVOLVED", F("bold", 40), col(GREEN, 255 * qq), spacing=2)
    return {"warp": 1.0}


def s_s2(d, fx, lt, dur, subs):
    pill(d, CX, 440, "STAY SAFE 2", F("bold", 46), col(DARK), col(CYAN, 240))
    p = eback(prog(lt, 0, .4))
    pp = min(1, max(0, p))
    d.rounded_rectangle([340, 700, 740, 1000], radius=30, fill=col((18, 26, 46), 240 * pp), outline=col(CYAN, 255 * pp), width=6)
    d.arc([400, 520, 680, 780], 180, 360, fill=col(CYAN, 255 * pp), width=22)
    d.ellipse([CX - 30, 810, CX + 30, 870], fill=col(GOLD, 255 * pp))
    q = eo(prog(lt, 0.5, 0.9))
    if q > 0:
        text(d, (CX, 1130), "FREEZE YOUR CREDIT", F("anton", 84), col(WHITE, 255 * q), spacing=4)
    return {"warp": 1.0}


def s_s3(d, fx, lt, dur, subs):
    pill(d, CX, 440, "STAY SAFE 3", F("bold", 46), col(DARK), col(CYAN, 240))
    _card(d, 200, 540, 880, 1100, GREY, eo(prog(lt, 0, .4)))
    text(d, (CX, 610), "STATEMENT", F("bold", 44), col(GREY), spacing=4)
    rows = [("GROCERY", "$42"), ("FUEL", "$30"), ("???", "$399")]
    for i, (a, b) in enumerate(rows):
        q = eo(prog(lt, 0.3 + i * 0.4, 0.7 + i * 0.4))
        if q <= 0:
            continue
        c = RED if i == 2 else WHITE
        y = 720 + i * 120
        text(d, (340, y), a, F("anton", 64), col(c, 255 * q), spacing=3)
        text(d, (740, y), b, F("anton", 64), col(c, 255 * q), spacing=3)
    q = eback(prog(lt, 1.6, 2.1))
    if q > 0:
        pill(d, CX, 1200, "UNKNOWN CHARGE", F("black", 54), col(WHITE, 255 * min(1, q)), col(RED, 240 * min(1, q)))
    return {"warp": 1.0}


def s_q(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, CYAN, n=3, rmax=480, period=2.0, w=4)
    q1 = eo(prog(lt, 0, .4))
    text(d, (CX, 540), "WHO HOLDS YOUR", F("anton", 110), col(WHITE, 255 * q1), spacing=6)
    s = eback(prog(lt, 0.4, 0.9))
    if s > 0:
        text(d, (CX, 740), "SOCIAL SECURITY", F("anton", int(110 * s)), col(CYAN), spacing=4)
    q2 = eback(prog(lt, 1.0, 1.5))
    if q2 > 0:
        text(d, (CX, 930), "NUMBER?", F("anton", int(200 * q2)), col(GOLD), spacing=6)
    return {"warp": 1.5}


V1S = {
    "hook": s_hook, "what": s_what, "when": s_when, "count": s_count, "data": s_data, "safe": s_safe,
    "unk": s_unk, "risk": s_risk, "s1": s_s1, "s2": s_s2, "s3": s_s3, "q": s_q,
    "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH"),
}
V2S = {}
