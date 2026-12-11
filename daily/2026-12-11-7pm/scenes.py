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


def shield(d, cx, cy, s, c, w=14, a=255):
    d.polygon([(cx, cy - s), (cx + s * .85, cy - s * .6), (cx + s * .72, cy + s * .4), (cx, cy + s), (cx - s * .72, cy + s * .4), (cx - s * .85, cy - s * .6)],
              fill=(*PANEL, int(a)), outline=col(c, a), width=w)


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .6
    pill(d, CX, 345, "  REPORTED BREACH  ", F("black", 46), col(WHITE), col(RED, 255 * a))
    s = .8 + .2 * eback(prog(lt, 0, .3))
    rings(d, CX, 690, lt, RED, n=3, rmax=500, period=1.1, w=5)
    shield(d, CX, 690, 270 * s, CYAN if lt < .5 else RED, w=16)
    if lt > .5:
        crack = [(CX + 30, 420), (CX - 40, 560), (CX + 55, 650), (CX - 25, 780), (CX + 40, 860), (CX, 955)]
        k = max(2, int(len(crack) * prog(lt, .5, .9) + .99))
        d.line(crack[:k], fill=col(WHITE), width=12, joint="curve")
    glitch_text(d, (CX, 1070), "CYBER COMMAND", fit_font(d, "CYBER COMMAND", "anton", 940, 150), col(WHITE), lt, amt=1.3)
    q = eback(prog(lt, .7, 1.0))
    if q > 0:
        glitch_text(d, (CX, 1210), "HACKED", F("anton", int(150 * q)), col(RED), lt, amt=1.0)
    sh = int(14 * max(0, 1 - abs(lt - .55) / .3))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.6, "tint": (55, 0, 0)}


def s_nets(d, fx, lt, dur, subs):
    hdr(d, "NBC NEWS REPORTS", GOLD, lt)
    src = (CX, 500)
    for i, (cx, name) in enumerate(((290, "NETWORK 1"), (790, "NETWORK 2"))):
        st = 1.2 + i * .5
        hit = prog(lt, st, st + .6)
        c = RED if hit >= 1 else CYAN
        panel(d, [cx - 220, 680, cx + 220, 1140], c, 1, r=30, w=6)
        nodes = [(cx, 790), (cx - 130, 890), (cx + 125, 880), (cx - 70, 1010), (cx + 90, 1015)]
        for a_, b_ in ((0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (0, 3)):
            d.line([nodes[a_], nodes[b_]], fill=col(c, 130), width=5)
        for j, (x, y) in enumerate(nodes):
            on = hit >= 1 and lt > st + .6 + j * .12
            d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col(RED if on else CYAN))
        text(d, (cx, 1090), name, F("black", 36), col(WHITE))
        if hit > 0:
            e = (lerp(src[0], cx, eio(hit)), lerp(src[1], 790, eio(hit)))
            d.line([src, e], fill=col(RED), width=9)
            d.ellipse([e[0] - 16, e[1] - 16, e[0] + 16, e[1] + 16], fill=col(WHITE))
    d.ellipse([CX - 80, 420, CX + 80, 580], fill=(*PANEL, 255), outline=col(RED), width=8)
    text(d, (CX, 500), "?", F("anton", 110), col(RED))
    q = eo(prog(lt, 2.4, 2.8))
    title(d, "2 INTERNAL NETWORKS", 1215, 80, WHITE, 255 * q)
    return {"warp": 1.4, "tint": (35, 0, 0)}


def s_job(d, fx, lt, dur, subs):
    hdr(d, "U.S. CYBER COMMAND", CYAN, lt)
    rings(d, CX, 760, lt, CYAN, n=3, rmax=470, period=1.8, w=4)
    shield(d, CX, 760, 250, CYAN)
    check(d, CX, 760, 110, col(GREEN), w=28, p=prog(lt, .4, 1.1))
    for i in range(6):
        ang = lt * 1.4 + i * math.pi / 3
        x, y = CX + 370 * math.cos(ang), 760 + 300 * math.sin(ang)
        d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=col(MAG))
        d.line([(x, y), (CX + 270 * math.cos(ang), 760 + 230 * math.sin(ang))], fill=col(MAG, 120), width=5)
    title(d, "THE MILITARY'S CYBER DEFENDERS", 1160, 74)
    return {"warp": 1.0}


def s_unknown(d, fx, lt, dur, subs):
    hdr(d, "OPEN QUESTIONS", ORANGE, lt)
    for i, (n, v) in enumerate((("HOW DID THEY GET IN?", "NOT DISCLOSED"), ("WHAT WAS TAKEN?", "UNKNOWN"), ("OFFICIAL DETAILS?", "NONE YET"))):
        st = .15 + i * .7
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 450 + i * 265
        x = 90 + (1 - p) * 400
        panel(d, [x, y, x + 900, y + 220], ORANGE, p, w=6)
        text(d, (x + 450, y + 70), n, fit_font(d, n, "anton", 820, 76), col(WHITE, 255 * p))
        pill(d, x + 450, y + 160, v, F("black", 40), col(DARK, 255 * p), col(GOLD, 255 * p))
    return {"warp": .9}


def s_offline(d, fx, lt, dur, subs):
    hdr(d, "SEPARATE MOVE  ·  PENTAGON", GOLD, lt)
    q = eback(prog(lt, .6, 1.0))
    if q > 0:
        panel(d, [CX - 190, 430, CX + 190, 650], RED, 1, w=6)
        d.rectangle([CX - 187, 433, CX + 187, 495], fill=col(RED))
        text(d, (CX, 464), "DECEMBER", F("black", 36), col(WHITE))
        text(d, (CX, 575), "4", F("anton", int(130 * q)), col(WHITE))
    for i in range(4):
        y = 700 + i * 105
        off = lt > 1.6 + i * .45
        panel(d, [180, y, 900, y + 88], GREY if off else GREEN, 1, r=16, w=4)
        for j in range(8):
            x = 230 + j * 38
            on = not off and (int(lt * 8) + i + j) % 3
            d.ellipse([x, y + 36, x + 16, y + 52], fill=col(GREEN if on else (60, 66, 84)))
        text(d, (770, y + 44), "OFFLINE" if off else "ONLINE", F("black", 34), col(RED if off else GREEN))
    q2 = eo(prog(lt, 3.0, 3.4))
    title(d, "SOFTWARE SYSTEMS OFFLINE", 1185, 80, WHITE, 255 * q2)
    return {"warp": .8, "tint": (30, 8, 0)}


def s_code(d, fx, lt, dur, subs):
    hdr(d, "REPORTS SAY", ORANGE, lt)
    panel(d, [90, 440, 990, 1070], CYAN, 1, w=5)
    for i, c in enumerate((RED, GOLD, GREEN)):
        d.ellipse([130 + i * 54, 475, 164 + i * 54, 509], fill=col(c))
    text(d, (CX, 492), "supplier_source_code", F("mono", 32), col(GREY))
    r = random.Random(5)
    bad = 4
    for i in range(9):
        y = 560 + i * 54
        show = prog(lt, i * .08, i * .08 + .3)
        w = r.randint(260, 640); ind = r.choice((0, 50, 100))
        c = (CYAN, MAG, GREEN, GREY)[r.randint(0, 3)]
        text(d, (135, y), str(i + 1), F("mono", 28), col(GREY, 160), anchor="mm")
        if i == bad and lt > 1.4:
            blink = 255 if int(lt * 5) % 2 == 0 else 170
            d.rounded_rectangle([165, y - 27, 955, y + 27], radius=10, fill=col(RED, blink))
            text(d, (CX + 20, y), "UNAUTHORIZED CHANGE?", F("mono", 36), col(WHITE))
        else:
            d.rounded_rectangle([180 + ind, y - 12, 180 + ind + w * show, y + 12], radius=12, fill=col(c, 190))
    q = eback(prog(lt, 2.2, 2.6))
    if q > 0:
        title(d, "TAMPERED CODE?", 1175, int(100 * q), RED)
    return {"warp": 1.0, "tint": (25, 0, 10)}


def s_pentagon(d, fx, lt, dur, subs):
    hdr(d, "PENTAGON STATEMENT", CYAN, lt)
    p = eo(prog(lt, .1, .5))
    panel(d, [90, 450, 990, 1015], CYAN, p, w=6)
    text(d, (175, 550), "“", F("anton", 200), col(CYAN, 255 * p))
    for i, s in enumerate(("PLANNED", "TEMPORARY", "DOWNTIMES")):
        q = eo(prog(lt, .4 + i * .3, .7 + i * .3))
        title(d, s, 600 + i * 130, 120, WHITE, 255 * q)
    text(d, (CX, 962), "department spokesperson", F("semi", 34), col(GREY, 255 * p))
    q = eback(prog(lt, 2.2, 2.6))
    if q > 0:
        pill(d, CX, 1100, "NO IMPACT ON CRITICAL MISSIONS", F("black", int(40 * q)), col(DARK), col(GREEN))
        text(d, (CX, 1195), "(the Pentagon says)", F("semi", 36), col(GREY))
    return {"warp": .7}


def s_link(d, fx, lt, dur, subs):
    hdr(d, "KEEP IN MIND", GOLD, lt)
    p = eo(prog(lt, 0, .35))
    for y, s in ((470, "CYBER COMMAND BREACH"), (930, "SOFTWARE SHUTDOWN")):
        panel(d, [120, y, 960, y + 180], CYAN, p, w=6)
        text(d, (CX, y + 90), s, fit_font(d, s, "anton", 760, 90), col(WHITE, 255 * p))
    for y in range(660, 740, 30): d.line([(CX, y), (CX, y + 18)], fill=col(GREY), width=10)
    for y in range(850, 920, 30): d.line([(CX, y), (CX, y + 18)], fill=col(GREY), width=10)
    q = eback(prog(lt, .6, .95))
    if q > 0:
        cross(d, CX - 340, 790, int(45 * q), col(RED), w=18)
        cross(d, CX + 340, 790, int(45 * q), col(RED), w=18)
        pill(d, CX, 790, "NO PROVEN LINK", F("black", int(50 * q)), col(WHITE), col(RED))
    return {"warp": .8}


def s_artex(d, fx, lt, dur, subs):
    hdr(d, "OTHER U.S. BREACHES  ·  REPORTS SAY", MAG, lt)
    p = eback(prog(lt, .2, .6))
    rings(d, CX, 650, lt, MAG, n=3, rmax=300, period=1.4, w=4)
    s = 150 * p
    d.rounded_rectangle([CX - s * 1.6, 650 - s, CX + s * 1.6, 650 + s], radius=36, fill=(*PANEL, 255), outline=col(MAG), width=8)
    if p > .5:
        glitch_text(d, (CX, 625), "ARTEX", F("anton", 140), col(WHITE), lt, amt=.9)
        text(d, (CX, 735), "A.I. HACKING TOOL", F("black", 32), col(MAG))
    for i, n in enumerate(("CIA", "FBI", "USDA")):
        q = eo(prog(lt, 1.2 + i * .35, 1.6 + i * .35))
        if q <= 0: continue
        x = 230 + i * 310
        arrow(d, CX + (i - 1) * 170, 815, lerp(CX, x, q), lerp(815, 905, q), col(RED), w=9)
        panel(d, [x - 130, 920, x + 130, 1020], RED, q, w=5)
        text(d, (x, 970), n, F("anton", 60), col(WHITE, 255 * q))
    q = eo(prog(lt, 3.2, 3.6))
    pill(d, CX, 1100, "SUSPECTED: CHINA-LINKED HACKERS", F("black", 38), col(DARK, 255 * q), col(GOLD, 255 * q))
    q = eback(prog(lt, dur - 1.4, dur - 1.0))
    if q > 0:
        pill(d, CX, 1195, "CHINA DENIES IT", F("black", int(40 * q)), col(WHITE), col((60, 70, 100)))
    return {"warp": 1.5, "tint": (35, 0, 30)}


def s_agents(d, fx, lt, dur, subs):
    hdr(d, "A.I. AGENTS ON AUTOPILOT", RED, lt)
    steps = (("SCAN TARGETS", CYAN), ("FIND UNPATCHED FLAW", ORANGE), ("BREAK IN", RED))
    for i, (n, c) in enumerate(steps):
        st = .2 + i * 1.1
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 470 + i * 250
        panel(d, [100, y, 980, y + 180], c, p, w=6)
        # little robot head
        bx, by = 205, y + 95
        d.rounded_rectangle([bx - 55, by - 42, bx + 55, by + 48], radius=18, outline=col(c, 255 * p), width=7)
        d.line([(bx, by - 42), (bx, by - 66)], fill=col(c, 255 * p), width=7)
        d.ellipse([bx - 10, by - 80, bx + 10, by - 60], fill=col(c, 255 * p))
        for dx in (-23, 23):
            d.ellipse([bx + dx - 11, by - 12, bx + dx + 11, by + 10], fill=col(WHITE, 255 * p))
        text(d, (300, y + 70), n, fit_font(d, n, "anton", 620, 70), col(WHITE, 255 * p), anchor="lm")
        bar = prog(lt, st + .2, st + 1.0)
        d.rounded_rectangle([300, y + 130, 930, y + 150], radius=10, fill=(40, 46, 66, 255))
        d.rounded_rectangle([300, y + 130, 300 + 630 * bar + 20 * (bar > 0), y + 150], radius=10, fill=col(c))
        if i < 2 and bar >= 1:
            arrow(d, CX, y + 190, CX, y + 240, col(WHITE), w=10)
    return {"warp": 2.0, "tint": (35, 0, 0)}


def s_safe1(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  STEP 1", GREEN, lt)
    for i, name in enumerate(("PHONE", "LAPTOP", "ROUTER")):
        y = 460 + i * 235
        st = .5 + i * .5
        p = prog(lt, st, st + .9)
        panel(d, [100, y, 980, y + 195], GREEN if p >= 1 else CYAN, 1, w=6)
        ix, iy = 230, y + 98
        if i == 0:
            d.rounded_rectangle([ix - 42, iy - 72, ix + 42, iy + 72], radius=16, outline=col(WHITE), width=8)
            d.line([(ix - 14, iy + 52), (ix + 14, iy + 52)], fill=col(WHITE), width=7)
        elif i == 1:
            d.rounded_rectangle([ix - 70, iy - 52, ix + 70, iy + 36], radius=10, outline=col(WHITE), width=8)
            d.line([(ix - 95, iy + 54), (ix + 95, iy + 54)], fill=col(WHITE), width=12)
        else:
            d.rounded_rectangle([ix - 75, iy, ix + 75, iy + 55], radius=14, outline=col(WHITE), width=8)
            for dx in (-48, 48): d.line([(ix + dx, iy), (ix + dx, iy - 65)], fill=col(WHITE), width=8)
            for j in range(3): d.ellipse([ix - 40 + j * 32, iy + 20, ix - 26 + j * 32, iy + 34], fill=col(GREEN))
        text(d, (360, y + 70), name, F("anton", 70), col(WHITE), anchor="lm")
        d.rounded_rectangle([360, y + 130, 800, y + 154], radius=12, fill=(40, 46, 66, 255))
        d.rounded_rectangle([360, y + 130, 380 + 420 * p, y + 154], radius=12, fill=col(GREEN))
        check(d, 890, y + 98, 38, col(GREEN), w=14, p=prog(lt, st + .85, st + 1.15))
    title(d, "UPDATE TODAY", 1200, 84, GREEN)
    return {"warp": 1.0, "tint": (0, 25, 10)}


def s_safe2(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  STEP 2", GREEN, lt)
    p = eo(prog(lt, 0, .4))
    panel(d, [100, 440, 980, 790], GREEN, p, w=6)
    text(d, (CX, 505), "TWO-STEP LOGIN: ON", F("black", 44), col(GREEN, 255 * p))
    for i in range(6):
        x = 170 + i * 128
        panel(d, [x, 580, x + 104, 720], CYAN, p, r=16, w=4)
        if lt > .5 + i * .14:
            d.ellipse([x + 34, 632, x + 70, 668], fill=col(WHITE))
    q = eo(prog(lt, 1.6, 2.0))
    if q > 0:
        panel(d, [270, 860, 810, 1150], RED, q, w=6)
        text(d, (CX, 915), "shared_file.txt", F("mono", 40), col(GREY, 255 * q))
        text(d, (CX, 1030), "password: ******", F("mono", 40), col(WHITE, 255 * q))
        c = eback(prog(lt, 2.3, 2.65))
        if c > 0:
            cross(d, CX, 1010, int(110 * c), col(RED), w=26)
    q2 = eo(prog(lt, 2.4, 2.8))
    title(d, "NO PASSWORDS IN FILES", 1215, 72, WHITE, 255 * q2)
    return {"warp": .9, "tint": (0, 20, 15)}


def s_outro(d, fx, lt, dur, subs):
    rings(d, CX, 700, lt, GOLD, n=3, rmax=460, period=1.6, w=4)
    s = eback(prog(lt, 0, .35))
    text(d, (CX, 560), "IS YOUR DEVICE", F("anton", int(120 * (.6 + .4 * s))), col(WHITE))
    text(d, (CX, 720), "UPDATED?", F("anton", int(170 * (.6 + .4 * s))), col(GOLD))
    pill(d, CX - 190, 920, "  YES  ", F("black", 52), col(DARK), col(GREEN))
    pill(d, CX + 190, 920, "  NOT YET  ", F("black", 52), col(WHITE), col(RED))
    arrow(d, CX, 1020, CX, 1170 + 14 * math.sin(lt * 7), col(CYAN), w=20, head=60)
    return {"warp": 1.2}


V1S = {"hook": s_hook, "nets": s_nets, "job": s_job, "unknown": s_unknown, "offline": s_offline, "code": s_code,
       "pentagon": s_pentagon, "link": s_link, "artex": s_artex, "agents": s_agents, "safe1": s_safe1, "safe2": s_safe2,
       "outro": s_outro, "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
