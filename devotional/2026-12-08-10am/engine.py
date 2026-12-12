"""Devotional-series drawing engine: Ken Burns deity paintings, saffron/gold look, diya embers,
falling petals, word-highlight captions. Separate from legal/kit (do not mix)."""
import math, random, re, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

LAND = os.environ.get("LANDSCAPE") == "1"
W, H, FPS = (1920, 1080, 30) if LAND else (1080, 1920, 30)
SY = H / 1920 if not LAND else 1.0   # layout helpers
CAP_Y = 940 if LAND else 1450
CAP_FS = 66 if LAND else 84
HEAD_Y = 64 if LAND else 120
SAFFRON = (255, 140, 26); DEEP = (120, 28, 10); GOLD = (255, 205, 96); CREAM = (255, 244, 220)
MAROON = (110, 14, 24); INK = (24, 8, 4); WHITE = (255, 250, 240); RED = (200, 30, 30)

_FD = os.environ.get("FONT_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONTS = {"serif": "Black.ttf", "bold": "Bold.ttf", "cap": "Caption.ttf", "semi": "Semi.ttf"}
_fc = {}
def F(name, size):
    k = (name, int(size))
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(_FD, FONTS[name]), int(size))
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

IMG_DIR = os.environ.get("IMG_DIR", "images")
_img = {}
def load(name):
    """Painting prepared for 1080x1920: portrait images fill the frame; landscape images sit on a blurred copy."""
    if name in _img: return _img[name]
    im = Image.open(os.path.join(IMG_DIR, name)).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.12)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    _img[name] = im
    return im

def kenburns(name, p, kb):
    """kb = ((zoom0, cx0, cy0), (zoom1, cx1, cy1)); cx/cy are 0..1 focus points in the source image.
    zoom 1.0 = the frame just covers the image height (portrait) or width-of-frame (landscape crop)."""
    im = load(name)
    (z0, x0, y0), (z1, x1, y1) = kb
    q = eio(p)
    z = lerp(z0, z1, q); cx = lerp(x0, x1, q); cy = lerp(y0, y1, q)
    iw, ih = im.size
    if LAND and iw / ih < 1.2:
        return _fitted(name, im, z, cx, cy)
    # crop box with frame aspect 9:16 that covers the image at zoom 1
    base_h = min(ih, iw * H / W)
    ch = base_h / z; cw = ch * W / H
    left = clamp(cx * iw - cw / 2, 0, iw - cw); top = clamp(cy * ih - ch / 2, 0, ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(left, top, left + cw, top + ch))

_bg = {}
def _fitted(name, im, z, cx, cy):
    """Landscape frame with a portrait painting: whole painting centred over a blurred copy of itself."""
    iw, ih = im.size
    if name not in _bg:
        b = ImageOps.fit(im, (W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
        _bg[name] = ImageEnhance.Brightness(b).enhance(0.45)
    out = _bg[name].copy()
    cw, ch = iw / z, ih / z
    left = clamp(cx * iw - cw / 2, 0, iw - cw); top = clamp(cy * ih - ch / 2, 0, ih - ch)
    fh = H - 40; fw = int(fh * cw / ch)
    fg = im.resize((fw, fh), Image.BICUBIC, box=(left, top, left + cw, top + ch))
    m = Image.new("L", (fw, fh), 255); md = ImageDraw.Draw(m)
    for i in range(40): md.rectangle([i, i, fw - 1 - i, fh - 1 - i], outline=int(255 * i / 40))
    out.paste(fg, ((W - fw) // 2, 20), m)
    return out

def _grade():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W * .65)) ** 2 + ((yy - H * .45) / (H * .62)) ** 2)
    vig = np.clip(1.08 - (d - 0.55) * 0.9, 0.25, 1.0)
    # darker band behind captions and header
    band = 1 - 0.55 * np.exp(-((yy - CAP_Y) / (230 if not LAND else 150)) ** 2) - 0.35 * np.exp(-((yy - HEAD_Y) / (160 if not LAND else 90)) ** 2)
    m = (vig * band)[..., None]
    warm = np.ones((H, W, 3), np.float32) * np.array([1.04, 0.98, 0.88], np.float32)
    return (m * warm).astype(np.float32)
GRADE = _grade()

rng = np.random.default_rng(11)
NE = 46   # rising diya embers
EMB = np.c_[rng.uniform(0, 1920, NE), rng.uniform(0, 1920, NE), rng.uniform(.3, 1, NE), rng.uniform(0, 6.28, NE)]
NP = 14   # falling marigold petals
PET = np.c_[rng.uniform(0, 1920, NP), rng.uniform(0, 1920, NP), rng.uniform(.5, 1, NP), rng.uniform(0, 6.28, NP)]

def atmosphere(img, t, petals=True, embers=True):
    a = np.asarray(img, np.float32) * GRADE
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if embers:
        for x, y, z, ph in EMB:
            yy = (y - t * 55 * z) % H; xx = x % W + 18 * math.sin(t * 1.3 + ph)
            s = 2 + 4 * z; a = int(120 + 120 * z * (0.6 + 0.4 * math.sin(t * 6 + ph)))
            d.ellipse([xx - s * 2.4, yy - s * 2.4, xx + s * 2.4, yy + s * 2.4], fill=(255, 150, 40, a // 6))
            d.ellipse([xx - s, yy - s, xx + s, yy + s], fill=(255, 210, 120, a))
    if petals:
        for x, y, z, ph in PET:
            yy = (y + t * 90 * z) % (H + 100) - 50; xx = x % W + 40 * math.sin(t * .9 + ph)
            r = 10 + 8 * z; ang = t * 2 + ph
            c = (255, 150 + int(40 * z), 20, 230)
            pts = [(xx + r * math.cos(ang + k * math.pi / 2) * (1 if k % 2 == 0 else .45),
                    yy + r * math.sin(ang + k * math.pi / 2) * (1 if k % 2 == 0 else .45)) for k in range(4)]
            d.polygon(pts, fill=c)
    img.paste(lay, (0, 0), lay)
    return img

def text(d, xy, s, font, fill, anchor="mm", stroke=0, sfill=(20, 6, 0)):
    d.text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def pill(d, cx, cy, s, font, fg, bg, padx=30, pady=14, outline=None, ow=3):
    w = d.textlength(s, font=font); b = d.textbbox((0, 0), s, font=font, anchor="mm"); h = b[3] - b[1]
    d.rounded_rectangle([cx - w / 2 - padx, cy - h / 2 - pady, cx + w / 2 + padx, cy + h / 2 + pady],
                        radius=(h + 2 * pady) / 2, fill=bg, outline=outline, width=ow)
    d.text((cx, cy), s, font=font, fill=fg, anchor="mm")

def header(img, t, total, label):
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W, 8], fill=(40, 12, 4))
    d.rectangle([0, 0, int(W * clamp(t / total)), 8], fill=SAFFRON)
    pill(d, W / 2, HEAD_Y, "ॐ  " + label + "  ॐ", F("bold", 34 if LAND else 38), CREAM, (70, 14, 4, 215), outline=GOLD)

def build_words(segs):
    words = []
    for s in segs:
        toks = s["text"].split()
        wts = [len(re.sub(r"[^\w]", "", w)) + 2.2 + (2.5 if re.search(r"[.,?:!।॥]$", w) else 0) for w in toks]
        tot = sum(wts); t = s["start"]; span = s["end"] - s["start"]
        for w, k in zip(toks, wts):
            dd = span * k / tot
            words.append({"w": w, "s": t, "e": t + dd}); t += dd
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if re.search(r"[.,?:!।॥]$", w["w"]) or len(cur) >= 3 or nxt is None or nxt["s"] - w["e"] > 0.15:
            groups.append(cur); cur = []
    for i, g in enumerate(groups):
        g_end = groups[i + 1][0]["s"] if i + 1 < len(groups) else g[-1]["e"] + 0.4
        for w in g: w["gend"] = min(g_end, g[-1]["e"] + 0.35)
    return groups

def captions(img, groups, t, y=None):
    y = y or CAP_Y
    g = None
    for gr in groups:
        if gr[0]["s"] - 0.05 <= t < gr[0]["gend"]: g = gr
    if g is None: return
    d = ImageDraw.Draw(img)
    pop = eback(prog(t, g[0]["s"] - 0.05, g[0]["s"] + 0.12))
    size = int(CAP_FS * (0.82 + 0.18 * pop)); f = F("cap", size)
    ws = [w["w"] for w in g]; space = d.textlength(" ", font=f)
    widths = [d.textlength(w, font=f) for w in ws]
    lines, cur, cw = [], [], 0
    for i, wd in enumerate(widths):
        if cur and cw + space + wd > (1500 if LAND else 960): lines.append(cur); cur, cw = [], 0
        cw += (space if cur else 0) + wd; cur.append(i)
    lines.append(cur)
    lh = size * 1.2; y0 = y - (len(lines) - 1) * lh / 2
    for li, line in enumerate(lines):
        tw = sum(widths[i] for i in line) + space * (len(line) - 1); x = W / 2 - tw / 2
        for i in line:
            w = g[i]; active = w["s"] <= t < w["e"] + 0.05; yy = y0 + li * lh
            fill = WHITE
            if active:
                d.rounded_rectangle([x - 10, yy - size * .64, x + widths[i] + 10, yy + size * .6], radius=14, fill=SAFFRON)
                fill = INK
            d.text((x, yy), ws[i], font=f, fill=fill, anchor="lm", stroke_width=0 if active else 8, stroke_fill=(30, 8, 0))
            x += widths[i] + space

def flash(img, lt, dur=0.35):
    """Warm light-bloom transition at the start of a scene."""
    if lt > dur: return img
    a = 1 - eo(lt / dur)
    return Image.blend(img, Image.new("RGB", (W, H), (255, 214, 150)), 0.55 * a)
