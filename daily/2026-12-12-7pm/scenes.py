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


def browser(d, box, c):
    x0, y0, x1, y1 = box
    panel(d, box, c, 1, w=6)
    for i, k in enumerate((RED, GOLD, GREEN)):
        d.ellipse([x0 + 34 + i * 46, y0 + 28, x0 + 62 + i * 46, y0 + 56], fill=col(k))
    d.line([(x0, y0 + 85), (x1, y0 + 85)], fill=col(c, 160), width=4)


def robot(d, x, y, c, s=1.0):
    d.rounded_rectangle([x - 55 * s, y - 42 * s, x + 55 * s, y + 48 * s], radius=18, fill=(*PANEL, 255), outline=col(c), width=7)
    d.line([(x, y - 42 * s), (x, y - 66 * s)], fill=col(c), width=7)
    d.ellipse([x - 10, y - 66 * s - 14, x + 10, y - 66 * s + 6], fill=col(c))
    for dx in (-23, 23):
        d.ellipse([x + dx * s - 11, y - 12, x + dx * s + 11, y + 10], fill=col(WHITE))


def s_hook(d, fx, lt, dur, subs):
    off = lt > .55
    a = 1 if int(lt * 4) % 2 == 0 else .6
    pill(d, CX, 345, "  A.I. ATTACKS  ", F("black", 46), col(WHITE), col(RED, 255 * a))
    browser(d, [110, 440, 970, 1010], RED if off else CYAN)
    text(d, (CX + 80, 482), "jobless-benefits portal", F("mono", 32), col(GREY))
    if off:
        cross(d, CX, 700, int(110 * eback(prog(lt, .55, .85))), col(RED), w=30)
        glitch_text(d, (CX, 915), "OFFLINE", F("anton", 130), col(RED), lt, amt=1.3)
    else:
        for i in range(4):
            d.rounded_rectangle([200, 590 + i * 95, 880, 640 + i * 95], radius=14, fill=col(CYAN, 150))
    for i in range(3):
        k = prog(lt, i * .08, .5 + i * .05)
        x = lerp((-100, 1180, -100)[i], (170, 910, 200)[i], eo(k))
        robot(d, x, (640, 760, 930)[i], MAG)
    glitch_text(d, (CX, 1160), "PORTALS SHUT", fit_font(d, "PORTALS SHUT", "anton", 940, 140), col(WHITE), lt, amt=1.0)
    sh = int(14 * max(0, 1 - abs(lt - .6) / .3))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.6, "tint": (55, 0, 0)}


def s_states(d, fx, lt, dur, subs):
    hdr(d, "U.S. STATE UNEMPLOYMENT SYSTEMS", GOLD, lt)
    r = random.Random(3)
    hit = r.sample(range(50), 17)
    n = max(1, int(17 * eio(prog(lt, 0, 2.6)) + .5))
    lit = set(hit[:n])
    for i in range(50):
        x, y = 135 + (i % 10) * 90, 450 + (i // 10) * 90
        c = RED if i in lit else (40, 56, 86)
        d.rounded_rectangle([x, y, x + 72, y + 72], radius=14, fill=col(c))
    text(d, (CX, 1010), f"{n}+" if n == 17 else f"{n}", F("anton", 210), col(RED))
    title(d, "STATES HIT", 1145, 80)
    q = eback(prog(lt, dur - 1.8, dur - 1.4))
    if q > 0:
        pill(d, CX, 1230, "SINCE DECEMBER 4", F("black", int(38 * q)), col(DARK), col(GOLD))
    return {"warp": 1.4, "tint": (35, 0, 0)}


def s_offline(d, fx, lt, dur, subs):
    hdr(d, "ASSOCIATED PRESS REPORTS", CYAN, lt)
    pos = [(215, 540), (540, 540), (865, 540), (215, 760), (540, 760), (865, 760), (540, 980)]
    for i, (x, y) in enumerate(pos):
        off = lt > .5 + i * .28
        c = RED if off else GREEN
        browser(d, [x - 140, y - 90, x + 140, y + 95], c)
        text(d, (x, y + 42), "OFFLINE" if off else "ONLINE", F("black", 42), col(c))
    q = eo(prog(lt, 2.5, 2.9))
    title(d, "AT LEAST 7 PORTALS OFFLINE", 1185, 80, WHITE, 255 * q)
    return {"warp": .9, "tint": (30, 0, 0)}


def s_official(d, fx, lt, dur, subs):
    hdr(d, "WHAT AN OFFICIAL SAYS", MAG, lt)
    p = eo(prog(lt, .1, .5))
    panel(d, [90, 450, 990, 980], MAG, p, w=6)
    text(d, (175, 550), "“", F("anton", 200), col(MAG, 255 * p))
    for i, s in enumerate(("THESE WERE", "A.I. ATTACKS")):
        q = eo(prog(lt, .5 + i * .4, .9 + i * .4))
        title(d, s, 660 + i * 150, 140, WHITE if i == 0 else RED, 255 * q)
    text(d, (CX, 920), "unnamed official, speaking to AP", F("semi", 36), col(GREY, 255 * p))
    robot(d, CX, 1120 + 10 * math.sin(lt * 6), MAG, 1.4)
    rings(d, CX, 1120, lt, MAG, n=2, rmax=240, period=1.2, w=4)
    return {"warp": 1.5, "tint": (35, 0, 30)}


def s_dead(d, fx, lt, dur, subs):
    hdr(d, "RED FLAG 1", ORANGE, lt)
    for i in range(4):
        p = eo(prog(lt, i * .3, i * .3 + .35))
        if p <= 0: continue
        y = 440 + i * 150
        x = 120 + (1 - p) * 700
        panel(d, [x, y, x + 840, y + 130], CYAN, 1, r=18)
        text(d, (x + 40, y + 45), f"NEW CLAIM #{i + 1}", F("mono", 40), col(WHITE), anchor="lm")
        d.rounded_rectangle([x + 40, y + 80, x + 420, y + 100], radius=10, fill=col(GREY, 140))
        s = eback(prog(lt, 1.3 + i * .25, 1.6 + i * .25))
        if s > 0:
            pill(d, x + 660, y + 65, "FLAGGED", F("black", int(36 * s)), col(WHITE), col(RED))
    title(d, "CLAIMS IN THE NAMES", 1100, 84)
    title(d, "OF DEAD PEOPLE", 1200, 100, RED)
    return {"warp": .9, "tint": (30, 8, 0)}


def s_bank(d, fx, lt, dur, subs):
    hdr(d, "RED FLAG 2", ORANGE, lt)
    panel(d, [110, 440, 970, 1080], CYAN, 1, w=6)
    d.ellipse([CX - 60, 480, CX + 60, 600], outline=col(CYAN), width=8)
    d.arc([CX - 105, 600, CX + 105, 760], 180, 360, fill=col(CYAN), width=8)
    for i, (lab, st) in enumerate((("EMAIL", .7), ("BANK ACCOUNT", 1.5))):
        y = 730 + i * 170
        text(d, (170, y), lab, F("black", 36), col(GREY), anchor="lm")
        ch = lt > st
        panel(d, [160, y + 35, 920, y + 125], RED if ch else GREEN, 1, r=16, w=5)
        s = ("changed??" if i == 0 else "XXXX-????") if ch else ("you@mail" if i == 0 else "XXXX-1234")
        text(d, (CX, y + 80), s, F("mono", 44), col(RED if ch else WHITE))
    title(d, "DETAILS CHANGED", 1185, 90, WHITE, 255 * eo(prog(lt, 1.6, 2.0)))
    return {"warp": 1.0, "tint": (35, 0, 0)}


def s_unknown(d, fx, lt, dur, subs):
    hdr(d, "STILL OPEN", GOLD, lt)
    rings(d, CX, 750, lt, GOLD, n=3, rmax=440, period=1.3, w=4)
    s = eback(prog(lt, 0, .35))
    d.ellipse([CX - 220, 530, CX + 220, 970], fill=(*PANEL, 255), outline=col(GOLD), width=10)
    glitch_text(d, (CX, 750), "?", F("anton", int(300 * (.5 + .5 * s))), col(GOLD), lt, amt=.8)
    title(d, "WHO DID IT? UNKNOWN", 1130, 90)
    return {"warp": 1.0}


def s_agents(d, fx, lt, dur, subs):
    hdr(d, "A LEXISNEXIS FRAUD EXPERT", CYAN, lt)
    for y in range(460, 1050, 60):
        d.line([(CX + 40, y), (CX + 40, y + 36)], fill=col(CYAN), width=16)
    d.polygon([(CX + 260, 590), (CX + 420, 650), (CX + 395, 850), (CX + 260, 950), (CX + 125, 850), (CX + 100, 650)], fill=(*PANEL, 255), outline=col(GREEN), width=14)
    check(d, CX + 260, 760, 80, col(GREEN), w=24, p=prog(lt, .4, 1.0))
    for i in range(3):
        y = 560 + i * 200
        x = lerp(80, CX - 90, eo(prog(lt, i * .2, i * .2 + .8)))
        robot(d, x, y, MAG)
        s = eback(prog(lt, i * .2 + .9, i * .2 + 1.2))
        if s > 0:
            cross(d, CX + 40, y, int(42 * s), col(RED), w=18)
    title(d, "BLOCK A.I. AGENTS", 1170, 100, WHITE, 255 * eo(prog(lt, 1.2, 1.6)))
    return {"warp": 1.3}


def s_you(d, fx, lt, dur, subs):
    hdr(d, "THE LESSON FOR YOU", GOLD, lt)
    panel(d, [220, 560, 860, 950], CYAN, 1, r=40, w=8)
    d.rectangle([224, 630, 856, 700], fill=col((40, 56, 86)))
    d.rounded_rectangle([280, 750, 380, 820], radius=14, fill=col(GOLD))
    text(d, (CX, 880), "YOUR BANK DETAILS", F("black", 40), col(WHITE))
    q = eo(prog(lt, .6, 1.6))
    r = lerp(480, 250, q)
    cy = 755
    d.ellipse([CX - r, cy - r, CX + r, cy + r], outline=col(RED), width=12)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        d.line([(CX + dx * (r - 50), cy + dy * (r - 50)), (CX + dx * (r + 50), cy + dy * (r + 50))], fill=col(RED), width=12)
    title(d, "IT'S A TARGET", 1150, 110, RED, 255 * eo(prog(lt, 1.6, 2.0)))
    return {"warp": 1.2, "tint": (30, 0, 0)}


def s_safe1(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  STEP 1", GREEN, lt)
    for i, name in enumerate(("BANK DETAILS", "EMAIL", "PHONE NUMBER")):
        y = 450 + i * 145
        panel(d, [130, y, 950, y + 122], GREEN, 1, w=5)
        text(d, (180, y + 61), name, F("anton", 56), col(WHITE), anchor="lm")
        check(d, 870, y + 61, 28, col(GREEN), w=12, p=prog(lt, .4 + i * .35, .75 + i * .35))
    q = eo(prog(lt, 1.8, 2.2))
    if q > 0:
        panel(d, [200, 920, 880, 1100], RED, q, w=6)
        text(d, (CX, 970), "SMS: verify your account", F("semi", 36), col(GREY, 255 * q))
        text(d, (CX, 1045), "http://bad-link.example", F("mono", 34), col(CYAN, 255 * q))
        s = eback(prog(lt, 2.4, 2.75))
        if s > 0:
            cross(d, CX, 1010, int(95 * s), col(RED), w=24)
    title(d, "TYPE THE ADDRESS YOURSELF", 1200, 70, WHITE, 255 * eo(prog(lt, 2.8, 3.2)))
    return {"warp": .9, "tint": (0, 25, 10)}


def s_safe2(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  STEP 2", GREEN, lt)
    for i, s in enumerate(("UNIQUE PASSWORD", "TWO-STEP LOGIN")):
        y = 450 + i * 170
        st = .1 + i * 1.0
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        panel(d, [130, y, 950, y + 145], GREEN, p, w=6)
        text(d, (190, y + 72), s, F("anton", 68), col(WHITE, 255 * p), anchor="lm")
        check(d, 870, y + 72, 32, col(GREEN), w=13, p=prog(lt, st + .3, st + .7))
    q = eo(prog(lt, 2.2, 2.6))
    if q > 0:
        for i in range(6):
            x = 170 + i * 128
            panel(d, [x, 840, x + 104, 970], RED, q, r=16, w=5)
            text(d, (x + 52, 905), "482915"[i], F("anton", 70), col(WHITE, 255 * q))
        title(d, "ONE-TIME CODE", 1060, 66, GOLD, 255 * q)
        s = eback(prog(lt, 2.9, 3.25))
        if s > 0:
            pill(d, CX, 1180, "NEVER SHARE IT", F("black", int(56 * s)), col(WHITE), col(RED))
    return {"warp": .9, "tint": (0, 20, 15)}


def s_outro(d, fx, lt, dur, subs):
    rings(d, CX, 700, lt, GOLD, n=3, rmax=460, period=1.6, w=4)
    s = eback(prog(lt, 0, .35))
    text(d, (CX, 560), "LAST TIME YOU", F("anton", int(120 * (.6 + .4 * s))), col(WHITE))
    text(d, (CX, 720), "CHECKED?", F("anton", int(180 * (.6 + .4 * s))), col(GOLD))
    pill(d, CX, 940, "COMMENT BELOW", F("black", 52), col(DARK), col(CYAN))
    arrow(d, CX, 1020, CX, 1170 + 14 * math.sin(lt * 7), col(CYAN), w=20, head=60)
    return {"warp": 1.2}


V1S = {"hook": s_hook, "states": s_states, "offline": s_offline, "official": s_official, "dead": s_dead, "bank": s_bank,
       "unknown": s_unknown, "agents": s_agents, "you": s_you, "safe1": s_safe1, "safe2": s_safe2,
       "outro": s_outro, "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
