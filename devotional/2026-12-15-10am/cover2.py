"""Scroll-stopping cover (thumbnail / first frame) for devotional videos.
make(im, spec) -> RGB image. im = deity picture already cropped to the final size (tight on the face).
spec: lines=[hook lines], top="small red tag", sub="optional gold line", glow=(gx, gy) face centre as fractions,
      layout="bottom" (Shorts 9:16) or "left" (16:9 thumbnail), tint=(r,g,b) glow colour."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

_FD = os.environ.get("FONT_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
if not os.path.exists(os.path.join(_FD, "Black.ttf")):
    _FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "legal", "kit", "fonts-hi")
GOLD = (255, 214, 90); WHITE = (255, 252, 242); RED = (214, 28, 28); MAROON = (96, 8, 18)

def font(name, size): return ImageFont.truetype(os.path.join(_FD, name), int(size))

def fit(d, s, name, size, maxw):
    f = font(name, size)
    while d.textlength(s, font=f) > maxw and size > 30:
        size -= 4; f = font(name, size)
    return f

def make(im, spec):
    W, H = im.size
    bottom = spec.get("layout", "bottom") == "bottom"
    gx, gy = spec.get("glow", (.5, .35)); tint = spec.get("tint", (255, 176, 60))
    im = ImageEnhance.Color(im.convert("RGB")).enhance(1.35)
    im = ImageEnhance.Contrast(im).enhance(1.22)
    im = ImageEnhance.Brightness(im).enhance(1.08)
    a = np.asarray(im).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = gx * W, gy * H; R = max(W, H)
    # warm glow around the face (screen blend) + soft light rays
    dist = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / (R * (.42 if bottom else .5))
    glow = np.exp(-dist ** 2 * 1.6)[..., None] * (np.array(tint, np.float32) / 255) * .55
    ang = np.arctan2(yy - cy, xx - cx)
    rays = (0.5 + 0.5 * np.sin(ang * 14 + 0.6)) ** 6 * np.exp(-dist * .9)
    rays = (rays[..., None] * np.array([1.0, .85, .5], np.float32)) * .28
    a = 1 - (1 - a) * (1 - np.clip(glow + rays, 0, .9))
    # vignette
    v = np.clip(1.12 - ((xx / W - .5) ** 2 + (yy / H - .45) ** 2) * 1.7, .32, 1.0)[..., None]
    a *= v
    # text-side gradient for contrast
    if bottom:
        g = np.clip((yy / H - .50) / .30, 0, 1) ** 1.3
        a = a * (1 - .88 * g[..., None]) + np.array([.22, .02, .03], np.float32) * (.88 * g[..., None])
    else:
        g = np.clip(1 - (xx / W) / .62, 0, 1) ** 1.2
        a = a * (1 - .90 * g[..., None]) + np.array([.22, .02, .03], np.float32) * (.90 * g[..., None])
    out = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    d = ImageDraw.Draw(out, "RGBA")
    lines = spec["lines"]; n = len(lines)
    if bottom:
        maxw = W * .90; size0 = int(W * .17); lh = int(size0 * 1.08)
        y_end = H * (.80 if spec.get("sub") else .86)
        y0 = y_end - lh * (n - 1)
        for i, l in enumerate(lines):
            f = fit(d, l, "Black.ttf", size0, maxw); col = GOLD if i == n - 1 else WHITE
            d.text((W / 2 + 6, y0 + i * lh + 8), l, font=f, fill=(0, 0, 0, 190), anchor="mm", stroke_width=14, stroke_fill=(0, 0, 0, 190))
            d.text((W / 2, y0 + i * lh), l, font=f, fill=col, anchor="mm", stroke_width=12, stroke_fill=(60, 4, 10))
        if spec.get("sub"):
            f = fit(d, spec["sub"], "Bold.ttf", int(W * .052), W * .86)
            w = d.textlength(spec["sub"], font=f); y = y_end + lh * .70
            d.rounded_rectangle([W / 2 - w / 2 - 34, y - 42, W / 2 + w / 2 + 34, y + 42], radius=44, fill=(255, 205, 80, 245))
            d.text((W / 2, y), spec["sub"], font=f, fill=(70, 8, 14), anchor="mm")
        if spec.get("top"):
            f = fit(d, spec["top"], "Black.ttf", int(W * .062), W * .84)
            w = d.textlength(spec["top"], font=f); y = H * .085
            d.rounded_rectangle([W / 2 - w / 2 - 40, y - 52, W / 2 + w / 2 + 40, y + 52], radius=30, fill=RED + (250,), outline=GOLD + (255,), width=5)
            d.text((W / 2, y), spec["top"], font=f, fill=WHITE, anchor="mm")
    else:
        x = W * .035; maxw = W * .52; size0 = int(H * .24); lh = int(size0 * 1.12)
        total = lh * n; y0 = H * .52 - total / 2 + lh / 2 + (H * .03 if spec.get("top") else 0)
        for i, l in enumerate(lines):
            f = fit(d, l, "Black.ttf", size0, maxw); col = GOLD if i == n - 1 else WHITE
            d.text((x + 5, y0 + i * lh + 7), l, font=f, fill=(0, 0, 0, 190), anchor="lm", stroke_width=13, stroke_fill=(0, 0, 0, 190))
            d.text((x, y0 + i * lh), l, font=f, fill=col, anchor="lm", stroke_width=11, stroke_fill=(60, 4, 10))
        if spec.get("top"):
            f = fit(d, spec["top"], "Black.ttf", int(H * .075), W * .5)
            w = d.textlength(spec["top"], font=f); y = H * .10
            d.rounded_rectangle([x - 6, y - 36, x + w + 40, y + 36], radius=26, fill=RED + (250,), outline=GOLD + (255,), width=4)
            d.text((x + 17, y), spec["top"], font=f, fill=WHITE, anchor="lm")
        if spec.get("sub"):
            f = fit(d, spec["sub"], "Bold.ttf", int(H * .06), W * .5)
            w = d.textlength(spec["sub"], font=f); y = H * .91
            d.rounded_rectangle([x - 6, y - 36, x + w + 34, y + 36], radius=36, fill=(255, 205, 80, 245))
            d.text((x + 14, y), spec["sub"], font=f, fill=(70, 8, 14), anchor="lm")
    # thin gold frame
    d.rectangle([6, 6, W - 7, H - 7], outline=GOLD + (230,), width=6)
    return out

def crop_fill(path, box, size):
    """box = (x0, y0, x1, y1) as fractions of the source; resized to fill `size` (centre-cropped to aspect)."""
    src = Image.open(path).convert("RGB"); w, h = src.size
    x0, y0, x1, y1 = box; c = src.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    tw, th = size; s = max(tw / c.width, th / c.height)
    c = c.resize((int(c.width * s) + 1, int(c.height * s) + 1), Image.LANCZOS)
    l, t = (c.width - tw) // 2, (c.height - th) // 2
    return c.crop((l, t, l + tw, t + th))

def compose_right(src, box, size, frac=.58, blur=28):
    """16:9 thumbnail base: sharp picture on the right `frac` of the frame, blurred copy of it behind the text side.
    src = path or PIL image."""
    W, H = size
    im = Image.open(src).convert("RGB") if isinstance(src, str) else src.convert("RGB")
    w, h = im.size; x0, y0, x1, y1 = box
    c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    s = max(W / c.width, H / c.height)
    bg = c.resize((int(c.width * s) + 1, int(c.height * s) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H)).filter(ImageFilter.GaussianBlur(blur))
    pw = int(W * frac); s2 = max(pw / c.width, H / c.height)
    fg = c.resize((int(c.width * s2) + 1, int(c.height * s2) + 1), Image.LANCZOS)
    fg = fg.crop(((fg.width - pw) // 2, (fg.height - H) // 2, (fg.width - pw) // 2 + pw, (fg.height - H) // 2 + H))
    bg.paste(fg, (W - pw, 0))
    return bg
