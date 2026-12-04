import math, random
from PIL import ImageDraw
from engine import *
from scenes_v1 import sc_sign, curve_draw, CX

def v2_hook(d, fx, lt, dur, subs):
    cx, cy = CX, 760
    for r in (180, 300, 420):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col(GREEN, 90), width=3)
    a = lt * 4
    d.line([(cx, cy), (cx + 420 * math.cos(a), cy + 420 * math.sin(a))], fill=col(GREEN), width=6)
    for k in range(1, 12):
        d.pieslice([cx - 420, cy - 420, cx + 420, cy + 420], math.degrees(a) - k * 3, math.degrees(a) - (k - 1) * 3, fill=col(GREEN, 70 - k * 6))
    blink = int(lt * 4) % 2 == 0
    pill(d, CX, 400, "  SINGULARITY CHECK  ", F("black", 46), col(WHITE), col(RED if blink else (120, 20, 20)))
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 700), "HAS IT", F("anton", int(200 * s)), col(WHITE), lt, 1.2)
    s2 = eback(prog(lt, .4, .8))
    if s2 > 0: glitch_text(d, (CX, 900), "ARRIVED?", F("anton", int(230 * s2)), col(GOLD), lt + 1, 1.2)
    sh = int(14 * max(0, 1 - lt / 1.0)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0}

def v2_sides(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .45))
    d.rounded_rectangle([60 - 500 * (1 - p), 450, 520 - 500 * (1 - p), 1150], radius=30, fill=(0, 40, 50, 230), outline=col(CYAN), width=5)
    d.rounded_rectangle([560 + 500 * (1 - p), 450, 1020 + 500 * (1 - p), 1150], radius=30, fill=(50, 0, 30, 230), outline=col(MAG), width=5)
    text(d, (290 - 500 * (1 - p), 800), "REAL", F("anton", 140), col(CYAN))
    text(d, (790 + 500 * (1 - p), 800), "HYPE", F("anton", 140), col(MAG))
    s = eback(prog(lt, .35, .7))
    if s > 0:
        r = 95 * s
        d.ellipse([CX - r, 800 - r, CX + r, 800 + r], fill=col(WHITE))
        text(d, (CX, 800), "VS", F("anton", int(90 * s)), col(DARK))
    return {"warp": 1.5}

def v2_for(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 430), "THE CASE FOR", F("anton", 120), col(GREEN, 255 * q), spacing=4)
    items = [("Hard math problems", "solved by AI", .9), ("Software built in", "weeks, not years", 2.6)]
    for i, (a, b, st) in enumerate(items):
        p = eo(prog(lt, st, st + .4))
        if p <= 0: continue
        y = 640 + i * 300; x = 110 + 120 * (1 - p)
        d.rounded_rectangle([x, y, x + 860, y + 240], radius=28, fill=(6, 30, 20, int(240 * p)), outline=col(GREEN, 255 * p), width=4)
        d.ellipse([x + 40, y + 70, x + 140, y + 170], fill=col(GREEN, 255 * p))
        check(d, x + 90, y + 122, 28, col(DARK), w=12, p=prog(lt, st + .2, st + .6))
        d.text((x + 180, y + 85), a, font=F("black", 52), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((x + 180, y + 160), b, font=F("semi", 46), fill=col(GREY, 255 * p), anchor="lm")
    return {"warp": 1.0}

def v2_against(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 440), "THE PUSHBACK", F("anton", int(130 * q)), col(RED), spacing=4)
    p = eo(prog(lt, .4, .8))
    y = 620 + 60 * (1 - p)
    d.rounded_rectangle([90, y, 990, y + 520], radius=32, fill=(30, 8, 14, int(245 * p)), outline=col(RED, 255 * p), width=4)
    text(d, (CX, y + 90), "“", F("anton", 200), col(RED, 160 * p))
    text(d, (CX, y + 250), "YANN LeCUN", F("anton", 120), col(WHITE, 255 * p), spacing=4)
    text(d, (CX, y + 370), "AI pioneer · Turing Award winner", F("semi", 46), col(GREY, 255 * p))
    return {"warp": 0.6, "tint": (40, 0, 10)}

def v2_car(d, fx, lt, dur, subs):
    hy = 560; by = 1200
    d.polygon([(CX - 40, hy), (CX + 40, hy), (CX + 520, by), (CX - 520, by)], fill=(20, 22, 34, 240))
    for k in range(8):
        z = ((k / 8) + lt * .9) % 1.0
        y1 = lerp(hy, by, z ** 2); y2 = lerp(hy, by, min(1, (z + .06) ** 2))
        w1 = lerp(3, 18, z ** 2)
        d.polygon([(CX - w1, y1), (CX + w1, y1), (CX + w1 * 1.3, y2), (CX - w1 * 1.3, y2)], fill=col(GOLD, 220))
    cy = 1060 + 4 * math.sin(lt * 20)
    d.rounded_rectangle([CX - 190, cy - 120, CX + 190, cy + 40], radius=40, fill=col(CYAN))
    d.rounded_rectangle([CX - 130, cy - 190, CX + 130, cy - 100], radius=30, fill=col((0, 150, 170)))
    for sx in (-120, 120): d.ellipse([CX + sx - 40, cy + 10, CX + sx + 40, cy + 80], fill=col((10, 10, 10)), outline=col(GREY), width=5)
    d.ellipse([CX - 170, cy - 70, CX - 120, cy - 40], fill=col(GOLD)); d.ellipse([CX + 120, cy - 70, CX + 170, cy - 40], fill=col(GOLD))
    q = eo(prog(lt, 0, .3))
    d.rounded_rectangle([110, 330, 970, 470], radius=26, fill=(30, 8, 14, int(240 * q)), outline=col(RED, 255 * q), width=4)
    d.text((160, 400), "FULL SELF-DRIVING", font=F("black", 56), fill=col(WHITE, 255 * q), anchor="lm")
    cross(d, 900, 400, 30 * eo(prog(lt, .6, .9)), col(RED), w=14)
    p = eo(prog(lt, 2.4, 2.8))
    if p > 0:
        hrs = int(20 * eo(prog(lt, 2.6, 4.6)))
        pill(d, CX, 1300, f"A TEEN LEARNS IN ~{hrs} HRS", F("black", 50), col(DARK, 255 * p), col(GOLD, 255 * p))
    return {"warp": 2.0}

def gauge(d, cx, cy, r, val, label, t):
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 300, fill=col(GREEN), width=26)
    d.arc([cx - r, cy - r, cx + r, cy + r], 300, 330, fill=col(GOLD), width=26)
    d.arc([cx - r, cy - r, cx + r, cy + r], 330, 360, fill=col(RED), width=26)
    a = math.radians(180 + 180 * val + 3 * math.sin(t * 25) * (val > .85))
    d.line([(cx, cy), (cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a))], fill=col(WHITE), width=12)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=col(WHITE))
    text(d, (cx, cy + 70), label, F("black", 48), col(WHITE))

def v2_limits(d, fx, lt, dur, subs):
    split = dur * .46
    if lt < split:
        q = eback(prog(lt, 0, .4))
        text(d, (CX, 640), "FAST PROGRESS", F("anton", int(130 * q)), col(WHITE), spacing=3)
        s = eback(prog(lt, .5, .9))
        if s > 0:
            text(d, (CX, 820), "≠", F("black", int(200 * s)), col(RED))
        s2 = eback(prog(lt, .9, 1.3))
        if s2 > 0: text(d, (CX, 1010), "SINGULARITY", F("anton", int(130 * s2)), col(GOLD), spacing=3)
    else:
        l = lt - split
        q = eo(prog(l, 0, .3))
        text(d, (CX, 430), "HARD LIMITS", F("anton", 130), col(RED, 255 * q), spacing=4)
        g1 = eo(prog(l, .2, 1.4)) * .95; g2 = eo(prog(l, .6, 1.8)) * .97
        gauge(d, CX, 790, 250, g1, "COMPUTE", lt)
        gauge(d, CX, 1180, 250, g2, "ENERGY", lt + 1)
    return {"warp": 0.8}

def v2_you(d, fx, lt, dur, subs):
    rings(d, CX, 800, lt, GOLD, n=4, rmax=460, period=1.4, w=6)
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 470), "WHAT IT MEANS FOR", F("black", 58), col(WHITE, 255 * q), spacing=3)
    s = eback(prog(lt, .25, .65))
    text(d, (CX, 820), "YOU", F("anton", int(360 * s)), col(GOLD))
    return {"warp": 2.5}

def numtitle(d, lt, num, title, c):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 370, num, F("anton", 70), col(DARK, 255 * q), col(c, 255 * q), padx=36, pady=10)
    text(d, (CX, 500), title, F("anton", 150), col(WHITE, 255 * q), spacing=4)

def v2_jobs(d, fx, lt, dur, subs):
    numtitle(d, lt, "01", "JOBS", CYAN)
    text(d, (CX, 640), "AUTOMATING FIRST", F("black", 46), col(CYAN), spacing=4)
    for i, lab in enumerate(["CODING", "WRITING", "ANALYSIS"]):
        st = 1.2 + i * .55
        p = eio(prog(lt, st, st + 1.8)) * (0.92 - i * .08)
        y = 790 + i * 170
        d.text((110, y), lab, font=F("black", 48), fill=col(WHITE), anchor="lm")
        d.rounded_rectangle([110, y + 45, 970, y + 95], radius=25, fill=(30, 36, 56, 255))
        if p > 0.02:
            d.rounded_rectangle([110, y + 45, 110 + 860 * p, y + 95], radius=25, fill=col(mix(CYAN, MAG, p)))
        if p > 0.02 and int(lt * 4) % 2 == 0:
            d.text((970, y), "AI ▲", font=F("black", 40), fill=col(MAG), anchor="rm")
    return {"warp": 1.2}

def v2_skills(d, fx, lt, dur, subs):
    numtitle(d, lt, "02", "SKILLS", GREEN)
    cx, cy = CX, 900
    for i in range(6):
        a = -math.pi / 2 + i * math.tau / 6 + lt * .4
        x, y = cx + 300 * math.cos(a), cy + 220 * math.sin(a)
        lit = prog(lt, .6 + i * .25, .9 + i * .25)
        d.line([(cx, cy), (x, y)], fill=col(GREEN, 60 + 195 * lit), width=5)
        d.ellipse([x - 44, y - 44, x + 44, y + 44], fill=col((10, 30, 22)), outline=col(GREEN, 80 + 175 * lit), width=5)
        text(d, (x, y), "AI", F("black", 32), col(GREEN, 100 + 155 * lit))
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=col(WHITE))
    d.ellipse([cx - 22, cy - 50, cx + 22, cy - 6], fill=col(DARK)); d.pieslice([cx - 44, cy - 4, cx + 44, cy + 80], 180, 360, fill=col(DARK))
    p1 = eback(prog(lt, 1.8, 2.2)); p2 = eback(prog(lt, 3.0, 3.4))
    if p1 > 0: pill(d, CX - 230, 1260, "DIRECT AI ✓", F("black", int(44 * p1)), col(DARK), col(GREEN))
    if p2 > 0: pill(d, CX + 230, 1260, "COMPETE ✗", F("black", int(44 * p2)), col(WHITE), col(RED))
    return {"warp": 1.0}

def v2_sec(d, fx, lt, dur, subs):
    numtitle(d, lt, "03", "SECURITY", RED)
    cx, cy = CX, 900; s = 1 + .05 * math.sin(lt * 8)
    pts = [(cx, cy - 200 * s), (cx + 170 * s, cy - 130 * s), (cx + 150 * s, cy + 60 * s), (cx, cy + 200 * s), (cx - 150 * s, cy + 60 * s), (cx - 170 * s, cy - 130 * s)]
    d.polygon(pts, fill=(10, 20, 40, 220), outline=col(CYAN))
    d.line(pts + [pts[0]], fill=col(CYAN), width=8)
    text(d, (cx, cy), "!", F("anton", 220), col(RED if int(lt * 5) % 2 else WHITE))
    alerts = [("DEEPFAKE DETECTED", 1.0, -1, 700), ("PHISHING SCAM", 1.7, 1, 930), ("CYBER ATTACK", 2.5, -1, 1160)]
    for lab, st, side, y in alerts:
        p = eback(prog(lt, st, st + .35))
        if p <= 0: continue
        x = CX + side * 170 + side * 400 * (1 - p)
        f = F("black", 40); w = d.textlength("⚠ " + lab, font=f)
        d.rounded_rectangle([x - w / 2 - 30, y - 45, x + w / 2 + 30, y + 45], radius=18, fill=(70, 6, 12, 240), outline=col(RED), width=4)
        d.text((x, y), "⚠ " + lab, font=f, fill=col(WHITE), anchor="mm")
    return {"warp": 1.5, "tint": (40, 0, 0)}

def v2_control(d, fx, lt, dur, subs):
    numtitle(d, lt, "04", "CONTROL", MAG)
    cx, cy = CX, 800
    op = eo(prog(lt, .2, .6))
    blink = 1 - (0.9 if 1.9 < lt % 3 < 2.05 else 0)
    hh = 130 * op * blink
    d.ellipse([cx - 320, cy - hh * 1.5, cx + 320, cy + hh * 1.5], fill=col((240, 240, 255)))
    if hh > 30:
        lx = 110 * math.sin(lt * 1.6); ly = 25 * math.sin(lt * 2.3)
        r = min(115, hh * .9)
        d.ellipse([cx + lx - r, cy + ly - r, cx + lx + r, cy + ly + r], fill=col(MAG))
        d.ellipse([cx + lx - r * .45, cy + ly - r * .45, cx + lx + r * .45, cy + ly + r * .45], fill=col((5, 5, 10)))
        d.ellipse([cx + lx - r * .5 + 20, cy + ly - r * .55, cx + lx - r * .5 + 50, cy + ly - r * .55 + 30], fill=col(WHITE))
    q = eo(prog(lt, 1.6, 2.0))
    text(d, (CX, 1110), "WHO CHECKS", F("anton", 92), col(WHITE, 255 * q), spacing=3)
    text(d, (CX, 1210), "THE MACHINE?", F("anton", 92), col(MAG, 255 * q), spacing=3)
    return {"warp": 0.7}

def v2_end(d, fx, lt, dur, subs):
    x0, y0, x1, y1 = 150, 1150, 950, 440
    p = eio(prog(lt, 0, dur * .55))
    curve_draw(d, x0, y0, x1, y1, p, k=7, t=lt)
    d.line([(x0, y0), (x1 + 20, y0)], fill=col(GREY), width=4); d.line([(x0, y0), (x0, y1 - 40)], fill=col(GREY), width=4)
    q = eo(prog(lt, 1.6, 2.0))
    text(d, (470, 520), "THE CURVE", F("anton", 100), col(WHITE, 255 * q))
    text(d, (470, 630), "IS BENDING", F("anton", 100), col(MAG, 255 * q))
    s = eback(prog(lt, dur - 1.4, dur - 1.0))
    if s > 0:
        pill(d, CX, 1290, "ARE YOU READY?", F("anton", int(90 * s)), col(DARK), col(GOLD), padx=40, pady=22)
    return {"warp": 1 + 3 * prog(lt, 0, dur)}

V2S = {"hook": v2_hook, "sides": v2_sides, "for": v2_for, "against": v2_against, "car": v2_car,
       "limits": v2_limits, "you": v2_you, "jobs": v2_jobs, "skills": v2_skills, "sec": v2_sec,
       "control": v2_control, "end": v2_end, "sign": lambda *a: sc_sign(*a, "PART 2 OF 2")}
