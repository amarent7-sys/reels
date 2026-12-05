import math, random, os
from PIL import ImageDraw
from engine import *
from kit import CX
from scripts import LANG
import engine
engine.CITE = "2026 INSC 1304"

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


def s_hook(d, fx, lt, dur, subs):
    rings(d, CX, 720, lt, GOLD, n=4, rmax=520, period=1.3, w=4)
    s = eback(prog(lt, 0, .4))
    badge(d, CX, 720, 230 * max(s, .02))
    q = eback(prog(lt, .5, .9))
    if q > 0:
        text(d, (CX + 230, 520), "?", F("black", int(220 * q)), col(WHITE))
    text(d, (CX, 1010), "पुलिस प्रमुख कौन?", F("black", 84), col(WHITE, 255 * eo(prog(lt, .2, .6))))
    b = eback(prog(lt, 1.6, 2.0))
    if b > 0:
        pill(d, CX, 1150, "  मनमानी बंद  ", F("black", int(62 * b)), col(WHITE), col(RED))
    sh = int(12 * max(0, 1 - lt / 1.0)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.0}


def s_sc(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .5))
    rings(d, CX, 740, lt, GOLD, n=3, rmax=480, period=2.0, w=3)
    pillars(d, CX, 740, 540 * (.8 + .2 * q), 440 * (.8 + .2 * q), 255 * q, WHITE)
    text(d, (CX, 420), "सर्वोच्च न्यायालय", F("black", 76), col(GOLD, 255 * q))
    b = eback(prog(lt, .9, 1.3))
    if b > 0:
        pill(d, CX, 1060, "1 दिसंबर 2026", F("black", int(56 * b)), col(DARK), col(CYAN))
    b2 = eback(prog(lt, 3.0, 3.4))
    if b2 > 0:
        pill(d, CX, 1170, "पूरे देश पर लागू", F("black", int(52 * b2)), col(WHITE), col(MAG))
    return {"warp": 1.2}


def s_odisha(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "ओडिशा", F("black", 84), col(WHITE, 255 * q))
    p = eo(prog(lt, .2, .7))
    listcard(d, 290, 780, 380, 480, "सूची", [.8, .6, .7, .5], 255 * p)
    a = eo(prog(lt, .9, 1.3))
    if a > 0:
        d.rounded_rectangle([600, 620, 1000, 940], radius=24, fill=col(PANEL, 240 * a), outline=col(CYAN, 255 * a), width=4)
        text(d, (800, 730), "संघ लोक", F("black", 50), col(WHITE, 255 * a))
        text(d, (800, 810), "सेवा आयोग", F("black", 50), col(WHITE, 255 * a))
    k = prog(lt, 1.6, 2.6)
    if k > 0:
        x = lerp(330, 800, eio(k)); y = 780 - 220 * math.sin(k * math.pi)
        folder(d, x, y, 130 * (1 - .4 * k), 100 * (1 - .4 * k), 255 * (1 - prog(k, .85, 1)), GOLD)
    if lt > 2.6:
        check(d, 800, 1010, 36, GREEN, w=10, p=prog(lt, 2.6, 2.9))
    return {"warp": 0.8}


def s_cert(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    d.rounded_rectangle([150, 470, 930, 1030], radius=20, fill=col(IVORY, 245 * p), outline=col(GOLD, 255 * p), width=8)
    d.rounded_rectangle([175, 495, 905, 1005], radius=14, outline=col(GOLDC, 255 * p), width=3)
    text(d, (CX, 580), "सत्यनिष्ठा", F("black", 70), col(DARK, 255 * p))
    text(d, (CX, 670), "प्रमाणपत्र", F("black", 70), col(DARK, 255 * p))
    for i in range(3):
        d.line([(280, 770 + i * 50), (800, 770 + i * 50)], fill=col(GREY, 200 * p), width=6)
    d.ellipse([CX - 60, 900, CX + 60, 980], fill=col(GOLD, 255 * p))
    stamp(d, CX, 830, "रोका गया", RED, prog(lt, 1.4, 1.8), fs=96)
    k = prog(lt, 1.6, 1.8)
    sh = int(14 * k * max(0, 1 - (lt - 1.8) / .4)) if lt > 1.6 else 0
    r = random.Random(int(lt * 30))
    return {"warp": 1.0, "tint": (40, 0, 0), "shake": (r.randint(-sh, sh), r.randint(-sh, sh)) if sh else (0, 0)}


def s_posts(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    listcard(d, CX, 760, 640, 640, "सूची", [.85, .7, .8, .6, .75, .65], 255 * q, hl=(4, 5) if lt > .5 else ())
    b = eback(prog(lt, .4, .8))
    if b > 0:
        pill(d, 860, 1050, " +2 ", F("black", int(90 * b)), col(WHITE), col(RED))
    return {"warp": 1.0}


def s_rule(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    listcard(d, CX - 120, 720, 520, 560, "सूची", [.85, .7, .8, .6], 255 * q)
    s = eback(prog(lt, .6, 1.0))
    if s > 0:
        d.ellipse([740 - 150 * s, 820 - 150 * s, 740 + 150 * s, 820 + 150 * s], fill=col(DARK, 230))
        padlock(d, 740, 840, 90 * s)
    b = eback(prog(lt, 1.6, 2.0))
    if b > 0:
        pill(d, CX, 1140, "भेजने के बाद बदलाव नहीं", F("black", int(54 * b)), col(DARK), col(GOLD))
    return {"warp": 0.8}


def stairs(d, lt, top_on, low_on, q):
    for i, (lab, on) in enumerate((("स्तर 16", top_on), ("स्तर 15", low_on))):
        y = 560 + i * 280; x0 = 170
        c = GOLD if on else (60, 66, 90)
        d.rounded_rectangle([x0, y, 910, y + 210], radius=22, fill=col(PANEL, 240 * q), outline=col(c, 255 * q), width=6)
        text(d, (x0 + 200, y + 105), lab, F("black", 68), col(WHITE if on else GREY, 255 * q))
        for j in range(3):
            px = 650 + j * 85
            d.ellipse([px - 26, y + 40, px + 26, y + 92], fill=col(c, 255 * q))
            d.rounded_rectangle([px - 36, y + 100, px + 36, y + 170], radius=16, fill=col(c, 255 * q))


def s_tier(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 420), "पहले कौन?", F("black", 76), col(WHITE, 255 * q))
    stairs(d, lt, True, False, q)
    k = prog(lt, .8, 1.2)
    if k > 0:
        check(d, 120, 665, 40, GREEN, w=12, p=k)
    return {"warp": 0.8}


def s_tier2(d, fx, lt, dur, subs):
    q = 1
    text(d, (CX, 420), "फिर कौन?", F("black", 76), col(WHITE))
    on = lt > 1.4
    stairs(d, lt, not on, on, q)
    if lt > .5:
        cross(d, 120, 665, 40 * eo(prog(lt, .5, .9)), RED, w=12)
    if on:
        arrow(d, 120, 760, 230, 930, GOLD, w=10, head=28)
    b = eback(prog(lt, 1.6, 2.0))
    if b > 0:
        pill(d, CX, 1170, "ऊपर कोई योग्य नहीं, तभी", F("black", int(50 * b)), col(DARK), col(GOLD))
    return {"warp": 0.8}


def s_odorder(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 400), "ओडिशा के लिए आदेश", F("black", 70), col(WHITE, 255 * q))
    p1 = eback(prog(lt, .3, .7))
    if p1 > 0:
        d.rounded_rectangle([110, 520, 970, 700], radius=26, fill=col(PANEL), outline=col(GREEN), width=4)
        check(d, 200, 610, 40, GREEN, w=12, p=prog(lt, .5, .9))
        d.text((270, 610), "प्रमाणपत्र बहाल", font=F("black", 64), fill=col(WHITE), anchor="lm")
    p2 = eback(prog(lt, 1.8, 2.2))
    if p2 > 0:
        d.rounded_rectangle([110, 760, 970, 1060], radius=26, fill=col(PANEL), outline=col(GOLD), width=4)
        text(d, (CX, 860), "2 हफ़्ते में", F("black", int(96 * p2)), col(GOLD))
        text(d, (CX, 990), "नया पुलिस प्रमुख", F("black", 56), col(WHITE, 255 * p2))
    return {"warp": 1.0}


def s_upsc(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    rings(d, CX, 700, lt, GOLD, n=3, rmax=420, period=1.6, w=3)
    v = max(1, int(8 * eo(prog(lt, 0, 1.0))))
    s = eback(prog(lt, 0, .35))
    text(d, (CX, 680), str(v), F("anton", int(360 * (.6 + .4 * s))), col(WHITE))
    text(d, (CX, 930), "हफ़्ते", F("black", 84), col(GOLD, 255 * q))
    b = eback(prog(lt, 1.0, 1.4))
    if b > 0:
        pill(d, CX, 1110, "आयोग अपने नियम बदलेगा", F("black", int(52 * b)), col(WHITE), col(MAG))
    return {"warp": 1.0}


def s_matters(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    tilt = 0.3 * eio(prog(lt, 1.0, 2.0))
    cx, cy, arm = CX, 600, 330
    d.polygon([(cx, cy), (cx - 70, 980), (cx + 70, 980)], fill=col(GREY, 255 * q))
    lx, ly = cx - arm * math.cos(tilt), cy + arm * math.sin(tilt)
    rx, ry = cx + arm * math.cos(tilt), cy - arm * math.sin(tilt)
    d.line([(lx, ly), (rx, ry)], fill=col(WHITE, 255 * q), width=12)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=col(GOLD, 255 * q))
    for (x, y, lab, c) in ((lx, ly, "नियम", GOLD), (rx, ry, "पसंद", MAG)):
        d.line([(x, y), (x - 90, y + 150)], fill=col(GREY, 255 * q), width=4)
        d.line([(x, y), (x + 90, y + 150)], fill=col(GREY, 255 * q), width=4)
        d.chord([x - 120, y + 90, x + 120, y + 210], 0, 180, fill=col(c, 255 * q))
        text(d, (x, y + 270), lab, F("black", 64), col(c, 255 * q))
    text(d, (CX, 420), "चयन किससे?", F("black", 76), col(WHITE, 255 * q))
    return {"warp": 0.7}


def s_outro(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    cx, cy, h = CX, 760, 600
    w = h * .55
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=w * .14, fill=col((20, 24, 40), 255 * q), outline=col(CYAN, 255 * q), width=5)
    d.rounded_rectangle([cx - w / 2 + 16, cy - h / 2 + 40, cx + w / 2 - 16, cy + h / 2 - 40], radius=w * .06, fill=col((10, 16, 34), 255 * q))
    for i in range(3):
        k = eback(prog(lt, .4 + i * .35, .7 + i * .35))
        if k <= 0: continue
        y = cy - 180 + i * 130
        x0 = cx - w / 2 + 40 + (40 if i == 1 else 0)
        d.rounded_rectangle([x0, y, x0 + (w - 120) * k, y + 90], radius=24, fill=col(GOLD if i == 1 else GREY, 230))
    text(d, (CX, 410), "आपके राज्य में?", F("black", 70), col(WHITE, 255 * q))
    b = eback(prog(lt, 1.2, 1.6))
    if b > 0:
        pill(d, CX, 1150, "टिप्पणी में बताइए", F("black", int(62 * b)), col(WHITE), col(MAG))
    return {"warp": 0.9}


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


V1S = {"intro": s_intro, "hook": s_hook, "sc": s_sc, "odisha": s_odisha, "cert": s_cert, "posts": s_posts, "rule": s_rule,
       "tier": s_tier, "tier2": s_tier2, "odorder": s_odorder, "upsc": s_upsc, "matters": s_matters, "outro": s_outro,
       "sign": s_sign}
V2S = {}
