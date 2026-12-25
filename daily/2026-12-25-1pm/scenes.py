import math, random
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"

CODE_L = ["def train(model):", "  scale_compute(gpus)", "  run_evals(model)",
          "  if risk > limit:", "    pause_release()", "  deploy(model)"]

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 720), "SAM ALTMAN", F("anton", int(190 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 900 + 40 * (1 - q)), "WANTS A WATCHDOG", F("anton", 120), col(CYAN, 255 * q), spacing=4)
    q2 = eo(prog(lt, 1.7, 2.1))
    if q2 > 0:
        text(d, (CX, 1050), "FOR AI", F("black", 62), col(GOLD, 255 * q2), spacing=4)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_post(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    y0 = 430 + 80 * (1 - q)
    text(d, (CX, 360), "ON X  ·  DEC 23, 2026", F("bold", 38), col(GREY, 255 * q), spacing=3)
    d.rounded_rectangle([70, y0, 1010, y0 + 640], radius=34, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=4)
    body = "Calling for a new federal agency to regulate the most powerful A.I. systems."
    end = min(3.4, max(1.0, dur - 1.0))
    n = int(len(body) * prog(lt, .4, end))
    shown = body[:n]
    f = F("bold", 60); lines, cur = [], ""
    for w in shown.split(" "):
        tst = (cur + " " + w).strip()
        if d.textlength(tst, font=f) > 860: lines.append(cur); cur = w
        else: cur = tst
    lines.append(cur)
    for i, ln in enumerate(lines):
        d.text((120, y0 + 120 + i * 80), ln, font=f, fill=col(WHITE, 255 * q), anchor="lm")
    if n < len(body) and int(lt * 3) % 2 == 0 and lines:
        x = 120 + d.textlength(lines[-1], font=f) + 6
        yy = y0 + 120 + (len(lines) - 1) * 80
        d.rectangle([x, yy - 30, x + 6, yy + 30], fill=col(CYAN))
    q2 = eo(prog(lt, 2.0, 2.6))
    d.text((120, y0 + 540), "SAM ALTMAN", font=F("black", 40), fill=col(GOLD, 255 * q2), anchor="lm")
    return {"warp": 0.8}

def s_limits(d, fx, lt, dur, subs):
    top, base = 560, 1180
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), "HOW SMART A.I. CAN GET", F("bold", 44), col(GREY, 255 * q), spacing=2)
    for x in range(120, 960, 40):
        d.line([(x, top), (x + 20, top)], fill=col(RED, 255 * q), width=10)
    text(d, (CX, top - 50), "LIMIT", F("black", 52), col(RED, 255 * q), spacing=6)
    p = eo(prog(lt, .3, 2.0))
    h = (base - top) * p
    if h > 0:
        d.rectangle([CX - 110, base - h, CX + 110, base], fill=col(CYAN, 220))
        if p > .15:
            pill(d, CX, max(base - h + 70, top + 70), "A.I.", F("black", 48), col(DARK), col(WHITE))
    text(d, (CX, base + 50), "RELATIVE TO PEOPLE", F("bold", 40), col(WHITE, 255 * q), spacing=2)
    return {"warp": 0.6}

def s_rise(d, fx, lt, dur, subs):
    base = 1150
    cap = 200 + 320 * eio(prog(lt, .2, 2.0))
    lim = 260 + 430 * eio(prog(lt, 1.6, 3.8))
    d.rectangle([200, base - cap, 520, base], fill=col(CYAN, 220))
    text(d, (360, base + 50), "CAPABILITY", F("black", 40), col(CYAN))
    yL = base - lim
    for x in range(560, 960, 40):
        d.line([(x, yL), (x + 20, yL)], fill=col(RED), width=10)
    text(d, (760, yL - 50), "LIMIT", F("black", 52), col(RED), spacing=4)
    q = eo(prog(lt, 3.4, 4.0))
    if q > 0:
        text(d, (CX, 400), "CAN RISE", F("anton", 130), col(GOLD, 255 * q), spacing=6)
    return {"warp": 0.8}

def s_scope(d, fx, lt, dur, subs):
    cx, cy = CX, 760
    q = eo(prog(lt, 0, .3))
    d.ellipse([cx - 400, cy - 400, cx + 400, cy + 400], outline=col(GREY, 255 * q), width=5)
    text(d, (cx, 330), "ALL A.I.", F("bold", 40), col(GREY, 255 * q), spacing=3)
    m = eo(prog(lt, .4, .9))
    if m > 0:
        d.ellipse([cx - 250 * m, cy - 250 * m, cx + 250 * m, cy + 250 * m], outline=col(CYAN, 255 * m), width=6)
        text(d, (cx, 462), "REASONABLY CAPABLE", F("bold", 40), col(CYAN, 255 * m), spacing=2)
    c = eback(prog(lt, 1.2, 1.7))
    if c > 0:
        pulse = 1 + .06 * math.sin(lt * 7)
        d.ellipse([cx - 110 * c * pulse, cy - 110 * c * pulse, cx + 110 * c * pulse, cy + 110 * c * pulse], fill=col(RED, 230))
        rings(d, cx, cy, lt, RED, n=2, rmax=260, period=1.4, w=4)
    q2 = eo(prog(lt, 1.9, 2.3))
    pill(d, CX, 1210, "CATASTROPHIC HARM", F("black", 48), col(WHITE, 255 * q2), col(RED, 255 * q2))
    return {"warp": 0.7}

def s_inspect(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    for i, ln in enumerate(CODE_L):
        c = GREEN if i in (2, 3, 4) else WHITE
        d.text((150, 470 + i * 90), ln, font=F("mono", 42), fill=col(c, 255 * q), anchor="lm")
    mx = 880 + 30 * math.sin(lt * 1.5)
    my = 700 + 160 * math.sin(lt * 2.3 + 1)
    d.ellipse([mx - 120, my - 120, mx + 120, my + 120], fill=(120, 230, 255, 40), outline=col(CYAN), width=12)
    d.line([(mx + 95, my + 95), (mx + 190, my + 190)], fill=col(CYAN), width=22)
    q2 = eo(prog(lt, 1.0, 1.4))
    pill(d, CX, 1210, "INSPECT", F("black", 56), col(DARK, 255 * q2), col(CYAN, 255 * q2))
    return {"warp": 0.6}

def s_dc(d, fx, lt, dur, subs):
    cx, top, base = CX, 600, 1090
    q = eo(prog(lt, 0, .4))
    d.polygon([(cx - 340, top), (cx + 340, top), (cx, top - 170)], fill=col((40, 50, 80), 255 * q), outline=col(WHITE, 255 * q))
    d.rectangle([cx - 340, top, cx + 340, top + 34], fill=col(WHITE, 255 * q))
    for i in range(6):
        x = cx - 275 + i * 110
        d.rectangle([x - 18, top + 50, x + 18, base - 40], fill=col(GREY, 255 * q))
    d.rectangle([cx - 380, base - 40, cx + 380, base], fill=col(WHITE, 255 * q))
    s = eback(prog(lt, .8, 1.3))
    if s > 0:
        pill(d, CX, 372, "ALTMAN + BROCKMAN", F("black", int(46 * max(s, .01))), col(DARK), col(GOLD))
    q2 = eo(prog(lt, 1.8, 2.2))
    if q2 > 0:
        text(d, (CX, 1180), "WASHINGTON", F("black", 58), col(WHITE, 255 * q2), spacing=6)
    return {"warp": 0.8}

def s_urgent(d, fx, lt, dur, subs):
    s = eback(prog(lt, 0, .35))
    pulse = 1 + .04 * math.sin(lt * 8)
    rings(d, CX, 720, lt, RED, n=3, rmax=460, period=1.4, w=4)
    text(d, (CX, 720), "URGENT", F("anton", int(230 * s * pulse)), col(RED))
    q = eo(prog(lt, .9, 1.3))
    text(d, (CX, 1000), "MOMENT FOR A.I.", F("black", 74), col(WHITE, 255 * q))
    return {"shake": (0, 0), "warp": 1.6, "tint": (50, 0, 0)}

def s_intl(d, fx, lt, dur, subs):
    q1 = eback(prog(lt, 0, .4)); q2 = eback(prog(lt, .5, .9)); lk = eo(prog(lt, 1.0, 1.6))
    if q1 > 0:
        pill(d, CX, 560, "FEDERAL AGENCY", F("black", int(50 * max(q1, .01))), col(WHITE), col(CYAN))
    if q2 > 0:
        pill(d, CX, 1020, "INTERNATIONAL BODY", F("black", int(50 * max(q2, .01))), col(DARK), col(GOLD))
    if lk > 0:
        d.line([(CX, 620), (CX, 620 + 280 * lk)], fill=col(MAG), width=8)
        t = (lt * 0.8) % 1
        y = 620 + 280 * t
        d.ellipse([CX - 16, y - 16, CX + 16, y + 16], fill=col(WHITE))
    rings(d, CX, 800, lt, GOLD, n=3, rmax=160, period=1.8, w=4)
    return {"warp": 0.8}

def s_congress(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    d.rounded_rectangle([250, 420, 830, 1010], radius=20, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=4)
    text(d, (CX, 370), "PROPOSED AGENCY", F("bold", 40), col(GREY, 255 * q), spacing=3)
    for i in range(9):
        p = eo(prog(lt, .3 + i * .15, .6 + i * .15))
        w = (460 if i % 3 else 300) * p
        d.rectangle([300, 480 + i * 56, 300 + w, 510 + i * 56], fill=col(GREY, 200 * q))
    s = eback(prog(lt, 1.8, 2.2))
    if s > 0:
        pill(d, CX, 1200, "NEEDS CONGRESS", F("black", int(56 * max(s, .01))), col(DARK), col(GOLD))
    return {"warp": 0.7}

def s_decide(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .4))
    rings(d, CX, 640, lt, MAG, n=2, rmax=260, period=1.6, w=4)
    text(d, (CX, 640), "?", F("anton", int(360 * max(q, .01))), col(WHITE))
    a = eo(prog(lt, .6, 1.2))
    if a > 0:
        arrow(d, CX, 820, CX - (CX - 270) * a, 820 + 260 * a, col(CYAN), w=10, head=34)
        arrow(d, CX, 820, CX + (810 - CX) * a, 820 + 260 * a, col(MAG), w=10, head=34)
    b = eback(prog(lt, 1.3, 1.7))
    if b > 0:
        pill(d, 270, 1140, "GOVERNMENTS", F("black", int(46 * max(b, .01))), col(DARK), col(CYAN))
        pill(d, 810, 1140, "AI COMPANIES", F("black", int(46 * max(b, .01))), col(WHITE), col(MAG))
    return {"warp": 1.0}

def s_watch(d, fx, lt, dur, subs):
    items = ["WHICH COMPANIES SIGN ON", "WHAT CONGRESS WRITES"]
    for i, lab in enumerate(items):
        y = 620 + i * 240
        p = eo(prog(lt, .2 + i * .9, .8 + i * .9))
        d.rounded_rectangle([110, y - 100, 970, y + 100], radius=26, fill=(14, 18, 32, int(245 * p)), outline=col(CYAN, 255 * p), width=4)
        check(d, 200, y, 44, col(GREEN), w=16, p=prog(lt, .6 + i * .9, 1.4 + i * .9))
        d.text((290, y), lab, font=F("black", 46), fill=col(WHITE, 255 * p), anchor="lm")
    return {"warp": 0.6}

V1S = {"hook": s_hook, "post": s_post, "limits": s_limits, "rise": s_rise, "scope": s_scope,
       "inspect": s_inspect, "dc": s_dc, "urgent": s_urgent, "intl": s_intl, "congress": s_congress,
       "decide": s_decide, "watch": s_watch,
       "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
