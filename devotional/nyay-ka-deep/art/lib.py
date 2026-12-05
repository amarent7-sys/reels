"""Self-made scene art (procedural, original, no outside images): layered silhouettes, glow, grain."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H = 2400, 1350

def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def sky(stops):
    """stops: [(pos 0..1, '#rrggbb')] vertical gradient."""
    ys = np.linspace(0, 1, H)[:, None]
    out = np.zeros((H, 1, 3), np.float32)
    ps = [p for p, _ in stops]; cs = [hexc(c) for _, c in stops]
    for ch in range(3):
        out[:, 0, ch] = np.interp(ys[:, 0], ps, [c[ch] for c in cs])
    arr = np.repeat(out, W, axis=1)
    return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")

def glow(im, x, y, r, color, a=200, power=2.2):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    k = np.clip(1 - d, 0, 1) ** power * (a / 255)
    base = np.asarray(im.convert("RGB"), np.float32)
    c = np.array(hexc(color) if isinstance(color, str) else color, np.float32)
    base = base * (1 - k[..., None]) + c * k[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")

def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def comp(base, lay, blur=0):
    if blur: lay = lay.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(base, lay)

def ridge(seed, y0, amp, rough=3, step=24):
    rnd = random.Random(seed); pts = []
    ph = [rnd.uniform(0, 6.28) for _ in range(rough + 2)]
    for x in range(0, W + step, step):
        y = y0
        for k in range(rough):
            y += amp / (k + 1) * math.sin(x / (700 / (k + 1)) + ph[k])
        pts.append((x, y))
    return pts

def hills(lay, seed, y0, amp, color, rough=3):
    d = ImageDraw.Draw(lay)
    pts = ridge(seed, y0, amp, rough)
    d.polygon(pts + [(W, H), (0, H)], fill=color)

def rect_ground(lay, y, color):
    ImageDraw.Draw(lay).rectangle([0, y, W, H], fill=color)

def stars(im, n=260, seed=2, ymax=0.6):
    rnd = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n):
        x = rnd.uniform(0, W); y = rnd.uniform(0, H * ymax); r = rnd.choice([1, 1, 1.5, 2])
        a = rnd.randint(120, 255); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 245, 220, a))

def moon(im, x, y, r, color="#fff1c9", halo="#ffd98a"):
    im = glow(im, x, y, r * 5, halo, 120, 2.0)
    d = ImageDraw.Draw(im); d.ellipse([x - r, y - r, x + r, y + r], fill=hexc(color) + (255,))
    return im

def sun(im, x, y, r, color="#fff2c0", halo="#ffb347"):
    im = glow(im, x, y, r * 9, halo, 190, 1.7)
    d = ImageDraw.Draw(im); d.ellipse([x - r, y - r, x + r, y + r], fill=hexc(color) + (255,))
    return im

# ---- figures ----
def person(d, x, base, h, robe, skin="#2a1a12", kind="stand", head="bare", cloth2=None, facing=1, arms="down", sit=False):
    """Stylised silhouette-ish person. (x, base) = feet centre. head: bare|turban|crown|tilak. arms: down|up|namaste|sword|write."""
    robe = hexc(robe) + (255,); skin = hexc(skin) + (255,)
    if sit:
        hh = h * .62
        d.polygon([(x - h * .24, base), (x + h * .24, base), (x + h * .15, base - hh * .55), (x - h * .15, base - hh * .55)], fill=robe)
        top = base - hh * .55
        d.polygon([(x - h * .13, top), (x + h * .13, top), (x + h * .11, top - hh * .45), (x - h * .11, top - hh * .45)], fill=robe)
        cy = top - hh * .45 - h * .07
    else:
        sh = base - h * .80
        d.polygon([(x - h * .075, sh), (x + h * .075, sh), (x + h * .12, base), (x - h * .12, base)], fill=robe)
        if cloth2:
            d.polygon([(x - h * .075, sh), (x - h * .01, sh), (x + h * .11, base - h * .35), (x + h * .06, base - h * .35)], fill=hexc(cloth2) + (255,))
        cy = sh - h * .08
    r = h * .068
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=skin)
    if head == "turban":
        d.ellipse([x - r * 1.35, cy - r * 1.55, x + r * 1.35, cy + r * .35], fill=hexc(cloth2 or "#c9a227") + (255,))
    elif head == "crown":
        d.polygon([(x - r * 1.2, cy - r * .5), (x - r * 1.2, cy - r * 2.1), (x - r * .6, cy - r * 1.4), (x, cy - r * 2.6), (x + r * .6, cy - r * 1.4), (x + r * 1.2, cy - r * 2.1), (x + r * 1.2, cy - r * .5)], fill=(235, 190, 70, 255))
    elif head == "tilak":
        d.ellipse([x - r * .22, cy - r * .85, x + r * .22, cy - r * .35], fill=(220, 60, 30, 255))
    sy = (sh if not sit else base - h * .62 * .55 - h * .62 * .45 * .85)
    aw = max(2, int(h * .045))
    if arms == "down": d.line([(x - h * .08, sy + h * .03), (x - h * .11, sy + h * .30)], fill=skin, width=aw); d.line([(x + h * .08, sy + h * .03), (x + h * .11, sy + h * .30)], fill=skin, width=aw)
    elif arms == "namaste": d.line([(x - h * .08, sy + h * .03), (x, sy + h * .10)], fill=skin, width=aw); d.line([(x + h * .08, sy + h * .03), (x, sy + h * .10)], fill=skin, width=aw)
    elif arms == "up": d.line([(x + facing * h * .08, sy + h * .02), (x + facing * h * .22, sy - h * .22)], fill=skin, width=aw); d.line([(x - facing * h * .08, sy + h * .03), (x - facing * h * .10, sy + h * .28)], fill=skin, width=aw)
    elif arms == "sword":
        ex, ey = x + facing * h * .24, sy - h * .20
        d.line([(x + facing * h * .08, sy + h * .02), (ex, ey)], fill=skin, width=aw)
        d.line([(ex, ey), (ex + facing * h * .12, ey - h * .30)], fill=(235, 235, 245, 255), width=max(3, aw // 2))
        d.line([(x - facing * h * .08, sy + h * .03), (x - facing * h * .10, sy + h * .28)], fill=skin, width=aw)
    elif arms == "write": d.line([(x - h * .08, sy + h * .03), (x + h * .10, sy + h * .16)], fill=skin, width=aw); d.line([(x + h * .08, sy + h * .03), (x + h * .12, sy + h * .15)], fill=skin, width=aw)

def lying(d, x, base, L, robe, skin="#2a1a12"):
    d.polygon([(x - L / 2, base), (x + L / 2 - L * .14, base), (x + L / 2 - L * .14, base - L * .09), (x - L / 2, base - L * .12)], fill=hexc(robe) + (255,))
    r = L * .06; d.ellipse([x + L / 2 - L * .14, base - r * 2, x + L / 2 - L * .14 + r * 2, base], fill=hexc(skin) + (255,))

# ---- structures ----
def shikhara(d, x, base, w, h, color, kalash=True):
    c = hexc(color) + (255,)
    pts = [(x - w / 2, base)]
    for i in range(1, 11):
        t = i / 10; hw = w / 2 * (1 - t ** 1.5) ** .9 * (1 + .07 * math.sin(i * 2.4)); pts.append((x - hw, base - h * t * .94))
    pts += [(x, base - h)]
    pts2 = [(2 * x - px, py) for px, py in reversed(pts[:-1])]
    d.polygon(pts + pts2, fill=c)
    if kalash:
        d.ellipse([x - w * .05, base - h - w * .08, x + w * .05, base - h + w * .02], fill=c)
        d.line([(x, base - h - w * .08), (x, base - h - w * .22)], fill=c, width=max(2, int(w * .02)))
    d.rectangle([x - w * .62, base - h * .12, x + w * .62, base], fill=c)

def temple(d, x, base, w, h, color):
    shikhara(d, x, base - h * .18, w, h * .82, color)
    c = hexc(color) + (255,)
    d.rectangle([x - w * .7, base - h * .18, x + w * .7, base], fill=c)

def dome_house(d, x, base, w, h, color, win="#ffcf6b", lit=True):
    c = hexc(color) + (255,)
    d.rectangle([x - w / 2, base - h, x + w / 2, base], fill=c)
    d.polygon([(x - w * .56, base - h), (x + w * .56, base - h), (x + w * .38, base - h - h * .16), (x - w * .38, base - h - h * .16)], fill=c)
    if lit:
        d.rectangle([x - w * .12, base - h * .55, x + w * .12, base - h * .22], fill=hexc(win) + (255,))

def banyan(lay, x, base, scale, color="#06100a", roots=True, seed=5):
    d = ImageDraw.Draw(lay); c = hexc(color) + (255,); rnd = random.Random(seed)
    d.polygon([(x - 90 * scale, base), (x - 45 * scale, base - 380 * scale), (x + 45 * scale, base - 380 * scale), (x + 100 * scale, base)], fill=c)
    for dx, dy, r in [(0, -620, 420), (-380, -520, 300), (380, -540, 310), (-200, -760, 300), (230, -750, 280), (-560, -440, 220), (560, -430, 230)]:
        X = x + dx * scale; Y = base + dy * scale; R = r * scale
        for k in range(14):
            a = rnd.uniform(0, 6.28); rr = R * rnd.uniform(.2, .75)
            xx = X + math.cos(a) * rr; yy = Y + math.sin(a) * rr * .65; q = R * rnd.uniform(.35, .6)
            d.ellipse([xx - q, yy - q * .7, xx + q, yy + q * .7], fill=c)
    if roots:
        for k in range(16):
            rx = x + rnd.uniform(-700, 700) * scale; ry = base + rnd.uniform(-560, -420) * scale
            d.line([(rx, ry), (rx + rnd.uniform(-8, 8), base - rnd.uniform(0, 80))], fill=c, width=max(2, int(7 * scale)))

def dry_tree(lay, x, base, scale, color="#0a0707", seed=8):
    d = ImageDraw.Draw(lay); c = hexc(color) + (255,); rnd = random.Random(seed)
    def branch(x0, y0, ang, ln, w, depth):
        if depth == 0 or ln < 14: return
        x1 = x0 + math.cos(ang) * ln; y1 = y0 - math.sin(ang) * ln
        d.line([(x0, y0), (x1, y1)], fill=c, width=max(2, int(w)))
        n = 2 if depth > 2 else rnd.choice([2, 3])
        for i in range(n):
            branch(x1, y1, ang + rnd.uniform(-.7, .7), ln * rnd.uniform(.66, .8), w * .66, depth - 1)
    branch(x, base, 1.57, 330 * scale, 40 * scale, 7)

def vulture(d, x, y, s, color="#120d0b", facing=1, wings="fold"):
    c = hexc(color) + (255,); f = facing
    d.ellipse([x - 38 * s, y - 20 * s, x + 38 * s, y + 70 * s], fill=c)
    d.polygon([(x - 38 * s * f, y), (x - 90 * s * f, y + 90 * s), (x - 20 * s * f, y + 80 * s)], fill=c)  # tail/wing droop
    d.polygon([(x + 38 * s * f, y + 5 * s), (x + 62 * s * f, y + 85 * s), (x + 10 * s * f, y + 70 * s)], fill=c)
    # ruff + neck + head
    d.ellipse([x + (12 * f - 30 * s) , y - 38 * s, x + (12 * f + 30 * s) , y + 6 * s], fill=(190, 175, 150, 255))
    d.polygon([(x + 18 * s * f, y - 20 * s), (x + 44 * s * f, y - 62 * s), (x + 56 * s * f, y - 52 * s), (x + 34 * s * f, y)], fill=(120, 80, 70, 255))
    hx, hy = x + 52 * s * f, y - 66 * s
    d.ellipse([hx - 14 * s, hy - 14 * s, hx + 14 * s, hy + 14 * s], fill=(130, 90, 80, 255))
    d.polygon([(hx + 8 * s * f, hy - 5 * s), (hx + 34 * s * f, hy + 6 * s), (hx + 22 * s * f, hy + 16 * s), (hx + 6 * s * f, hy + 8 * s)], fill=(215, 190, 120, 255))
    d.ellipse([hx - 3 * s + 4 * s * f, hy - 6 * s, hx + 4 * s + 4 * s * f, hy], fill=(255, 220, 90, 255))
    d.line([(x - 12 * s, y + 70 * s), (x - 14 * s, y + 98 * s)], fill=c, width=max(2, int(5 * s))); d.line([(x + 12 * s, y + 70 * s), (x + 14 * s, y + 98 * s)], fill=c, width=max(2, int(5 * s)))

def pillar(d, x, top, base, w, color, cap="#d9a93a"):
    c = hexc(color) + (255,)
    d.rectangle([x - w / 2, top, x + w / 2, base], fill=c)
    d.rectangle([x - w * .8, top - 26, x + w * .8, top + 16], fill=hexc(cap) + (255,))
    d.rectangle([x - w * .8, base - 20, x + w * .8, base], fill=hexc(cap) + (255,))

def arch(d, x0, x1, ytop, color, thick=26):
    cx = (x0 + x1) / 2; r = (x1 - x0) / 2
    d.arc([x0, ytop, x1, ytop + 2 * r], 180, 360, fill=hexc(color) + (255,), width=thick)

def diya(im, x, y, s=1.0, a=230):
    im = glow(im, x, y - 20 * s, 190 * s, "#ffa53a", a, 2.0)
    d = ImageDraw.Draw(im)
    d.pieslice([x - 34 * s, y - 14 * s, x + 34 * s, y + 30 * s], 0, 180, fill=(150, 70, 20, 255))
    d.ellipse([x - 8 * s, y - 52 * s, x + 8 * s, y - 8 * s], fill=(255, 220, 120, 255))
    return im

def finish(im, grain=9, vig=.45, tint=None):
    a = np.asarray(im.convert("RGB"), np.float32)
    rng = np.random.default_rng(4); a += rng.normal(0, grain, a.shape[:2])[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dd = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .66)) ** 2)
    a *= (1 - vig * np.clip(dd - .35, 0, 1) ** 1.4)[..., None]
    if tint: a *= np.array(tint, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
