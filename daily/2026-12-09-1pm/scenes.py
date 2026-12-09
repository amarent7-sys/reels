import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"
PANEL = (14, 18, 32)


def title(d, s, y, size, c=WHITE, a=255, name="anton"):
    text(d, (CX, y), s, fit_font(d, s, name, 940, size), col(c, a))


def panel(d, box, c, a=1.0, r=26, w=4):
    d.rounded_rectangle(box, radius=r, fill=(*PANEL, int(242 * a)), outline=col(c, 255 * a), width=w)


def padlock(d, cx, cy, s, c=CYAN, a=255, open_=0.0):
    lift = 60 * open_ * s / 200
    w = max(8, int(s * .11))
    top = cy - s * .85 - lift
    d.arc([cx - s * .36, top, cx + s * .36, top + s * .72], 180, 360, fill=col(c, a), width=w)
    d.line([(cx - s * .36 + w / 2, top + s * .36), (cx - s * .36 + w / 2, cy - s * .2)], fill=col(c, a), width=w)
    d.line([(cx + s * .36 - w / 2, top + s * .36), (cx + s * .36 - w / 2, cy - s * .2 - lift)], fill=col(c, a), width=w)
    d.rounded_rectangle([cx - s * .55, cy - s * .22, cx + s * .55, cy + s * .62], radius=s * .1,
                        fill=(*PANEL, int(250 * a / 255)), outline=col(c, a), width=max(5, int(s * .045)))
    d.ellipse([cx - s * .1, cy + s * .04, cx + s * .1, cy + s * .24], fill=col(c, a))
    d.polygon([(cx - s * .05, cy + s * .18), (cx + s * .05, cy + s * .18), (cx + s * .09, cy + s * .42), (cx - s * .09, cy + s * .42)], fill=col(c, a))


def crack(d, pts, p, c=RED, w=12):
    if p <= 0: return
    n = len(pts) - 1
    shown = [pts[0]]
    for i in range(n):
        q = clamp(p * n - i)
        if q <= 0: break
        shown.append((lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q)))
    d.line(shown, fill=col(c), width=w, joint="curve")
    d.line(shown, fill=col(WHITE, 220), width=max(2, w // 3))


def agent(d, cx, cy, c, a=255, blink=0.0):
    d.line([(cx, cy - 70), (cx, cy - 105)], fill=col(c, a), width=6)
    d.ellipse([cx - 11, cy - 124, cx + 11, cy - 102], fill=col(c, a))
    panel(d, [cx - 90, cy - 70, cx + 90, cy + 70], c, a / 255, r=30, w=6)
    for dx in (-35, 35):
        d.ellipse([cx + dx - 14, cy - 22, cx + dx + 14, cy + 6 + 0 * blink], fill=col(c, a))
    d.rounded_rectangle([cx - 36, cy + 26, cx + 36, cy + 40], radius=7, fill=col(c, a * .7))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 350, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 840, lt, RED, n=3, rmax=480, period=1.4, w=4)
    cx, cy, R = CX, 900, 330
    q = eo(prog(lt, 0, .4))
    for (a0, a1, c) in ((180, 240, GREEN), (240, 300, GOLD), (300, 360, RED)):
        d.arc([cx - R, cy - R, cx + R, cy + R], a0, a1, fill=col(c, 255 * q), width=46)
    p = eio(prog(lt, .5, 1.9))
    ang = 180 + 180 * (.06 + .88 * p) + (math.sin(lt * 31) * 3 if p > 0 else 0)
    rad = math.radians(ang)
    ex, ey = cx + R * .86 * math.cos(rad), cy + R * .86 * math.sin(rad)
    d.line([(cx, cy), (ex, ey)], fill=col(WHITE), width=14)
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=col(WHITE))
    d.text((cx - R, cy + 60), "HIGH", font=F("black", 38), fill=col(GREEN, 255 * q), anchor="mm")
    d.text((cx + R, cy + 60), "LOST", font=F("black", 38), fill=col(RED, 255 * q), anchor="mm")
    text(d, (cx, cy + 150), "HUMAN CONTROL", F("black", 54), col(WHITE, 255 * q), spacing=4)
    glitch_text(d, (CX, 1175), "SLIPPING AWAY", fit_font(d, "SLIPPING AWAY", "anton", 940, 130), col(WHITE), lt, amt=1.3)
    sh = int(14 * max(0, 1 - abs(lt - 1.9) / .3))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.6, "tint": (55, 0, 0)}


def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 360, "TUE, DEC 8  ·  WASHINGTON, D.C.", F("black", 38), col(DARK, 255 * q), col(GOLD, 255 * q))
    p = eback(prog(lt, .3, .8))
    if p > 0:
        panel(d, [150, 450, 930, 640], CYAN, p)
        text(d, (CX, 520), "MICROSOFT PRESIDENT", F("black", max(10, int(54 * p))), col(WHITE))
        text(d, (CX, 590), "BRAD SMITH", F("anton", max(10, int(80 * p))), col(CYAN))
    title(d, "FIVE-POINT PLAN", 790, 120, GOLD, 255 * eo(prog(lt, 1.0, 1.4)))
    for i in range(5):
        st = 1.5 + i * .5
        pp = eback(prog(lt, st, st + .35))
        if pp <= 0: continue
        x = 140 + i * 200
        r = 62 * pp
        d.ellipse([x - r, 1010 - r, x + r, 1010 + r], fill=(*PANEL, 250), outline=col(CYAN), width=8)
        text(d, (x, 1010), str(i + 1), F("anton", max(10, int(78 * pp))), col(WHITE))
        if i: d.line([(x - 200 + 66, 1010), (x - 66, 1010)], fill=col(CYAN, 140), width=5)
    pill(d, CX, 1200, "A.I. SAFETY  ·  WHITE PAPER", F("black", 38), col(WHITE, 255 * q), col((40, 50, 85), 240 * q))
    return {"warp": 1.1}


def s_warn(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 360, "FROM SMITH'S BLOG POST", F("black", 38), col(WHITE, 255 * q), col((40, 50, 85), 240 * q))
    # card 1
    p = eo(prog(lt, .3, .7))
    if p > 0:
        y = 450 + 40 * (1 - p)
        panel(d, [80, y, 1000, y + 300], ORANGE, p)
        cx, cy = 230, y + 150
        d.polygon([(cx, cy - 85), (cx + 95, cy + 70), (cx - 95, cy + 70)], outline=col(ORANGE, 255 * p), width=12)
        text(d, (cx, cy + 22), "!", F("anton", 100), col(ORANGE, 255 * p))
        d.text((370, y + 105), "A.I. SYSTEMS", font=fit_font(d, "A.I. SYSTEMS", "black", 580, 62), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((370, y + 195), "DEFIED INSTRUCTIONS", font=fit_font(d, "DEFIED INSTRUCTIONS", "anton", 580, 66), fill=col(ORANGE, 255 * p), anchor="lm")
    # card 2
    p2 = eo(prog(lt, 2.0, 2.4))
    if p2 > 0:
        y = 810 + 40 * (1 - p2)
        panel(d, [80, y, 1000, y + 340], RED, p2)
        cx = 230
        for k in range(3):
            yy = y + 60 + k * 82
            d.rounded_rectangle([cx - 90, yy - 32, cx + 90, yy + 32], radius=10, fill=(24, 30, 52, 255), outline=col(GREY, 255 * p2), width=4)
            dead = lt > 2.6 + k * .35
            lc = RED if dead else GREEN
            if dead and int(lt * 6) % 2: lc = (120, 0, 0)
            d.ellipse([cx + 52, yy - 10, cx + 72, yy + 10], fill=col(lc, 255 * p2))
            d.line([(cx - 70, yy), (cx + 10, yy)], fill=col(GREY, 200 * p2), width=5)
        d.text((370, y + 125), "A.I. CYBERATTACKS", font=fit_font(d, "A.I. CYBERATTACKS", "black", 580, 62), fill=col(WHITE, 255 * p2), anchor="lm")
        d.text((370, y + 215), "TOOK DOWN SERVICES", font=fit_font(d, "TOOK DOWN SERVICES", "anton", 580, 66), fill=col(RED, 255 * p2), anchor="lm")
    return {"warp": 0.9, "tint": (35, 8, 0)}


def s_lang(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "NEURALESE", 390, 150, MAG, 255 * q)
    glyphs = "∑∆≈∞⊕∴◇▲≡§"
    for i, (x, c) in enumerate(((230, CYAN), (850, GOLD))):
        p = eback(prog(lt, .2 + i * .15, .7 + i * .15))
        if p <= 0: continue
        agent(d, x, 900, c, 255)
        on = (int(lt * 2.2) % 2) == i and lt > .9
        if on:
            bx = x + (40 if i == 0 else -40)
            by = 640
            panel(d, [bx - 190, by - 60, bx + 190, by + 60], c, 1, r=30)
            r = random.Random(int(lt * 7) * 3 + i)
            s = "".join(r.choice(glyphs) for _ in range(7))
            text(d, (bx, by), s, F("mono", 54), col(c))
            tip = 330 if i == 0 else 750
            d.polygon([(tip - 24, by + 58), (tip + 24, by + 58), (x, 790)], fill=(*PANEL, 255), outline=col(c, 255))
    d.line([(350, 900), (730, 900)], fill=col(MAG, 180), width=4)
    for k in range(5):
        pos = (lt * .9 + k / 5) % 1
        x = lerp(350, 730, pos)
        d.ellipse([x - 9, 891, x + 9, 909], fill=col(MAG))
    hp = eo(prog(lt, 1.8, 2.3))
    if hp > 0:
        hx, hy = CX, 1090
        d.ellipse([hx - 38, hy - 100, hx + 38, hy - 24], outline=col(WHITE, 255 * hp), width=8)
        d.arc([hx - 80, hy - 20, hx + 80, hy + 120], 180, 360, fill=col(WHITE, 255 * hp), width=8)
        text(d, (hx, hy - 62), "?", F("anton", 70), col(GOLD, 255 * hp))
        pill(d, CX, 1230, "HUMANS CAN'T FOLLOW", F("black", 44), col(WHITE, 255 * hp), col(RED, 240 * hp))
    return {"warp": 1.0, "tint": (35, 0, 25)}


def s_step1(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "STEP 1", 390, 150, GOLD, 255 * q)
    s = 270 * (.6 + .4 * eback(prog(lt, .1, .55)))
    p = prog(lt, 1.6, 2.4)
    cy = 790
    rings(d, CX, cy, lt, RED, n=2, rmax=360, period=2.0, w=3)
    padlock(d, CX, cy, s, mix(CYAN, RED, p))
    crack(d, [(CX + 30, cy - 30), (CX - 40, cy + 40), (CX + 25, cy + 90), (CX - 25, cy + 150)], p, w=14)
    b = eback(prog(lt, .6, 1.0))
    if b > 0:
        pill(d, CX, 1075, "LEGAL LIMITS", F("black", int(80 * b)), col(DARK), col(GOLD))
    t2 = eo(prog(lt, 1.0, 1.4))
    text(d, (CX, 1160), "ON THE MOST DANGEROUS A.I.", fit_font(d, "ON THE MOST DANGEROUS A.I.", "black", 940, 54), col(WHITE, 255 * t2))
    t3 = eo(prog(lt, 2.4, 2.8))
    pill(d, CX, 1235, "E.G. A.I. BUILT TO BREAK ENCRYPTION", F("black", 32), col(WHITE, 255 * t3), col(RED, 235 * t3))
    return {"warp": 0.9, "tint": (30, 10, 0)}


def s_step2(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "STEP 2", 390, 150, GOLD, 255 * q)
    y = 860
    d.line([(60, y + 95), (1020, y + 95)], fill=col(GREY, 200 * q), width=6)
    gx = 760
    for k in range(8):
        yy = 620 + k * 50
        c = RED if k % 2 == 0 else WHITE
        d.rounded_rectangle([gx - 22, yy, gx + 22, yy + 50], radius=4, fill=col(c, 255 * q))
    pg = eo(prog(lt, .3, .8))
    d.rounded_rectangle([gx - 150 * pg, 590, gx + 150 * pg, 620], radius=8, fill=col(CYAN, 255 * q))
    text(d, (gx, 560), "GOV TEST", F("black", 38), col(CYAN, 255 * pg))
    mx = lerp(-200, 480, eo(prog(lt, .4, 2.0)))
    hit = lt > 2.0
    mc = RED if hit and int(lt * 6) % 2 == 0 else CYAN
    d.rounded_rectangle([mx - 150, y - 55, mx + 150, y + 90], radius=22, fill=(*PANEL, 250), outline=col(mc), width=8)
    text(d, (mx, y - 5), "NEW A.I.", F("black", 46), col(WHITE))
    text(d, (mx, y + 48), "MODEL", F("black", 40), col(mc))
    b = eback(prog(lt, 2.0, 2.4))
    if b > 0:
        pill(d, CX, 1060, "HALT", F("black", int(110 * b)), col(WHITE), col(RED), padx=60, pady=20)
    t2 = eo(prog(lt, 1.0, 1.4))
    text(d, (CX, 1190), "GOVERNMENT TESTING CAN DELAY A RELEASE", fit_font(d, "GOVERNMENT TESTING CAN DELAY A RELEASE", "black", 960, 44), col(WHITE, 255 * t2))
    return {"warp": 1.4, "tint": (0, 15, 30)}


def s_step3(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "STEP 3", 390, 150, GOLD, 255 * q)
    cp = eback(prog(lt, .1, .6))
    cx, cy = CX, 640
    for dx, dy, r in ((-110, 20, 70), (-30, -30, 95), (70, -5, 80), (140, 30, 55), (0, 40, 85)):
        rr = r * cp
        d.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr], fill=(*PANEL, 252), outline=col(CYAN), width=6)
    d.rounded_rectangle([cx - 190, cy + 10, cx + 190, cy + 110], radius=40, fill=(*PANEL, 255))
    text(d, (cx, cy + 30), "CLOUD", F("anton", max(10, int(80 * cp))), col(WHITE))
    for i in range(3):
        x = 210 + i * 330
        st = 1.0 + i * .7
        p = eo(prog(lt, st - .4, st))
        if p <= 0: continue
        d.line([(cx, cy + 110), (x, 880)], fill=col(CYAN, 150 * p), width=4)
        panel(d, [x - 130, 880, x + 130, 1090], CYAN, p, r=24)
        d.ellipse([x - 38, 910, x + 38, 986], outline=col(WHITE, 255 * p), width=7)
        d.arc([x - 70, 990, x + 70, 1100], 180, 360, fill=col(WHITE, 255 * p), width=7)
        ok = prog(lt, st + .1, st + .6)
        if ok > 0:
            check(d, x + 80, 905, 26, col(GREEN), w=13, p=ok)
    b = eo(prog(lt, 1.0, 1.4))
    pill(d, CX, 1195, "CLOUD PROVIDERS MUST KNOW CUSTOMERS", F("black", 36), col(WHITE, 255 * b), col((40, 50, 85), 240 * b))
    return {"warp": 0.9, "tint": (0, 20, 30)}


def s_ask(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "ASKING CONGRESS", 385, 116, WHITE, 255 * q)
    text(d, (CX, 490), "BIPARTISAN A.I. SAFETY LAW", fit_font(d, "BIPARTISAN A.I. SAFETY LAW", "black", 940, 54), col(GOLD, 255 * q))
    p = eback(prog(lt, .3, .8))
    cy = 760
    if p > 0:
        dr = 190 * p
        d.pieslice([CX - dr, cy - dr * .9, CX + dr, cy + dr * 1.1], 180, 360, fill=(*PANEL, 255), outline=col(CYAN), width=7)
        d.line([(CX, cy - dr * .95), (CX, cy - dr * 1.25)], fill=col(CYAN), width=7)
        d.rectangle([CX - 300 * p, cy + 20, CX + 300 * p, cy + 60], fill=(*PANEL, 255), outline=col(CYAN), width=6)
        for k in range(7):
            x = CX - 240 * p + k * 80 * p
            d.rectangle([x - 14, cy + 60, x + 14, cy + 150], fill=col(CYAN, 200))
        d.rectangle([CX - 330 * p, cy + 150, CX + 330 * p, cy + 185], fill=(*PANEL, 255), outline=col(CYAN), width=6)
    x0, x1, y = 150, 930, 1030
    d.rounded_rectangle([x0, y - 20, x1, y + 20], radius=20, outline=col(WHITE, 200 * q), width=4)
    pr = eio(prog(lt, 1.0, 3.0))
    d.rounded_rectangle([x0 + 5, y - 15, lerp(x0 + 30, x1 - 5, pr), y + 15], radius=14, fill=col(CYAN, 235 * q))
    d.text((x0, y + 60), "2026", font=F("black", 40), fill=col(GREY, 255 * q), anchor="lm")
    d.text((x1, y + 60), "2027", font=F("black", 40), fill=col(CYAN, 255 * q), anchor="rm")
    b = eback(prog(lt, 2.4, 2.8))
    if b > 0:
        title(d, "FIRST HALF OF 2027", 1180, int(96 * b), GOLD)
    return {"warp": 1.4}


def s_nadella(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 370, "POST ON X  ·  TUE, DEC 8", F("black", 38), col(DARK, 255 * q), col(GOLD, 255 * q))
    y = 470 + 50 * (1 - q)
    panel(d, [90, y, 990, y + 560], CYAN, q)
    d.ellipse([150, y + 50, 250, y + 150], fill=col((40, 50, 85), 255 * q), outline=col(CYAN, 255 * q), width=5)
    d.text((290, y + 78), "SATYA NADELLA", font=F("black", 46), fill=col(WHITE, 255 * q), anchor="lm")
    d.text((290, y + 130), "MICROSOFT CEO", font=F("bold", 34), fill=col(GREY, 255 * q), anchor="lm")
    quote = "“AI SAFETY CAN'T WAIT”"
    n = int(len(quote) * prog(lt, .5, 2.0) + .999)
    shown = quote[:n]
    d.text((CX, y + 330), shown, font=fit_font(d, quote, "anton", 780, 100), fill=col(WHITE, 255 * q), anchor="mm")
    if int(lt * 3) % 2 == 0 and n < len(quote):
        pass
    p = eo(prog(lt, 2.0, 2.4))
    pill(d, CX, 1160, "BACKING SMITH'S PLAN", F("black", 44), col(WHITE, 255 * p), col(MAG, 240 * p))
    return {"warp": 0.8}


def s_caveat(d, fx, lt, dur, subs):
    from PIL import Image
    q = eo(prog(lt, 0, .35))
    title(d, "STILL JUST", 385, 110, GREY, 255 * q)
    panel(d, [250, 470, 830, 1010], GREY, q, r=22)
    for k in range(8):
        w = 400 if k % 3 else 300
        d.rounded_rectangle([310, 530 + k * 55, 310 + w, 545 + k * 55], radius=7, fill=col((70, 80, 110), 255 * q))
    p = eback(prog(lt, .4, .9))
    if p > 0:
        sw, sh = 760, 190
        st = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([6, 6, sw - 6, sh - 6], radius=22, outline=col(RED), width=12)
        sd.text((sw / 2, sh / 2), "PROPOSALS", font=F("anton", 118), fill=col(RED), anchor="mm")
        sc_ = .55 + .45 * p
        st = st.resize((int(sw * sc_), int(sh * sc_)))
        st = st.rotate(-12, expand=True, resample=Image.BICUBIC)
        fx.alpha_composite(st, (int(CX - st.width / 2), int(740 - st.height / 2)))
    t2 = eo(prog(lt, 1.0, 1.4))
    pill(d, CX, 1110, "NOT LAW", F("black", 64), col(WHITE, 255 * t2), col(RED, 240 * t2))
    s2 = subs[1] if len(subs) > 1 else 2.3
    b = eback(prog(lt, s2, s2 + .4))
    if b > 0:
        title(d, "NOTHING CHANGES", 1215, int(80 * b), CYAN)
        text(d, (CX, 1280), "FOR USERS TODAY", F("black", 36), col(WHITE, 255 * b), spacing=3)
    return {"warp": 0.7}


def s_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    title(d, "HALT AN A.I.", 385, int(120 * q) or 20, CYAN)
    title(d, "RELEASE?", 505, int(120 * q) or 20, GOLD)
    rings(d, CX, 850, lt, RED, n=3, rmax=330, period=1.8, w=4)
    pr = 1 + .04 * math.sin(lt * 6)
    r = 150 * pr
    d.ellipse([CX - r, 850 - r, CX + r, 850 + r], fill=(*PANEL, 255), outline=col(RED), width=12)
    d.rounded_rectangle([CX - 58, 850 - 62, CX - 18, 850 + 62], radius=8, fill=col(RED))
    d.rounded_rectangle([CX + 18, 850 - 62, CX + 58, 850 + 62], radius=8, fill=col(RED))
    for i, (s, c, x) in enumerate((("YES", CYAN, 300), ("NO", MAG, 780))):
        p = eback(prog(lt, .7 + i * .2, 1.1 + i * .2))
        if p <= 0: continue
        on = (int(lt * 2) % 2) == i
        pill(d, x, 1090, s, F("black", int(66 * p)), col(DARK if on else WHITE), col(c, 255 if on else 90), padx=60, pady=18, outline=col(c))
    p = eo(prog(lt, 1.6, 2.0))
    if p > 0:
        pill(d, CX, 1215, "COMMENT BELOW", F("black", 58), col(WHITE, 255 * p), col(MAG, 240 * p))
    return {"warp": 1.0}


V1S = {"hook": s_hook, "who": s_who, "warn": s_warn, "lang": s_lang, "step1": s_step1, "step2": s_step2,
       "step3": s_step3, "ask": s_ask, "nadella": s_nadella, "caveat": s_caveat, "outro": s_outro,
       "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
