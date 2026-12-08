import math, random
from engine import *
from kit import sc_sign, CX

SERIES = "CYBER THREAT WATCH"
PANEL = (14, 18, 32)


def title(d, s, y, size, c=WHITE, a=255, name="anton"):
    text(d, (CX, y), s, fit_font(d, s, name, 940, size), col(c, a))


def panel(d, box, c, a=1.0, r=26, w=4):
    d.rounded_rectangle(box, radius=r, fill=(*PANEL, int(242 * a)), outline=col(c, 255 * a), width=w)


def tag(d, y, s, size, fg, bg, p, x=CX):
    if p <= 0: return
    pill(d, x, y, s, F("black", max(10, int(size * p))), col(fg), col(bg))


def envelope(d, cx, cy, w, c, a=255, lw=5):
    h = w * .66
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=w * .08, fill=(*PANEL, int(245 * a / 255)), outline=col(c, a), width=lw)
    d.line([(cx - w / 2 + 4, cy - h / 2 + 4), (cx, cy + h * .1), (cx + w / 2 - 4, cy - h / 2 + 4)], fill=col(c, a), width=lw, joint="curve")


def person(d, cx, cy, s, c):
    d.ellipse([cx - s * .3, cy - s * .7, cx + s * .3, cy - s * .1], fill=col(c))
    d.pieslice([cx - s * .6, cy, cx + s * .6, cy + s * 1.1], 180, 360, fill=col(c))


def pin(d, cx, cy, s, c):
    d.ellipse([cx - s * .5, cy - s * .8, cx + s * .5, cy + s * .2], fill=col(c))
    d.polygon([(cx - s * .46, cy - s * .12), (cx + s * .46, cy - s * .12), (cx, cy + s * .8)], fill=col(c))
    d.ellipse([cx - s * .19, cy - s * .49, cx + s * .19, cy - s * .11], fill=(*PANEL, 255))


def phone_icon(d, cx, cy, s, c):
    d.rounded_rectangle([cx - s * .4, cy - s * .75, cx + s * .4, cy + s * .75], radius=s * .16, outline=col(c), width=7)
    d.line([(cx - s * .14, cy + s * .55), (cx + s * .14, cy + s * .55)], fill=col(c), width=7)


def card(d, cx, cy, s, c):
    d.rounded_rectangle([cx - s, cy - s * .62, cx + s, cy + s * .62], radius=s * .12, fill=(*PANEL, 245), outline=col(c), width=7)
    d.rectangle([cx - s, cy - s * .34, cx + s, cy - s * .12], fill=col(c))
    for i in range(4):
        d.rounded_rectangle([cx - s * .8 + i * s * .42, cy + s * .18, cx - s * .5 + i * s * .42, cy + s * .3], radius=4, fill=col(c))


def s_hook(d, fx, lt, dur, subs):
    rings(d, CX, 800, lt, RED, n=4, rmax=520, period=1.1, w=5)
    r = random.Random(5)
    for i in range(38):
        ang = r.random() * math.tau; sp = .45 + r.random() * .6
        k = (lt * sp + r.random()) % 1
        x, y = CX + math.cos(ang) * (120 + k * 520), 800 + math.sin(ang) * (90 + k * 430)
        if 330 < y < 1250: envelope(d, x, y, 40 + k * 50, CYAN, 255 * (1 - k * .7), 4)
    n = 274 * eo(prog(lt, 0, .8))
    glitch_text(d, (CX, 700), f"{int(round(n))}M", F("anton", 330), col(WHITE), lt, amt=1.2)
    pill(d, CX, 925, "EMAIL ADDRESSES", F("black", 62), col(WHITE), col(RED))
    tag(d, 1170, "ONE FOOD APP", 70, DARK, GOLD, eback(prog(lt, 1.4, 1.75)))
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 360, "  DATA BREACH  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    sh = int(16 * max(0, 1 - abs(lt - .8) / .3))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}


def s_what(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "DOORDASH", 400, 150, a=255 * q)
    text(d, (CX, 505), "FOOD DELIVERY COMPANY", F("black", 44), col(GREY, 255 * q), spacing=3)
    # server
    for i in range(4):
        y = 640 + i * 120
        p = eo(prog(lt, .3 + i * .12, .7 + i * .12))
        if p <= 0: continue
        hot = lt > 3.0 + i * .2
        panel(d, [560, y, 940, y + 95], RED if hot else CYAN, p)
        for j in range(5):
            on = (int(lt * 7) + i + j) % 3 == 0
            d.ellipse([595 + j * 42, y + 36, 619 + j * 42, y + 60], fill=col(RED if hot else GREEN, 255 if on else 80))
    text(d, (750, 1155), "USER INFORMATION", F("black", 36), col(WHITE, 255 * q))
    # intruder terminal
    panel(d, [90, 700, 400, 940], MAG, q)
    for i, s in enumerate(("> scan", "> probe", "> enter")):
        if lt > 1.2 + i * .7: d.text((125, 750 + i * 65), s, font=F("mono", 42), fill=col(MAG), anchor="lm")
    p = eio(prog(lt, 2.4, 3.1))
    if p > 0:
        arrow(d, 410, 820, 410 + 135 * p, 820, col(RED), w=14, head=36)
    tag(d, 1230 - 0, "BREACH REVEALED LAST WEEK", 40, WHITE, RED, eback(prog(lt, 3.3, 3.7)))
    return {"warp": 1.0}


def s_ai(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "AUTOMATED A.I. TOOLS", 390, 110, MAG, 255 * q)
    cx, cy = CX, 780
    for i in range(10):
        ang = i * math.tau / 10 + lt * .5
        p = eo(prog(lt, .2 + i * .06, .7 + i * .06))
        x, y = cx + math.cos(ang) * 350 * p, cy + math.sin(ang) * 270 * p
        d.line([(cx, cy), (x, y)], fill=col(MAG, 110), width=4)
        k = (lt * 1.6 + i * .17) % 1
        d.ellipse([lerp(cx, x, k) - 10, lerp(cy, y, k) - 10, lerp(cx, x, k) + 10, lerp(cy, y, k) + 10], fill=col(WHITE, 255 * p))
        d.rounded_rectangle([x - 34, y - 34, x + 34, y + 34], radius=12, fill=(*PANEL, 250), outline=col(CYAN, 255 * p), width=4)
        d.text((x, y), ">_", font=F("mono", 28), fill=col(CYAN, 255 * p), anchor="mm")
    s = 150 * (.7 + .3 * eback(prog(lt, 0, .4)))
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=36, fill=(*PANEL, 252), outline=col(MAG), width=9)
    text(d, (cx, cy), "A.I.", F("anton", int(s * .95)), col(WHITE))
    tag(d, 1180, "“USED TO GAIN ACCESS”", 50, DARK, GOLD, eback(prog(lt, 1.8, 2.2)))
    text(d, (CX, 1255), "— PER DOORDASH", F("black", 34), col(GREY, 255 * prog(lt, 2.0, 2.4)))
    return {"warp": 1.6, "tint": (40, 0, 40)}


def s_count(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 370, "BREACH TRACKER", F("black", 40), col(DARK, 255 * q), col(CYAN, 255 * q))
    title(d, "HAVE I BEEN PWNED", 480, 100, a=255 * q)
    panel(d, [90, 590, 990, 1110], CYAN, q)
    n = 273.9 * eio(prog(lt, 1.0, 4.4))
    text(d, (CX, 750), f"{n:.1f}M", F("anton", 230), col(RED))
    text(d, (CX, 910), "EMAIL ADDRESSES IN THE DATA", F("black", 40), col(WHITE, 255 * q))
    for i in range(40):
        x = 135 + i * 21
        h = 20 + 90 * clamp(prog(lt, 1.0, 4.4) * 40 - i) * (.35 + .65 * i / 40)
        d.rectangle([x, 1075 - h, x + 12, 1075], fill=col(mix(CYAN, RED, i / 40)))
    tag(d, 1200, "REPORTED DEC 7", 44, WHITE, (40, 50, 85), eback(prog(lt, 4.4, 4.8)))
    return {"warp": 1.0}


def s_caveat(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "EMAILS ARE NOT PEOPLE", 400, 120, GOLD, 255 * q)
    person(d, 270, 760, 170, CYAN)
    for i in range(3):
        p = eback(prog(lt, .3 + i * .25, .65 + i * .25))
        if p <= 0: continue
        y = 640 + i * 150
        d.line([(390, 780), (620, y)], fill=col(CYAN, 160), width=5)
        envelope(d, 730, y, 170 * p, CYAN, 255, 6)
    text(d, (270, 1000), "1 PERSON", F("black", 40), col(WHITE, 255 * q))
    text(d, (730, 1060), "MANY EMAILS", F("black", 40), col(WHITE, 255 * q))
    st = 2.3
    tag(d, 1180, "NUMBER NOT CONFIRMED", 52, WHITE, RED, eback(prog(lt, st, st + .4)))
    text(d, (CX, 1255), "BY DOORDASH", F("black", 34), col(GREY, 255 * prog(lt, st + .2, st + .6)))
    return {"warp": 0.8}


def s_fields(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "EXPOSED", 390, 150, RED, 255 * q)
    rows = (("NAMES", person, .55), ("EMAILS", None, 1.3), ("PHONE NUMBERS", phone_icon, 2.05), ("DELIVERY ADDRESSES", pin, 3.0))
    for i, (lab, icon, at) in enumerate(rows):
        p = eback(prog(lt, at, at + .35))
        if p <= 0: continue
        y = 580 + i * 180
        x0 = 100 - (1 - p) * 500
        panel(d, [x0, y - 72, x0 + 880, y + 72], RED)
        ix = x0 + 100
        if icon is person: person(d, ix, y - 4, 66, CYAN)
        elif icon is None: envelope(d, ix, y, 105, CYAN, 255, 6)
        elif icon is phone_icon: phone_icon(d, ix, y, 64, CYAN)
        else: pin(d, ix, y, 66, CYAN)
        d.text((x0 + 200, y), lab, font=fit_font(d, lab, "black", 650, 56), fill=col(WHITE), anchor="lm")
    return {"warp": 1.0, "tint": (45, 0, 10)}


def s_spared(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "NOT ACCESSED", 400, 140, GREEN, 255 * q)
    p = eback(prog(lt, .4, .8))
    if p > 0:
        panel(d, [110, 560, 520, 940], GREEN)
        d.arc([270, 620, 360, 720], 180, 360, fill=col(CYAN), width=14)
        for i in range(4):
            text(d, (225 + i * 55, 760), "✱", F("mono", 48), col(WHITE))
        d.rounded_rectangle([190, 715, 440, 805], radius=18, outline=col(CYAN), width=6)
        text(d, (315, 880), "PASSWORDS", F("black", 46), col(WHITE))
        check(d, 470, 590, 38, col(GREEN), w=16, p=prog(lt, .9, 1.4))
    if prog(lt, 1.4, 1.8) > 0:
        panel(d, [560, 560, 970, 940], GREEN)
        card(d, 765, 735, 140, CYAN)
        text(d, (765, 880), "CARD DETAILS", F("black", 46), col(WHITE))
        check(d, 920, 590, 38, col(GREEN), w=16, p=prog(lt, 2.0, 2.5))
    shield(d, CX, 1100, 120 * eback(prog(lt, 2.2, 2.6)))
    text(d, (CX, 1255), "ACCORDING TO DOORDASH", F("black", 34), col(GREY, 255 * q))
    return {"warp": 0.8}


def shield(d, cx, cy, s):
    if s <= 5: return
    pts = [(cx, cy - s), (cx + s * .85, cy - s * .65), (cx + s * .75, cy + s * .3), (cx, cy + s),
           (cx - s * .75, cy + s * .3), (cx - s * .85, cy - s * .65)]
    d.polygon(pts, fill=(*PANEL, 240))
    d.line(pts + [pts[0], pts[1]], fill=col(GREEN), width=11, joint="curve")
    check(d, cx, cy - s * .08, s * .42, col(GREEN), w=18)


def s_phish(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "NEXT RISK: PHISHING", 390, 115, ORANGE, 255 * q)
    # hook swinging
    hx = CX + 230 * math.sin(lt * 1.5); hy = 660 + 25 * math.sin(lt * 3)
    d.line([(hx, 465), (hx, hy)], fill=col(GREY), width=6)
    d.arc([hx - 90, hy - 50, hx, hy + 50], 0, 180, fill=col(WHITE), width=12)
    d.polygon([(hx - 90, hy - 28), (hx - 106, hy + 10), (hx - 72, hy + 8)], fill=col(WHITE))
    p = eback(prog(lt, 1.8, 2.2))
    if p > 0:
        panel(d, [110, 780, 970, 1120], ORANGE)
        pin(d, 185, 855, 55, RED)
        d.text((250, 845), "UNKNOWN SENDER", font=F("bold", 38), fill=col(GREY), anchor="lm")
        for i, s in enumerate(("“Hi! About your order to", " [YOUR HOME ADDRESS]…", " verify your account now.”")):
            if lt > 2.2 + i * .5:
                d.text((160, 930 + i * 65), s, font=F("black" if i == 1 else "semi", 46), fill=col(GOLD if i == 1 else WHITE), anchor="lm")
    tag(d, 1210, "SOUNDS VERY REAL", 54, WHITE, RED, eback(prog(lt, 3.9, 4.3)))
    return {"warp": 0.9, "tint": (45, 18, 0)}


def s_links(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    pill(d, CX, 360, "STAY SAFE  ·  1", F("black", 46), col(DARK, 255 * q), col(GREEN, 255 * q))
    d.rounded_rectangle([280, 450, 800, 1120], radius=60, fill=(*PANEL, 250), outline=col(CYAN, 255 * q), width=8)
    d.rounded_rectangle([470, 478, 610, 508], radius=14, fill=col((60, 70, 100)))
    panel(d, [320, 580, 760, 860], ORANGE, q)
    text(d, (540, 650), "⚠ VERIFY YOUR", F("mono", 40), col(WHITE, 255 * q))
    text(d, (540, 710), "ACCOUNT", F("mono", 40), col(WHITE, 255 * q))
    pill(d, 540, 795, "TAP HERE", F("black", 40), col(WHITE), col((40, 90, 220)))
    p = prog(lt, 1.0, 1.4)
    if p > 0:
        r = 170 * eback(p)
        d.ellipse([540 - r, 790 - r, 540 + r, 790 + r], outline=col(RED), width=24)
        d.line([(540 - r * .7, 790 - r * .7), (540 + r * .7, 790 + r * .7)], fill=col(RED), width=24)
    title(d, "DON'T TAP SURPRISE LINKS", 1200, 84, a=255 * eo(prog(lt, .5, .9)))
    return {"warp": 1.0}


def s_codes(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    pill(d, CX, 360, "STAY SAFE  ·  2", F("black", 46), col(DARK, 255 * q), col(GREEN, 255 * q))
    title(d, "NEVER SHARE", 500, 150, RED, 255 * q)
    for i, ch in enumerate("482913"):
        p = eback(prog(lt, .3 + i * .1, .6 + i * .1))
        if p <= 0: continue
        x = 190 + i * 140
        panel(d, [x - 60, 640, x + 60, 800], CYAN)
        text(d, (x, 720), ch if lt < 1.8 else "•", F("mono", int(80 * p)), col(WHITE))
    text(d, (CX, 870), "SIGN-IN CODE  ·  PASSWORD", F("black", 46), col(WHITE, 255 * q))
    p = eback(prog(lt, 2.4, 2.8))
    if p > 0:
        rings(d, CX, 1050, lt, ORANGE, n=3, rmax=200, period=1.0, w=4)
        phone_icon(d, CX, 1050, 100 * p, ORANGE)
    tag(d, 1200, "EVEN IF THEY KNOW YOUR NAME", 44, DARK, GOLD, eback(prog(lt, 2.9, 3.3)))
    return {"warp": 1.0}


def s_lock(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    pill(d, CX, 360, "STAY SAFE  ·  3", F("black", 46), col(DARK, 255 * q), col(GREEN, 255 * q))
    s = 300
    close = eio(prog(lt, .5, 1.1)); cy = 720; lift = 80 * (1 - close)
    rings(d, CX, cy, lt, GREEN, n=3, rmax=420, period=2.0, w=3)
    d.arc([CX - 110, cy - 255 - lift, CX + 110, cy - 35 - lift], 180, 360, fill=col(GREEN), width=36)
    d.line([(CX - 92, cy - 145 - lift), (CX - 92, cy - 50)], fill=col(GREEN), width=36)
    d.line([(CX + 92, cy - 145 - lift), (CX + 92, cy - 50 - lift)], fill=col(GREEN), width=36)
    d.rounded_rectangle([CX - 170, cy - 60, CX + 170, cy + 200], radius=34, fill=(*PANEL, 252), outline=col(GREEN), width=12)
    check(d, CX, cy + 70, 75, col(GREEN), w=26, p=prog(lt, 1.1, 1.6))
    for i, lab in enumerate(("TWO-STEP VERIFICATION", "PASSKEYS")):
        p = eback(prog(lt, .8 + i * 1.0, 1.2 + i * 1.0))
        tag(d, 1060 + i * 135, lab, 56, DARK if i else WHITE, GREEN if i else (30, 80, 200), p)
    return {"warp": 1.0, "tint": (0, 30, 15)}


def s_ask(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "USED DOORDASH?", 410, 130, a=255 * q)
    panel(d, [100, 580, 980, 900], CYAN, q)
    text(d, (CX, 650), "haveibeenpwned.com", F("mono", 56), col(CYAN, 255 * q))
    d.rounded_rectangle([150, 730, 760, 840], radius=20, fill=(0, 0, 0, 255), outline=col(GREY), width=4)
    typed = "you@example.com"[:int(max(0, lt - .5) * 12)]
    d.text((180, 785), typed + ("|" if int(lt * 3) % 2 == 0 else ""), font=F("mono", 42), fill=col(WHITE), anchor="lm")
    s = 1 + .06 * math.sin(lt * 8)
    pill(d, 865, 785, "CHECK", F("black", int(38 * s)), col(DARK), col(GREEN), padx=20, pady=24)
    tag(d, 1060, "CHECK YOUR EMAIL", 70, DARK, GOLD, eback(prog(lt, 1.2, 1.6)))
    return {"warp": 1.2}


V1S = {"hook": s_hook, "what": s_what, "ai": s_ai, "count": s_count, "caveat": s_caveat, "fields": s_fields,
       "spared": s_spared, "phish": s_phish, "links": s_links, "codes": s_codes, "lock": s_lock, "ask": s_ask,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
