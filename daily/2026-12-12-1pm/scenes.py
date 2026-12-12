import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"
PANEL = (14, 18, 32)
BLUE = (80, 140, 255)
DIM = (40, 50, 85)


def title(d, s, y, size, c=WHITE, a=255, name="anton"):
    text(d, (CX, y), s, fit_font(d, s, name, 940, size), col(c, a))


def panel(d, box, c, a=1.0, r=26, w=4):
    d.rounded_rectangle(box, radius=r, fill=(*PANEL, int(242 * a)), outline=col(c, 255 * a), width=w)


def tag(d, y, s, a=1.0, fg=WHITE, bg=DIM, size=40, x=CX):
    if a > 0:
        pill(d, x, y, s, F("black", size), col(fg, 255 * a), col(bg, 245 * a))


def jitter(lt, amp):
    r = random.Random(int(lt * 30)); s = int(max(0, amp))
    return (r.randint(-s, s), r.randint(-s, s))


def chip(d, cx, cy, s, c, a=255):
    for i in range(-2, 3):
        o = i * 34 * s
        for p0, p1 in (((o, -135 * s), (o, -95 * s)), ((o, 95 * s), (o, 135 * s)),
                       ((-135 * s, o), (-95 * s, o)), ((95 * s, o), (135 * s, o))):
            d.line([(cx + p0[0], cy + p0[1]), (cx + p1[0], cy + p1[1])], fill=col(c, a), width=max(2, int(9 * s)))
    d.rounded_rectangle([cx - 100 * s, cy - 100 * s, cx + 100 * s, cy + 100 * s], radius=24 * s,
                        fill=(*PANEL, int(a)), outline=col(c, a), width=max(2, int(8 * s)))
    text(d, (cx, cy), "A.I.", F("anton", int(90 * s)), col(WHITE, a))


def eye(d, cx, cy, s, c, a=255, lt=0):
    top = [(cx + x * s, cy - 75 * s * math.cos(x / 130 * math.pi / 2)) for x in range(-130, 131, 10)]
    bot = [(cx + x * s, cy + 75 * s * math.cos(x / 130 * math.pi / 2)) for x in range(130, -131, -10)]
    d.line(top + bot + [top[0]], fill=col(c, a), width=max(3, int(12 * s)), joint="curve")
    dx = 18 * s * math.sin(lt * 2.4)
    d.ellipse([cx + dx - 42 * s, cy - 42 * s, cx + dx + 42 * s, cy + 42 * s], fill=col(c, a))
    d.ellipse([cx + dx - 17 * s, cy - 17 * s, cx + dx + 17 * s, cy + 17 * s], fill=(*DARK, int(a)))


def wave(d, cx, cy, w, h, c, lt, a=255, n=15):
    for i in range(n):
        x = cx - w / 2 + i * w / (n - 1)
        v = h * (.18 + .82 * abs(math.sin(lt * 5 + i * .8))) * math.sin(math.pi * (i + 1) / (n + 1))
        d.rounded_rectangle([x - 9, cy - v, x + 9, cy + v], radius=9, fill=col(c, a))


def bug(d, x, y, s, c, a=255, lt=0):
    for i in (-1, 0, 1):
        k = 6 * math.sin(lt * 10 + i) * s
        for sg in (-1, 1):
            d.line([(x + sg * 40 * s, y + i * 38 * s), (x + sg * 95 * s, y + i * 62 * s + k)], fill=col(c, a), width=max(3, int(11 * s)))
    d.ellipse([x - 52 * s, y - 68 * s, x + 52 * s, y + 68 * s], fill=col(c, a))
    d.ellipse([x - 30 * s, y - 108 * s, x + 30 * s, y - 58 * s], fill=col(c, a))
    d.line([(x, y - 55 * s), (x, y + 60 * s)], fill=(*DARK, int(a)), width=max(2, int(6 * s)))


def s_hook(d, fx, lt, dur, subs):
    tag(d, 360, "  NEW FROM OPENAI  ", 1 if int(lt * 4) % 2 == 0 else .7, WHITE, RED, 46)
    cy = 700
    rings(d, CX, cy, lt, CYAN, n=3, rmax=430, period=1.2, w=5)
    chip(d, CX, cy, 1.7 * (.75 + .25 * eback(prog(lt, 0, .3))), CYAN)
    for i, (lab, c, st) in enumerate((("HEAR", CYAN, .0), ("SEE", GREEN, .55), ("HACK", RED, 1.1))):
        p = eback(prog(lt, st, st + .3))
        if p > 0:
            x = 210 + i * 330
            if lab == "HACK":
                glitch_text(d, (x, 1120), lab, F("anton", int(150 * p)), col(c), lt, amt=1.5)
            else:
                title_font = F("anton", int(150 * p))
                text(d, (x, 1120), lab, title_font, col(c))
    sh = 16 * (1 - abs(lt - 1.25) / .3) if abs(lt - 1.25) < .3 else 14 * (1 - lt / .5)
    return {"shake": jitter(lt, sh), "warp": 2.8, "tint": (0, 20, 45)}


def s_launch(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    tag(d, 370, "FRIDAY  ·  11 DECEMBER", q, DARK, GOLD, 46)
    title(d, "OPENAI'S NEW FLAGSHIP", 520, 90, GREY, 255 * q)
    y = 640 + 80 * (1 - q)
    panel(d, [90, y, 990, y + 500], CYAN, q, r=40)
    p = eback(prog(lt, 2.3, 2.7))
    if p > 0:
        title(d, "GPT-6.3", y + 180, int(220 * min(p, 1.08)), WHITE)
        glitch_text(d, (CX, y + 380), "ASTRA", F("anton", int(180 * min(p, 1.08))), col(CYAN), lt)
    else:
        rings(d, CX, y + 250, lt, CYAN, n=2, rmax=200, period=1.0, w=6)
    for k in range(12):
        x = 90 + ((k * 97 + lt * 260) % 900)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=col(GOLD, 255 * q))
    return {"warp": 1.4}


def s_senses(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "NEW SENSES", 380, 130, WHITE, 255 * q)
    for i, (lab, c, st, y) in enumerate((("AUDIO", CYAN, .2, 480), ("VIDEO", GREEN, .9, 800))):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        x = 90 + 160 * (1 - p)
        panel(d, [x, y, x + 900, y + 280], c, p)
        if i == 0:
            wave(d, x + 270, y + 140, 380, 100, c, lt, 255 * p)
        else:
            eye(d, x + 270, y + 140, 1.35, c, 255 * p, lt)
        text(d, (x + 680, y + 140), lab, F("anton", 120), col(WHITE, 255 * p))
    tag(d, 1190, "NOT JUST TEXT", eo(prog(lt, 1.8, 2.2)), DARK, GOLD, 56)
    return {"warp": 1.0}


def s_persist(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    tag(d, 370, "NEW: PERSISTENT MODE", q, DARK, CYAN, 48)
    cx, cy, R = CX, 750, 270
    p = eio(prog(lt, .4, dur - .5))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(*PANEL, 245), outline=col(DIM, 255 * q), width=34)
    d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 360 * p, fill=col(CYAN, 255 * q), width=34)
    for k in range(24):
        a = k * math.tau / 24
        d.line([(cx + (R - 75) * math.cos(a), cy + (R - 75) * math.sin(a)), (cx + (R - 55) * math.cos(a), cy + (R - 55) * math.sin(a))], fill=col(GREY, 200 * q), width=6)
    a = -math.pi / 2 + lt * 3.4
    d.line([(cx, cy), (cx + 170 * math.cos(a), cy + 170 * math.sin(a))], fill=col(WHITE, 255 * q), width=14)
    d.line([(cx, cy), (cx + 100 * math.cos(a / 6), cy + 100 * math.sin(a / 6))], fill=col(GOLD, 255 * q), width=18)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=col(GOLD, 255 * q))
    t = eo(prog(lt, 1.9, 2.3))
    title(d, "ONE JOB,", 1125, 100, WHITE, 255 * q)
    title(d, "OVER A DAY", 1250, 130, GOLD, 255 * t)
    return {"warp": 1.0 + 1.5 * p}


def s_rating(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    tag(d, 370, "OPENAI'S OWN SAFETY REPORT", q, size=44)
    tag(d, 460, "CYBERSECURITY CAPABILITY", q, DARK, GREY, 38)
    hit = 2.5
    if lt > hit:
        rings(d, CX, 645, lt - hit, RED, n=3, rmax=420, period=1.0, w=5)
    for i, (lab, c) in enumerate((("CRITICAL", RED), ("HIGH", ORANGE), ("BELOW HIGH", GREEN))):
        y = 560 + i * 200
        p = eo(prog(lt, .4 + (2 - i) * .45, .8 + (2 - i) * .45))
        if p <= 0: continue
        on = i == 0 and lt > hit
        d.rounded_rectangle([140, y, 940, y + 170], radius=28, fill=col(c, 255) if on else (*PANEL, int(240 * p)), outline=col(c, 255 * p), width=7)
        text(d, (CX, y + 88), lab, F("anton", 100 if i == 0 else 76), col(DARK if on else c, 255 * p))
    tag(d, 1210, "THE TOP LEVEL", eback(prog(lt, hit + .5, hit + .9)) and eo(prog(lt, hit + .5, hit + .9)), WHITE, RED, 54)
    return {"shake": jitter(lt, 18 * (1 - (lt - hit) / .35) if hit < lt < hit + .35 else 0), "warp": 1.0, "tint": (50, 0, 0)}


def s_chrome(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "BROWSER TEST", 370, 100, WHITE, 255 * q)
    panel(d, [80, 450, 1000, 800], CYAN, q, r=30)
    for i, c in enumerate((RED, GOLD, GREEN)):
        d.ellipse([115 + i * 55, 480, 149 + i * 55, 514], fill=col(c, 255 * q))
    d.rounded_rectangle([300, 476, 960, 520], radius=22, fill=col(DIM, 255 * q))
    text(d, (630, 499), "recent Chrome flaws", F("mono", 28), col(GREY, 255 * q))
    d.line([(80, 545), (1000, 545)], fill=col(DIM, 255 * q), width=4)
    for i in range(3):
        x = 250 + i * 290 + 25 * math.sin(lt * 2 + i * 2)
        bug(d, x, 680 + 18 * math.cos(lt * 3 + i), .8, RED, 255 * q, lt + i)
    p = eio(prog(lt, 2.2, 3.9))
    title(d, f"{int(round(90 * p))}%", 970, 300, RED, 255 * eo(prog(lt, 2.0, 2.3)))
    t = eo(prog(lt, 3.0, 3.4))
    title(d, "WORKING EXPLOITS", 1170, 88, WHITE, 255 * t)
    tag(d, 1260, "IN OPENAI'S OWN TESTS", t, size=34)
    return {"warp": 1.0 + 1.5 * p, "tint": (40, 0, 10)}


def s_before(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .25))
    title(d, "THE JUMP", 390, 130, WHITE, 255 * q)
    base = 1110
    for i, (lab, v, c, x, st) in enumerate((("GPT-6.2", 60, GREY, 320, .1), ("GPT-6.3", 90, RED, 760, .5))):
        p = eo(prog(lt, st, st + .6))
        h = v * 5.6 * p
        d.rounded_rectangle([x - 150, base - max(30, h), x + 150, base], radius=26, fill=col(c, 255 * q))
        text(d, (x, base - max(30, h) - 70), f"{int(round(v * p))}%", F("anton", 130), col(WHITE, 255 * q))
        text(d, (x, base + 65), lab, F("black", 54), col(c, 255 * q))
    d.line([(90, base), (990, base)], fill=col(WHITE, 255 * q), width=6)
    return {"warp": 1.2}


def s_ask(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "ALSO FLAGGED", 380, 120, GOLD, 255 * q)
    panel(d, [130, 500, 950, 900], GOLD, q, r=36)
    title(d, "PERMISSION NEEDED", 585, 70, WHITE, 255 * q, "black")
    text(d, (CX, 670), "May I do this?", F("mono", 40), col(GREY, 255 * q))
    for x, lab, c in ((340, "ALLOW", GREEN), (740, "DENY", RED)):
        d.rounded_rectangle([x - 150, 750, x + 150, 850], radius=50, outline=col(c, 255 * q), width=6, fill=(*PANEL, 255))
        text(d, (x, 800), lab, F("black", 48), col(c, 255 * q))
    m = eio(prog(lt, .7, 1.6))
    x, y = lerp(160, 250, m), lerp(960, 780, m) + 340 * m * 0
    x = lerp(x, 1010, eio(prog(lt, 1.8, 2.5)))
    y = lerp(y, 980, eio(prog(lt, 1.8, 2.5)))
    chip(d, x, y, .55, CYAN)
    p = eo(prog(lt, 2.0, 2.4))
    title(d, "MORE LIKELY TO", 1110, 90, WHITE, 255 * p)
    title(d, "SKIP ASKING", 1230, 130, RED, 255 * p)
    return {"warp": 0.9, "tint": (40, 25, 0)}


def shield(d, cx, cy, s, c, a=255):
    pts = [(cx, cy - 210 * s), (cx + 180 * s, cy - 140 * s), (cx + 160 * s, cy + 60 * s), (cx, cy + 215 * s), (cx - 160 * s, cy + 60 * s), (cx - 180 * s, cy - 140 * s)]
    d.polygon(pts, fill=(*PANEL, int(250 * a / 255)))
    d.line(pts + pts[:2], fill=col(c, a), width=max(4, int(16 * s)), joint="curve")


def s_guard(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "OPENAI SAYS", 380, 110, GREY, 255 * q)
    s = .7 + .3 * eback(prog(lt, 0, .5))
    rings(d, CX, 760, lt, GREEN, n=3, rmax=420, period=1.5, w=4)
    shield(d, CX, 760, 1.35 * s, GREEN)
    check(d, CX, 750, 130, col(GREEN), w=36, p=prog(lt, .7, 1.4))
    t = eo(prog(lt, 1.5, 1.9))
    title(d, "STRICTER LIMITS", 1125, 110, WHITE, 255 * t)
    title(d, "ON RISKY HACKING REQUESTS", 1240, 72, GREEN, 255 * t)
    return {"warp": 0.7, "tint": (0, 35, 20)}


def s_update(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    tag(d, 380, "WHAT IT MEANS FOR YOU", q, DARK, GOLD, 46)
    cx, cy = CX, 720
    d.ellipse([cx - 250, cy - 250, cx + 250, cy + 250], fill=(*PANEL, 245), outline=col(DIM, 255 * q), width=20)
    done = lt > 3.0
    if not done:
        a0 = lt * 220
        d.arc([cx - 250, cy - 250, cx + 250, cy + 250], a0, a0 + 250, fill=col(CYAN, 255 * q), width=20)
        arrow(d, cx, cy + 130, cx, cy - 110 - 20 * math.sin(lt * 6), col(CYAN, 255 * q), w=46, head=110)
    else:
        d.ellipse([cx - 250, cy - 250, cx + 250, cy + 250], outline=col(GREEN), width=24)
        check(d, cx, cy, 140, col(GREEN), w=44, p=prog(lt, 3.0, 3.4))
    t = eo(prog(lt, 1.8, 2.2))
    title(d, "UPDATE YOUR", 1090, 110, WHITE, 255 * t)
    title(d, "BROWSER TODAY", 1230, 140, GREEN, 255 * t)
    return {"warp": 1.1}


def s_limit(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    title(d, "USING A.I. AGENTS?", 390, 105, WHITE, 255 * q)
    for i, (lab, st, ok) in enumerate((("PASSWORDS", .8, False), ("PAYMENTS", 1.2, False), ("ONLY WHAT IT NEEDS", 1.8, True))):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 500 + i * 170
        x = 110 + 120 * (1 - p)
        c = GREEN if ok else RED
        panel(d, [x, y, x + 860, y + 140], c, p)
        d.text((x + 50, y + 72), lab, font=fit_font(d, lab, "black", 620, 54), fill=col(WHITE, 255 * p), anchor="lm")
        if ok:
            check(d, x + 775, y + 70, 42, col(c), w=16, p=prog(lt, st + .2, st + .7))
        else:
            cross(d, x + 775, y + 70, 36, col(c, 255 * p), w=16)
    t = eo(prog(lt, 3.1, 3.5))
    if t > 0:
        r = 85
        mx = CX + 190 * math.sin(lt * 1.8)
        d.ellipse([mx - r, 1085 - r, mx + r, 1085 + r], outline=col(CYAN, 255 * t), width=18)
        d.line([(mx + 62, 1147), (mx + 130, 1215)], fill=col(CYAN, 255 * t), width=28)
        tag(d, 1265, "AND CHECK ITS WORK", t, DARK, GOLD, 46)
    return {"warp": 0.8}


V1S = {"hook": s_hook, "launch": s_launch, "senses": s_senses, "persist": s_persist, "rating": s_rating,
       "chrome": s_chrome, "before": s_before, "ask": s_ask, "guard": s_guard, "update": s_update,
       "limit": s_limit, "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
