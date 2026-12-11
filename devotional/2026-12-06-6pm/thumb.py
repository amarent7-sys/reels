import os
os.environ["LANDSCAPE"] = "1"
from engine import *
from PIL import Image, ImageDraw, ImageOps
im = load("ramapanchayan.jpg")
bg = ImageOps.fit(im, (W, H), centering=(.5, .4)).filter(ImageFilter.GaussianBlur(18))
bg = ImageEnhance.Brightness(bg).enhance(.35)
fg = ImageOps.fit(im, (760, 1000), centering=(.5, .5)).resize((800, 1052))
bg.paste(fg, (W - 840, 40))
d = ImageDraw.Draw(bg, "RGBA")
d.rectangle([0, 70, 1120, 210], fill=col(MAROON, 240)); d.line([(0, 70), (1120, 70)], fill=GOLD, width=6); d.line([(0, 210), (1120, 210)], fill=GOLD, width=6)
text(d, (560, 140), "रविवार की पावन कथा", F("serif", 80), CREAM, stroke=3)
text(d, (560, 430), "शबरी के जूठे", F("serif", 150), WHITE, stroke=10)
text(d, (560, 610), "बेर!", F("serif", 170), GOLD, stroke=10)
pill(d, 560, 820, "  माता शबरी और श्रीराम  ", F("bold", 64), WHITE, col(DEEP, 240), outline=GOLD, ow=4)
bg.resize((1280, 720), Image.LANCZOS).save("thumb.jpg", quality=92)
