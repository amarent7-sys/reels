import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"
PANEL = (14, 18, 32)
BLUE = (80, 140, 255)


def title(d, s, y, size, c=WHITE, a=255, name="anton"):
    text(d, (CX, y), s, fit_font(d, s, name, 940, size), col(c, a))


def panel(d, box, c, a=1.0, r=26, w=4):
    d.rounded_rectangle(box, radius=r, fill=(*PANEL, int(242 * a)), outline=col(c, 255 * a), width=w)


def agent(d, cx, cy, s, c, a=255, blink=False):
    d.line([(cx, cy - 70 * s), (cx, cy - 108 * s)], fill=col(c, a), width=max(2, int(7 * s)))
    d.ellipse([cx - 13 * s, cy - 130 * s, cx + 13 * s, cy - 104 * s], fill=col(c, a))
    d.rounded_rectangle([cx - 95 * s, cy - 72 * s, cx + 95 * s, cy + 72 * s], radius=32 * s,
                        fill=(*PANEL, int(245 * a / 255)), outline=col(c, a), width=max(2, int(7 * s)))
    for dx in (-36, 36):
        h = 3 if blink else 15
        d.ellipse([cx + (dx - 15) * s, cy - (6 + h) * s, cx + (dx + 15) * s, cy - (6 - h) * s], fill=col(c, a))
    d.rounded_rectangle([cx - 36 * s, cy + 28 * s, cx + 36 * s, cy + 42 * s], radius=7 * s, fill=col(c, a * .7))


def dashed_ellipse(d, box, c, a, w, off, n=14):
    for k in range(n):
        st = off + k * 360 / n
        d.arc(box, st, st + 360 / n * .6, fill=col(c, a), width=w)


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    rings(d, CX, 820, lt, CYAN, n=3, rmax=420, period=1.3, w=4)
    pill(d, CX, 350, "  NEW HIRE ALERT  ", F("black", 46), col(WHITE), col(RED, 255 * a))
    flick = 1 if (int(lt * 11) % 5) else .35
    dashed_ellipse(d, [CX - 125, 500, CX + 125, 750], CYAN, 255 * flick, 10, lt * 90)
    dashed_ellipse(d, [CX - 290, 780, CX + 290, 1300], CYAN, 200 * flick, 10, -lt * 60, n=24)
    for dx in (-48, 48):
        d.ellipse([CX + dx - 17, 600, CX + dx + 17, 634], fill=col(CYAN, 255 * flick))
    s = eback(prog(lt, .5, .9))
    if s > 0:
        panel(d, [200, 930, 880, 1180], MAG, 1)
        text(d, (CX, 990), "COWORKER", F("black", 46), col(GREY))
        glitch_text(d, (CX, 1095), "NO BODY", F("anton", max(10, int(150 * s))), col(WHITE), lt, amt=1.3)
    sh = int(14 * max(0, 1 - lt / .8))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.8, "tint": (0, 25, 50)}


def s_launch(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 360, "WED, DEC 9  ·  GOOGLE", F("black", 42), col(DARK, 255 * q), col(GOLD, 255 * q))
    cx, cy, R = CX, 780, 300
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col(BLUE, 255 * q), width=7)
    for k in range(6):
        w = abs(math.cos(lt * .7 + k * math.pi / 6)) * R
        d.ellipse([cx - w, cy - R, cx + w, cy + R], outline=col(BLUE, 110 * q), width=3)
    for yy in (-170, 0, 170):
        hw = math.sqrt(R * R - yy * yy)
        d.line([(cx - hw, cy + yy), (cx + hw, cy + yy)], fill=col(BLUE, 110 * q), width=3)
    r = random.Random(11)
    for i in range(26):
        ang, rad = r.random() * math.tau, R * math.sqrt(r.random()) * .92
        x, y = cx + rad * math.cos(ang), cy + rad * math.sin(ang)
        st = .6 + (rad / R) * 2.6 + r.random() * .5
        p = prog(lt, st, st + .35)
        if p <= 0: continue
        s = 11 * eback(p)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col(CYAN))
        if p < 1: d.ellipse([x - s - 40 * p, y - s - 40 * p, x + s + 40 * p, y + s + 40 * p], outline=col(CYAN, 220 * (1 - p)), width=4)
    t = eo(prog(lt, .5, .9))
    title(d, "GEMINI AGENT", 1165, 125, WHITE, 255 * t)
    t2 = eo(prog(lt, 2.4, 2.8))
    pill(d, CX, 1280, "ROLLING OUT TO BUSINESSES WORLDWIDE", F("black", 34), col(WHITE, 255 * t2), col(MAG, 235 * t2))
    return {"warp": 1.2}


def s_minis(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "MEET THE", 355, 80, GREY, 255 * q)
    s = eback(prog(lt, .7, 1.1))
    if s > 0:
        title(d, "MINIS", 535, int(220 * min(s, 1.08)), CYAN)
    cols = (CYAN, MAG, GOLD, GREEN, ORANGE, BLUE)
    for i in range(6):
        p = eback(prog(lt, .2 + i * .17, .6 + i * .17))
        if p <= 0: continue
        x = 220 + (i % 3) * 320
        y = 820 + (i // 3) * 260 + 14 * math.sin(lt * 3 + i)
        agent(d, x, y, 1.05 * p, cols[i], blink=(lt * 1.3 + i * .37) % 1.6 < .1)
    t = eo(prog(lt, 1.5, 1.9))
    pill(d, CX, 1250, "A.I. COWORKERS", F("black", 52), col(WHITE, 255 * t), col((40, 50, 85), 245 * t))
    return {"warp": 1.8}


def s_account(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 360, "TEAM MINI  ·  ITS OWN IDENTITY", F("black", 40), col(WHITE, 255 * q), col((40, 50, 85), 245 * q))
    y = 440 + 60 * (1 - q)
    panel(d, [110, y, 970, y + 420], CYAN, q, r=36)
    d.rounded_rectangle([CX - 80, y + 22, CX + 80, y + 40], radius=9, fill=col(GREY, 200 * q))
    agent(d, 290, y + 260, 1.25, CYAN, blink=(lt % 1.5) < .1)
    d.text((470, y + 140), "NAME", font=F("bold", 30), fill=col(GREY, 255 * q), anchor="lm")
    d.text((470, y + 196), "TEAM MINI", font=F("anton", 82), fill=col(WHITE, 255 * q), anchor="lm")
    d.text((470, y + 285), "ACCOUNT", font=F("bold", 30), fill=col(GREY, 255 * q), anchor="lm")
    p = eback(prog(lt, .9, 1.3))
    if p > 0:
        pill(d, 650, y + 345, "ITS OWN", F("black", max(10, int(50 * p))), col(DARK), col(GREEN), padx=40)
    # inbox
    p1 = eback(prog(lt, 2.0, 2.4))
    if p1 > 0:
        cx, cy = 320, 1040
        panel(d, [90, 920, 530, 1230], GOLD, min(1, p1))
        w, h = 110 * p1, 70 * p1
        d.rectangle([cx - w, cy - h, cx + w, cy + h], outline=col(GOLD), width=9)
        d.line([(cx - w, cy - h), (cx, cy + 12), (cx + w, cy - h)], fill=col(GOLD), width=9)
        text(d, (cx, 1175), "INBOX", F("black", 56), col(WHITE))
        n = 1 + int(max(0, lt - 2.4) * 3) % 5
        d.ellipse([cx + w - 34, cy - h - 34, cx + w + 34, cy - h + 34], fill=col(RED))
        text(d, (cx + w, cy - h), str(n), F("black", 38), col(WHITE))
    p2 = eback(prog(lt, 2.8, 3.2))
    if p2 > 0:
        panel(d, [550, 920, 990, 1230], GREEN, min(1, p2))
        for k in range(3):
            x = 670 + k * 55; yy = 955 + k * 26
            d.rounded_rectangle([x, yy, x + 100 * p2, yy + 130 * p2], radius=12, fill=(*PANEL, 255), outline=col(GREEN), width=7)
        text(d, (770, 1175), "DRIVE FILES", F("black", 48), col(WHITE))
    return {"warp": 0.9}


def s_tag(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    panel(d, [80, 380, 1000, 1240], BLUE, q, r=36)
    d.text((130, 445), "# team-chat", font=F("black", 46), fill=col(WHITE, 255 * q), anchor="lm")
    d.line([(80, 505), (1000, 505)], fill=col((60, 72, 110), 255 * q), width=3)
    d.ellipse([130, 560, 230, 660], fill=col((60, 75, 120), 255 * q))
    text(d, (180, 610), "YOU", F("black", 32), col(WHITE, 255 * q))
    msg = "@mini can you pull this week's numbers?"
    n = int(len(msg) * prog(lt, .1, .8))
    d.rounded_rectangle([260, 560, 950, 760], radius=28, fill=col((34, 44, 76), 255 * q))
    shown = msg[:n]
    d.text((295, 620), shown[:14], font=F("bold", 46), fill=col(CYAN), anchor="lm")
    d.text((295, 695), shown[14:], font=F("bold", 42), fill=col(WHITE), anchor="lm")
    p = eback(prog(lt, .85, 1.15))
    if p > 0:
        agent(d, 180, 920, .62 * p, CYAN)
        d.rounded_rectangle([260, 840, 950, 1010], radius=28, fill=col((24, 66, 70), 255))
        if lt < 1.35:
            for k in range(3):
                yy = 925 + 12 * math.sin(lt * 14 - k)
                d.ellipse([330 + k * 70, yy - 16, 362 + k * 70, yy + 16], fill=col(WHITE))
        else:
            text(d, (605, 925), "On it.", F("black", 72), col(WHITE))
    t = eo(prog(lt, .6, 1.0))
    pill(d, CX, 1150, "TAG IT LIKE A TEAMMATE", F("black", 44), col(DARK, 255 * t), col(GOLD, 255 * t))
    return {"warp": 0.7}


def s_jobs(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "ITS TO-DO LIST", 390, 110, WHITE, 255 * q)
    for i, (lab, c, st) in enumerate((("ONBOARDING", CYAN, .15), ("WEEKLY SALES REPORT", GOLD, 1.0), ("LAUNCH CHECKS", MAG, 2.2))):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 490 + i * 180
        x = 80 + 120 * (1 - p)
        panel(d, [x, y, x + 920, y + 150], c, p)
        d.rounded_rectangle([x + 35, y + 35, x + 115, y + 115], radius=14, outline=col(c, 255 * p), width=7)
        check(d, x + 76, y + 76, 32, col(GREEN), w=13, p=prog(lt, st + .4, st + .8))
        d.text((x + 160, y + 75), lab, font=fit_font(d, lab, "black", 720, 62), fill=col(WHITE, 255 * p), anchor="lm")
    p = eback(prog(lt, 3.2, 3.6))
    if p > 0:
        pill(d, CX, 1160, "NO CODE NEEDED", F("anton", max(10, int(100 * p))), col(DARK), col(GREEN), padx=44, pady=24)
    return {"warp": 1.0}


def s_tools(d, fx, lt, dur, subs):
    cx, cy = CX, 800
    q = eo(prog(lt, 0, .35))
    nodes = (("SLACK", 540, 430, MAG, .3), ("MICROSOFT 365", 280, 1130, CYAN, .9), ("SALESFORCE", 800, 1130, BLUE, 1.7))
    for lab, x, y, c, st in nodes:
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        d.line([(cx, cy), (lerp(cx, x, p), lerp(cy, y, p))], fill=col(c), width=9)
        for k in range(3):
            pos = (lt * .8 + k / 3) % 1
            if pos < p:
                px, py = lerp(cx, x, pos), lerp(cy, y, pos)
                d.ellipse([px - 13, py - 13, px + 13, py + 13], fill=col(WHITE))
        if p >= 1:
            s = eback(prog(lt, st + .4, st + .7))
            pill(d, x, y, lab, F("black", max(10, int(48 * s))), col(WHITE), col(PANEL, 255), padx=34, pady=30, outline=col(c))
    d.ellipse([cx - 170, cy - 170, cx + 170, cy + 170], fill=(*PANEL, 255), outline=col(CYAN, 255 * q), width=8)
    dashed_ellipse(d, [cx - 205, cy - 205, cx + 205, cy + 205], GOLD, 220 * q, 7, lt * 80)
    agent(d, cx, cy + 15, 1.15, CYAN, blink=(lt % 1.4) < .1)
    t = eo(prog(lt, 2.2, 2.6))
    pill(d, CX, 1265, "PLUS MORE CONNECTORS", F("bold", 36), col(WHITE, 255 * t), col((40, 50, 85), 240 * t))
    return {"warp": 1.4}


def s_models(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "PICK THE BRAIN", 390, 115, WHITE, 255 * q)
    rows = (("GEMINI", "GOOGLE'S OWN", "BUILT IN", GREEN, .15),
            ("CLAUDE", "FROM ANTHROPIC", "ADMIN OPT-IN", GOLD, 1.1),
            ("OPENAI MODELS", "PREVIEW NEXT WEEK", "COMING", MAG, 3.0))
    for i, (nm, sub, tag, c, st) in enumerate(rows):
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 500 + i * 235
        x = 80 + (140 if i % 2 else -140) * (1 - p)
        panel(d, [x, y, x + 920, y + 200], c, p)
        d.text((x + 45, y + 75), nm, font=fit_font(d, nm, "anton", 540, 86), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((x + 45, y + 155), sub, font=F("bold", 32), fill=col(GREY, 255 * p), anchor="lm")
        pill(d, x + 750, y + 100, tag, fit_font(d, tag, "black", 240, 38), col(DARK, 255 * p), col(c, 255 * p), padx=22, pady=18)
    return {"warp": 1.0}


def s_fortune(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 360, "GOOGLE'S OWN FIGURE", F("black", 40), col(WHITE, 255 * q), col((40, 50, 85), 240 * q))
    cx, cy, R = CX, 780, 290
    p = eio(prog(lt, .3, 2.4))
    d.arc([cx - R, cy - R, cx + R, cy + R], 0, 360, fill=col((50, 60, 95), 255 * q), width=60)
    if p > 0:
        d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 324 * p, fill=col(CYAN), width=60)
    text(d, (cx, cy - 105), "NEARLY", F("black", 56), col(GOLD, 255 * q))
    text(d, (cx, cy + 30), f"{int(round(90 * p))}%", F("anton", 200), col(WHITE, 255 * q))
    t = eo(prog(lt, 1.6, 2.0))
    title(d, "OF THE FORTUNE 100", 1155, 90, WHITE, 255 * t)
    title(d, "USE GEMINI", 1260, 70, CYAN, 255 * t)
    return {"warp": 0.8}


def s_preview(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .25))
    title(d, "THE CATCH", 420, 140, RED, 255 * q)
    for i, x in enumerate((250, 540, 830)):
        agent(d, x, 800, 1.1, mix(GREY, CYAN, .25), a=int(170 * q))
    for k in range(-1, 12):
        x = 60 + k * 100 + (lt * 60) % 100
        for y in (570, 1000):
            if 60 < x < 980:
                d.polygon([(x, y), (x + 50, y), (x + 20, y + 40), (x - 30, y + 40)], fill=col(GOLD, 255 * q))
    s = prog(lt, .8, 1.05)
    if s > 0:
        k = 2.2 - 1.2 * eo(s)
        w, h = 400 * k, 110 * k
        d.rounded_rectangle([CX - w, 800 - h, CX + w, 800 + h], radius=24, fill=(*PANEL, 250), outline=col(RED), width=14)
        text(d, (CX, 800), "PREVIEW", F("anton", int(170 * k)), col(RED))
    t = eo(prog(lt, 1.2, 1.5))
    title(d, "NOT A FINISHED PRODUCT YET", 1170, 66, WHITE, 255 * t, "black")
    sh = int(18 * max(0, 1 - abs(lt - 1.05) / .2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 0.7, "tint": (45, 8, 0)}


def folder(d, x, y, c, shared, label):
    d.rounded_rectangle([x - 120, y - 100, x - 20, y - 60], radius=10, fill=col(c))
    d.rounded_rectangle([x - 120, y - 75, x + 120, y + 85], radius=18, fill=(*PANEL, 255), outline=col(c), width=8)
    if shared:
        check(d, x, y + 5, 46, col(GREEN), w=16)
    else:
        d.arc([x - 28, y - 45, x + 28, y + 15], 180, 360, fill=col(c), width=10)
        d.rounded_rectangle([x - 40, y - 15, x + 40, y + 45], radius=10, fill=col(c))
    text(d, (x, y + 125), label, F("black", 32), col(WHITE))


def s_access(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "DAY ONE ACCESS", 390, 110, WHITE, 255 * q)
    agent(d, CX, 620, 1.2, CYAN, blink=(lt % 1.6) < .1)
    shared = lt > 2.7
    z = eback(prog(lt, .6, 1.0))
    if z > 0:
        lab = "1 FOLDER SHARED" if shared else "0 PRIVATE DATA"
        pill(d, CX, 800, lab, F("anton", max(10, int(80 * z))), col(DARK), col(GREEN if shared else GOLD), padx=40, pady=22)
    for i, (x, lab) in enumerate(((200, "PROJECT"), (540, "PAYROLL"), (880, "CLIENTS"))):
        on = shared and i == 0
        folder(d, x, 1060, GREEN if on else GREY, on, lab)
    if shared:
        p = eo(prog(lt, 2.7, 3.2))
        d.ellipse([200 - 130 - 50 * p, 1060 - 130 - 50 * p, 200 + 130 + 50 * p, 1060 + 130 + 50 * p], outline=col(GREEN, 220 * (1 - p)), width=7)
    return {"warp": 0.8}


def s_safe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    # shield
    cy = 560
    pts = [(CX, cy - 170), (CX + 150, cy - 110), (CX + 130, cy + 60), (CX, cy + 170), (CX - 130, cy + 60), (CX - 150, cy - 110)]
    rings(d, CX, cy, lt, GREEN, n=2, rmax=340, period=2.0, w=3)
    d.polygon(pts, fill=(*PANEL, int(250 * q)), outline=col(GREEN, 255 * q), width=10)
    check(d, CX, cy, 70, col(GREEN), w=22, p=prog(lt, .3, .9))
    title(d, "TREAT IT LIKE A NEW HIRE", 820, 88, WHITE, 255 * q)
    t2 = subs[1] if len(subs) > 1 else dur * .4
    for i, (n, lab, c, st) in enumerate((("1", "SHARE ONLY WHAT IT NEEDS", CYAN, t2), ("2", "CHECK WHAT IT SENDS", GOLD, t2 + 1.3))):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 920 + i * 180
        x = 80 + 100 * (1 - p)
        panel(d, [x, y, x + 920, y + 150], c, p)
        d.ellipse([x + 30, y + 33, x + 114, y + 117], fill=col(c, 255 * p))
        text(d, (x + 72, y + 75), n, F("anton", 58), col(DARK, 255 * p))
        d.text((x + 145, y + 75), lab, font=fit_font(d, lab, "black", 745, 56), fill=col(WHITE, 255 * p), anchor="lm")
    return {"warp": 0.7, "tint": (0, 35, 20)}


V1S = {"hook": s_hook, "launch": s_launch, "minis": s_minis, "account": s_account, "tag": s_tag, "jobs": s_jobs,
       "tools": s_tools, "models": s_models, "fortune": s_fortune, "preview": s_preview, "access": s_access,
       "safe": s_safe, "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
