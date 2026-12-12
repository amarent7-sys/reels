from lib import *
from PIL import Image, ImageFilter, ImageDraw
def cover4(photo, hook, sub, caseno, date, top="सुप्रीम कोर्ट का बड़ा फ़ैसला", cy=0.3):
    ph = Image.open(photo).convert("RGB")
    # crop to 4:5 head area, fit 780x900
    from PIL import ImageOps
    ph = ImageOps.fit(ph, (800, 740), Image.LANCZOS, centering=(0.5, cy))
    mask = Image.new("L", ph.size, 255); md = ImageDraw.Draw(mask)
    for i in range(110):  # fade bottom + sides
        a = int(255 * i / 110)
        md.rectangle([0, ph.size[1] - 110 + i, ph.size[0], ph.size[1] - 110 + i], fill=255 - a)
    for i in range(60):
        a = int(255 * (1 - i / 60))
        md.line([(i, 0), (i, ph.size[1])], fill=min(255, int(255 * i / 60)))
        md.line([(ph.size[0] - 1 - i, 0), (ph.size[0] - 1 - i, ph.size[1])], fill=min(255, int(255 * i / 60)))
    ph = ph.convert("RGBA"); ph.putalpha(Image.composite(mask, Image.new("L", ph.size, 0), mask))
    def f(d, fx, lt, dur, subs):
        fx.alpha_composite(ph, (int(CX) - 460, 430))
        d.rectangle([0, 270, W, 430], fill=col(RED))
        text(d, (CX, 350), top, F("black", 78), col(WHITE), stroke=4, sfill=(60, 0, 10))
        gavel(d, 900, 700, 1.1)
        # case chip
        y0 = 1205
        cw = d.textlength(caseno, font=F("black", 50))
        d.rounded_rectangle([CX - cw / 2 - 40, y0 - 48, CX + cw / 2 + 40, y0 + 48], radius=22, fill=(8, 14, 34, 235), outline=col(GOLD), width=5)
        text(d, (CX, y0), caseno, F("black", 50), col(GOLD))
        text(d, (CX, y0 + 84), "फ़ैसला: " + date, F("bold", 46), col(WHITE), stroke=4, sfill=(5, 8, 20))
        lines = hook.split("\n")
        for i, l in enumerate(lines):
            fs = 116 if len(l) <= 14 else 94
            text(d, (CX, 1400 + i * 124), l, F("black", fs), col(GOLD if i == len(lines) - 1 else WHITE), stroke=8, sfill=(5, 8, 20))
        y = 1400 + len(lines) * 124 + 10
        pill(d, CX, y, "  " + sub + "  ", F("black", 52), col(WHITE), col(MAG))
        text(d, (CX, 1810), "सर्वोच्च न्यायालय के फ़ैसले · साधारण भाषा में", F("bold", 40), col(GOLD))
        return {"warp": 0.4, "nocap": True}
    return f
