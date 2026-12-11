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
    pill(d, x, y, s, F("black", size), col(fg, 255 * a), col(bg, 245 * a))


def star(d, cx, cy, R, c, a=255, rot=0.0):
    pts = []
    for i in range(10):
        ang = rot - math.pi / 2 + i * math.pi / 5
        rr = R if i % 2 == 0 else R * .43
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col(c, a))


def chip(d, cx, cy, s, c, a=255):
    for i in range(-2, 3):
        o = i * 34 * s
        for x0, y0, x1, y1 in ((o, -135, o, -95), (o, 95, o, 135), (-135, o, -95, o), (95, o, 135, o)):
            xx0, yy0 = (x0 if x0 == o else x0 * s), (y0 if y0 == o else y0 * s)
            xx1, yy1 = (x1 if x1 == o else x1 * s), (y1 if y1 == o else y1 * s)
            d.line([(cx + xx0, cy + yy0), (cx + xx1, cy + yy1)], fill=col(c, a), width=max(2, int(9 * s)))
    d.rounded_rectangle([cx - 100 * s, cy - 100 * s, cx + 100 * s, cy + 100 * s], radius=24 * s,
                        fill=(*PANEL, int(a)), outline=col(c, a), width=max(2, int(8 * s)))
    text(d, (cx, cy), "A.I.", F("anton", max(10, int(90 * s))), col(WHITE, a))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .6
    pill(d, CX, 350, "  JUST ANNOUNCED  ", F("black", 46), col(WHITE), col(RED, 255 * a))
    cy = 690
    rings(d, CX, cy, lt, GOLD, n=3, rmax=430, period=1.3, w=5)
    for k in range(16):
        ang = k * math.tau / 16 + lt * .6
        d.line([(CX + 250 * math.cos(ang), cy + 250 * math.sin(ang)),
                (CX + 340 * math.cos(ang), cy + 340 * math.sin(ang))], fill=col(GOLD, 150), width=8)
    s = .75 + .25 * eback(prog(lt, 0, .35))
    star(d, CX, cy, 220 * s, GOLD, rot=.12 * math.sin(lt * 3))
    title(d, "PERSON OF", 1050, 130)
    glitch_text(d, (CX, 1200), "THE YEAR", F("anton", 170), col(GOLD), lt, amt=1.2)
    sh = int(14 * max(0, 1 - lt / .8))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.8, "tint": (45, 30, 0)}


def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    tag(d, 360, "TIME  ·  PERSON OF THE YEAR 2026", q, DARK, GOLD, 38)
    y = 450 + 60 * (1 - q)
    panel(d, [90, y, 990, y + 470], GOLD, q, r=36)
    star(d, CX, y + 100, 60, GOLD, 255 * q, lt)
    title(d, "DARIO", y + 245, 140, WHITE, 255 * q)
    title(d, "AMODEI", y + 385, 150, CYAN, 255 * q)
    p = eo(prog(lt, 1.4, 1.8))
    if p > 0:
        tag(d, 1030, "CEO OF ANTHROPIC", p, size=56)
    p = eback(prog(lt, 2.8, 3.2))
    if p > 0:
        pill(d, CX, 1180, "MAKER OF CLAUDE", F("anton", max(10, int(82 * p))), col(DARK), col(GREEN), padx=44, pady=22)
    return {"warp": 1.1}


def s_cite(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "TIME'S REASON", 380, 100, GREY, 255 * q)
    tilt = math.sin(lt * 1.9) * .13
    cx, cy = CX, 640
    d.polygon([(cx, cy), (cx - 80, 1030), (cx + 80, 1030)], outline=col(GREY, 255 * q), fill=(*PANEL, 255), width=7)
    ends = []
    for sgn in (-1, 1):
        ends.append((cx + sgn * 310 * math.cos(tilt), cy + sgn * 310 * math.sin(tilt)))
    d.line([ends[0], ends[1]], fill=col(WHITE, 255 * q), width=14)
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=col(GOLD, 255 * q))
    for (x, y), lab, c, st in ((ends[0], "PROMISE", GREEN, .9), (ends[1], "RISKS", RED, 1.9)):
        p = eback(prog(lt, st, st + .35))
        d.line([(x, y), (x - 130, y + 220)], fill=col(c, 255 * q), width=6)
        d.line([(x, y), (x + 130, y + 220)], fill=col(c, 255 * q), width=6)
        d.chord([x - 150, y + 150, x + 150, y + 290], 0, 180, fill=(*PANEL, 255), outline=col(c, 255 * q), width=9)
        if p > 0:
            pill(d, x, y + 340, lab, F("anton", max(10, int(80 * p))), col(DARK), col(c), padx=30, pady=18)
    t = eo(prog(lt, 2.6, 3.0))
    tag(d, 1190, "“GIVING VOICE” TO BOTH", t, size=46)
    return {"warp": 0.8}


def s_author(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    tag(d, 370, "TIME EDITOR IN CHIEF  ·  SAM JACOBS", q, size=38)
    panel(d, [80, 470, 1000, 1220], CYAN, q, r=40)
    text(d, (200, 590), "“", F("anton", 260), col(CYAN, 255 * q))
    for i, (ln, c, st) in enumerate((("THE AUTHOR", WHITE, .5), ("OF THIS", WHITE, 1.3), ("DIZZYING", GOLD, 2.0), ("MOMENT", GOLD, 2.5))):
        p = eo(prog(lt, st, st + .3))
        if p > 0:
            title(d, ln, 690 + i * 145 + 40 * (1 - p), 130, c, 255 * p)
    return {"warp": 1.6}


def person(d, x, y, s, c, a=255):
    d.ellipse([x - 34 * s, y - 80 * s, x + 34 * s, y - 12 * s], fill=col(c, a))
    d.pieslice([x - 66 * s, y - 2 * s, x + 66 * s, y + 130 * s], 180, 360, fill=col(c, a))


def s_solo(d, fx, lt, dur, subs):
    t2 = subs[1] if len(subs) > 1 else dur * .55
    s2 = eio(prog(lt, t2 - .2, t2 + .4))
    q = eo(prog(lt, 0, .35))
    if s2 < .5:
        a = 255 * q * (1 - 2 * s2)
        title(d, "2025", 400, 150, GREY, a)
        for i in range(8):
            p = eback(prog(lt, .15 + i * .12, .45 + i * .12))
            if p > 0:
                person(d, 210 + (i % 4) * 220, 660 + (i // 4) * 240, p, GOLD if i == 5 else CYAN, a)
        pill(d, CX, 1180, "SHARED: “ARCHITECTS OF A.I.”", F("black", 46), col(WHITE, a), col(DIM, a * .96))
    else:
        p = (s2 - .5) * 2
        title(d, "2026", 400, 150, GOLD, 255 * p)
        rings(d, CX, 780, lt, GOLD, n=3, rmax=400, period=1.5, w=5)
        person(d, CX, 760, 2.4 + .8 * eback(p), GOLD)
        tag(d, 1180, "HONORED ON HIS OWN", p, DARK, GOLD, 54)
    return {"warp": 1.2}


def s_ipo(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "FIRST, WALL STREET", 390, 105, WHITE, 255 * q)
    y = 500
    panel(d, [260, y, 820, y + 560], CYAN, q, r=40)
    d.rounded_rectangle([260, y, 820, y + 140], radius=40, fill=col(RED, 255 * q))
    text(d, (CX, y + 72), "NOVEMBER", F("black", 66), col(WHITE, 255 * q))
    s = eback(prog(lt, 1.6, 2.0))
    if s > 0:
        text(d, (CX, y + 345), "19", F("anton", max(10, int(330 * s))), col(WHITE))
    p = eo(prog(lt, 2.2, 2.6))
    tag(d, 1180, "ANTHROPIC LISTS ON NASDAQ", p, DARK, GOLD, 46)
    return {"warp": 1.0}


def s_value(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    tag(d, 370, "VALUE AT FIRST TRADE", q, size=44)
    p = eio(prog(lt, .1, 1.7))
    rings(d, CX, 780, lt, GREEN, n=3, rmax=430, period=1.7, w=3)
    text(d, (CX, 650), "ABOUT", F("black", 70), col(GOLD, 255 * q))
    title(d, f"${1.5 * p:.1f}", 850, 340, WHITE, 255 * q)
    title(d, "TRILLION", 1090, 170, GREEN, 255 * q)
    return {"warp": 1.0 + 3 * p}


def s_mythos(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    panel(d, [80, 400, 1000, 1020], RED, q, r=30)
    for i, c in enumerate((RED, GOLD, GREEN)):
        d.ellipse([120 + i * 60, 440, 156 + i * 60, 476], fill=col(c, 255 * q))
    d.line([(80, 510), (1000, 510)], fill=col((90, 40, 60), 255 * q), width=3)
    r = random.Random(7)
    for i in range(8):
        y = 560 + i * 56
        p = prog(lt, .2 + i * .22, .5 + i * .22)
        x = 130
        for k in range(4):
            w = 60 + r.random() * 150
            if x + w * p > 950: break
            c = RED if (i + k) % 5 == 0 else GREEN
            d.rounded_rectangle([x, y, x + max(1, w * p), y + 18], radius=9, fill=col(c, 210 * q * p))
            x += w + 24
    s = eback(prog(lt, 1.2, 1.55))
    if s > 0:
        pill(d, CX, 760, "MYTHOS", F("anton", max(10, int(180 * s))), col(WHITE), col(RED, 245), padx=50, pady=40)
    t = eo(prog(lt, 2.2, 2.6))
    title(d, "ALARM OVER", 1135, 90, WHITE, 255 * t)
    title(d, "A.I. HACKING", 1245, 105, RED, 255 * t)
    sh = int(16 * max(0, 1 - abs(lt - 1.4) / .25))
    rr = random.Random(int(lt * 30))
    return {"shake": (rr.randint(-sh, sh), rr.randint(-sh, sh)), "warp": 1.4, "tint": (45, 0, 10)}


def s_pentagon(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "THE CLASH", 380, 130, WHITE, 255 * q)
    x = lerp(-200, 260, eo(prog(lt, 0, .5)))
    pts = [(x + 190 * math.cos(-math.pi / 2 + i * math.tau / 5), 660 + 190 * math.sin(-math.pi / 2 + i * math.tau / 5)) for i in range(5)]
    d.polygon(pts, fill=(*PANEL, 250), outline=col(GOLD), width=12)
    text(d, (x, 665), "PENTAGON", F("black", 44), col(WHITE))
    x2 = lerp(1280, 820, eo(prog(lt, 0, .5)))
    chip(d, x2, 660, 1.35, CYAN)
    s = eback(prog(lt, .6, .95))
    if s > 0:
        glitch_text(d, (CX, 660), "VS", F("anton", max(10, int(150 * s))), col(RED), lt)
    tag(d, 940, "OVER MILITARY USE", eo(prog(lt, 1.3, 1.7)), DARK, GOLD, 48)
    for i, (lab, st) in enumerate((("SURVEILLANCE", 2.0), ("AUTONOMOUS WEAPONS", 2.6))):
        p = eo(prog(lt, st, st + .35))
        if p > 0:
            y = 1020 + i * 130
            panel(d, [130 + 80 * (1 - p), y, 950 + 80 * (1 - p), y + 108], RED, p)
            text(d, (CX + 80 * (1 - p), y + 55), lab, F("black", 50), col(WHITE, 255 * p))
    return {"warp": 0.9}


def bubble(d, box, c, a, tail_x):
    panel(d, box, c, a, r=44, w=7)
    d.polygon([(tail_x - 40, box[3] - 4), (tail_x + 40, box[3] - 4), (tail_x - 60, box[3] + 80)], fill=col(c, 255 * a))


def s_critics(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "NOT EVERYONE CHEERS", 380, 95, RED, 255 * q)
    p = eback(prog(lt, .5, .9))
    if p > 0:
        bubble(d, [90, 480, 990, 830], MAG, min(1, p), 300)
        text(d, (CX, 570), "THE ACCUSATION", F("black", 38), col(GREY))
        title(d, "“FEARMONGERING”", 710, int(125 * min(p, 1.06)), WHITE)
    t = eo(prog(lt, 1.4, 1.8))
    tag(d, 975, "CRITICS INCLUDING DAVID SACKS", t, size=42)
    t = eo(prog(lt, 2.7, 3.1))
    if t > 0:
        panel(d, [130, 1070, 950, 1240], GOLD, t)
        text(d, (CX, 1120), "THE CLAIM: IT IS A WAY TO", F("bold", 36), col(GREY, 255 * t))
        text(d, (CX, 1185), "SHAPE THE RULES", F("black", 56), col(GOLD, 255 * t))
    return {"warp": 0.8, "tint": (30, 0, 25)}


def s_owner(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "WORTH KNOWING", 370, 90, GOLD, 255 * q)
    boxes = (("MARC BENIOFF", "OWNS TIME", CYAN, .2, 460), ("SALESFORCE", "HE IS ITS CEO", BLUE, 1.5, 750), ("ANTHROPIC", "SALESFORCE INVESTED", GREEN, 2.6, 1040))
    for i, (nm, sub, c, st, y) in enumerate(boxes):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        if i:
            arrow(d, CX, y - 90, CX, y - 90 + 82 * p, col(c), w=14, head=34)
        panel(d, [150, y, 930, y + 195], c, p)
        text(d, (CX, y + 72), nm, F("anton", 84), col(WHITE, 255 * p))
        text(d, (CX, y + 152), sub, F("black", 36), col(c, 255 * p))
    return {"warp": 0.8}


def s_lesson(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    for i, (lab, c, st) in enumerate((("BUSINESS", GREEN, 0), ("DEFENSE", GOLD, .2), ("POLITICS", MAG, .4), ("SECURITY", RED, .6))):
        p = eback(prog(lt, st, st + .35))
        if p <= 0: continue
        x, y = (270, 810)[i % 2], (430, 1170)[i // 2]
        d.line([(CX, 800), (lerp(CX, x, min(1, p)), lerp(800, y, min(1, p)))], fill=col(c, 220), width=8)
        pill(d, x, y, lab, F("black", max(10, int(52 * p))), col(WHITE), col(PANEL, 255), padx=36, pady=28, outline=col(c))
    rings(d, CX, 800, lt, CYAN, n=3, rmax=330, period=1.3, w=4)
    chip(d, CX, 800, 1.5, CYAN, 255 * q)
    return {"warp": 1.8}


def s_judge(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "YOUR FILTER", 380, 120, WHITE, 255 * q)
    for i, (lab, sub, c, st) in enumerate((("WHAT THEY DO", "PRODUCTS · SAFEGUARDS · CONTRACTS", GREEN, .5), ("WHAT THEY SAY", "SPEECHES · COVERS · PROMISES", GREY, 2.2))):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 520 + i * 350
        x = 80 + 110 * (1 - p)
        panel(d, [x, y, x + 920, y + 290], c, p, w=7 if i == 0 else 4)
        d.text((x + 50, y + 100), lab, font=F("anton", 96), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((x + 50, y + 220), sub, font=fit_font(d, sub, "bold", 820, 38), fill=col(c, 255 * p), anchor="lm")
        if i == 0:
            check(d, x + 810, y + 100, 60, col(GREEN), w=22, p=prog(lt, st + .4, st + .9))
    t = eo(prog(lt, 2.8, 3.2))
    tag(d, 1220, "JUDGE ACTIONS FIRST", t, DARK, GOLD, 46)
    return {"warp": 0.7, "tint": (0, 35, 20)}


V1S = {"hook": s_hook, "who": s_who, "cite": s_cite, "author": s_author, "solo": s_solo, "ipo": s_ipo,
       "value": s_value, "mythos": s_mythos, "pentagon": s_pentagon, "critics": s_critics, "owner": s_owner,
       "lesson": s_lesson, "judge": s_judge, "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
