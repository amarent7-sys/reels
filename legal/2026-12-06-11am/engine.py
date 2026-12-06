"""Shared drawing engine: background, glow, captions, header, transitions."""
import math, random, json, re, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
# Legal-series palette. Old names are kept so scenes stay portable:
# CYAN/GOLD = gold accents, MAG = maroon, RED = stamp red, GREEN = teal (upheld), WHITE = ivory, DARK = navy ink.
NAVY = (11, 21, 48); IVORY = (243, 236, 220); GOLDC = (201, 165, 74); MAROON = (139, 30, 45); TEAL = (63, 167, 150)
CYAN = (214, 182, 104); MAG = MAROON; GOLD = (232, 196, 108); RED = (190, 45, 60)
GREEN = TEAL; WHITE = IVORY; GREY = (165, 170, 190); ORANGE = (214, 140, 60)
DARK = (12, 20, 42)
CITE = ""   # case-citation chip under the series pill; scenes set engine.CITE

_FD = os.environ.get("FONT_DIR")
# FONT_DIR must hold: Display.ttf (headings), Black.ttf, Bold.ttf, Semi.ttf, Caption.ttf, Mono.ttf
_FD = _FD or os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONTS = {k: os.path.join(_FD, v) for k, v in {"anton": "Display.ttf", "display": "Display.ttf", "black": "Black.ttf",
         "bold": "Bold.ttf", "semi": "Semi.ttf", "cap": "Caption.ttf", "mono": "Mono.ttf"}.items()}
_fc = {}
def F(name, size):
    size = max(8, int(size))
    k = (name, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONTS[name], size)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eback(x):
    x = clamp(x)
    if x <= 0: return 0.0
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def lerp(a, b, t): return a + (b - a) * t
def col(c, a=255): return (c[0], c[1], c[2], int(clamp(a, 0, 255)))
def mix(c1, c2, t): return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))

rng = np.random.default_rng(7)
def _paper():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * .42) / (H * .8)) ** 2)
    g = np.exp(-r * r * 3.2)[..., None]
    img = np.array(NAVY, np.float32) * (0.75 + 0.55 * g) + np.array((40, 30, 10), np.float32) * g * .35
    img = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(300, 1300, 64):          # faint ruled-paper lines
        d.line([(150, y), (W - 150, y)], fill=(201, 165, 74, 14), width=2)
    for x0 in (18, W - 108):                # two faint pillars at the edges
        d.rectangle([x0 - 8, 250, x0 + 98, 280], fill=(201, 165, 74, 34))
        d.rectangle([x0 - 8, 1640, x0 + 98, 1672], fill=(201, 165, 74, 34))
        for k in range(4):
            fx = x0 + 10 + k * 22
            d.rectangle([fx, 288, fx + 10, 1632], fill=(201, 165, 74, 22))
    return img
PAPER = _paper()
NS = 70
DUST = np.c_[rng.uniform(0, W, NS), rng.uniform(0, H, NS), rng.uniform(.3, 1, NS)]
def _vig():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .6)) ** 2)
    m = np.clip(1 - (d - 0.6) * 0.8, 0.35, 1)
    return Image.fromarray((m * 255).astype(np.uint8), "L")
VIG = _vig()
BLACK = Image.new("RGB", (W, H), (0, 0, 0))

def background(t, warp=1.0, tint=None):
    base = PAPER.copy()
    if tint is not None:
        base = Image.blend(base, Image.new("RGB", (W, H), tint), 0.10)
    d = ImageDraw.Draw(base)
    for x, y, z in DUST:                    # slow rising gold dust
        yy = (y - t * 18 * z) % H
        s = 1 + 2 * z; c = int(60 + 90 * z)
        d.ellipse([x - s, yy - s, x + s, yy + s], fill=(c + 40, c + 20, c - 20 if c > 20 else 0))
    return base

def new_layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def composite(base, fx, shake=(0, 0), glow=1.0):
    small = fx.resize((270, 480), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).convert("RGB")
    small = Image.blend(Image.new("RGB", small.size, (0, 0, 0)), small, 0.22 * glow)
    gr = small.resize((W, H), Image.BILINEAR)
    if shake != (0, 0):
        gr = ImageChops.offset(gr, *shake); fx = ImageChops.offset(fx, *shake)
    base = ImageChops.add(base, gr)
    base.paste(fx, (0, 0), fx)
    return base

def tsize(d, text, font, spacing=0):
    b = d.textbbox((0, 0), text, font=font)
    return b[2] - b[0] + spacing * max(0, len(text) - 1), b[3] - b[1]

def text(d, xy, s, font, fill, anchor="mm", stroke=0, sfill=(0, 0, 0), spacing=0):
    if spacing == 0:
        d.text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill); return
    w, _ = tsize(d, s, font, spacing)
    x = xy[0] - w / 2 if anchor[0] == "m" else xy[0]
    for ch in s:
        d.text((x, xy[1]), ch, font=font, fill=fill, anchor="l" + anchor[1], stroke_width=stroke, stroke_fill=sfill)
        x += d.textlength(ch, font=font) + spacing

def fit_font(d, s, name, maxw, start):
    size = start
    while size > 20 and d.textlength(s, font=F(name, size)) > maxw: size -= 4
    return F(name, size)

def glitch_text(d, xy, s, font, fill, t, amt=1.0):
    r = random.Random(int(t * 30))
    if r.random() < 0.35 * amt:
        dx = r.randint(-14, 14) * amt
        d.text((xy[0] + dx, xy[1]), s, font=font, fill=(255, 0, 80, 200), anchor="mm")
        d.text((xy[0] - dx, xy[1] + r.randint(-4, 4)), s, font=font, fill=(0, 230, 255, 200), anchor="mm")
    d.text(xy, s, font=font, fill=fill, anchor="mm")

def pill(d, cx, cy, s, font, fg, bg, padx=28, pady=14, outline=None):
    w = d.textlength(s, font=font); b = d.textbbox((0, 0), s, font=font); h = b[3] - b[1]
    d.rounded_rectangle([cx - w / 2 - padx, cy - h / 2 - pady, cx + w / 2 + padx, cy + h / 2 + pady],
                        radius=(h + 2 * pady) / 2, fill=bg, outline=outline, width=3)
    d.text((cx, cy), s, font=font, fill=fg, anchor="mm")

def cross(d, cx, cy, r, c, w=14):
    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=c, width=w)
    d.line([(cx - r, cy + r), (cx + r, cy - r)], fill=c, width=w)

def check(d, cx, cy, r, c, w=14, p=1.0):
    pts = [(cx - r, cy), (cx - r * .3, cy + r * .7), (cx + r, cy - r * .7)]
    if p <= 0: return
    if p < .4:
        q = p / .4; d.line([pts[0], (lerp(pts[0][0], pts[1][0], q), lerp(pts[0][1], pts[1][1], q))], fill=c, width=w)
    else:
        q = (p - .4) / .6
        d.line([pts[0], pts[1], (lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))], fill=c, width=w, joint="curve")

def arrow(d, x1, y1, x2, y2, c, w=10, head=30):
    d.line([(x1, y1), (x2, y2)], fill=c, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - .45), y2 - head * math.sin(a - .45))
    p2 = (x2 - head * math.cos(a + .45), y2 - head * math.sin(a + .45))
    d.polygon([(x2, y2), p1, p2], fill=c)

def rings(d, cx, cy, t, c, n=3, rmax=420, period=1.6, w=4):
    for i in range(n):
        p = ((t / period) + i / n) % 1.0
        r = 40 + p * rmax
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col(c, 255 * (1 - p)), width=w)

def build_words(segs):
    words = []
    for s in segs:
        toks = s["text"].replace("A.I.", "AI").replace("I. J.", "I.J.").split()
        wts = [len(re.sub(r"[^\w]", "", w)) + 2.2 + (2.5 if re.search(r"[.,?:!।]$", w) else 0) for w in toks]
        tot = sum(wts); t = s["start"]; span = s["end"] - s["start"]
        for w, k in zip(toks, wts):
            d = span * k / tot
            words.append({"w": w, "s": t, "e": t + d, "scene": s["scene"]}); t += d
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        brk = re.search(r"[.,?:!।]$", w["w"]) or len(cur) >= 3 or nxt is None or nxt["s"] - w["e"] > 0.15
        if brk: groups.append(cur); cur = []
    for i, g in enumerate(groups):
        g_end = groups[i + 1][0]["s"] if i + 1 < len(groups) else g[-1]["e"] + 0.4
        for w in g: w["gend"] = min(g_end, g[-1]["e"] + 0.35)
    return groups

def draw_captions(base, groups, t, y=1440):
    g = None
    for gr in groups:
        if gr[0]["s"] - 0.05 <= t < gr[0]["gend"]: g = gr
    if g is None: return
    d = ImageDraw.Draw(base)
    pop = eback(prog(t, g[0]["s"] - 0.05, g[0]["s"] + 0.12))
    size = int(86 * (0.82 + 0.18 * pop))
    f = F("cap", size)
    ws = [w["w"] for w in g]
    space = d.textlength(" ", font=f)
    widths = [d.textlength(w, font=f) for w in ws]
    lines, cur, cw = [], [], 0
    for i, wd in enumerate(widths):
        if cur and cw + space + wd > 960: lines.append(cur); cur, cw = [], 0
        cw += (space if cur else 0) + wd; cur.append(i)
    lines.append(cur)
    lh = size * 1.18
    y0 = y - (len(lines) - 1) * lh / 2
    for li, line in enumerate(lines):
        tw = sum(widths[i] for i in line) + space * (len(line) - 1)
        x = W / 2 - tw / 2
        for i in line:
            w = g[i]; active = w["s"] <= t < w["e"] + 0.05
            fill = WHITE
            yy = y0 + li * lh
            if active:
                pad = 10
                d.rounded_rectangle([x - pad, yy - size * .62, x + widths[i] + pad, yy + size * .58], radius=14, fill=GOLDC)
                fill = NAVY
            d.text((x, yy), ws[i], font=f, fill=fill, anchor="lm", stroke_width=8 if not active else 0, stroke_fill=(5, 8, 20))
            x += widths[i] + space

def scales(d, cx, cy, s, c):
    d.line([(cx, cy - s), (cx, cy + s * .8)], fill=c, width=3)
    d.line([(cx - s, cy - s * .6), (cx + s, cy - s * .6)], fill=c, width=3)
    d.line([(cx - s * .6, cy + s * .8), (cx + s * .6, cy + s * .8)], fill=c, width=3)
    for sx in (-1, 1):
        px = cx + sx * s
        d.line([(px, cy - s * .6), (px - s * .35, cy + s * .2)], fill=c, width=2)
        d.line([(px, cy - s * .6), (px + s * .35, cy + s * .2)], fill=c, width=2)
        d.chord([px - s * .4, cy - s * .1, px + s * .4, cy + s * .45], 0, 180, fill=c)

def header(base, t, label, total):
    d = ImageDraw.Draw(base)
    d.rectangle([0, 0, W, 8], fill=(30, 36, 60))
    d.rectangle([0, 0, int(W * clamp(t / total)), 8], fill=GOLDC)
    f = F("bold", 34)
    lab = "      " + label.strip()
    pill(d, W / 2, 128, lab, f, IVORY, (10, 17, 38), outline=GOLDC)
    w = d.textlength(lab, font=f)
    scales(d, W / 2 - w / 2 + 14, 126, 17, GOLDC)
    if CITE:
        fc = F("semi", 28)
        cw = d.textlength(CITE, font=fc)
        d.rounded_rectangle([W / 2 - cw / 2 - 18, 178, W / 2 + cw / 2 + 18, 224], radius=10, outline=(201, 165, 74), width=2)
        d.text((W / 2, 201), CITE, font=fc, fill=GOLDC, anchor="mm")

def transition(base, lt):
    if lt > 0.25: return base
    p = eio(lt / 0.25)
    d = ImageDraw.Draw(base)
    x = -200 + (W + 400) * p
    d.polygon([(x - 120, 0), (x + 60, 0), (x - 60, H), (x - 240, H)], fill=GOLDC)
    return base

def finish(base):
    return Image.composite(base, BLACK, VIG)
