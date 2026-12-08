import math, random, os
from PIL import ImageDraw
from engine import *
from kit import CX
from scripts import LANG
import engine

HI = LANG == "hi"
SERIES = "सर्वोच्च न्यायालय के फ़ैसले" if HI else "SUPREME COURT EXPLAINED"
PANEL = (14, 18, 32)


def L(en, hi):
    return hi if HI else en


def folder(d, cx, cy, w, h, a=255, c=GOLD, label=None, fs=40):
    """Manila file folder with a tab."""
    tw = w * .38
    d.rounded_rectangle([cx - w / 2, cy - h / 2 - h * .12, cx - w / 2 + tw, cy - h / 2 + 20], radius=14, fill=col(mix(c, DARK, .25), a))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=18, fill=col(mix(c, DARK, .1), a), outline=col(WHITE, a * .6), width=3)
    for i in range(3):
        y = cy - h * .2 + i * h * .16
        d.line([(cx - w * .32, y), (cx + w * .32, y)], fill=col(DARK, a * .5), width=6)
    if label:
        text(d, (cx, cy + h * .32), label, F("black", fs), col(DARK, a))


def stamp(d, cx, cy, s, c, p, fs=64):
    if p <= 0: return
    sc = 1 + 1.2 * (1 - eo(p))
    f = F("black", int(fs * sc))
    w, h = tsize(d, s, f)
    pad = 24 * sc
    d.rounded_rectangle([cx - w / 2 - pad, cy - h / 2 - pad, cx + w / 2 + pad, cy + h / 2 + pad], radius=14, outline=col(c, 255 * min(1, p * 2)), width=int(8 * sc))
    text(d, (cx, cy), s, f, col(c, 255 * min(1, p * 2)))


def pillars(d, cx, cy, w, h, a=255, c=WHITE):
    """Generic classical court building (not a logo)."""
    d.polygon([(cx - w / 2 - 20, cy - h / 2 + h * .18), (cx, cy - h / 2 - h * .1), (cx + w / 2 + 20, cy - h / 2 + h * .18)], fill=col(c, a))
    d.rectangle([cx - w / 2, cy - h / 2 + h * .2, cx + w / 2, cy - h / 2 + h * .28], fill=col(c, a))
    n = 6
    for i in range(n):
        x = cx - w / 2 + w * (i + .5) / n
        d.rectangle([x - w * .035, cy - h / 2 + h * .3, x + w * .035, cy + h / 2 - h * .1], fill=col(c, a))
    d.rectangle([cx - w / 2 - 20, cy + h / 2 - h * .08, cx + w / 2 + 20, cy + h / 2], fill=col(c, a))


def coin(d, x, y, r, a=255):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col(GOLD, a), outline=col((200, 140, 0), a), width=4)
    text(d, (x, y), "₹" if HI else "RS", F("black", int(r * (1.1 if HI else .8))), col(DARK, a))



# ---------------- scenes (DGP appointments, Prakash Singh v. Union of India, 1 Dec 2026) ----------------
from intro import s_intro


def badge(d, cx, cy, r, a=255, c=GOLD):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * .5
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col(c, a))
    d.ellipse([cx - r * .3, cy - r * .3, cx + r * .3, cy + r * .3], fill=col(DARK, a))


def listcard(d, cx, cy, w, h, title, rows, a=255, hl=(), lock=0):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=24, fill=col(PANEL, 240 * a / 255), outline=col(GOLD, a), width=4)
    text(d, (cx, cy - h / 2 + 60), title, F("black", 50), col(GOLD, a))
    for i, r in enumerate(rows):
        y = cy - h / 2 + 140 + i * 78
        c = RED if i in hl else GREY
        d.ellipse([cx - w / 2 + 40, y - 16, cx - w / 2 + 72, y + 16], fill=col(c, a))
        d.rounded_rectangle([cx - w / 2 + 95, y - 12, cx - w / 2 + 95 + r * (w - 160), y + 12], radius=10, fill=col(c, a * .8))


def padlock(d, cx, cy, s, a=255, c=GOLD):
    d.arc([cx - s * .6, cy - s * 1.3, cx + s * .6, cy - s * .1], 180, 360, fill=col(c, a), width=int(s * .18))
    d.line([(cx - s * .6, cy - s * .7), (cx - s * .6, cy - s * .2)], fill=col(c, a), width=int(s * .18))
    d.line([(cx + s * .6, cy - s * .7), (cx + s * .6, cy - s * .2)], fill=col(c, a), width=int(s * .18))
    d.rounded_rectangle([cx - s, cy - s * .25, cx + s, cy + s], radius=int(s * .2), fill=col(c, a))
    d.ellipse([cx - s * .15, cy + s * .2, cx + s * .15, cy + s * .5], fill=col(DARK, a))


def s_sign(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .6))
    rings(d, CX, 760, lt, CYAN, n=3, rmax=480, period=2.2, w=3)
    d.line([(CX - 380 * p, 900), (CX + 380 * p, 900)], fill=col(CYAN), width=5)
    name = "अंकित झा" if HI else "ANKIT JHA"; f = F("black", 120) if HI else F("anton", 128)
    n = len(name) if HI else int(len(name) * clamp(prog(lt, 0.1, 0.9)) + .999)
    text(d, (CX, 770), name[:n], f, col(WHITE), spacing=0 if HI else 10)
    q = eo(prog(lt, .9, 1.5))
    text(d, (CX, 990 + 30 * (1 - q)), L("STAY TUNED FOR MORE", "जुड़े रहिए"), F("black", 60), col(CYAN, 255 * q), spacing=0 if HI else 6)
    q2 = eo(prog(lt, 1.5, 2.0))
    pill(d, CX, 1130, SERIES, F("bold", 40), col(WHITE, 255 * q2), col(MAG, 230 * q2))
    return {"warp": 0.6, "nocap": True}



# ---------- generic scene factories ----------
def court(date, sub=None):
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .5))
        rings(d, CX, 740, lt, GOLD, n=3, rmax=480, period=2.0, w=3)
        pillars(d, CX, 740, 540 * (.8 + .2 * q), 440 * (.8 + .2 * q), 255 * q, WHITE)
        text(d, (CX, 420), "सर्वोच्च न्यायालय", F("black", 76), col(GOLD, 255 * q))
        b = eback(prog(lt, .9, 1.3))
        if b > 0: pill(d, CX, 1060, date, F("black", int(56 * b)), col(DARK), col(CYAN))
        if sub:
            b2 = eback(prog(lt, 2.2, 2.6))
            if b2 > 0: pill(d, CX, 1170, sub, F("black", int(52 * b2)), col(WHITE), col(MAG))
        return {"warp": 1.2}
    return f

def bignum(val, unit, pillt=None, c=GOLD, tint=None, top=None):
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4))
        rings(d, CX, 700, lt, c, n=3, rmax=460, period=1.5, w=3)
        s = eback(prog(lt, 0, .35))
        if top: text(d, (CX, 420), top, F("black", 70), col(WHITE, 255 * q))
        fs = 300 if len(val) <= 4 else (200 if len(val) <= 7 else 150)
        text(d, (CX, 690), val, F("anton", int(fs * (.6 + .4 * s))), col(WHITE))
        text(d, (CX, 920), unit, F("black", 80), col(c, 255 * q))
        if pillt:
            b = eback(prog(lt, 1.0, 1.4))
            if b > 0: pill(d, CX, 1110, pillt, F("black", int(54 * b)), col(WHITE), col(MAG))
        return {"warp": 1.5, "tint": tint}
    return f

def checklist(title, items):
    """items: [(text, True/False/None)] True=check, False=cross."""
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4))
        text(d, (CX, 410), title, F("black", 72), col(WHITE, 255 * q))
        n = len(items); step = max(.6, (dur - 1.0) / max(n, 1))
        for i, (t, ok) in enumerate(items):
            st = .3 + i * step; k = eback(prog(lt, st, st + .4))
            if k <= 0: continue
            y = 560 + i * 200
            cc = GREEN if ok else (RED if ok is False else GOLD)
            d.rounded_rectangle([90, y - 75, 990, y + 75], radius=26, fill=col(PANEL), outline=col(cc), width=4)
            if ok: check(d, 170, y, 34, GREEN, w=11, p=prog(lt, st + .1, st + .5))
            elif ok is False: cross(d, 170, y, 32 * eo(prog(lt, st + .1, st + .4)), RED, w=11)
            else: d.ellipse([150, y - 18, 186, y + 18], fill=col(GOLD))
            fs = 52 if len(t) < 18 else 44
            d.text((235, y), t, font=F("black", int(fs * min(1, .7 + .3 * k))), fill=col(WHITE), anchor="lm")
        return {"warp": 0.8}
    return f

def stampcard(lines, st, c=RED, ok=False):
    def f(d, fx, lt, dur, subs):
        p = eo(prog(lt, 0, .5))
        d.rounded_rectangle([150, 470, 930, 1030], radius=20, fill=col(IVORY, 245 * p), outline=col(GOLD, 255 * p), width=8)
        d.rounded_rectangle([175, 495, 905, 1005], radius=14, outline=col(GOLDC, 255 * p), width=3)
        for i, l in enumerate(lines):
            text(d, (CX, 580 + i * 90), l, F("black", 64), col(DARK, 255 * p))
        y0 = 580 + len(lines) * 90 + 20
        for i in range(3):
            d.line([(280, y0 + i * 50), (800, y0 + i * 50)], fill=col(GREY, 200 * p), width=6)
        stamp(d, CX, 880, st, c, prog(lt, 1.2, 1.6), fs=84)
        k = prog(lt, 1.4, 1.6); sh = int(12 * k * max(0, 1 - (lt - 1.6) / .4)) if lt > 1.4 else 0
        r = random.Random(int(lt * 30))
        return {"warp": 1.0, "tint": (40, 0, 0) if not ok else None, "shake": (r.randint(-sh, sh), r.randint(-sh, sh)) if sh else (0, 0)}
    return f

def vs(left, right, lose="right", pillt=None):
    def f(d, fx, lt, dur, subs):
        p = eo(prog(lt, 0, .5))
        for i, (lab, c) in enumerate(((left, GOLD), (right, CYAN))):
            x = 270 + i * 540
            d.rounded_rectangle([x - 200, 560, x + 200, 960], radius=26, fill=col(PANEL, 240 * p), outline=col(c, 255 * p), width=5)
            ws = lab.split("\n")
            for j, w in enumerate(ws):
                text(d, (x, 760 + (j - (len(ws) - 1) / 2) * 70), w, F("black", 52), col(WHITE, 255 * p))
        text(d, (CX, 760), "बनाम", F("black", 50), col(GOLD, 255 * p))
        k = prog(lt, 1.6, 2.1)
        if k > 0 and lose:
            x = 810 if lose == "right" else 270
            cross(d, x, 760, 150 * eo(k), RED, w=18)
        if pillt:
            b = eback(prog(lt, 1.9, 2.3))
            if b > 0: pill(d, CX, 1110, pillt, F("black", int(52 * b)), col(DARK), col(GOLD))
        return {"warp": 1.0}
    return f

def quote(lines, by="- सर्वोच्च न्यायालय (भावार्थ)", c=MAG):
    def f(d, fx, lt, dur, subs):
        p = eo(prog(lt, 0, .5))
        d.rounded_rectangle([80, 500, 1000, 1080], radius=30, fill=col(PANEL, 240 * p), outline=col(c, 255 * p), width=5)
        text(d, (180, 580), "“", F("anton", 220), col(c, 255 * p))
        n = len(lines)
        for i, l in enumerate(lines):
            k = eo(prog(lt, .3 + i * .5, .8 + i * .5))
            text(d, (CX, 790 + (i - (n - 1) / 2) * 105), l, F("black", 76), col(GOLD if i == n - 1 else WHITE, 255 * k))
        text(d, (CX, 1150), by, F("bold", 42), col(GREY, 255 * eo(prog(lt, 1.2, 1.6))))
        return {"warp": 0.6, "tint": (30, 0, 30)}
    return f

def timeline(marks, active, title=None, card=None):
    """marks: list of labels; active index; card: (heading, text) shown below."""
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4))
        if title: text(d, (CX, 410), title, F("black", 70), col(WHITE, 255 * q))
        x0, x1, y = 120, 960, 560
        d.line([(x0, y), (x1, y)], fill=col(GREY, 200 * q), width=6)
        for i, lab in enumerate(marks):
            x = lerp(x0, x1, i / max(1, len(marks) - 1))
            on = i == active; c = GOLD if on else GREY
            r = 24 if on else 14
            d.ellipse([x - r, y - r, x + r, y + r], fill=col(c, 255 * q))
            text(d, (x, y + 70), lab, F("anton" if lab.isascii() else "black", 56 if on else 40), col(c, 255 * q))
        if card:
            p = eback(prog(lt, .6, 1.0))
            if p > 0:
                d.rounded_rectangle([110, 760, 970, 1120], radius=26, fill=col(PANEL), outline=col(CYAN), width=4)
                text(d, (CX, 850), card[0], F("black", int(60 * p)), col(CYAN))
                for j, l in enumerate(card[1].split("\n")):
                    text(d, (CX, 960 + j * 75), l, F("black", 52), col(WHITE, 255 * eo(prog(lt, 1.0 + j * .4, 1.4 + j * .4))))
        return {"warp": 0.9}
    return f

def icon(draw, title, pillt=None, pc=MAG, warp=1.0, tint=None):
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4)); s = eback(prog(lt, 0, .5))
        rings(d, CX, 740, lt, GOLD, n=3, rmax=460, period=1.8, w=3)
        draw(d, CX, 740, max(s, .02), lt)
        text(d, (CX, 410), title, F("black", 76), col(WHITE, 255 * q))
        if pillt:
            b = eback(prog(lt, 1.2, 1.6))
            if b > 0: pill(d, CX, 1130, pillt, F("black", int(56 * b)), col(WHITE), col(pc))
        return {"warp": warp, "tint": tint}
    return f

def outro(q_text, pillt):
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4))
        cx, cy, h = CX, 760, 600; w = h * .55
        d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=w * .14, fill=col((20, 24, 40), 255 * q), outline=col(CYAN, 255 * q), width=5)
        d.rounded_rectangle([cx - w / 2 + 16, cy - h / 2 + 40, cx + w / 2 - 16, cy + h / 2 - 40], radius=w * .06, fill=col((10, 16, 34), 255 * q))
        for i in range(3):
            k = eback(prog(lt, .4 + i * .35, .7 + i * .35))
            if k <= 0: continue
            y = cy - 180 + i * 130; x0 = cx - w / 2 + 40 + (40 if i == 1 else 0)
            d.rounded_rectangle([x0, y, x0 + (w - 120) * k, y + 90], radius=24, fill=col(GOLD if i == 1 else GREY, 230))
        text(d, (CX, 410), q_text, F("black", 66), col(WHITE, 255 * q))
        b = eback(prog(lt, 1.2, 1.6))
        if b > 0: pill(d, CX, 1150, pillt, F("black", int(60 * b)), col(WHITE), col(MAG))
        return {"warp": 0.9}
    return f

# ---------- icons ----------
def ic_coin(d, cx, cy, s, lt):
    for i in range(4):
        y = cy + 120 - i * 60 * s
        d.ellipse([cx - 170 * s, y - 50 * s, cx + 170 * s, y + 50 * s], fill=col(GOLD), outline=col((200, 140, 0)), width=4)
    text(d, (cx, cy - 70 * s), "₹", F("black", int(150 * s)), col(DARK))

def ic_clock(d, cx, cy, s, lt):
    r = 220 * s
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col(PANEL), outline=col(GOLD), width=10)
    for k in range(12):
        a = k * math.pi / 6; d.line([(cx + r * .85 * math.cos(a), cy + r * .85 * math.sin(a)), (cx + r * .95 * math.cos(a), cy + r * .95 * math.sin(a))], fill=col(GREY), width=6)
    a = lt * 3; d.line([(cx, cy), (cx + r * .7 * math.cos(a), cy + r * .7 * math.sin(a))], fill=col(WHITE), width=10)
    a2 = lt * .3; d.line([(cx, cy), (cx + r * .5 * math.cos(a2), cy + r * .5 * math.sin(a2))], fill=col(GOLD), width=14)

def ic_city(d, cx, cy, s, lt):
    r = random.Random(3)
    base = cy + 220 * s
    for i in range(9):
        w = 90 * s; x = cx - 420 * s + i * 95 * s; h = (120 + r.random() * 320) * s
        c = mix(PANEL, GOLD, .25 + .4 * r.random())
        d.rectangle([x, base - h, x + w - 10 * s, base], fill=col(c), outline=col(GOLD, 160), width=2)
        for yy in range(int(base - h + 20 * s), int(base - 20 * s), max(1, int(40 * s))):
            d.rectangle([x + 18 * s, yy, x + 36 * s, yy + 16 * s], fill=col(GOLD, 200 if (i + yy) % 3 else 60))
    d.line([(cx - 460 * s, base), (cx + 460 * s, base)], fill=col(GOLD), width=6)

def ic_paw(d, cx, cy, s, lt):
    d.ellipse([cx - 150 * s, cy - 40 * s, cx + 150 * s, cy + 200 * s], fill=col(GOLD))
    for dx, dy in ((-200, -120), (-80, -230), (80, -230), (200, -120)):
        d.ellipse([cx + (dx - 65) * s, cy + (dy - 75) * s, cx + (dx + 65) * s, cy + (dy + 75) * s], fill=col(GOLD))

def ic_fuel(d, cx, cy, s, lt):
    d.rounded_rectangle([cx - 150 * s, cy - 230 * s, cx + 110 * s, cy + 230 * s], radius=int(30 * s), fill=col(RED))
    d.rounded_rectangle([cx - 110 * s, cy - 190 * s, cx + 70 * s, cy - 50 * s], radius=int(14 * s), fill=col(IVORY))
    d.line([(cx + 110 * s, cy - 120 * s), (cx + 200 * s, cy - 60 * s), (cx + 200 * s, cy + 120 * s)], fill=col(GREY), width=max(2, int(16 * s)))
    d.rounded_rectangle([cx - 220 * s, cy + 230 * s, cx + 180 * s, cy + 270 * s], radius=10, fill=col(GREY))

def ic_land(d, cx, cy, s, lt):
    pts = [(cx - 380 * s, cy + 120 * s), (cx - 120 * s, cy - 120 * s), (cx + 380 * s, cy - 60 * s), (cx + 160 * s, cy + 200 * s)]
    d.polygon(pts, fill=col(mix(GREEN, DARK, .3)), outline=col(GOLD))
    for i in range(4):
        d.line([pts[i], pts[(i + 1) % 4]], fill=col(GOLD), width=6)
    # flag
    d.line([(cx, cy + 40 * s), (cx, cy - 220 * s)], fill=col(WHITE), width=8)
    d.polygon([(cx, cy - 220 * s), (cx + 140 * s, cy - 180 * s), (cx, cy - 140 * s)], fill=col(GOLD))

def ic_lens(d, cx, cy, s, lt):
    r = 170 * s
    d.ellipse([cx - r - 40 * s, cy - r - 40 * s, cx + r - 40 * s, cy + r - 40 * s], outline=col(GOLD), width=max(3, int(26 * s)))
    d.line([(cx + r * .62, cy + r * .62), (cx + r * 1.5, cy + r * 1.5)], fill=col(GOLD), width=max(3, int(40 * s)))

def ic_doc(d, cx, cy, s, lt):
    folder(d, cx, cy, 460 * s, 340 * s, 255, GOLD)


# ---------- cover (thumbnail) + case card ----------
def cover(hook, sub, top="सुप्रीम कोर्ट का बड़ा फ़ैसला"):
    """First scene = thumbnail. Fully drawn at t=0 (no fade) so frame 0 works as the cover."""
    def f(d, fx, lt, dur, subs):
        d.rectangle([0, 300, W, 460], fill=col(RED))
        text(d, (CX, 380), top, F("black", 76), col(WHITE))
        rings(d, CX, 700, lt + .6, GOLD, n=3, rmax=330, period=1.6, w=4)
        scales(d, CX, 690, 150, GOLD)
        lines = hook.split("\n")
        for i, l in enumerate(lines):
            fs = 118 if len(l) <= 14 else 96
            text(d, (CX, 960 + i * 135), l, F("black", fs), col(GOLD if i == len(lines) - 1 else WHITE), stroke=6, sfill=(5, 8, 20))
        y = 960 + len(lines) * 135 + 30
        pill(d, CX, y, "  " + sub + "  ", F("black", 56), col(WHITE), col(MAG))
        text(d, (CX, 1700), "सर्वोच्च न्यायालय के फ़ैसले · साधारण भाषा में", F("bold", 40), col(GOLD))
        return {"warp": 0.4, "nocap": True}
    return f


def casecard(kind, num, judges):
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4))
        text(d, (CX, 410), "आज का मामला", F("black", 80), col(GOLD, 255 * q))
        p = eback(prog(lt, .2, .6))
        if p > 0:
            d.rounded_rectangle([90, 500, 990, 760], radius=26, fill=col(PANEL), outline=col(GOLD), width=4)
            text(d, (CX, 570), kind, F("black", int(50 * p)), col(GREY))
            text(d, (CX, 670), num, F("black", int(84 * p)), col(WHITE))
        k = eback(prog(lt, 1.6, 2.0))
        if k > 0:
            d.rounded_rectangle([90, 810, 990, 1220], radius=26, fill=col(PANEL), outline=col(CYAN), width=4)
            text(d, (CX, 880), "पीठ", F("black", int(56 * k)), col(CYAN))
            for i, j in enumerate(judges):
                text(d, (CX, 980 + i * 90), j, F("black", 54), col(WHITE, 255 * eo(prog(lt, 1.9 + i * .3, 2.3 + i * .3))))
        return {"warp": 0.6}
    return f


# ---------- cover v3: illustrated expressive face + gavel (no real people) ----------
SKIN = (214, 160, 120); SKIN_D = (170, 115, 82); HAIR = (30, 24, 22)

def face(d, cx, cy, r, mood="shock", t=0.0):
    """Cartoon face. mood: shock (O mouth, hands on cheeks), worry (frown, sweat), surprise (open smile)."""
    # neck + shirt
    d.rounded_rectangle([cx - r * .9, cy + r * .85, cx + r * .9, cy + r * 1.6], radius=int(r * .4), fill=(245, 245, 240))
    d.polygon([(cx - r * .25, cy + r * .85), (cx, cy + r * 1.2), (cx + r * .25, cy + r * .85)], fill=(20, 30, 60))
    d.rectangle([cx - r * .28, cy + r * .6, cx + r * .28, cy + r * .95], fill=SKIN_D)
    # ears, head
    for sx in (-1, 1):
        d.ellipse([cx + sx * r * .92 - r * .18, cy - r * .15, cx + sx * r * .92 + r * .18, cy + r * .25], fill=SKIN_D)
    d.ellipse([cx - r * .9, cy - r, cx + r * .9, cy + r * .85], fill=SKIN)
    # hair
    d.chord([cx - r * .95, cy - r * 1.08, cx + r * .95, cy + r * .1], 180, 360, fill=HAIR)
    d.rectangle([cx - r * .95, cy - r * .5, cx - r * .78, cy - r * .1], fill=HAIR)
    d.rectangle([cx + r * .78, cy - r * .5, cx + r * .95, cy - r * .1], fill=HAIR)
    # eyebrows (raised)
    lift = r * (.12 if mood != "worry" else .0)
    for sx in (-1, 1):
        ex = cx + sx * r * .36
        if mood == "worry":
            d.line([(ex - r * .2, cy - r * .3 - (0 if sx == -1 else r * .14)), (ex + r * .2, cy - r * .3 - (r * .14 if sx == -1 else 0))], fill=HAIR, width=max(3, int(r * .09)))
        else:
            d.arc([ex - r * .22, cy - r * .5 - lift, ex + r * .22, cy - r * .2 - lift], 200, 340, fill=HAIR, width=max(3, int(r * .09)))
    # eyes: big whites, small pupils (shock)
    for sx in (-1, 1):
        ex, ey = cx + sx * r * .36, cy - r * .05
        er = r * (.2 if mood != "worry" else .16)
        d.ellipse([ex - er, ey - er * 1.15, ex + er, ey + er * 1.15], fill=(255, 255, 255), outline=(40, 30, 30), width=max(2, int(r * .03)))
        pr = er * (.35 if mood == "shock" else .5)
        d.ellipse([ex - pr, ey - pr, ex + pr, ey + pr], fill=(25, 20, 20))
    # nose
    d.arc([cx - r * .1, cy + r * .05, cx + r * .1, cy + r * .28], 300, 90, fill=SKIN_D, width=max(2, int(r * .05)))
    # mouth
    if mood == "shock":
        d.ellipse([cx - r * .18, cy + r * .38, cx + r * .18, cy + r * .75], fill=(90, 20, 30), outline=(50, 10, 15), width=3)
    elif mood == "surprise":
        d.chord([cx - r * .32, cy + r * .25, cx + r * .32, cy + r * .72], 0, 180, fill=(90, 20, 30))
        d.rectangle([cx - r * .25, cy + r * .48, cx + r * .25, cy + r * .54], fill=(255, 255, 255))
    else:
        d.arc([cx - r * .28, cy + r * .45, cx + r * .28, cy + r * .8], 200, 340, fill=(90, 20, 30), width=max(3, int(r * .07)))
        # sweat drop
        sx_, sy_ = cx + r * .75, cy - r * .45
        d.polygon([(sx_, sy_ - r * .2), (sx_ - r * .1, sy_), (sx_ + r * .1, sy_)], fill=(140, 200, 255))
        d.ellipse([sx_ - r * .1, sy_ - r * .08, sx_ + r * .1, sy_ + r * .12], fill=(140, 200, 255))
    # hands on cheeks (shock / worry)
    if mood in ("shock", "worry"):
        for sx in (-1, 1):
            hx, hy = cx + sx * r * .95, cy + r * .35
            d.rounded_rectangle([hx - r * .22, hy - r * .45, hx + r * .22, hy + r * .35], radius=int(r * .2), fill=SKIN, outline=SKIN_D, width=3)
            d.rounded_rectangle([hx - r * .2, hy + r * .3, hx + r * .2, hy + r * .9], radius=int(r * .1), fill=(245, 245, 240))
    # shock lines
    if mood != "worry":
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * .35
            x1, y1 = cx + math.cos(a) * r * 1.15, cy - r * .2 + math.sin(a) * r * 1.15
            x2, y2 = cx + math.cos(a) * r * 1.4, cy - r * .2 + math.sin(a) * r * 1.4
            d.line([(x1, y1), (x2, y2)], fill=GOLD, width=max(3, int(r * .06)))


def gavel(d, cx, cy, s, ang=-.6):
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(x, y): return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    # handle
    d.polygon([rot(-12 * s, 0), rot(12 * s, 0), rot(12 * s, 170 * s), rot(-12 * s, 170 * s)], fill=(140, 90, 50))
    # head
    d.polygon([rot(-70 * s, -40 * s), rot(70 * s, -40 * s), rot(70 * s, 30 * s), rot(-70 * s, 30 * s)], fill=(120, 72, 38))
    for e in (-70, 70):
        d.polygon([rot((e - 10) * s, -46 * s), rot((e + 10) * s, -46 * s), rot((e + 10) * s, 36 * s), rot((e - 10) * s, 36 * s)], fill=GOLD)
    # block
    d.rounded_rectangle([cx + 30 * s, cy + 150 * s, cx + 190 * s, cy + 190 * s], radius=8, fill=(120, 72, 38))


def cover3(hook, sub, mood="shock", top="सुप्रीम कोर्ट का बड़ा फ़ैसला"):
    def f(d, fx, lt, dur, subs):
        d.rectangle([0, 270, W, 430], fill=col(RED))
        text(d, (CX, 350), top, F("black", 78), col(WHITE), stroke=4, sfill=(60, 0, 10))
        # spotlight
        d.ellipse([CX - 470, 470, CX + 330, 1150], fill=col(GOLD, 40))
        face(d, CX - 70, 760, 230, mood, lt)
        gavel(d, 870, 640, 1.25)
        lines = hook.split("\n")
        for i, l in enumerate(lines):
            fs = 124 if len(l) <= 14 else 100
            text(d, (CX, 1260 + i * 140), l, F("black", fs), col(GOLD if i == len(lines) - 1 else WHITE), stroke=8, sfill=(5, 8, 20))
        y = 1260 + len(lines) * 140 + 20
        pill(d, CX, y, "  " + sub + "  ", F("black", 56), col(WHITE), col(MAG))
        text(d, (CX, 1790), "सर्वोच्च न्यायालय के फ़ैसले · साधारण भाषा में", F("bold", 40), col(GOLD))
        return {"warp": 0.4, "nocap": True}
    return f
