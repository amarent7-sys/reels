import math, random
from PIL import ImageDraw
from engine import *
from kit import curve_draw, CX
from scripts import LANG
import engine
engine.CITE = "2026 INSC 1306"

HI = LANG == "hi"
PANEL = (14, 18, 32)

T = {
 "series":   ("SUPREME COURT EXPLAINED", "सुप्रीम कोर्ट के फ़ैसले"),
 "verdict":  ("SUPREME COURT VERDICT", "सुप्रीम कोर्ट का फ़ैसला"),
 "nojob":    ("NO PERMANENT JOB", "PERMANENT नौकरी नहीं"),
 "date":     ("1 DEC 2026", "1 दिसंबर 2026"),
 "tripura":  ("TRIPURA", "त्रिपुरा"),
 "ct":       ("CONTRACT TEACHERS", "CONTRACT टीचर्स"),
 "ssa":      ("SARVA SHIKSHA ABHIYAN", "सर्व शिक्षा अभियान"),
 "want":     ("WANTED: PERMANENT JOB", "चाहिए: PERMANENT नौकरी"),
 "without":  ("WITHOUT PASSING TET", "बिना TET पास किए"),
 "hc":       ("HIGH COURT", "हाई कोर्ट"),
 "sc":       ("SUPREME COURT", "सुप्रीम कोर्ट"),
 "exempt":   ("EXEMPTED", "छूट दी"),
 "overturn": ("OVERTURNED", "फ़ैसला पलटा"),
 "step1":    ("PASS TET", "TET पास"),
 "step2":    ("PERMANENT JOB", "PERMANENT नौकरी"),
 "first":    ("FIRST", "पहले"),
 "then":     ("THEN", "फिर"),
 "notrev":   ("NOT THE OTHER WAY ROUND", "उल्टा नहीं चलेगा"),
 "hired":    ("HIRED", "भर्ती"),
 "later":    ("DEGREE LATER", "बाद की डिग्री"),
 "day1":     ("QUALIFIED ON DAY ONE", "भर्ती के दिन QUALIFIED"),
 "last":     ("LAST CHANCE", "आखिरी मौका"),
 "dl":       ("31 AUG 2028", "31 अगस्त 2028"),
 "cleartet": ("TO CLEAR TET", "TET पास करने तक"),
 "twice":    ("TET EXAM: TWICE A YEAR", "TET परीक्षा: साल में 2 बार"),
 "months":   (["J","F","M","A","M","J","J","A","S","O","N","D"], ["J","F","M","A","M","J","J","A","S","O","N","D"]),
 "under5":   ("< 5 YEARS LEFT", "< 5 साल नौकरी बाकी"),
 "on":       ("AS ON 1 SEP 2025", "1 सितंबर 2025 को"),
 "exempt2":  ("TET EXEMPT", "TET से छूट"),
 "promo":    ("NO PROMOTION", "PROMOTION नहीं"),
 "art":      ("ARTICLE 21A", "अनुच्छेद 21A"),
 "rte":      ("RIGHT TO EDUCATION", "शिक्षा का अधिकार"),
 "good":     ("GOOD TEACHERS", "अच्छे टीचर"),
 "note":     ("TAKE NOTE", "ध्यान दें"),
 "anyw":     ("CONTRACT TEACHERS ACROSS INDIA", "देश भर के CONTRACT टीचर्स"),
 "q":        ("EXEMPTION FOR", "अनुभवी टीचर्स को"),
 "q2":       ("EXPERIENCED TEACHERS?", "छूट मिले?"),
 "comment":  ("COMMENT BELOW", "कमेंट करें"),
 "stay":     ("STAY TUNED FOR MORE", "जुड़े रहिए"),
 "case":     ("State of Tripura v. Sajal Deb", "State of Tripura v. Sajal Deb"),
}
def L(k): return T[k][1 if HI else 0]
SERIES = L("series")

from PIL import Image as _I
_MD = ImageDraw.Draw(_I.new("RGB", (8, 8)))
def big(s, size, maxw=820):
    """Display serif for Latin text, the Devanagari serif (mapped to 'black') for Hindi; shrinks to fit maxw."""
    name, size = ("black", int(size * .8)) if any(ord(c) > 0x900 for c in s) else ("anton", size)
    f = F(name, size)
    while _MD.textlength(s, font=f) > maxw and size > 24:
        size -= 3; f = F(name, size)
    return f

def gavel(d, cx, cy, s, a=255, c=GOLD, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(x, y): return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    head = [R(-s * .45, -s * .18), R(s * .45, -s * .18), R(s * .45, s * .18), R(-s * .45, s * .18)]
    d.polygon(head, fill=col(c, a))
    d.line([R(0, s * .18), R(0, s * 1.1)], fill=col(c, a), width=max(6, int(s * .12)))

def stamp(d, cx, cy, s, c, txt, a=255):
    d.rounded_rectangle([cx - s, cy - s * .32, cx + s, cy + s * .32], radius=14, outline=col(c, a), width=8)
    text(d, (cx, cy), txt, F("black", int(s * .26)), col(c, a))

def card(d, x0, y0, x1, y1, c, a=255):
    d.rounded_rectangle([x0, y0, x1, y1], radius=26, fill=(*PANEL, int(240 * a / 255)), outline=col(c, a), width=4)

def teacher_icon(d, cx, cy, s, c, a=255):
    d.ellipse([cx - s * .22, cy - s * .62, cx + s * .22, cy - s * .18], fill=col(c, a))
    d.pieslice([cx - s * .42, cy - s * .12, cx + s * .42, cy + s * .7], 180, 360, fill=col(c, a))

def board(d, cx, cy, w, h, a=255, lines=0.0):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=14, fill=(18, 60, 46, int(a)), outline=col((150, 110, 60), a), width=12)
    for i in range(4):
        p = clamp(lines * 4 - i)
        if p <= 0: continue
        y = cy - h * .28 + i * h * .18
        d.line([(cx - w * .38, y), (cx - w * .38 + w * .76 * p * (0.6 + 0.4 * ((i * 7) % 3) / 2), y)], fill=(230, 240, 230, int(a * .8)), width=6)


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .6
    pill(d, CX, 375, "  " + L("verdict") + "  ", F("black", 46), col(WHITE), col(MAG, 255 * a))
    rings(d, CX, 800, lt, GOLD, n=3, rmax=480, period=1.6, w=3)
    s = eback(prog(lt, 0, .35))
    if s > 0:
        text(d, (CX, 700), "TET", F("anton", int(300 * s)), col(GOLD))
    q = eback(prog(lt, .3, .6))
    if q > 0: cross(d, CX, 700, 210 * q, RED, w=26)
    p = eo(prog(lt, .7, 1.1))
    if p > 0:
        fz = big(L("nojob"), int(108 * p))
        while d.textlength(L("nojob"), font=fz) > 900 and fz.size > 30: fz = F("black" if HI else "anton", fz.size - 4)
        text(d, (CX, 1060), L("nojob"), fz, col(WHITE))
    sh = int(18 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 1.0, "tint": (70, 0, 0)}


def s_when(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    # calendar card
    x0, y0 = CX - 300, 380
    d.rounded_rectangle([x0, y0, x0 + 600, y0 + 420], radius=30, fill=(240, 244, 255, int(250 * q)))
    d.rounded_rectangle([x0, y0, x0 + 600, y0 + 110], radius=30, fill=col(RED, 255 * q))
    d.rectangle([x0, y0 + 80, x0 + 600, y0 + 110], fill=col(RED, 255 * q))
    text(d, (CX, y0 + 58), L("date"), big(L("date"), 70), col(WHITE, 255 * q))
    text(d, (CX, y0 + 270), "1", F("anton", 230), col(DARK, 255 * q))
    # gavel strikes
    g = prog(lt, .6, 1.0); hit = g >= 1
    ang = -0.9 + 0.9 * eio(g) if not hit else 0.0
    gavel(d, CX + 40, 860, 120, 255 * prog(lt, .4, .6), GOLD, ang - 0.6)
    if hit:
        rings(d, CX - 40, 930, lt - 1.0, GOLD, n=2, rmax=160, period=.9, w=4)
    b = eback(prog(lt, 1.2, 1.6))
    if b > 0:
        pill(d, CX, 1080, L("tripura"), big(L("tripura"), int(64 * b)), col(DARK), col(CYAN))
        text(d, (CX, 1190), L("case"), F("semi", 40), col(GREY, 255 * b))
    return {"warp": 1.0}


def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    board(d, CX, 600, 820, 380, 255 * q, prog(lt, .2, 1.6))
    for i in range(3):
        p = eback(prog(lt, .3 + i * .25, .7 + i * .25))
        if p > 0: teacher_icon(d, CX - 220 + i * 220, 760, 150 * p, CYAN)
    text(d, (CX, 455), L("ct"), big(L("ct"), 72, 740), col(WHITE, 255 * q))
    text(d, (CX, 525), L("ssa"), F("bold", 36), col(GOLD, 255 * q))
    b = eo(prog(lt, 1.6, 2.0))
    if b > 0:
        card(d, 110, 930, 970, 1170, MAG, 255 * b)
        text(d, (CX, 1000), L("want"), big(L("want"), 64, 780), col(WHITE, 255 * b))
        c = eback(prog(lt, 2.4, 2.8))
        if c > 0: pill(d, CX, 1100, L("without"), F("black", int(46 * c)), col(WHITE), col(RED))
    return {"warp": 0.9}


def s_hc(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    for side, (lab, c, st) in enumerate(((L("hc"), CYAN, 0.0), (L("sc"), GOLD, dur * .42))):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        x = 280 + side * 520
        card(d, x - 230, 420, x + 230, 1150, c, 255 * p)
        text(d, (x, 500), lab, F("black", 46), col(c, 255 * p))
        gavel(d, x, 700, 110, 255 * p, c, -0.5)
        if side == 0:
            k = eback(prog(lt, .4, .8))
            if k > 0: check(d, x, 950, 70 * k, GREEN, w=16)
            text(d, (x, 1080), L("exempt"), F("black", 42), col(GREEN, 255 * prog(lt, .6, .9)))
        else:
            k = eback(prog(lt, st + .3, st + .7))
            if k > 0:
                cross(d, x, 950, 70 * k, RED, w=18)
                text(d, (x, 1080), L("overturn"), F("black", 42), col(RED, 255 * k))
    vs = eback(prog(lt, .2, .5))
    if vs > 0: text(d, (CX, 780), "VS", F("anton", int(90 * vs)), col(WHITE))
    r = random.Random(int(lt * 30)); sh = int(14 * max(0, 1 - (lt - dur * .42 - .5) / .5)) if lt > dur * .42 + .5 else 0
    return {"warp": 1.2, "shake": (r.randint(-sh, sh), r.randint(-sh, sh)) if sh else (0, 0)}


def s_rule(d, fx, lt, dur, subs):
    for i, (k, tag, c, st) in enumerate((("step1", "first", GOLD, 0.0), ("step2", "then", GREEN, 1.1))):
        p = eback(prog(lt, st, st + .45))
        if p <= 0: continue
        y = 520 + i * 380
        card(d, 160, y - 120, 920, y + 120, c, 255 * min(1, p))
        d.ellipse([200, y - 70, 340, y + 70], fill=col(c))
        text(d, (270, y), str(i + 1), F("anton", 100), col(DARK))
        text(d, (630, y - 40), L(tag), F("bold", 40), col(GREY))
        fz = big(L(k), int(84 * min(1, p)))
        while d.textlength(L(k), font=fz) > 520 and fz.size > 30: fz = F("black" if HI else "anton", fz.size - 4)
        text(d, (630, y + 30), L(k), fz, col(WHITE))
    a = prog(lt, .6, 1.1)
    if a > 0: arrow(d, CX, 650, CX, 650 + 130 * eo(a), CYAN, w=12, head=34)
    b = eback(prog(lt, 2.0, 2.4))
    if b > 0: pill(d, CX, 1180, L("notrev"), F("black", int(46 * b)), col(WHITE), col(RED))
    return {"warp": 0.8}


def s_degree(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    y = 720
    d.line([(120, y), (120 + 840 * q, y)], fill=col(WHITE, 220), width=8)
    p1 = eback(prog(lt, .3, .7))
    if p1 > 0:
        d.ellipse([300 - 26 * p1, y - 26 * p1, 300 + 26 * p1, y + 26 * p1], fill=col(CYAN))
        text(d, (300, y - 90), L("hired"), big(L("hired"), 70), col(CYAN, 255 * p1))
        teacher_icon(d, 300, y + 170, 140 * p1, CYAN)
    p2 = eback(prog(lt, 1.0, 1.4))
    if p2 > 0:
        d.ellipse([780 - 26 * p2, y - 26 * p2, 780 + 26 * p2, y + 26 * p2], fill=col(GOLD))
        text(d, (780, y - 90), L("later"), F("black", 46), col(GOLD, 255 * p2))
        # degree scroll
        d.rounded_rectangle([700, y + 100, 860, y + 220], radius=14, fill=col((240, 230, 200), 255 * p2))
        d.line([(730, y + 140), (830, y + 140)], fill=col(DARK, 255 * p2), width=6)
        d.line([(730, y + 175), (800, y + 175)], fill=col(DARK, 255 * p2), width=6)
        k = eback(prog(lt, 1.6, 2.0))
        if k > 0: cross(d, 780, y + 160, 110 * k, RED, w=20)
    b = eo(prog(lt, max(2.4, dur * .5), max(2.8, dur * .5 + .4)))
    if b > 0:
        card(d, 140, 1040, 940, 1200, GREEN, 255 * b)
        check(d, 230, 1120, 40, GREEN, w=12, p=b)
        text(d, (580, 1120), L("day1"), F("black", 50), col(WHITE, 255 * b))
    return {"warp": 0.8}


def s_deadline(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .4))
    pill(d, CX, 420, "  " + L("last") + "  ", F("black", int(60 * max(q, .05))), col(DARK), col(GOLD))
    # clock
    cy = 720; r = 200
    rings(d, CX, cy, lt, GOLD, n=2, rmax=360, period=1.6, w=3)
    d.ellipse([CX - r, cy - r, CX + r, cy + r], outline=col(WHITE), width=10, fill=(*PANEL, 230))
    for i in range(12):
        an = i * math.pi / 6
        d.line([(CX + math.sin(an) * r * .82, cy - math.cos(an) * r * .82), (CX + math.sin(an) * r * .92, cy - math.cos(an) * r * .92)], fill=col(GREY), width=6)
    an = lt * 4
    d.line([(CX, cy), (CX + math.sin(an) * r * .75, cy - math.cos(an) * r * .75)], fill=col(GOLD), width=10)
    d.line([(CX, cy), (CX + math.sin(an / 12) * r * .5, cy - math.cos(an / 12) * r * .5)], fill=col(WHITE), width=14)
    p = eback(prog(lt, .8, 1.3))
    if p > 0:
        text(d, (CX, 1050), L("dl"), big(L("dl"), int(150 * p)), col(GOLD))
        text(d, (CX, 1180), L("cleartet"), F("bold", 44), col(WHITE, 255 * min(1, p)))
    return {"warp": 1.4, "tint": (40, 30, 0)}


def s_twice(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 420), L("twice"), F("black", 56), col(WHITE, 255 * q))
    ms = L("months")
    for i, m in enumerate(ms):
        p = eo(prog(lt, .1 + i * .05, .4 + i * .05))
        if p <= 0: continue
        x = 150 + (i % 4) * 260; y = 600 + (i // 4) * 220
        hot = i in (2, 8)
        c = GOLD if hot else GREY
        k = eback(prog(lt, 1.0 + (i == 8) * .5, 1.4 + (i == 8) * .5)) if hot else 0
        d.rounded_rectangle([x - 100, y - 85, x + 100, y + 85], radius=20, fill=(*PANEL, int(230 * p)), outline=col(c, 255 * p), width=4 + 4 * hot)
        text(d, (x, y - 30), m, F("anton", 60), col(WHITE if not hot else GOLD, 255 * p))
        if k > 0:
            pill(d, x, y + 42, "TET", F("black", int(34 * k)), col(DARK), col(GOLD))
    b = eback(prog(lt, 2.0, 2.4))
    if b > 0: text(d, (CX, 1220), "2x", F("anton", int(120 * b)), col(GOLD))
    return {"warp": 0.9}


def s_retire(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 410), L("under5"), big(L("under5"), 110), col(GOLD, 255 * q))
    text(d, (CX, 510), L("on"), F("bold", 42), col(GREY, 255 * q))
    # service bar: 5 of N blocks remaining
    x0, y0 = 140, 600
    for i in range(10):
        p = prog(lt, .2 + i * .06, .4 + i * .06)
        c = (60, 70, 100) if i < 6 else CYAN
        if p > 0:
            d.rounded_rectangle([x0 + i * 82, y0, x0 + i * 82 + 70, y0 + 90], radius=12, fill=col(c, 255 * p))
    text(d, (x0 + 8 * 82 + 30, y0 + 140), "< 5", F("anton", 56), col(CYAN, 255 * prog(lt, .9, 1.2)))
    a = eback(prog(lt, dur * .45, dur * .45 + .4))
    if a > 0:
        card(d, 100, 860, 520, 1180, GREEN, 255 * min(1, a))
        check(d, 310, 960, 60 * a, GREEN, w=16)
        text(d, (310, 1100), L("exempt2"), F("black", 48), col(WHITE))
    b = eback(prog(lt, dur * .7, dur * .7 + .4))
    if b > 0:
        card(d, 560, 860, 980, 1180, RED, 255 * min(1, b))
        cross(d, 770, 960, 60 * b, RED, w=16)
        text(d, (770, 1100), L("promo"), F("black", 48), col(WHITE))
    return {"warp": 0.8}


def s_why(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    cy = 720
    rings(d, CX, cy, lt, CYAN, n=3, rmax=430, period=2.0, w=3)
    # shield
    s = 260 * eback(prog(lt, 0, .5))
    if s > 1:
        pts = [(CX, cy - s), (CX + s * .85, cy - s * .65), (CX + s * .7, cy + s * .35), (CX, cy + s), (CX - s * .7, cy + s * .35), (CX - s * .85, cy - s * .65)]
        d.polygon(pts, fill=(*PANEL, 235), outline=col(CYAN))
        d.line(pts + [pts[0]], fill=col(CYAN), width=8)
        # open book
        b = s / 260
        d.polygon([(CX - 150 * b, cy - 40 * b), (CX, cy - 10 * b), (CX, cy + 120 * b), (CX - 150 * b, cy + 90 * b)], fill=col(WHITE))
        d.polygon([(CX + 150 * b, cy - 40 * b), (CX, cy - 10 * b), (CX, cy + 120 * b), (CX + 150 * b, cy + 90 * b)], fill=col((220, 230, 255)))
        teacher_icon(d, CX, cy - 60 * b, 110 * b, GOLD)
    text(d, (CX, 400), L("art"), big(L("art"), 100), col(GOLD, 255 * q))
    p = eback(prog(lt, 1.0, 1.4))
    if p > 0:
        pill(d, CX, 1080, L("rte"), F("black", int(56 * p)), col(DARK), col(CYAN))
    g = eo(prog(lt, 1.8, 2.2))
    if g > 0:
        text(d, (CX, 1190), "= " + L("good"), F("black", 50), col(WHITE, 255 * g))
    return {"warp": 0.7}


def s_you(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    cy = 700
    rings(d, CX, cy, lt, MAG, n=4, rmax=480, period=1.3, w=4)
    # bell
    sw = math.sin(lt * 14) * .25 * max(0, 1 - lt / 2)
    s = 170 * eback(prog(lt, 0, .4))
    if s > 1:
        ca, sa = math.cos(sw), math.sin(sw)
        def R(x, y): return (CX + x * ca - y * sa, cy - 100 + x * sa + y * ca)
        body = [R(-s * .2, 0), R(s * .2, 0), R(s * .55, s * 1.0), R(-s * .55, s * 1.0)]
        d.polygon(body, fill=col(GOLD))
        d.ellipse([R(0, -s * .12)[0] - s * .2, R(0, -s * .12)[1] - s * .2, R(0, -s * .12)[0] + s * .2, R(0, -s * .12)[1] + s * .2], fill=col(GOLD))
        cx2, cy2 = R(0, s * 1.15)
        d.ellipse([cx2 - s * .14, cy2 - s * .14, cx2 + s * .14, cy2 + s * .14], fill=col(GOLD))
    p = eback(prog(lt, .5, .9))
    if p > 0:
        text(d, (CX, 1010), L("note"), big(L("note"), int(130 * p)), col(WHITE))
    b = eo(prog(lt, 1.0, 1.4))
    if b > 0:
        text(d, (CX, 1150), L("anyw"), F("black", 44), col(MAG, 255 * b))
    return {"warp": 1.2}


def s_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .4))
    if q > 0: text(d, (CX, 640), "?", F("anton", int(420 * q)), col(GOLD))
    p = eo(prog(lt, .4, .8))
    if p > 0:
        card(d, 120, 870, 960, 1160, CYAN, 255 * p)
        d.polygon([(260, 1158), (330, 1158), (240, 1220)], fill=col(CYAN, 255 * p))
        text(d, (CX, 960), L("q"), F("black", 54), col(WHITE, 255 * p))
        text(d, (CX, 1060), L("q2"), F("black", 54), col(GOLD, 255 * p))
    b = eback(prog(lt, 1.4, 1.8))
    if b > 0: pill(d, CX, 400, L("comment"), F("black", int(46 * b)), col(WHITE), col(MAG))
    return {"warp": 1.0}


def s_sign(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .6))
    rings(d, CX, 760, lt, CYAN, n=3, rmax=480, period=2.2, w=3)
    d.line([(CX - 380 * p, 900), (CX + 380 * p, 900)], fill=col(CYAN), width=5)
    name = "ANKIT JHA"; f = F("anton", 170)
    n = int(len(name) * clamp(prog(lt, 0.1, 0.9)) + .999)
    text(d, (CX, 770), name[:n], f, col(WHITE), spacing=10)
    q = eo(prog(lt, .9, 1.5))
    text(d, (CX, 990 + 30 * (1 - q)), L("stay"), F("black", 60), col(CYAN, 255 * q), spacing=0 if HI else 6)
    q2 = eo(prog(lt, 1.5, 2.0))
    pill(d, CX, 1130, SERIES, F("bold", 40), col(WHITE, 255 * q2), col(MAG, 230 * q2))
    return {"warp": 0.6, "nocap": True}


V1S = {"hook": s_hook, "when": s_when, "who": s_who, "hc": s_hc, "rule": s_rule, "degree": s_degree,
       "deadline": s_deadline, "twice": s_twice, "retire": s_retire, "why": s_why, "you": s_you,
       "outro": s_outro, "sign": s_sign}
V2S = {}
