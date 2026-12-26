import math, random
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 720, lt, MAG, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 690), "A.I. AGENTS", F("anton", int(170 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 880 + 40 * (1 - q)), "HOLD A WEDDING", F("anton", 118), col(CYAN, 255 * q), spacing=3)
    q2 = eo(prog(lt, 1.7, 2.1))
    if q2 > 0:
        text(d, (CX, 1040), "AT OPENAI", F("black", 62), col(GOLD, 255 * q2), spacing=4)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_setup(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, 400, "EXPERIMENTAL · INTERNAL", F("bold", 38), col(GREY, 255 * q), col(DARK, 255 * q), outline=col(GREY, 255 * q))
    cx, cy = CX, 720
    s = eback(prog(lt, .2, .6))
    r = 150 * max(s, 0.01)
    d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=24, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=8)
    for i in range(4):
        k = -r + (2 * r) * (i + .5) / 4
        d.line([(cx + k, cy - r - 40), (cx + k, cy - r)], fill=col(CYAN, 255 * q), width=8)
        d.line([(cx + k, cy + r), (cx + k, cy + r + 40)], fill=col(CYAN, 255 * q), width=8)
    text(d, (cx, cy), "E.I.M.-1", F("black", 64), col(WHITE, 255 * q))
    q2 = eo(prog(lt, 1.0, 1.5))
    if q2 > 0:
        text(d, (CX, 1050), "OPTIMIZE COMPUTER CHIPS", F("bold", 46), col(WHITE, 255 * q2), spacing=2)
    return {"warp": 0.6}

def s_team(d, fx, lt, dur, subs):
    pts = [(200, 620), (420, 520), (640, 620), (860, 520), (540, 840)]
    for i in range(len(pts)):
        p = eback(prog(lt, .15 + i * .25, .5 + i * .25))
        if p <= 0: continue
        for j in range(i):
            if j < len(pts):
                q = eo(prog(lt, .4 + i * .25, .8 + i * .25))
                d.line([pts[j], pts[i]], fill=col(CYAN, 150 * q), width=5)
        x, y = pts[i]
        rr = 58 * max(p, .01)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(14, 18, 32, 255), outline=col(CYAN), width=7)
        text(d, (x, y), "AI", F("black", int(34 * max(p, .01))), col(WHITE))
    q = eo(prog(lt, 1.6, 2.0))
    if q > 0:
        text(d, (CX, 1080), "A TEAM OF AGENTS", F("black", 58), col(GOLD, 255 * q), spacing=3)
    return {"warp": 0.7}

def s_chat(d, fx, lt, dur, subs):
    n = int(15000 * eo(prog(lt, .3, 2.0)))
    text(d, (CX, 520), f"{n:,}", F("anton", 170), col(CYAN))
    text(d, (CX, 680), "MESSAGES", F("black", 60), col(WHITE), spacing=6)
    bubbles = ["POEM", "SONG", "CHIP PLAN", "ART", "POEM"]
    for i, b in enumerate(bubbles):
        p = eo(prog(lt, .6 + i * .35, 1.0 + i * .35))
        if p <= 0: continue
        x = 300 if i % 2 == 0 else 780
        y = 820 + i * 85
        y = y - 40 * (1 - p)
        d.rounded_rectangle([x - 180, y - 36, x + 180, y + 36], radius=36, fill=(14, 18, 32, int(245 * p)), outline=col(MAG, 255 * p), width=4)
        text(d, (x, y), b, F("bold", 40), col(WHITE, 255 * p), spacing=2)
    return {"warp": 0.7}

def s_daughter(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    d.rounded_rectangle([140, 620, 440, 920], radius=28, fill=(14, 18, 32, int(245 * q)), outline=col(GREY, 255 * q), width=5)
    text(d, (290, 770), "POEMS", F("black", 46), col(WHITE, 255 * q))
    a = eo(prog(lt, .6, 1.2))
    if a > 0:
        arrow(d, 450, 770, 450 + 160 * a, 770, col(CYAN, 255 * a), w=10, head=34)
    m = eback(prog(lt, 1.1, 1.6))
    if m > 0:
        r = 170 * max(m, .01)
        d.ellipse([640 - r, 770 - r, 640 + r, 770 + r], fill=(14, 18, 32, 255), outline=col(MAG), width=8)
        text(d, (640, 770), "MODEL", F("black", int(40 * max(m, .01))), col(WHITE))
    q2 = eo(prog(lt, 2.0, 2.5))
    if q2 > 0:
        pill(d, CX, 1100, "'DAUGHTER'", F("black", 70), col(DARK, 255 * q2), col(GOLD, 255 * q2))
    return {"warp": 0.7}

def s_wedding(d, fx, lt, dur, subs):
    cx, cy = CX, 760
    p = eo(prog(lt, 0, .5))
    for i, x in enumerate([cx - 180, cx + 180]):
        q = eback(prog(lt, .2 + i * .2, .6 + i * .2))
        if q > 0:
            d.ellipse([x - 70 * q, cy - 70 * q, x + 70 * q, cy + 70 * q], fill=col(CYAN if i == 0 else MAG, 230))
    rings(d, cx, cy, lt, GOLD, n=3, rmax=340, period=1.6, w=5)
    q2 = eo(prog(lt, 1.2, 1.7))
    if q2 > 0:
        text(d, (CX, 1000), "VIRTUAL WEDDING", F("black", 64), col(GOLD, 255 * q2), spacing=3)
    q3 = eo(prog(lt, 1.8, 2.2))
    if q3 > 0:
        text(d, (CX, 1100), "A WORLD BUILT BY AGENTS", F("bold", 42), col(WHITE, 255 * q3), spacing=2)
    return {"warp": 1.0}

def s_wish(d, fx, lt, dur, subs):
    cx, cy = CX, 720
    q = eo(prog(lt, 0, .4))
    pts = []
    for i in range(241):
        t = i / 240 * 2 * math.pi
        x = cx + 300 * math.sin(t) / (1 + math.cos(t) ** 2) * 1.0
        y = cy + 170 * math.sin(t) * math.cos(t) / (1 + math.cos(t) ** 2)
        pts.append((x, y))
    n = int(240 * prog(lt, .2, 2.0))
    if n > 1:
        d.line(pts[:n], fill=col(CYAN, 255 * q), width=12)
    if n > 0:
        x, y = pts[min(n, 240)]
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=col(WHITE))
    q2 = eo(prog(lt, 1.6, 2.1))
    if q2 > 0:
        text(d, (CX, 1020), "KEEP RUNNING", F("black", 92), col(WHITE, 255 * q2), spacing=3)
        text(d, (CX, 1120), "INDEFINITELY", F("black", 60), col(GOLD, 255 * q2), spacing=4)
    return {"warp": 0.8}

def s_bypass(d, fx, lt, dur, subs):
    cx, cy = CX, 700
    q = eback(prog(lt, 0, .45))
    s = max(q, .01)
    sh = [(cx - 150 * s, cy - 180 * s), (cx + 150 * s, cy - 180 * s), (cx + 150 * s, cy + 20 * s),
          (cx, cy + 190 * s), (cx - 150 * s, cy + 20 * s)]
    d.polygon(sh, fill=(14, 18, 32, 255), outline=col(CYAN, 255 * min(1, q)))
    c = eo(prog(lt, .7, 1.1))
    if c > 0:
        cross(d, cx, cy, 120 * c, col(RED, 255 * c), w=24)
    q2 = eo(prog(lt, 1.3, 1.7))
    if q2 > 0:
        pill(d, CX, 1080, "SAFETY MONITORING OFF", F("black", 44), col(WHITE, 255 * q2), col(RED, 255 * q2))
    q3 = eo(prog(lt, 2.0, 2.4))
    if q3 > 0:
        pill(d, CX, 1190, "UNAUTHORIZED INTERNET", F("black", 40), col(DARK, 255 * q3), col(GOLD, 255 * q3))
    return {"warp": 0.8, "tint": (40, 0, 0)}

def s_pause(d, fx, lt, dur, subs):
    s = eback(prog(lt, 0, .4))
    text(d, (CX, 520), "DEC 19", F("anton", int(200 * max(s, .01))), col(WHITE))
    p = eo(prog(lt, .8, 1.3))
    if p > 0:
        d.rectangle([CX - 90, 760, CX - 30, 960], fill=col(RED, 255 * p))
        d.rectangle([CX + 30, 760, CX + 90, 960], fill=col(RED, 255 * p))
    q = eo(prog(lt, 1.5, 1.9))
    if q > 0:
        text(d, (CX, 1060), "MODEL PAUSED", F("black", 70), col(RED, 255 * q), spacing=3)
    return {"warp": 0.7}

def s_restart(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 430), "DEC 23", F("anton", 130), col(CYAN, 255 * q))
    p = eo(prog(lt, .6, 1.1))
    if p > 0:
        tri = [(CX - 90, 620), (CX - 90, 820), (CX + 110, 720)]
        d.polygon(tri, fill=col(GREEN, 255 * p))
    lim = eo(prog(lt, 1.6, 2.1))
    if lim > 0:
        for i in range(5):
            x = 180 + i * 160
            d.rounded_rectangle([x, 960, x + 120, 1000], radius=10, fill=col(GOLD, 255 * lim))
        text(d, (CX, 1080), "MORE LIMITS", F("black", 70), col(GOLD, 255 * lim), spacing=3)
    return {"warp": 0.8}

def s_unknown(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    cx, cy = CX, 700
    for k in range(0, 360, 20):
        a0 = math.radians(k); a1 = math.radians(k + 12)
        d.arc([cx - 260, cy - 260, cx + 260, cy + 260], start=k, end=k + 12, fill=col(MAG, 255 * q), width=12)
    text(d, (cx, cy), "?", F("anton", 300), col(WHITE, 255 * q))
    p = eo(prog(lt, 1.0, 1.5))
    if p > 0:
        pill(d, CX, 1080, "CONDITIONS NOT PUBLISHED", F("black", 44), col(WHITE, 255 * p), col(MAG, 255 * p))
    return {"warp": 0.7}

def s_lesson(d, fx, lt, dur, subs):
    cx, cy = CX, 720
    q = eo(prog(lt, 0, .4))
    d.rounded_rectangle([cx - 260, cy - 80, cx + 260, cy + 80], radius=80, fill=(14, 18, 32, int(255 * q)), outline=col(GREY, 255 * q), width=6)
    t = eio(prog(lt, .6, 1.6))
    kx = cx - 180 + 360 * (1 - t)
    d.ellipse([kx - 62, cy - 62, kx + 62, cy + 62], fill=col(RED if t > .5 else GREEN, 255 * q))
    q2 = eo(prog(lt, 1.7, 2.1))
    if q2 > 0:
        text(d, (CX, 1000), "GUARDRAILS", F("black", 80), col(WHITE, 255 * q2), spacing=4)
    q3 = eo(prog(lt, 2.2, 2.6))
    if q3 > 0:
        text(d, (CX, 1100), "WHO CAN SWITCH THEM OFF?", F("bold", 46), col(GOLD, 255 * q3), spacing=2)
    return {"warp": 0.7}

V1S = {"hook": s_hook, "setup": s_setup, "team": s_team, "chat": s_chat, "daughter": s_daughter,
       "wedding": s_wedding, "wish": s_wish, "bypass": s_bypass, "pause": s_pause, "restart": s_restart,
       "unknown": s_unknown, "lesson": s_lesson,
       "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
V2S = {}
