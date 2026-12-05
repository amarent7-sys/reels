# Weekly roundup scene templates (इस सप्ताह के फ़ैसले). Data-driven: an episode's scenes.py only fills SPEC.
# Every template draws inside y 300-1260; captions sit at y~1440. Devanagari text always uses spacing=0.
import math, random
from engine import *
from kit import CX
from intro import s_intro

SERIES = "सर्वोच्च न्यायालय के फ़ैसले"
PANEL = (14, 18, 32)
TONE = {"gold": GOLD, "teal": TEAL, "maroon": MAROON, "red": RED, "ivory": IVORY, "grey": GREY}


def tone(name):
    return TONE.get(name, GOLD)


def lines_at(d, cx, y0, lines, size, c, a, lh=1.22, maxw=900, font="black"):
    for i, s in enumerate(lines):
        f = fit_font(d, s, font, maxw, size)
        text(d, (cx, y0 + i * size * lh), s, f, col(c, a))


def card(d, cx, cy, w, h, a, c=GOLD, fill=PANEL):
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=26, fill=col(fill, 235 * a / 255), outline=col(c, a), width=4)


# ---------------- icons (generic, no logos) ----------------
def i_pillars(d, cx, cy, s, a, c=IVORY):
    w, h = s * 2.2, s * 1.8
    d.polygon([(cx - w / 2 - 16, cy - h / 2 + h * .18), (cx, cy - h / 2 - h * .1), (cx + w / 2 + 16, cy - h / 2 + h * .18)], fill=col(c, a))
    d.rectangle([cx - w / 2, cy - h / 2 + h * .2, cx + w / 2, cy - h / 2 + h * .28], fill=col(c, a))
    for i in range(5):
        x = cx - w / 2 + w * (i + .5) / 5
        d.rectangle([x - w * .04, cy - h / 2 + h * .3, x + w * .04, cy + h / 2 - h * .1], fill=col(c, a))
    d.rectangle([cx - w / 2 - 16, cy + h / 2 - h * .08, cx + w / 2 + 16, cy + h / 2], fill=col(c, a))


def i_badge(d, cx, cy, s, a, c=GOLD):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = s if i % 2 == 0 else s * .5
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col(c, a))
    d.ellipse([cx - s * .3, cy - s * .3, cx + s * .3, cy + s * .3], fill=col(DARK, a))


def i_book(d, cx, cy, s, a, c=GOLD):
    d.polygon([(cx, cy - s * .6), (cx - s * 1.2, cy - s * .8), (cx - s * 1.2, cy + s * .7), (cx, cy + s * .9)], fill=col(c, a))
    d.polygon([(cx, cy - s * .6), (cx + s * 1.2, cy - s * .8), (cx + s * 1.2, cy + s * .7), (cx, cy + s * .9)], fill=col(mix(c, IVORY, .4), a))
    for i in range(3):
        y = cy - s * .35 + i * s * .35
        d.line([(cx + s * .2, y), (cx + s * 1.0, y - s * .1)], fill=col(DARK, a * .6), width=5)
        d.line([(cx - s * .2, y), (cx - s * 1.0, y - s * .1)], fill=col(DARK, a * .6), width=5)


def i_ballot(d, cx, cy, s, a, c=GOLD):
    d.rounded_rectangle([cx - s, cy - s * .2, cx + s, cy + s], radius=12, fill=col(c, a))
    d.rectangle([cx - s * .5, cy - s * .25, cx + s * .5, cy - s * .1], fill=col(DARK, a))
    d.rounded_rectangle([cx - s * .4, cy - s * 1.1, cx + s * .4, cy - s * .15], radius=6, fill=col(IVORY, a))
    check(d, cx, cy - s * .62, s * .22, col(TEAL, a), w=8)


def i_bars(d, cx, cy, s, a, c=GREY):
    d.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=10, outline=col(c, a), width=8)
    for i in range(5):
        x = cx - s + (i + 1) * 2 * s / 6
        d.line([(x, cy - s), (x, cy + s)], fill=col(c, a), width=10)


def i_calendar(d, cx, cy, s, a, c=GOLD, label=""):
    d.rounded_rectangle([cx - s, cy - s * .8, cx + s, cy + s], radius=18, fill=col(IVORY, a), outline=col(c, a), width=6)
    d.rounded_rectangle([cx - s, cy - s * .8, cx + s, cy - s * .35], radius=18, fill=col(MAROON, a))
    for sx in (-.5, .5):
        d.rounded_rectangle([cx + sx * s - 8, cy - s * 1.0, cx + sx * s + 8, cy - s * .6], radius=6, fill=col(c, a))
    if label:
        text(d, (cx, cy + s * .35), label, fit_font(d, label, "black", s * 1.7, int(s * .9)), col(DARK, a))


def i_house(d, cx, cy, s, a, c=GOLD):
    d.polygon([(cx - s * 1.1, cy - s * .1), (cx, cy - s), (cx + s * 1.1, cy - s * .1)], fill=col(c, a))
    d.rectangle([cx - s * .8, cy - s * .1, cx + s * .8, cy + s * .9], fill=col(mix(c, IVORY, .4), a))
    d.rectangle([cx - s * .2, cy + s * .3, cx + s * .2, cy + s * .9], fill=col(DARK, a))


def i_rupee(d, cx, cy, s, a, c=GOLD):
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=col(c, a), outline=col((200, 140, 0), a), width=5)
    text(d, (cx, cy), "₹", F("black", int(s * 1.1)), col(DARK, a))


def i_scales(d, cx, cy, s, a, c=GOLD):
    scales(d, cx, cy, s, col(c, a))


def i_people(d, cx, cy, s, a, c=IVORY):
    for k, dx in enumerate((-s * .9, 0, s * .9)):
        r = s * (.32 if k != 1 else .38)
        y = cy - s * .3 + (0 if k == 1 else s * .1)
        d.ellipse([cx + dx - r, y - r, cx + dx + r, y + r], fill=col(c, a))
        d.chord([cx + dx - r * 1.6, y + r * 1.1, cx + dx + r * 1.6, y + r * 4.2], 180, 360, fill=col(c, a))


ICONS = {"pillars": i_pillars, "badge": i_badge, "book": i_book, "ballot": i_ballot, "bars": i_bars, "calendar": i_calendar,
         "house": i_house, "rupee": i_rupee, "scales": i_scales, "people": i_people}


def icon(d, name, cx, cy, s, a, c=None, **kw):
    fn = ICONS.get(name)
    if not fn: return
    if c is None: fn(d, cx, cy, s, a, **kw)
    else: fn(d, cx, cy, s, a, c, **kw)


# ---------------- templates ----------------
def t_title(title, sub, pill_text=""):
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .5))
        rings(d, CX, 620, lt, GOLD, n=3, rmax=420, period=1.8, w=3)
        icon(d, "calendar", CX, 600, 150 * max(eback(prog(lt, 0, .45)), .05), 255, label="7 दिन")
        lines_at(d, CX, 860, title, 96, IVORY, 255 * q)
        y = 860 + len(title) * 96 * 1.22 + 10
        text(d, (CX, y), sub, fit_font(d, sub, "bold", 900, 54), col(GOLD, 255 * eo(prog(lt, .4, .8))))
        if pill_text:
            b = eback(prog(lt, .8, 1.2))
            if b > 0: pill(d, CX, y + 110, pill_text, F("black", int(48 * b)), col(DARK), col(GOLD))
        return {"warp": 0.6, "nocap": False}
    return f


def t_glance(head, items):
    # items reveal one by one on each spoken sub-line (or every 1.2 s)
    def f(d, fx, lt, dur, subs):
        q = eo(prog(lt, 0, .4))
        text(d, (CX, 360), head, fit_font(d, head, "black", 900, 76), col(GOLD, 255 * q))
        n = len(items)
        for i, it in enumerate(items):
            t0 = subs[i] if i < len(subs) and len(subs) >= n else .4 + i * 1.0
            p = eback(prog(lt, t0, t0 + .4))
            if p <= 0: continue
            y = 520 + i * 230
            x = CX + (1 - p) * 300
            card(d, x, y, 900, 190, 255 * min(1, p), GOLD)
            d.ellipse([x - 410, y - 55, x - 300, y + 55], fill=col(GOLD))
            text(d, (x - 355, y), str(i + 1), F("black", 70), col(DARK))
            s = it
            text(d, (x + 60, y), s, fit_font(d, s, "black", 640, 62), col(IVORY))
        return {"warp": 0.8}
    return f


def t_story(num, title, date, ico="scales", c="gold", caseno=""):
    cc = tone(c)
    def f(d, fx, lt, dur, subs):
        b = eback(prog(lt, 0, .45))
        rings(d, CX, 640, lt, cc, n=3, rmax=430, period=1.5, w=3)
        d.ellipse([CX - 150 * b, 640 - 150 * b, CX + 150 * b, 640 + 150 * b], outline=col(cc), width=8)
        icon(d, ico, CX, 640, 85 * max(b, .05), 255)
        p = eback(prog(lt, .1, .5))
        if p > 0: pill(d, CX, 430, "  ख़बर " + str(num) + "  ", F("black", int(50 * p)), col(DARK), col(cc))
        q = eo(prog(lt, .3, .8))
        lines_at(d, CX, 890, title, 84, IVORY, 255 * q)
        r = eback(prog(lt, .8, 1.2))
        if r > 0 and date:
            pill(d, CX, 890 + len(title) * 84 * 1.22 + 40, date, F("bold", int(46 * r)), col(IVORY), col(MAROON))
        k = eo(prog(lt, 1.0, 1.4))
        if k > 0 and caseno:
            y = 890 + len(title) * 84 * 1.22 + 125
            fc = fit_font(d, caseno, "black", 860, 46); cw = d.textlength(caseno, font=fc)
            d.rounded_rectangle([CX - cw / 2 - 30, y - 38, CX + cw / 2 + 30, y + 38], radius=18, fill=col((8, 14, 34), 235 * k), outline=col(GOLD, 255 * k), width=4)
            text(d, (CX, y), caseno, fc, col(GOLD, 255 * k))
        return {"warp": 1.4}
    return f


def t_point(lines, ico=None, c="gold", tag="", tag_c="teal"):
    cc = tone(c)
    def f(d, fx, lt, dur, subs):
        p = eo(prog(lt, 0, .45))
        top = 560 if ico else 640
        if ico:
            icon(d, ico, CX, 470, 120 * max(eback(prog(lt, 0, .5)), .05), 255)
        h = 120 + len(lines) * 92
        card(d, CX, top + h / 2 + 40, 940, h, 255 * p, cc)
        lines_at(d, CX, top + 40 + 60 + 46, lines, 74, IVORY, 255 * p, lh=1.24, maxw=860)
        if tag:
            b = eback(prog(lt, .7, 1.1))
            if b > 0:
                pill(d, CX, top + h + 130, tag, F("black", int(54 * b)), col(IVORY), col(tone(tag_c)))
        return {"warp": 1.0}
    return f


def t_stamp(word, sub, c="red", ico=None):
    cc = tone(c)
    def f(d, fx, lt, dur, subs):
        if ico: icon(d, ico, CX, 560, 140, 255 * eo(prog(lt, 0, .4)))
        p = prog(lt, .3, .7)
        if p > 0:
            sc = 1 + 1.1 * (1 - eo(p))
            fnt = F("black", int(110 * sc)); w, h = tsize(d, word, fnt); pad = 30 * sc
            a = 255 * min(1, p * 2)
            d.rounded_rectangle([CX - w / 2 - pad, 860 - h / 2 - pad, CX + w / 2 + pad, 860 + h / 2 + pad], radius=16, outline=col(cc, a), width=int(9 * sc))
            text(d, (CX, 860), word, fnt, col(cc, a))
        q = eo(prog(lt, .9, 1.3))
        text(d, (CX, 1080), sub, fit_font(d, sub, "bold", 900, 58), col(IVORY, 255 * q))
        k = prog(lt, .6, .7); sh = int(12 * k * max(0, 1 - (lt - .7) / .4)) if lt > .6 else 0
        r = random.Random(int(lt * 30))
        return {"warp": 1.2, "shake": (r.randint(-sh, sh), r.randint(-sh, sh)) if sh else (0, 0)}
    return f


def t_timeline(head, items):
    # items: [(year, label)], revealed over the scene
    def f(d, fx, lt, dur, subs):
        text(d, (CX, 360), head, fit_font(d, head, "black", 900, 70), col(GOLD, 255 * eo(prog(lt, 0, .4))))
        n = len(items); y0, y1 = 480, 1220
        step = (y1 - y0) / max(1, n - 1)
        span = max(1.0, dur - .8)
        lp = eo(prog(lt, .2, .2 + span * .9))
        d.line([(300, y0), (300, y0 + (y1 - y0) * lp)], fill=col(GOLD), width=6)
        for i, (yr, lab) in enumerate(items):
            t0 = .2 + span * .9 * (i / max(1, n - 1)) * .95
            p = eback(prog(lt, t0, t0 + .35))
            if p <= 0: continue
            y = y0 + i * step
            r = 22 * p
            d.ellipse([300 - r, y - r, 300 + r, y + r], fill=col(GOLD))
            text(d, (250, y), yr, F("black", 54), col(GOLD, 255 * min(1, p)), anchor="rm")
            text(d, (345, y), lab, fit_font(d, lab, "bold", 640, 52), col(IVORY, 255 * min(1, p)), anchor="lm")
        return {"warp": 0.8}
    return f


def t_bite(num, title, line, ico="scales", c="gold"):
    cc = tone(c)
    def f(d, fx, lt, dur, subs):
        p = eback(prog(lt, 0, .4))
        x = CX + (1 - p) * 500
        text(d, (CX, 360), "झटपट ख़बरें", F("black", 70), col(GOLD, 255 * eo(prog(lt, 0, .3))))
        card(d, x, 800, 940, 640, 255 * min(1, p), cc)
        d.ellipse([x - 60, 520 - 60, x + 60, 520 + 60], fill=col(cc))
        text(d, (x, 520), str(num), F("black", 72), col(DARK))
        icon(d, ico, x, 700, 75, 255 * eo(prog(lt, .3, .6)))
        lines_at(d, x, 860, title, 66, IVORY, 255 * eo(prog(lt, .2, .6)), maxw=860)
        y = 860 + len(title) * 66 * 1.22 + 30
        q = eo(prog(lt, .6, 1.0))
        text(d, (x, y), line, fit_font(d, line, "bold", 860, 48), col(GOLD, 255 * q))
        return {"warp": 1.0}
    return f


def t_next(date_lbl, title, sub=""):
    def f(d, fx, lt, dur, subs):
        text(d, (CX, 360), "अगले हफ़्ते पर नज़र", F("black", 72), col(GOLD, 255 * eo(prog(lt, 0, .3))))
        b = eback(prog(lt, .1, .55))
        icon(d, "calendar", CX, 610, 160 * max(b, .05), 255, label=date_lbl)
        q = eo(prog(lt, .5, .9))
        lines_at(d, CX, 900, title, 76, IVORY, 255 * q)
        if sub:
            y = 900 + len(title) * 76 * 1.22 + 20
            text(d, (CX, y), sub, fit_font(d, sub, "bold", 900, 50), col(GOLD, 255 * eo(prog(lt, .9, 1.3))))
        return {"warp": 0.8}
    return f


def t_question(lines):
    def f(d, fx, lt, dur, subs):
        rings(d, CX, 600, lt, GOLD, n=3, rmax=380, period=1.6, w=3)
        b = eback(prog(lt, 0, .5))
        text(d, (CX, 600), "?", F("black", int(320 * max(b, .05))), col(GOLD))
        lines_at(d, CX, 940, lines, 72, IVORY, 255 * eo(prog(lt, .3, .7)))
        return {"warp": 0.8}
    return f


def t_sign():
    def f(d, fx, lt, dur, subs):
        p = eo(prog(lt, 0, .6))
        rings(d, CX, 760, lt, GOLD, n=3, rmax=480, period=2.2, w=3)
        d.line([(CX - 380 * p, 900), (CX + 380 * p, 900)], fill=col(GOLD), width=5)
        text(d, (CX, 770), "अंकित झा", F("black", 120), col(IVORY))
        q = eo(prog(lt, .9, 1.5))
        text(d, (CX, 990 + 30 * (1 - q)), "हर शुक्रवार, हफ़्ते के फ़ैसले", F("black", 56), col(GOLD, 255 * q))
        q2 = eo(prog(lt, 1.5, 2.0))
        pill(d, CX, 1130, SERIES, F("bold", 40), col(IVORY, 255 * q2), col(MAROON, 230 * q2))
        return {"warp": 0.6, "nocap": True}
    return f


T = {"title": t_title, "glance": t_glance, "story": t_story, "point": t_point, "stamp": t_stamp, "timeline": t_timeline,
     "bite": t_bite, "next": t_next, "question": t_question, "sign": t_sign}


def t_cover(photo, hook, sub, weekrange, cy=0.3, top="इस हफ़्ते के बड़े फ़ैसले"):
    """Frame-0 thumbnail (FORMAT v2 + COVER FACES, weekly version): Ankit's face-library photo under the red banner,
    gold chip with the week range, a 2-line hook and a pill. Same layout as legal/kit/cover4.py."""
    from cover4 import cover4
    f0 = cover4(photo, hook, sub, weekrange, "", top=top, cy=cy)
    def f(d, fx, lt, dur, subs):
        o = f0(d, fx, lt, dur, subs)
        # cover4 writes "फ़ैसला: <date>" under the chip; paint it over with the weekly line
        d.rectangle([CX - 300, 1205 + 50, CX + 300, 1205 + 118], fill=col(NAVY))
        text(d, (CX, 1205 + 84), "हर शुक्रवार · साप्ताहिक", F("bold", 46), col(IVORY), stroke=4, sfill=(5, 8, 20))
        return o
    return f


T["cover"] = t_cover


def build(spec):
    """spec: {scene_id: (template, kwargs)}. 'intro' defaults to the animated series intro; FORMAT v2 sets
    "intro": ("cover", {...}) so frame 0 is the face cover (render.py skips the wipe on scene 1)."""
    out = {"intro": s_intro}
    for k, (tpl, kw) in spec.items():
        out[k] = T[tpl](**kw)
    return out
