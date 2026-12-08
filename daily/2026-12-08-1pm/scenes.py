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


def shield(d, cx, cy, s, c, a=255):
    pts = [(cx, cy - s), (cx + s * .85, cy - s * .65), (cx + s * .75, cy + s * .3), (cx, cy + s),
           (cx - s * .75, cy + s * .3), (cx - s * .85, cy - s * .65)]
    d.polygon(pts, fill=(*PANEL, int(240 * a / 255)))
    d.line(pts + [pts[0], pts[1]], fill=col(c, a), width=12, joint="curve")


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 350, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=500, period=1.2, w=5)
    s = 340 * (.7 + .3 * eback(prog(lt, 0, .3)))
    p = prog(lt, .45, 1.0)
    padlock(d, CX, 760, s, mix(CYAN, RED, p))
    crack(d, [(CX + 40, 690), (CX - 50, 780), (CX + 20, 830), (CX - 60, 910), (CX - 10, 975)], p, w=16)
    glitch_text(d, (CX, 1130), "ENCRYPTION CRACKS", fit_font(d, "ENCRYPTION CRACKS", "anton", 940, 150), col(WHITE), lt, amt=1.4)
    sh = int(18 * max(0, 1 - abs(lt - .85) / .35))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}


def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 360, "JOINT STATEMENT  ·  SAT, DEC 5", F("black", 40), col(DARK, 255 * q), col(GOLD, 255 * q))
    for i, (name, c) in enumerate((("OPENAI", GREEN), ("ANTHROPIC", ORANGE))):
        p = eback(prog(lt, .4 + i * .35, .85 + i * .35))
        if p <= 0: continue
        x = 290 + i * 500
        panel(d, [x - 220 * p, 520 - 70 * p, x + 220 * p, 520 + 70 * p], c)
        text(d, (x, 520), name, F("anton", max(10, int(68 * p))), col(c))
        e = eo(prog(lt, 1.5 + i * .2, 2.1 + i * .2))
        if e > 0:
            ex, ey = lerp(x, CX + (i * 2 - 1) * 90, e), lerp(600, 810, e)
            d.line([(x, 595), (ex, ey)], fill=col(c, 220), width=7)
            k = (lt * 1.3 + i * .4) % 1
            d.ellipse([lerp(x, ex, k) - 11, lerp(595, ey, k) - 11, lerp(x, ex, k) + 11, lerp(595, ey, k) + 11], fill=col(WHITE))
    gx, gy, R = CX, 990, 190
    g = eo(prog(lt, 1.0, 1.6))
    if g > 0:
        d.ellipse([gx - R, gy - R, gx + R, gy + R], outline=col(CYAN, 255 * g), width=6)
        for k in range(4):
            w = R * abs(math.cos(lt * .9 + k * math.pi / 4))
            d.ellipse([gx - w, gy - R, gx + w, gy + R], outline=col(CYAN, 130 * g), width=3)
        for off in (-95, 0, 95):
            hw = math.sqrt(R * R - off * off)
            d.line([(gx - hw, gy + off), (gx + hw, gy + off)], fill=col(CYAN, 130 * g), width=3)
    st = subs[0] + 3.3
    b = eback(prog(lt, st, st + .4))
    if b > 0:
        pill(d, CX, 990, "WEAKNESSES FOUND", F("black", int(62 * b)), col(WHITE), col(RED))
    pill(d, CX, 1235, "BY UNRELEASED A.I. MODELS", F("black", 40), col(WHITE, 255 * g), col((40, 50, 85), 240 * g))
    return {"warp": 1.1}


def s_math(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "THE FLAW IS IN THE MATHS", 380, 100, a=255 * q)
    r = random.Random(11)
    syms = "0123456789+=×÷∑√π≡"
    f = F("mono", 54)
    for row in range(8):
        for c in range(11):
            ch = syms[(r.randrange(len(syms)) + int(lt * (2 + r.random() * 5))) % len(syms)]
            x, y = 140 + c * 80, 530 + row * 80
            near = abs((x - CX) - 160 * math.sin(row * 1.9)) < 90
            hot = near and lt > 1.2 + row * .12
            d.text((x, y), ch, font=f, fill=col(RED if hot else CYAN, (255 if hot else 120) * q), anchor="mm")
    crack(d, [(CX + 160 * math.sin(i * 1.9), 490 + i * 80) for i in range(9)], eio(prog(lt, 1.2, 2.4)), w=12)
    st = subs[0] + 2.7
    b = eback(prog(lt, st, st + .4))
    if b > 0:
        pill(d, CX, 1210, "“ALWAYS EXISTED”", F("black", int(60 * b)), col(DARK), col(GOLD))
    return {"warp": 0.7}


def s_secret(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "WHICH ALGORITHMS?", 380, 110, a=255 * q)
    panel(d, [110, 500, 970, 1110], GREY, q)
    for i in range(4):
        p = eo(prog(lt, .3 + i * .25, .7 + i * .25))
        if p <= 0: continue
        y = 590 + i * 140
        d.text((170, y), f"ALGORITHM {i + 1}", font=F("mono", 40), fill=col(GREY, 255 * p), anchor="lm")
        d.rounded_rectangle([560, y - 30, 560 + 350 * p, y + 30], radius=8, fill=(0, 0, 0, 255), outline=col((70, 80, 110)), width=3)
        text(d, (735, y), "? ? ?", F("black", 36), col(WHITE, 200 * p * (.5 + .5 * math.sin(lt * 5 - i))))
    b = eback(prog(lt, 2.2, 2.6))
    if b > 0:
        pill(d, CX, 1205, "ACCESS RESTRICTED", F("black", int(62 * b)), col(WHITE), col(RED))
    return {"warp": 0.8, "tint": (35, 0, 10)}


def s_calm(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "NO IMMEDIATE THREAT", 400, 108, GREEN, 255 * q)
    text(d, (CX, 505), "TO THE PUBLIC", F("black", 54), col(WHITE, 255 * q), spacing=4)
    rings(d, CX, 850, lt, GREEN, n=3, rmax=430, period=2.4, w=3)
    shield(d, CX, 850, 230 * (.6 + .4 * eback(prog(lt, .1, .55))), GREEN)
    check(d, CX, 830, 100, col(GREEN), w=30, p=prog(lt, .6, 1.3))
    pill(d, CX, 1200, "SAY OPENAI AND ANTHROPIC", F("black", 40), col(WHITE, 255 * q), col((40, 50, 85), 240 * q))
    return {"warp": 0.5, "tint": (0, 40, 20)}


def s_nsa(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    a = 1 if int(lt * 3) % 2 == 0 else .6
    pill(d, CX, 370, "NSA WARNING  ·  DEC 2", F("black", 52), col(WHITE), col(RED, 255 * a))
    y = 480 + 60 * (1 - q)
    panel(d, [90, y, 990, y + 330], ORANGE, q)
    d.polygon([(CX, y + 40), (CX + 80, y + 180), (CX - 80, y + 180)], outline=col(ORANGE, 255 * q), width=10)
    text(d, (CX, y + 130), "!", F("anton", 90), col(ORANGE, 255 * q))
    text(d, (CX, y + 260), "NATIONAL SECURITY SYSTEMS", fit_font(d, "NATIONAL SECURITY SYSTEMS", "black", 840, 52), col(WHITE, 255 * q))
    p = eo(prog(lt, 1.4, 1.9))
    title(d, "SPEED UP THE SWITCH TO", 910, 76, a=255 * p)
    s = eback(prog(lt, 2.0, 2.5))
    if s > 0:
        title(d, "POST-QUANTUM", 1035, int(150 * s), CYAN)
    for k in range(9):
        x = 180 + k * 90
        on = (lt * 9) % 9 > k
        d.polygon([(x, 1160), (x + 40, 1160), (x + 75, 1195), (x + 40, 1230), (x, 1230), (x + 35, 1195)], fill=col(CYAN, 255 if on else 60))
    return {"warp": 1.6, "tint": (45, 15, 0)}


def s_harvest(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "COLLECT NOW", 370, 110, RED, 255 * q)
    p2 = eo(prog(lt, 2.3, 2.7))
    title(d, "DECRYPT LATER?", 495, 110, GOLD, 255 * p2)
    bx, by = CX, 1020
    panel(d, [bx - 230, by - 100, bx + 230, by + 190], RED, q)
    text(d, (bx, by + 130), "STORED DATA", F("black", 44), col(RED, 255 * q))
    r = random.Random(5)
    for i in range(14):
        x0 = 90 + r.random() * 900; off = i / 14
        k = (lt * .55 + off) % 1
        if lt * .55 + off < 1: continue
        x = lerp(x0, bx, eio(k)); y = lerp(610, by - 80, k)
        d.rounded_rectangle([x - 42, y - 26, x + 42, y + 26], radius=8, fill=(*PANEL, 245), outline=col(CYAN), width=4)
        d.line([(x - 42, y - 26), (x, y + 4), (x + 42, y - 26)], fill=col(CYAN), width=4)
    padlock(d, bx, by + 10, 110, GOLD if lt > 2.3 else CYAN, 255 * q)
    return {"warp": 1.0, "tint": (45, 0, 0)}


def s_safe(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "NEW STANDARDS", 390, 116, a=255 * q)
    text(d, (CX, 500), "NIST POST-QUANTUM", F("black", 52), col(CYAN, 255 * q), spacing=3)
    shield(d, CX, 800, 220 * (.6 + .4 * eback(prog(lt, .1, .55))), CYAN)
    padlock(d, CX, 830, 150, CYAN)
    for i in range(10):
        an = lt * 1.1 + i / 10 * math.tau
        x, y = CX + 370 * math.cos(an), 800 + 190 * math.sin(an)
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=col(MAG, 230 * q))
    b = eback(prog(lt, 1.5, 1.9))
    if b > 0:
        pill(d, CX, 1115, "NOT AFFECTED", F("black", int(70 * b)), col(DARK), col(GREEN))
    p = eo(prog(lt, 2.0, 2.4))
    text(d, (CX, 1225), "PER THE COMPANIES", F("bold", 36), col(GREY, 255 * p), spacing=3)
    return {"warp": 0.8}


def s_move(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "THEIR OWN SYSTEMS", 390, 108, a=255 * q)
    text(d, (CX, 505), "OPENAI  +  ANTHROPIC", F("black", 50), col(GOLD, 255 * q), spacing=3)
    x0, x1, y = 150, 930, 870
    d.rounded_rectangle([x0, y - 22, x1, y + 22], radius=22, outline=col(WHITE, 200 * q), width=4)
    p = eio(prog(lt, .4, 2.6))
    x = lerp(x0 + 40, x1 - 6, p)
    d.rounded_rectangle([x0 + 6, y - 16, x, y + 16], radius=14, fill=col(CYAN, 235 * q))
    d.ellipse([x - 40, y - 40, x + 40, y + 40], fill=col(WHITE, 255 * q))
    padlock(d, x, y - 150, 100, mix(GREY, GREEN, p), 255 * q)
    d.text((x0, y + 80), "TODAY", font=F("black", 42), fill=col(GREY, 255 * q), anchor="lm")
    d.text((x1, y + 80), "2027", font=F("black", 42), fill=col(CYAN, 255 * q), anchor="rm")
    b = eback(prog(lt, 1.8, 2.2))
    if b > 0:
        title(d, "FIRST HALF OF 2027", 1100, int(100 * b), CYAN)
    pill(d, CX, 1220, "POST-QUANTUM MIGRATION", F("black", 38), col(WHITE, 255 * q), col((40, 50, 85), 240 * q))
    return {"warp": 1.8}


def s_biz(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "RUN A BUSINESS?", 400, 116, GOLD, 255 * q)
    rows = [("MAP YOUR", "ENCRYPTION", CYAN, .9), ("ASK VENDORS FOR", "THEIR UPGRADE PLAN", MAG, 2.5)]
    for i, (a1, a2, c, st) in enumerate(rows):
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 680 + i * 330
        panel(d, [80 + 50 * (1 - p), y - 135, 1000, y + 135], c, p)
        d.rounded_rectangle([130, y - 55, 240, y + 55], radius=20, outline=col(c, 255 * p), width=8)
        check(d, 185, y, 36, col(GREEN), w=15, p=prog(lt, st + .5, st + 1.0))
        d.text((290, y - 40), a1, font=fit_font(d, a1, "black", 660, 56), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((290, y + 40), a2, font=fit_font(d, a2, "black", 660, 56), fill=col(c, 255 * p), anchor="lm")
    return {"warp": 0.7}


def s_you(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    title(d, "DON'T PANIC", 380, 140, GREEN, 255 * q)
    panel(d, [300, 500, 780, 1250], CYAN, q, r=60, w=7)
    d.rounded_rectangle([470, 525, 610, 550], radius=12, fill=col((50, 60, 90), 255 * q))
    for i, name in enumerate(("BROWSER", "PHONE", "APPS")):
        y = 660 + i * 190
        st = 1.0 + i * .55
        p = eio(prog(lt, st, st + .8))
        d.text((350, y - 25), name, font=F("black", 52), fill=col(WHITE, 255 * q), anchor="lm")
        d.rounded_rectangle([350, y + 30, 730, y + 62], radius=16, outline=col(GREY, 220 * q), width=3)
        if p > 0:
            d.rounded_rectangle([355, y + 35, 355 + max(24, 370 * p), y + 57], radius=11, fill=col(GREEN if p >= 1 else CYAN))
        if p >= 1: check(d, 695, y - 25, 30, col(GREEN), w=13)
    pill(d, CX, 1195, "KEEP UPDATED", F("black", 40), col(DARK, 255 * q), col(GOLD, 255 * q))
    return {"warp": 0.7, "tint": (0, 30, 25)}


def s_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    title(d, "A.I. TESTING", 390, int(120 * q) or 20, CYAN)
    title(d, "OUR LOCKS?", 515, int(120 * q) or 20, GOLD)
    padlock(d, CX, 910, 230, CYAN, open_=.5 + .5 * math.sin(lt * 3))
    for i in range(14):
        an = -lt * 1.8 + i / 14 * math.tau
        x, y = CX + 310 * math.cos(an), 900 + 230 * math.sin(an)
        if y > 1100 or y < 640: continue
        d.text((x, y), "01"[i % 2], font=F("mono", 56), fill=col(MAG if i % 2 else CYAN, 220), anchor="mm")
    p = eo(prog(lt, 1.0, 1.4))
    if p > 0:
        pill(d, CX, 1190, "COMMENT BELOW", F("black", 58), col(WHITE, 255 * p), col(MAG, 240 * p))
    return {"warp": 1.0}


V1S = {"hook": s_hook, "who": s_who, "math": s_math, "secret": s_secret, "calm": s_calm, "nsa": s_nsa,
       "harvest": s_harvest, "safe": s_safe, "move": s_move, "biz": s_biz, "you": s_you, "outro": s_outro,
       "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
