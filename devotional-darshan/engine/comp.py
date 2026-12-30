# Daily darshan compositor. Same code every day; the day's JSON gives deity images, voice, words and colours.
import math, os, sys, subprocess
import numpy as np
import shutil
FFMPEG = shutil.which('ffmpeg') or __import__('imageio_ffmpeg').get_ffmpeg_exe()
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from cfg import *
W, H, FPS = 1080, 1920, 30
FD = os.path.join(KIT, 'fonts') + '/'
A = os.path.join(KIT, 'assets') + '/'
CAP_Y = 1440
rng = np.random.default_rng(5)
ACC = tuple(C['accent']); GLC = tuple(C['glow'])
def F(name, size): return ImageFont.truetype(FD + name, size, layout_engine=ImageFont.Layout.RAQM)
def cl(x): return min(max(x, 0.0), 1.0)
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x):
    x = cl(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
# ---------------- static layers
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
RR = np.sqrt((xx - 540) ** 2 + (yy - 820) ** 2)
BGB = np.array(C['bg_out'], np.float32) + (np.array(C['bg_in'], np.float32) - np.array(C['bg_out'], np.float32)) * (np.clip(1 - RR / 1300, 0, 1) ** 1.5)[..., None]
VIG = np.clip(1 - 0.5 * (((xx - 540) / 780) ** 2 + ((yy - 900) / 1200) ** 2), 0.4, 1)[..., None]
# god rays from top centre (additive), two rotating sets
RX, RY = 540.0, 120.0; TH = np.arctan2(yy - RY, xx - RX); RD = np.sqrt((xx - RX) ** 2 + (yy - RY) ** 2)
RFALL = (np.clip(1 - RD / 1700, 0, 1) ** 1.3 * np.clip((yy - 330) / 200, 0, 1)).astype(np.float32)
def rays(t, k):
    r = (0.5 + 0.5 * np.cos(14 * TH + 0.25 * t)) ** 6 + 0.6 * (0.5 + 0.5 * np.cos(9 * TH - 0.17 * t + 1)) ** 8
    return (r * RFALL * k)[..., None] * np.array(GLC, np.float32)[None, None] / 255
FRAME = Image.open(A + 'frame.png').convert('RGBA')
DOORS = Image.open(A + 'doors.png').convert('RGBA')
DL, DR = DOORS.crop((100, 0, 540, H)), DOORS.crop((540, 0, 980, H))
BELL = Image.open(A + 'bell.png').convert('RGBA'); BELL = BELL.crop(BELL.getbbox())
BELL = BELL.resize((int(BELL.width * 0.62), int(BELL.height * 0.62)), Image.LANCZOS)
OX0, OY0, OX1, OY1 = 96, 330, 984, 1630  # deity window (frame covers its edges)
OW, OH = OX1 - OX0, OY1 - OY0
def _hole():
    from scipy import ndimage
    a = np.asarray(FRAME.getchannel('A')) < 40
    lab, _ = ndimage.label(a); hole = lab == lab[1000, 540]
    hole = ndimage.binary_dilation(hole, iterations=14)
    m = Image.fromarray((hole[OY0:OY1, OX0:OX1] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    return m
HOLE = _hole()
HOLE_FULL = Image.new('L', (W, H), 0); HOLE_FULL.paste(HOLE, (OX0, OY0))
def prep(fn):
    im = Image.open(A + fn).convert('RGB'); im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Color(im).enhance(1.18); im = ImageEnhance.Contrast(im).enhance(1.06)
    up = 2 if im.width < 1100 else 1
    if up > 1: im = im.resize((im.width * up, im.height * up), Image.LANCZOS)
    return im
IMGS = {k: prep('images/' + v['file']) for k, v in C['images'].items()}
def view(key, fx, fy, z):
    im = IMGS[key]; iw, ih = im.size; s = max(OW / iw, OH / ih) * z
    vw, vh = OW / s, OH / s
    cx = min(max(fx * iw, vw / 2), iw - vw / 2); cy = min(max(fy * ih, vh / 2), ih - vh / 2)
    box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    out = im.transform((OW, OH), Image.EXTENT, box, Image.BICUBIC)
    return out, (box, s)
def deity_layer(t):
    """returns (RGB image OWxOH, face screen pos or None)"""
    hero = C['images']['hero']; alt = C['images']['alt']
    s0 = SEG['mantra'][0]; r1, r2, r3 = REPS
    def heroshot(tt):
        if tt < SEG['mantra'][0]:
            z = lerp(1.0, 1.12, ease((tt - DOOR_OPEN[0]) / (SEG['mantra'][0] - DOOR_OPEN[0])))
            return view('hero', hero['focus'][0], 0.5 + (hero['focus'][1] - 0.5) * ease((tt - 6) / 8), z)
        if tt < r2[0] - 0.5:  # close-up on the face for first chant
            k = ease((tt - s0) / 1.2); return view('hero', hero['focus'][0], lerp(0.45, hero['focus'][1], k), lerp(1.12, 1.9, k) + 0.04 * (tt - s0) / 7)
        z = lerp(1.35, 1.0, ease((tt - (r3[0] - 0.5)) / 5)); return view('hero', 0.5, lerp(0.35, 0.5, ease((tt - (r3[0] - 0.5)) / 5)), z + 0.03 * math.sin(tt * 0.3))
    def altshot(tt):
        u = cl((tt - (r2[0] - 0.5)) / (r3[0] - r2[0])); return view('alt', lerp(alt['focus'][0], 0.62, ease(u)), alt['focus'][1] - 0.05 * u, lerp(1.45, 1.3, u))
    a_in, a_out = r2[0] - 0.9, r3[0] - 0.9
    if t < a_in: im, _ = heroshot(t)
    elif t < a_in + 0.8:
        k = ease((t - a_in) / 0.8); im = Image.blend(heroshot(t)[0], altshot(t)[0], k)
    elif t < a_out: im, _ = altshot(t)
    elif t < a_out + 0.8:
        k = ease((t - a_out) / 0.8); im = Image.blend(altshot(t)[0], heroshot(t)[0], k)
    else: im, _ = heroshot(t)
    return im.filter(ImageFilter.UnsharpMask(2, 60, 2))
def sprite_glow(r, col, power=2.0):
    s = int(r * 2 + 2); g = np.mgrid[0:s, 0:s].astype(np.float32) - s / 2
    a = np.clip(1 - np.sqrt(g[0] ** 2 + g[1] ** 2) / r, 0, 1) ** power
    im = np.zeros((s, s, 4), np.uint8); im[..., :3] = col; im[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(im, 'RGBA')
GLOW_FL = sprite_glow(150, (255, 170, 60), 2.2); GLOW_SM = sprite_glow(40, (255, 230, 160), 1.6)
GLOW_DOOR = sprite_glow(420, (255, 225, 150), 1.6)
def flame(h=74):
    w = int(h * 0.46); im = np.zeros((h, w, 4), np.float32); y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    u = (x - w / 2) / (w / 2); v = y / h  # v=0 top
    width = np.sin(np.pi * np.clip(v, 0, 1) ** 0.75) * (0.35 + 0.65 * v)
    m = np.clip(1 - np.abs(u) / np.maximum(width, 1e-3), 0, 1) ** 0.8
    core = np.clip(1 - np.abs(u) / np.maximum(width * 0.45, 1e-3), 0, 1) * np.clip((v - 0.35) / 0.4, 0, 1)
    col = np.stack([np.full_like(v, 255), 150 + 90 * core + 40 * (1 - v), 40 + 200 * core], -1)
    im[..., :3] = col; im[..., 3] = m * 255
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8), 'RGBA')
FLAME = flame()
WICKS = [(205, 1464), (875, 1464)]
BELL_POS = [(188, 596), (892, 596)]
def petal_sprite(col):
    im = Image.new('RGBA', (56, 34), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((2, 4, 54, 30), fill=col + (235,)); d.ellipse((13, 10, 43, 24), fill=tuple(min(255, c + 35) for c in col) + (190,))
    return im
PCOLS = [(255, 150, 0), (255, 190, 20), (246, 110, 10), (255, 215, 60), (230, 40, 60)]
PSPR = [petal_sprite(c) for c in PCOLS]
BURSTS = [DOOR_OPEN[0] + 0.4] + [r[0] - 0.3 for r in REPS] + [SEG['bless'][0]]
PETALS = []
for b in BURSTS:
    for i in range(26):
        PETALS.append(dict(t0=b + rng.uniform(0, 1.2), x=rng.uniform(60, W - 60), y0=rng.uniform(-300, -20), v=rng.uniform(220, 380),
                           sw=rng.uniform(20, 70), ph=rng.uniform(0, 6), rot=rng.uniform(0, 360), vr=rng.uniform(-200, 200),
                           s=rng.uniform(0.6, 1.2), spr=PSPR[i % 5]))
DUST = [dict(x=rng.uniform(0, W), y=rng.uniform(0, H), v=rng.uniform(12, 40), ph=rng.uniform(0, 6.28), r=rng.uniform(0.15, 0.4)) for _ in range(40)]
SPARK = [dict(x=rng.uniform(100, 980), y=rng.uniform(340, 1600), ph=rng.uniform(0, 6.28), f=rng.uniform(1.5, 4), r=rng.uniform(0.4, 1.0), v=rng.uniform(15, 60)) for _ in range(70)]
# ---------------- text
_cache = {}
def text_img(text, font, size, fill=(255, 255, 255), stroke=6, stroke_col=(30, 8, 0), gold=False, shadow=True):
    key = (text, font, size, fill, stroke, gold, shadow)
    if key in _cache: return _cache[key]
    f = F(font, size); bb = f.getbbox(text, stroke_width=stroke)
    w, h = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40; ox, oy = 20 - bb[0], 20 - bb[1]
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((ox + 3, oy + 5), text, font=f, fill=(0, 0, 0, 210), stroke_width=stroke, stroke_fill=(0, 0, 0, 210))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im)
    if gold:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text((ox, oy), text, font=f, fill=255)
        d.text((ox, oy), text, font=f, fill=stroke_col, stroke_width=stroke, stroke_fill=stroke_col)
        g = np.zeros((h, w, 4), np.uint8); ramp = np.linspace(0, 1, h)[:, None]
        top = np.array([255, 248, 200]); bot = np.array([255, 165, 30])
        g[..., :3] = (top + (bot - top) * ramp[..., None]).astype(np.uint8); g[..., 3] = np.array(m)
        im.alpha_composite(Image.fromarray(g, 'RGBA'))
    else:
        d.text((ox, oy), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_col)
    _cache[key] = (im, ox, oy); return _cache[key]
def paste_c(base, im, cx, cy, scale=1.0, alpha=1.0):
    if alpha <= 0.01: return
    if scale != 1.0: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
    if alpha < 1.0:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
def chip(text, size=50, col=ACC):
    key = ('chip', text, size)
    if key in _cache: return _cache[key]
    f = F('Bold.ttf', size); bb = f.getbbox(text); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w, h = tw + 80, int(size * 1.75); im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + w, 10 + h), radius=h // 2, fill=(40, 10, 2, 215), outline=col + (255,), width=4)
    d.text((10 + 40 - bb[0], 10 + (h - th) / 2 - bb[1]), text, font=f, fill=(255, 246, 228))
    _cache[key] = im; return im
def plaque():
    name = C['channel']; f = F('Display.ttf', 44); bb = f.getbbox(name); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w, h = tw + 90, 78; im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, 10 + w, 10 + h), radius=h // 2, fill=(30, 8, 2, 200), outline=ACC + (255,), width=3)
    d.text((10 + 45 - bb[0], 10 + (h - th) / 2 - bb[1]), name, font=f, fill=(255, 228, 160))
    return im
PLAQUE = plaque()
def groups(words):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 4 or sum(len(x[0]) for x in cur) >= 15 or w[0][-1] in ',।.': out.append(cur); cur = []
    if cur: out.append(cur)
    return out
CAPS = []
for ws in (N1[RUKIYE:], N2, N3, N4, N5[:9]):
    g = groups(ws)
    for i, c in enumerate(g):
        end = g[i + 1][0][1] - 0.02 if i + 1 < len(g) else c[-1][2] + 0.45
        CAPS.append((c[0][1] - 0.08, end, c))
def draw_caption(base, t, y=CAP_Y):
    for st, en, c in CAPS:
        if st <= t < en:
            imgs = []
            for w, a, b in c:
                on = a - 0.04 <= t
                im, _, _ = text_img(w, 'Bold.ttf', 92 if (a - 0.04 <= t < b + 0.1) else 86, fill=ACC if on else (255, 255, 255), stroke=7)
                imgs.append(im)
            gap = -12; tw = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
            sc = lerp(0.85, 1.0, back((t - st) / 0.15)); sc = min(sc, 1000 / max(tw, 1) * 1.0) if tw > 1000 else sc
            x = 540 - tw * sc / 2
            for im in imgs:
                paste_c(base, im, x + im.width * sc / 2, y, sc); x += (im.width + gap) * sc
            return
def draw_mantra(base, t):
    for k, (a, b) in enumerate(REPS):
        if a - 0.5 <= t < b + 0.7:
            rel = t - a; alpha = ease((t - (a - 0.5)) / 0.4) * (1 - ease((t - (b + 0.3)) / 0.4))
            imgs = []
            for w, s, e in MW:
                active = s - 0.05 <= rel < e; done = rel >= e
                im, _, _ = text_img(w, 'Black.ttf', 106 if active else 90, gold=active or done, fill=(255, 255, 255), stroke=8)
                imgs.append((im, active))
            gap = 6; tw = sum(i.width for i, _ in imgs) + gap * (len(imgs) - 1); sc = min(1.0, 1040 / tw)
            x = 540 - tw * sc / 2
            for im, act in imgs:
                if act: paste_c(base, GLOW_SM, x + im.width * sc / 2, CAP_Y, 4.0, 0.55)
                paste_c(base, im, x + im.width * sc / 2, CAP_Y, sc, alpha); x += (im.width + gap) * sc
            # 3 lamps counter
            for j in range(3):
                lit = j <= k; cx = 540 + (j - 1) * 70; LY = CAP_Y + 112
                if lit: paste_c(base, GLOW_SM, cx, LY, 1.3, alpha)
                d = ImageDraw.Draw(base); r = 13
                d.ellipse((cx - r, LY - r, cx + r, LY + r), fill=(255, 205, 80, int(255 * alpha)) if lit else (90, 50, 30, int(200 * alpha)))
            lab = chip(f'{C["mantra_title"]}  {k + 1}/3', 44)
            paste_c(base, lab, 540, CAP_Y - 125, lerp(0.8, 1, back((t - (a - 0.5)) / 0.3)), alpha)
            return True
    return False
def heart(size=110):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size
    d.ellipse((0.05 * s, 0.1 * s, 0.53 * s, 0.58 * s), fill=(235, 50, 70)); d.ellipse((0.47 * s, 0.1 * s, 0.95 * s, 0.58 * s), fill=(235, 50, 70))
    d.polygon([(0.08 * s, 0.42 * s), (0.92 * s, 0.42 * s), (0.5 * s, 0.92 * s)], fill=(235, 50, 70)); return im
HEART = heart()
def share_icon(size=96):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size
    pts = [(0.75 * s, 0.2 * s), (0.25 * s, 0.5 * s), (0.75 * s, 0.8 * s)]
    d.line([pts[0], pts[1], pts[2]], fill=(255, 255, 255), width=int(s * 0.07))
    for p in pts: d.ellipse((p[0] - 0.14 * s, p[1] - 0.14 * s, p[0] + 0.14 * s, p[1] + 0.14 * s), fill=(255, 255, 255))
    return im
SHARE = share_icon()
def comment_box(t, st):
    w, h = 840, 132; im = Image.new('RGBA', (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((15, 15, 15 + w, 15 + h), radius=62, fill=(255, 250, 240, 245), outline=ACC + (255,), width=5)
    d.ellipse((42, 38, 124, 112), fill=(240, 150, 20)); d.polygon([(58, 102), (50, 130), (88, 108)], fill=(240, 150, 20))
    full = C['comment_text']; n = int(cl((t - st - 0.3) / 0.9) * len(full)); typed = full[:n]
    f = F('Bold.ttf', 66); d.text((152, 30), typed if typed else 'कमेंट लिखें...', font=f, fill=(70, 22, 0) if typed else (150, 130, 110))
    if typed and n < len(full) and int(t * 3) % 2 == 0:
        x = 152 + d.textlength(typed, font=f) + 8; d.rectangle((x, 48, x + 6, 125), fill=(70, 22, 0))
    d.ellipse((w - 92, 32, w + 0, 124), fill=(240, 150, 20)); d.polygon([(w - 62, 56), (w - 14, 78), (w - 62, 100), (w - 52, 78)], fill=(255, 255, 255))
    return im
# ---------------- per frame
def frame(fi):
    t = fi / FPS
    arr = BGB.copy()
    base = Image.fromarray(arr.astype(np.uint8)).convert('RGBA')
    # deity
    dl = deity_layer(t)
    base.paste(dl, (OX0, OY0), HOLE)
    # aura pulse around the hero faces + soft light from above
    arr = np.asarray(base.convert('RGB')).astype(np.float32)
    rk = 0.22 + 0.10 * math.sin(t * 0.9)
    if t > SEG['mantra'][0]: rk += 0.08
    arr += rays(t, 255 * rk * ease((t - DOOR_OPEN[0]) / 1.5))
    base = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    glow_k = ease((t - DOOR_OPEN[0]) / 1.0)
    paste_c(base, GLOW_DOOR, 540, 700, 1.0, 0.35 * glow_k * (0.8 + 0.2 * math.sin(t * 1.3)))
    # blessing sparkles
    bs, be = SEG['bless'][0] - 0.2, SEG['cta'][0] + 2.0
    if bs <= t < be:
        ka = ease((t - bs) / 0.6) * (1 - ease((t - (be - 0.8)) / 0.8))
        for s in SPARK:
            tw_ = 0.5 + 0.5 * math.sin(s['ph'] + t * s['f'] * 2)
            y = (s['y'] + s['v'] * (t - bs)) % 1300 + 330
            paste_c(base, GLOW_SM, s['x'], y, 0.35 * s['r'] + 0.25 * tw_, ka * tw_)
    for d_ in DUST:
        y = (d_['y'] - d_['v'] * t) % H; x = d_['x'] + 18 * math.sin(t * 0.5 + d_['ph'])
        paste_c(base, GLOW_SM, x, y, d_['r'], 0.35 + 0.3 * math.sin(t * 2 + d_['ph']))
    # doors
    p = 1.0
    if t < DOOR_OPEN[1]: p = ease((t - DOOR_OPEN[0]) / (DOOR_OPEN[1] - DOOR_OPEN[0]))
    if t >= DOOR_CLOSE[0]: p = 1 - ease((t - DOOR_CLOSE[0]) / (DOOR_CLOSE[1] - DOOR_CLOSE[0]))
    if p < 0.999:
        dlay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ang = p * math.radians(84); wv = max(2, int(440 * math.cos(ang))); shade = 1 - 0.55 * p
        for half, hinge, side in ((DL, 100, -1), (DR, 980, 1)):
            im = half.resize((wv, int(H * (1 + 0.06 * math.sin(ang)))), Image.BILINEAR)
            if shade < 1:
                rgb = ImageEnhance.Brightness(im).enhance(shade); rgb.putalpha(im.getchannel('A')); im = rgb
            x = hinge if side < 0 else hinge - wv
            dlay.alpha_composite(im, (x, int(-(im.height - H) / 2)))
        if True:
            da = dlay.getchannel('A'); dlay.putalpha(Image.fromarray(np.minimum(np.asarray(da), np.asarray(HOLE_FULL))))
            base.alpha_composite(dlay)
        # light leaking through the gap before opening
        if t < DOOR_OPEN[1]:
            lk = 0.35 + 0.65 * ease((t - (DOOR_OPEN[0] - 1.5)) / 1.5)
            lk = lk * (1 - ease((t - DOOR_OPEN[0] - 0.6) / 0.8))
            gap = Image.new('RGBA', (60, 1200), (0, 0, 0, 0)); gd = np.zeros((1200, 60, 4), np.uint8)
            gx = np.abs(np.arange(60) - 30) / 30.0; gd[..., :3] = (255, 236, 180); gd[..., 3] = (np.clip(1 - gx, 0, 1) ** 2 * 255 * lk)[None, :]
            gd[..., 3] = (gd[..., 3] * np.clip(np.sin(np.linspace(0, np.pi, 1200)), 0, 1)[:, None] ** 0.5).astype(np.uint8)
            base.alpha_composite(Image.fromarray(gd, 'RGBA'), (510, 400))
            paste_c(base, GLOW_DOOR, 540, 1000, 0.8 + 0.5 * p, (0.25 + 0.5 * p) * lk)
    # temple frame (3D render)
    base.alpha_composite(FRAME)
    # bells
    for j, (bx, by) in enumerate(BELL_POS):
        sw = 0.0
        for bt in BELLS:
            if 0 <= t - bt < 6: sw += 14 * math.exp(-(t - bt) * 0.9) * math.sin(2 * math.pi * 0.9 * (t - bt) + j * 0.6)
        sw += 1.5 * math.sin(t * 1.1 + j)
        pad = Image.new('RGBA', (BELL.width, BELL.height * 2), (0, 0, 0, 0)); pad.paste(BELL, (0, BELL.height))
        r = pad.rotate(sw, resample=Image.BICUBIC, center=(BELL.width / 2, BELL.height))
        base.alpha_composite(r, (int(bx - BELL.width / 2), int(by - BELL.height)))
    # diya flames
    for j, (wx, wy) in enumerate(WICKS):
        fl = 1 + 0.08 * math.sin(t * 13 + j) + 0.05 * math.sin(t * 23 + 2 * j)
        sway = 3 * math.sin(t * 5 + j)
        paste_c(base, GLOW_FL, wx, wy - 30, 1.0 + 0.06 * math.sin(t * 9 + j), 0.75)
        fim = FLAME.resize((FLAME.width, int(FLAME.height * fl))).rotate(sway, resample=Image.BICUBIC, expand=True)
        base.alpha_composite(fim, (int(wx - fim.width / 2), int(wy - fim.height + 4)))
    # petals
    for pt in PETALS:
        dt = t - pt['t0']
        if dt < 0 or dt > 7: continue
        y = pt['y0'] + pt['v'] * dt
        if y > H + 40: continue
        x = pt['x'] + pt['sw'] * math.sin(dt * 2 + pt['ph'])
        im = pt['spr'].rotate(pt['rot'] + pt['vr'] * dt, expand=True, resample=Image.BICUBIC)
        paste_c(base, im, x, y, pt['s'] * (0.75 + 0.25 * abs(math.sin(dt * 3 + pt['ph']))))
    # ---------------- text
    if t < DOOR_OPEN[0] + 0.6:
        a = 1 - ease((t - DOOR_OPEN[0]) / 0.6)
        paste_c(base, chip(C['chip'], 46), 540, 470, 1.0, a)
        im, _, _ = text_img(C['hook_top'], 'Black.ttf', 132, gold=True, stroke=9)
        paste_c(base, im, 540, 640, lerp(1.15, 1.0, back(t / 0.35)), a)
        if t > N1[RUKIYE][1] - 0.1:
            im2, _, _ = text_img('रुकिए...', 'Bold.ttf', 96, fill=(255, 255, 255), stroke=7)
            paste_c(base, im2, 540, 830, lerp(0.7, 1.0, back((t - N1[RUKIYE][1]) / 0.25)), a)
    if not draw_mantra(base, t):
        if DOOR_OPEN[0] < t < DOOR_CLOSE[0] - 0.2: draw_caption(base, t)
    # comment + share asks
    cs = SEG['cta'][0]; ce = SEG['end'][0] + 0.2
    if cs <= t < ce:
        a = ease((t - cs) / 0.4) * (1 - ease((t - (ce - 0.4)) / 0.4))
        cb = comment_box(t, cs); paste_c(base, cb, 540, lerp(1300, 1220, back((t - cs) / 0.45)), 1.0, a)
        hp = t - (cs + 1.4)
        if hp > 0: paste_c(base, HEART, 900, 1120 - 80 * cl(hp / 1.2), lerp(0.4, 1.0, back(hp / 0.3)), a * (1 - ease((hp - 1.0) / 0.4)))
        ss = next((w[1] for w in N4 if w[0].startswith('परिवार')), N4[-3][1]) - 0.4
        if t > ss:
            sh = chip('अपनों को भेजें', 50); ic = SHARE.resize((64, 64))
            box = Image.new('RGBA', (sh.width + 70, sh.height), (0, 0, 0, 0)); box.alpha_composite(sh, (70, 0))
            g = Image.new('RGBA', (sh.height, sh.height), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((8, 8, sh.height - 8, sh.height - 8), fill=(240, 150, 20))
            g.alpha_composite(ic, ((sh.height - 64) // 2, (sh.height - 64) // 2)); box.alpha_composite(g, (0, 0))
            paste_c(base, box, 540, 1060, lerp(0.6, 1.0, back((t - ss) / 0.3)), a * ease((t - ss) / 0.2))
    # end card: channel name + follow button while n5 is spoken
    es = SEG['end'][0] + 0.3; ee = DUR - 2.5
    if es <= t < ee:
        a = ease((t - es) / 0.4) * (1 - ease((t - (ee - 0.4)) / 0.4))
        paste_c(base, GLOW_DOOR, 540, 1150, 0.75, 0.45 * a)
        for word, wy, wi in (('Simply', 1020, 9), ('Devotional', 1130, 10), ('India', 1236, 11)):
            st = N5[wi][1] - 0.15 if len(N5) > wi else es
            if t >= st:
                im, _, _ = text_img(word, 'Display.ttf', 108 if word != 'India' else 100, gold=True, stroke=8)
                paste_c(base, im, 540, wy, lerp(1.3, 1.0, back((t - st) / 0.35)), a)
        ft = (N5[13][1] if len(N5) > 13 else es + 3) - 0.15
        if t >= ft:
            k = (t - ft) / 0.35; press = 0.5 < t - ft < 0.75
            btn = chip('फ़ॉलो करें', 60, (255, 90, 70)); paste_c(base, btn, 540, CAP_Y, lerp(0.6, 1.0, back(k)) * (0.93 if press else 1.0), a)
    # channel plaque at the top
    pa = ease((t - 0.3) / 0.5) * (1 - ease((t - (SEG['end'][0])) / 0.4))
    if pa > 0.01: paste_c(base, PLAQUE, 540, 250, 1.0, pa)
    if t >= DUR - 2.4:
        a = ease((t - (DUR - 2.4)) / 0.4) * (1 - ease((t - (DUR - 0.5)) / 0.45))
        gsz = 150
        while gsz > 90 and F('Black.ttf', gsz).getbbox(C['greeting'], stroke_width=9)[2] > 940: gsz -= 6
        im, _, _ = text_img(C['greeting'], 'Black.ttf', gsz, gold=True, stroke=9)
        paste_c(base, GLOW_DOOR, 540, 1180, 0.7, 0.5 * a); paste_c(base, im, 540, 1180, lerp(1.25, 1.0, back((t - (DUR - 2.4)) / 0.4)), a)
    out = np.asarray(base.convert('RGB')).astype(np.float32) * VIG
    fl = 0.0
    for bt in BELLS[1:]:
        if 0 <= t - bt < 0.3: fl = max(fl, 0.12 * (1 - (t - bt) / 0.3))
    if DOOR_OPEN[0] + 0.3 <= t < DOOR_OPEN[0] + 1.2: fl = max(fl, 0.22 * math.sin(math.pi * (t - DOOR_OPEN[0] - 0.3) / 0.9))
    if fl > 0: out = out + (np.array([255, 238, 200]) - out) * fl
    return np.clip(out, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        os.makedirs(os.path.join(RUN, 'stills'), exist_ok=True)
        ts = [float(x) for x in sys.argv[2:]] or [1.0, DOOR_OPEN[1] + 0.5, N2[0][1] + 1.0, REPS[0][0] + 2.0, REPS[1][0] + 2.0, REPS[2][0] + 2.0,
                                                  N3[2][1], SEG['cta'][0] + 2.5, SEG['end'][0] + 4.0, DUR - 1.5]
        ims = []
        for t_ in ts:
            im = Image.fromarray(frame(int(t_ * FPS))); im.save(os.path.join(RUN, 'stills', f's_{t_:05.1f}.jpg'), quality=86); ims.append(im)
        sheet = Image.new('RGB', (5 * 270, 2 * 480))
        for i, im in enumerate(ims[:10]): sheet.paste(im.resize((270, 480)), ((i % 5) * 270, (i // 5) * 480))
        sheet.save(os.path.join(RUN, 'stills', 'contact.jpg'), quality=85); print('stills', [round(x, 1) for x in ts])
    else:
        from multiprocessing import Pool
        out = sys.argv[2]; n = int(DUR * FPS)
        ff = subprocess.Popen([FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-i', os.path.join(RUN, 'out', 'mix_ln.wav'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4500k', '-bufsize', '9M', '-pix_fmt', 'yuv420p',
                               '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        with Pool(int(os.environ.get('NP', '4'))) as pool:
            for i, fr in enumerate(pool.imap(frame, range(n), chunksize=6)):
                ff.stdin.write(fr.tobytes())
                if i % 300 == 0: print(i, flush=True)
        ff.stdin.close(); ff.wait(); print('done')
