"""Shared drawing engine: background, glow, captions, header, transitions."""
import math, random, json, re, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
CYAN = (0, 229, 255); MAG = (255, 46, 136); GOLD = (255, 204, 40); RED = (255, 58, 58)
GREEN = (40, 255, 150); WHITE = (255, 255, 255); GREY = (150, 160, 185); ORANGE = (255, 140, 30)
DARK = (10, 13, 24)

_FD = os.environ.get("FONT_DIR")
FONTS = {
    "anton": "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf",
    "black": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
    "bold": "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "semi": "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf",
    "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
}
if _FD:
    FONTS = {k: os.path.join(_FD, os.path.basename(v)) for k, v in FONTS.items()}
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
def _nebula():
    w, h = 1400, 2400
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    img = np.zeros((h, w, 3), np.float32)
    blobs = [(350, 600, 520, (20, 40, 120)), (1050, 1500, 600, (90, 10, 70)),
             (700, 2000, 450, (0, 60, 90)), (1100, 400, 380, (50, 0, 90)), (300, 1700, 400, (10, 30, 80))]
    for x, y, r, c in blobs:
        g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))
        for i in range(3): img[..., i] += g * c[i]
    img *= 0.62; img += np.array([4, 5, 11], np.float32)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
NEB = _nebula()
NS = 340
STARS = np.c_[rng.uniform(-1, 1, NS), rng.uniform(-1, 1, NS), rng.uniform(0.05, 1, NS)]
def _vig():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .6)) ** 2)
    m = np.clip(1 - (d - 0.55) * 0.9, 0.25, 1)
    return Image.fromarray((m * 255).astype(np.uint8), "L")
VIG = _vig()
BLACK = Image.new("RGB", (W, H), (0, 0, 0))

def background(t, warp=1.0, tint=None):
    ox = int(160 + 120 * math.sin(t * 0.11)); oy = int(240 + 200 * math.sin(t * 0.07 + 1))
    base = NEB.crop((ox, oy, ox + W, oy + H))
    if tint is not None:
        base = Image.blend(base, Image.new("RGB", (W, H), tint), 0.18)
    d = ImageDraw.Draw(base)
    cx, cy = W / 2, H * 0.42
    for x, y, z in STARS:
        zz = ((z - t * 0.06 * warp) % 1.0) + 0.02
        px, py = cx + x / zz * 260, cy + y / zz * 420
        if not (-10 < px < W + 10 and -10 < py < H + 10): continue
        b = clamp(1.2 - zz) ; s = 1 + (1 - zz) * 2.6
        c = int(90 + 165 * b)
        if warp > 2.5:
            px2, py2 = cx + x / (zz + 0.04 * warp / 3) * 260, cy + y / (zz + 0.04 * warp / 3) * 420
            d.line([(px2, py2), (px, py)], fill=(c, c, 255), width=max(1, int(s * .7)))
        else:
            d.ellipse([px - s, py - s, px + s, py + s], fill=(c, c, min(255, c + 30)))
    return base

def new_layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def composite(base, fx, shake=(0, 0), glow=1.0):
    small = fx.resize((270, 480), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).convert("RGB")
    small = Image.blend(Image.new("RGB", small.size, (0, 0, 0)), small, 0.5 * glow)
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
        wts = [len(re.sub(r"[^\w]", "", w)) + 2.2 + (2.5 if re.search(r"[.,?:!]$", w) else 0) for w in toks]
        tot = sum(wts); t = s["start"]; span = s["end"] - s["start"]
        for w, k in zip(toks, wts):
            d = span * k / tot
            words.append({"w": w, "s": t, "e": t + d, "scene": s["scene"]}); t += d
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        brk = re.search(r"[.,?:!]$", w["w"]) or len(cur) >= 3 or nxt is None or nxt["s"] - w["e"] > 0.15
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
    f = F("black", size)
    ws = [w["w"].upper() for w in g]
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
                d.rounded_rectangle([x - pad, yy - size * .62, x + widths[i] + pad, yy + size * .58], radius=16, fill=(255, 46, 136))
            d.text((x, yy), ws[i], font=f, fill=fill, anchor="lm", stroke_width=9 if not active else 0, stroke_fill=(0, 0, 0))
            x += widths[i] + space

def header(base, t, label, total):
    d = ImageDraw.Draw(base)
    d.rectangle([0, 0, W, 10], fill=(30, 34, 50))
    d.rectangle([0, 0, int(W * clamp(t / total)), 10], fill=CYAN)
    f = F("bold", 34)
    pill(d, W / 2, 128, label, f, WHITE, (12, 16, 30), outline=(60, 70, 100))
    w = d.textlength(label, font=f)
    a = 0.5 + 0.5 * math.sin(t * 6)
    cx = W / 2 - w / 2 + 4
    d.ellipse([cx - 9, 128 - 9, cx + 9, 128 + 9], fill=mix((90, 0, 0), RED, a))

def transition(base, lt):
    if lt > 0.2: return base
    p = lt / 0.2
    r, g, b = base.split()
    off = int(26 * (1 - p))
    if off:
        r = ImageChops.offset(r, off, 0); b = ImageChops.offset(b, -off, 0)
        base = Image.merge("RGB", (r, g, b))
    if lt < 0.1:
        base = Image.blend(base, Image.new("RGB", (W, H), (255, 255, 255)), 0.45 * (1 - lt / 0.1))
    return base

def finish(base):
    return Image.composite(base, BLACK, VIG)
