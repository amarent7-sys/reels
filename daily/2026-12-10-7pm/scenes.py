import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
PANEL = (14, 18, 32)


def title(d, s, y, size, c=WHITE, a=255, name="anton"):
    text(d, (CX, y), s, fit_font(d, s, name, 940, size), col(c, a))


def panel(d, box, c, a=1.0, r=26, w=4):
    d.rounded_rectangle(box, radius=r, fill=(*PANEL, int(242 * a)), outline=col(c, 255 * a), width=w)


def hdr(d, s, c, lt, y=360):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, y, s, F("black", 38), col(DARK if c in (GOLD, GREEN, CYAN) else WHITE, 255 * q), col(c, 235 * q))


# stylised outline of the Australian mainland (x, y in a 0..100 box) plus Tasmania
AUS = [(3, 33), (10, 24), (20, 20), (27, 10), (35, 12), (40, 5), (52, 6), (50, 13), (61, 21), (66, 4), (70, 0), (73, 13),
       (79, 20), (84, 30), (93, 38), (99, 50), (96, 62), (89, 72), (84, 83), (75, 85), (68, 78), (62, 74), (60, 66),
       (55, 73), (49, 62), (38, 62), (26, 68), (14, 72), (8, 70), (9, 58), (3, 45)]
TAS = [(76, 90), (85, 90), (82, 99), (78, 97)]


def inside(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
    return c


DOTS = [(x, y) for x in range(2, 100, 3) for y in range(1, 100, 3) if inside(x, y, AUS) or inside(x, y, TAS)]


def aus(x, y):
    return 140 + x * 8.0, 460 + y * 6.6


def envelope(d, cx, cy, s, c, a=255):
    w = max(5, int(s * .07))
    d.rounded_rectangle([cx - s, cy - s * .65, cx + s, cy + s * .65], radius=s * .1, fill=(*PANEL, int(a)), outline=col(c, a), width=w)
    d.line([(cx - s, cy - s * .58), (cx, cy + s * .12), (cx + s, cy - s * .58)], fill=col(c, a), width=w)


def shield(d, cx, cy, s, c):
    d.polygon([(cx, cy - s), (cx + s * .85, cy - s * .55), (cx + s * .7, cy + s * .5), (cx, cy + s), (cx - s * .7, cy + s * .5), (cx - s * .85, cy - s * .55)],
              fill=(*PANEL, 250), outline=col(c), width=10)


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 350, "  ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    for x, y in DOTS:
        X, Y = aus(x, y)
        d.ellipse([X - 8, Y - 8, X + 8, Y + 8], fill=col(CYAN, 215))
    for i, (x, y) in enumerate(((88, 62), (72, 74), (12, 58), (90, 42), (58, 62))):
        st = i * .22
        if lt > st:
            X, Y = aus(x, y)
            rings(d, X, Y, lt - st, RED, n=2, rmax=90, period=.9, w=5)
            d.ellipse([X - 18, Y - 18, X + 18, Y + 18], fill=col(RED))
    glitch_text(d, (CX, 1200), "AUSTRALIA HIT", fit_font(d, "AUSTRALIA HIT", "anton", 940, 150), col(WHITE), lt, amt=1.3)
    sh = int(12 * max(0, 1 - abs(lt - 1.1) / .3))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.4, "tint": (55, 0, 0)}


def s_three(d, fx, lt, dur, subs):
    hdr(d, "ONE WEEK  ·  DEC 2026", GOLD, lt)
    rows = (("WOOLWORTHS", "SUPERMARKET GIANT", GREEN), ("AUSTRALIA POST", "NATIONAL POSTAL SERVICE", ORANGE), ("NAB", "MAJOR BANK", CYAN))
    for i, (n, sub, c) in enumerate(rows):
        st = .5 + i * .9
        p = eo(prog(lt, st, st + .45))
        if p <= 0: continue
        y = 480 + i * 245
        x = 90 + (1 - p) * 500
        panel(d, [x, y, x + 900, y + 200], c, p, r=28, w=6)
        d.text((x + 50, y + 75), n, font=fit_font(d, n, "anton", 620, 96), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((x + 50, y + 155), sub, font=F("black", 32), fill=col(c, 255 * p), anchor="lm")
        q = eback(prog(lt, st + .35, st + .65))
        if q > 0:
            pill(d, x + 775, y + 100, "HIT", F("anton", int(54 * q)), col(WHITE), col(RED))
    return {"warp": 1.3, "tint": (25, 5, 0)}


def s_post(d, fx, lt, dur, subs):
    hdr(d, "AUSTRALIA POST SAYS", ORANGE, lt)
    p = eback(prog(lt, .1, .6))
    envelope(d, CX, 640, 190 * min(1, p), ORANGE, 255 * min(1, p))
    r = random.Random(9)
    for i in range(14):
        ph = (lt * .5 + r.random()) % 1.0
        x = CX + (r.random() - .5) * 760 * ph
        envelope(d, x, 640 - 40 * ph + (r.random() - .3) * 300 * ph, 22, GREY, 200 * (1 - ph) * eo(prog(lt, .6, 1.2)))
    v = int(5_000_000 * eo(prog(lt, .6, 2.8)))
    title(d, f"{v:,}", 960, 200, GOLD, 255 * eo(prog(lt, .5, .8)))
    title(d, "CUSTOMERS  (ABOUT)", 1095, 66, WHITE, 255 * eo(prog(lt, .9, 1.3)), "black")
    title(d, "DATA ACCESSED", 1195, 90, RED, 255 * eo(prog(lt, 2.0, 2.5)))
    return {"warp": 1.1, "tint": (30, 10, 0)}


def s_wool(d, fx, lt, dur, subs):
    hdr(d, "WOOLWORTHS", GREEN, lt)
    p = eo(prog(lt, .1, .6))
    x0, x1, top = CX - 220, CX + 220, 480
    scan = (lt * .8) % 1.0
    for k in (2, 1, 0):
        y = top + k * 130
        d.rectangle([x0, y + 40, x1, y + 130], fill=(*PANEL, int(245 * p)))
        d.line([(x0, y + 40), (x0, y + 130)], fill=col(CYAN, 255 * p), width=7)
        d.line([(x1, y + 40), (x1, y + 130)], fill=col(CYAN, 255 * p), width=7)
        d.arc([x0, y + 90, x1, y + 170], 0, 180, fill=col(CYAN, 255 * p), width=7)
        d.ellipse([x0, y, x1, y + 80], fill=(*PANEL, int(250 * p)), outline=col(CYAN, 255 * p), width=7)
        for j in range(5):
            d.ellipse([x0 + 50 + j * 36, y + 100, x0 + 68 + j * 36, y + 118], fill=col(RED if lt > 1 + k * .4 else GREY, 255 * p))
    d.line([(x0 - 60, top + 450 * scan), (x1 + 60, top + 450 * scan)], fill=col(RED, 220 * p), width=6)
    v = eo(prog(lt, .8, 3.0)) * 14
    title(d, f"{v:.0f} MILLION", 1050, 190, GOLD, 255 * eo(prog(lt, .6, 1.0)))
    title(d, "CUSTOMER RECORDS  (ABOUT)", 1195, 62, WHITE, 255 * eo(prog(lt, 1.2, 1.7)), "black")
    return {"warp": 1.3, "tint": (35, 0, 0)}


def s_data(d, fx, lt, dur, subs):
    hdr(d, "WHAT WAS EXPOSED?", MAG, lt)
    d.text((CX, 455), "TAKEN", font=F("black", 46), fill=col(RED, 255 * eo(prog(lt, .2, .5))), anchor="mm")
    for i, s in enumerate(("NAMES", "ADDRESSES", "DATES OF BIRTH")):
        st = .5 + i * .55
        p = eback(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 510 + i * 130
        panel(d, [150, y, 930, y + 108], RED, min(1, p), r=22)
        d.text((200, y + 54), s, font=F("anton", 60), fill=col(WHITE), anchor="lm")
        d.ellipse([850 - 22, y + 32, 850 + 22, y + 76], fill=col(RED))
        text(d, (850, y + 53), "!", F("anton", 38), col(WHITE))
    d.text((CX, 945), "NOT TAKEN", font=F("black", 46), fill=col(GREEN, 255 * eo(prog(lt, 2.5, 2.9))), anchor="mm")
    for i, s in enumerate(("PASSWORDS", "BANK CARDS")):
        st = 2.8 + i * .5
        p = eback(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 1000 + i * 130
        panel(d, [150, y, 930, y + 108], GREEN, min(1, p), r=22)
        d.text((200, y + 54), s, font=F("anton", 60), fill=col(WHITE), anchor="lm")
        check(d, 850, y + 54, 28, GREEN, 11)
    return {"warp": 0.9}


def s_nab(d, fx, lt, dur, subs):
    hdr(d, "NAB  ·  DENIAL-OF-SERVICE", CYAN, lt)
    back = lt > dur * .56
    c = GREEN if back else RED
    cx = CX
    panel(d, [cx - 180, 450, cx + 180, 1060], c, 1, r=50, w=8)
    d.rounded_rectangle([cx - 60, 470, cx + 60, 492], radius=10, fill=col(GREY, 160))
    d.polygon([(cx - 110, 660), (cx, 590), (cx + 110, 660)], fill=col(WHITE))
    for k in (-72, 0, 72):
        d.rectangle([cx + k - 16, 678, cx + k + 16, 790], fill=col(WHITE))
    d.rectangle([cx - 115, 805, cx + 115, 835], fill=col(WHITE))
    text(d, (cx, 940), "ONLINE BANKING", F("black", 32), col(GREY))
    pill(d, cx, 1000, "RESTORED" if back else "OFFLINE", F("anton", 52), col(DARK if back else WHITE), col(c))
    r = random.Random(11)
    amp = 1 - eo(prog(lt, dur * .5, dur * .62))
    for i in range(46):
        side = -1 if i % 2 else 1
        y = 520 + r.random() * 500
        ph = (lt * 1.5 + r.random()) % 1.0
        x = cx + side * (540 - 340 * ph)
        if amp > 0:
            arrow(d, x + side * 60, y, x, y, col(RED, 255 * amp * eo(prog(lt, .2, .8)) * (.35 + .65 * ph)), w=6, head=20)
    q = eo(prog(lt, dur * .62, dur * .62 + .5))
    if q > 0:
        panel(d, [90, 1110, 990, 1250], GREEN, q, r=26)
        d.text((cx, 1155), "NAB SAYS:", font=F("black", 34), fill=col(GREEN, 255 * q), anchor="mm")
        d.text((cx, 1208), "NO CUSTOMER DATA COMPROMISED", font=fit_font(d, "NO CUSTOMER DATA COMPROMISED", "anton", 840, 56), fill=col(WHITE, 255 * q), anchor="mm")
    return {"warp": 0.9 if back else 2.0, "tint": (0, 20, 10) if back else (40, 0, 0)}


def s_brief(d, fx, lt, dur, subs):
    hdr(d, "10 DEC  ·  CYBER BRIEFING", GOLD, lt)
    cx, cy = CX, 760
    p = eo(prog(lt, .1, .6))
    d.ellipse([cx - 280, cy - 150, cx + 280, cy + 150], fill=(*PANEL, int(250 * p)), outline=col(GOLD, 255 * p), width=8)
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2
        x, y = cx + 370 * math.cos(a), cy + 260 * math.sin(a)
        q = eback(prog(lt, .3 + i * .1, .7 + i * .1))
        if q > 0:
            d.ellipse([x - 28 * q, y - 62 * q, x + 28 * q, y - 6 * q], fill=col(CYAN))
            d.pieslice([x - 52 * q, y, x + 52 * q, y + 100 * q], 180, 360, fill=col(CYAN))
    text(d, (cx, cy - 30), "BANKS +", F("anton", 76), col(WHITE, 255 * p))
    text(d, (cx, cy + 60), "INSURERS", F("anton", 76), col(WHITE, 255 * p))
    title(d, "REGULATORS: APRA + ASIC", 1180, 70, GOLD, 255 * eo(prog(lt, 1.4, 1.9)))
    return {"warp": 0.9}


def s_link(d, fx, lt, dur, subs):
    hdr(d, "WHO IS BEHIND IT?", GREY, lt)
    pts = [(220, 580), (860, 580), (540, 1010)]
    names = ["WOOLWORTHS", "AUS POST", "NAB"]
    p = eo(prog(lt, .1, .7))
    for i in range(3):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 3]
        for k in range(14):
            if k % 2 == 0:
                a, b = k / 14, (k + 1) / 14
                d.line([(lerp(x1, x2, a), lerp(y1, y2, a)), (lerp(x1, x2, b), lerp(y1, y2, b))], fill=col(GREY, 190 * p), width=7)
    for (x, y), n in zip(pts, names):
        panel(d, [x - 150, y - 60, x + 150, y + 60], CYAN, p, r=22, w=5)
        text(d, (x, y), n, fit_font(d, n, "anton", 270, 52), col(WHITE, 255 * p))
    q = eback(prog(lt, .8, 1.4))
    if q > 0: text(d, (CX, 750), "?", F("anton", max(10, int(260 * q))), col(GOLD))
    title(d, "NO PROVEN LINK YET", 1185, 100, WHITE, 255 * eo(prog(lt, 1.6, 2.1)))
    return {"warp": 0.8}


def s_scam(d, fx, lt, dur, subs):
    hdr(d, "NEXT RISK: SCAMS", RED, lt)
    p = eo(prog(lt, .2, .7))
    y = 440 + 80 * (1 - p)
    panel(d, [80, y, 1000, y + 640], RED, p, r=30, w=6)
    envelope(d, 175, y + 100, 52, RED, 255 * p)
    d.text((260, y + 75), "\"Your Rewards Team\"", font=F("black", 44), fill=col(WHITE, 255 * p), anchor="lm")
    d.text((260, y + 132), "x9k2@random-mail.example", font=F("mono", 30), fill=col(GREY, 255 * p), anchor="lm")
    d.line([(120, y + 185), (960, y + 185)], fill=col(GREY, 120 * p), width=3)
    d.text((130, y + 245), "Hi, we noticed a problem", font=F("semi", 46), fill=col(WHITE, 255 * p), anchor="lm")
    d.text((130, y + 310), "with your account.", font=F("semi", 46), fill=col(WHITE, 255 * p), anchor="lm")
    pill(d, CX, y + 420, "VERIFY YOUR DETAILS NOW", F("black", 38), col(WHITE, 255 * p), col(MAG, 235 * p), pady=22)
    text(d, (CX, y + 560), "EXAMPLE ONLY", F("black", 36), col(GREY, 200 * p))
    for i, (s, yy) in enumerate((("ODD SENDER", y + 190), ("ASKS FOR DETAILS", y + 490))):
        st = 2.0 + i * .8
        q = eback(prog(lt, st, st + .4))
        if q > 0: pill(d, 790 - i * 40, yy, "⚠ " + s if False else s, F("black", int(38 * min(1.1, q))), col(DARK), col(GOLD))
    title(d, "LOOKS REAL. ISN'T.", 1190, 90, GOLD, 255 * eo(prog(lt, 3.2, 3.7)))
    return {"warp": 1.1, "tint": (30, 0, 10)}


def s_safe1(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  1", GREEN, lt)
    p = eback(prog(lt, .1, .6))
    panel(d, [90, 460, 990, 720], RED, min(1, p), r=30, w=6)
    d.text((140, 530), "LINK IN A MESSAGE", font=F("black", 40), fill=col(GREY), anchor="lm")
    d.text((140, 625), "http://verify-now...", font=F("mono", 46), fill=col(CYAN), anchor="lm")
    if lt > .5: cross(d, 880, 625, 52, RED, 22)
    title(d, "DON'T CLICK", 810, 110, RED, 255 * eo(prog(lt, .6, 1.0)))
    q = eback(prog(lt, 1.4, 1.9))
    if q > 0:
        panel(d, [90, 920, 990, 1130], GREEN, min(1, q), r=30, w=6)
        d.rounded_rectangle([140, 955, 280, 1095], radius=34, fill=col(GREEN))
        check(d, 210, 1025, 44, DARK, 16)
        d.text((320, 985), "OPEN IT YOURSELF", font=fit_font(d, "OPEN IT YOURSELF", "anton", 620, 70), fill=col(WHITE), anchor="lm")
        d.text((320, 1070), "official app or website", font=F("semi", 40), fill=col(GREY), anchor="lm")
    return {"warp": 0.9, "tint": (0, 25, 10)}


def s_safe2(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  2", GREEN, lt)
    p = eback(prog(lt, .1, .7))
    s = 220 * min(1, p)
    shield(d, CX, 670, s, GREEN)
    text(d, (CX, 665), "* * * *", F("anton", max(10, int(90 * min(1, p)))), col(WHITE))
    for i, (t_, c) in enumerate((("NEVER SHARE: PASSWORD / OTP", RED), ("TURN ON: TWO-STEP LOGIN", GREEN))):
        st = .9 + i * 1.5
        q = eo(prog(lt, st, st + .45))
        if q <= 0: continue
        y = 950 + i * 145
        panel(d, [70, y, 1010, y + 120], c, q, r=24, w=5)
        d.text((CX, y + 60), t_, font=fit_font(d, t_, "anton", 860, 64), fill=col(WHITE, 255 * q), anchor="mm")
    return {"warp": 1.0, "tint": (0, 15, 20)}


def s_outro(d, fx, lt, dur, subs):
    rings(d, CX, 740, lt, MAG, n=3, rmax=420, period=1.8, w=4)
    p = eback(prog(lt, .1, .6))
    envelope(d, CX, 700, 230 * min(1, p), MAG, 255 * min(1, p))
    text(d, (CX, 760), "?", F("anton", max(10, int(170 * min(1, p)))), col(GOLD))
    title(d, "WOULD YOU SPOT IT?", 1050, 100, WHITE, 255 * eo(prog(lt, .6, 1.0)))
    pill(d, CX, 1180, "  COMMENT BELOW  ", F("black", 46), col(DARK, 255 * eo(prog(lt, 1.4, 1.8))), col(GOLD, 255 * eo(prog(lt, 1.4, 1.8))))
    return {"warp": 1.0}


V1S = {"hook": s_hook, "three": s_three, "post": s_post, "wool": s_wool, "data": s_data, "nab": s_nab,
       "brief": s_brief, "link": s_link, "scam": s_scam, "safe1": s_safe1, "safe2": s_safe2, "outro": s_outro,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
