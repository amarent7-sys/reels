import os, sys, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); os.makedirs(OUT, exist_ok=True)
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "Black.ttf")
def save(im, name, **kw): finish(im, **kw).save(f"{OUT}/{name}.jpg", quality=92); print(name)

def ujjain():
    im = sky([(0, "#2b3a6b"), (.35, "#c46a6a"), (.55, "#ffb06a"), (.7, "#ffd9a0"), (1, "#ffe9c4")])
    im = sun(im, 1500, 760, 80)
    far = layer(); hills(far, 3, 800, 60, hexc("#8a5a62") + (255,)); im = comp(im, far, 3)
    city = layer(); d = ImageDraw.Draw(city)
    rnd = random.Random(9)
    for x in range(40, W, 90): dome_house(d, x + rnd.randint(-15, 15), 900, rnd.randint(70, 110), rnd.randint(70, 150), "#5a3340", lit=False)
    temple(d, 560, 900, 220, 560, "#4a2a38"); temple(d, 1100, 900, 170, 430, "#4a2a38"); temple(d, 1900, 900, 200, 500, "#4a2a38")
    im = comp(im, city, 1.2)
    ground = layer(); rect_ground(ground, 900, hexc("#2b1a28") + (255,)); im = comp(im, ground)
    river = layer(); d = ImageDraw.Draw(river)
    for i in range(46):
        y = 920 + i * 9; d.line([(0, y), (W, y)], fill=(255, 200 - i * 2, 130 - i * 2, 90 - i))
    d.polygon([(1400, 920), (1600, 920), (1750, 1350), (1150, 1350)], fill=(255, 190, 110, 60)); im = comp(im, river, 2)
    fg = layer(); d = ImageDraw.Draw(fg)
    person(d, 700, 1230, 330, "#1b1020", head="turban", cloth2="#7a3b2a"); person(d, 860, 1250, 340, "#1b1020", head="tilak")
    im = comp(im, fg); save(im, "ujjain")

def farewell():
    im = sky([(0, "#3a3f78"), (.4, "#e4806a"), (.7, "#ffc680"), (1, "#ffe3a8")])
    im = sun(im, 1200, 640, 90)
    t = layer(); d = ImageDraw.Draw(t); shikhara(d, 1200, 880, 330, 560, "#7a4452"); im = comp(im, t, 4)
    g = layer(); rect_ground(g, 900, hexc("#2a1a22") + (255,)); im = comp(im, g)
    d = ImageDraw.Draw(im)
    fg = layer(); d = ImageDraw.Draw(fg)
    person(d, 1050, 1180, 470, "#f2e6cf", head="tilak", arms="down")        # guru (light robe)
    d.polygon([(1030, 770), (1070, 770), (1060, 700), (1040, 700)], fill=(240, 240, 235, 255))
    person(d, 1500, 1190, 460, "#241222", head="turban", cloth2="#8a3a2a"); person(d, 1680, 1210, 440, "#2c1a28", head="tilak")
    person(d, 700, 1200, 420, "#1a1220", head="tilak", arms="namaste"); person(d, 560, 1210, 410, "#7a2a2a", head="bare")
    person(d, 1280, 1230, 360, "#1b1020", head="turban", cloth2="#3a6a8a", arms="namaste")
    im = comp(im, fg); save(im, "farewell")

def road():
    im = sky([(0, "#41407a"), (.4, "#d8756a"), (.65, "#ffb87a"), (1, "#ffe0a0")])
    im = sun(im, 1900, 800, 70)
    for i, (y, c) in enumerate([(820, "#8a5468"), (900, "#63384c"), (980, "#3f2438")]):
        l = layer(); hills(l, 11 + i, y, 50 + i * 15, hexc(c) + (255,)); im = comp(im, l, 2 - i * .5)
    g = layer(); d = ImageDraw.Draw(g)
    d.polygon([(0, 1000), (W, 960), (W, H), (0, H)], fill=hexc("#2a1a24") + (255,))
    d.polygon([(900, 990), (1060, 985), (1500, H), (400, H)], fill=hexc("#7a5238") + (255,)); im = comp(im, g)
    t = layer(); d = ImageDraw.Draw(t)
    for x in (260, 2100): 
        d.polygon([(x - 18, 1010), (x + 18, 1010), (x + 10, 760), (x - 10, 760)], fill=hexc("#1a0f14") + (255,))
        for dx, dy, r in [(0, -80, 150), (-110, -20, 110), (110, -30, 120)]: d.ellipse([x + dx - r, 760 + dy - r * .7, x + dx + r, 760 + dy + r * .7], fill=hexc("#1a1318") + (255,))
    im = comp(im, t)
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 1030, 1140, 190, "#150d12", head="turban", cloth2="#7a3b2a"); person(d, 1110, 1148, 195, "#150d12", head="tilak")
    d.line([(1003, 1000), (1003, 1090)], fill=(30, 20, 20, 255), width=5)
    im = comp(im, f); save(im, "road")

def kashi():
    im = sky([(0, "#2d3b78"), (.35, "#e8946a"), (.6, "#ffd28a"), (1, "#ffeab8")])
    im = sun(im, 1200, 700, 85)
    c = layer(); d = ImageDraw.Draw(c)
    for x, w, h in [(200, 160, 380), (480, 220, 520), (820, 180, 430), (1540, 200, 470), (1860, 230, 560), (2200, 170, 400)]: temple(d, x, 900, w, h, "#4d2d3c")
    im = comp(im, c, 1.5)
    ghat = layer(); d = ImageDraw.Draw(ghat)
    for i in range(9): d.rectangle([0, 900 + i * 22, W, 920 + i * 22], fill=hexc(["#3a2230", "#47293a"][i % 2]) + (255,))
    im = comp(im, ghat)
    r = layer(); d = ImageDraw.Draw(r); d.rectangle([0, 1100, W, H], fill=(60, 50, 90, 255))
    for i in range(40): y = 1110 + i * 6; d.line([(0, y), (W, y)], fill=(255, 200, 130, max(0, 130 - i * 3)), width=2)
    im = comp(im, r, 1.5)
    f = layer(); d = ImageDraw.Draw(f)
    for x in range(180, 2300, 260): 
        x2 = x + random.Random(x).randint(-30, 30); d.ellipse([x2 - 12, 1180, x2 + 12, 1196], fill=(255, 160, 50, 255))
    person(d, 800, 1100, 280, "#17101a", head="turban", cloth2="#7a3b2a", sit=False); person(d, 900, 1105, 285, "#17101a", head="tilak")
    person(d, 1600, 1060, 260, "#f1e4cc", head="tilak"); person(d, 1480, 1070, 250, "#e0b050", head="bare")
    im = comp(im, f); save(im, "kashi")

def study():
    im = sky([(0, "#1a0f1e"), (1, "#3a1f1a")])
    d = ImageDraw.Draw(im); 
    for x in (300, 2100): pillar(d, x, 150, 1250, 120, "#2a1a18", "#a07a2a")
    d.rectangle([0, 1180, W, H], fill=(60, 36, 22, 255))
    im = diya(im, 800, 1010, 1.8, 255); im = diya(im, 1600, 1010, 1.8, 255)
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 800, 1150, 520, "#e8d4b0", head="tilak", sit=True); person(d, 1600, 1150, 520, "#d9b878", head="turban", cloth2="#7a3b2a", sit=True)
    for x in (800, 1600): d.rectangle([x - 190, 1040, x + 190, 1070], fill=(150, 100, 50, 255)); d.rectangle([x - 150, 1010, x + 150, 1040], fill=(235, 220, 170, 255))
    im = comp(im, f); im = diya(im, 800, 1010, 1.8, 120); save(im, "study")

def forest_rest():
    im = sky([(0, "#05081a"), (.6, "#0f1d33"), (1, "#162b2a")]); stars(im, 220)
    im = moon(im, 1900, 260, 90)
    for i, (y, c, b) in enumerate([(800, "#0c1a24", 3), (900, "#08130f", 1.5)]):
        l = layer(); hills(l, 21 + i, y, 70, hexc(c) + (255,)); im = comp(im, l, b)
    t = layer(); banyan(t, 1000, 1120, 1.5); im = comp(im, t)
    g = layer(); rect_ground(g, 1120, hexc("#050c08") + (255,)); im = comp(im, g)
    im = diya(im, 1550, 1190, 1.3, 140)
    f = layer(); d = ImageDraw.Draw(f); person(d, 1500, 1260, 290, "#1d1626", head="turban", cloth2="#7a3b2a", sit=True); lying(d, 800, 1250, 360, "#3a3350"); im = comp(im, f)
    save(im, "forest_rest")

def murder():
    im = sky([(0, "#14040a"), (.5, "#3a0f14"), (1, "#1a0508")]); stars(im, 120)
    im = moon(im, 1200, 330, 130, "#ffb48a", "#ff5a3a")
    t = layer(); banyan(t, 1250, 1160, 1.7, "#050203"); im = comp(im, t)
    g = layer(); rect_ground(g, 1160, hexc("#060203") + (255,)); im = comp(im, g)
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 700, 1260, 520, "#0b0507", head="turban", cloth2="#2a1010", arms="sword", facing=1)
    lying(d, 1250, 1270, 520, "#1e0f12"); 
    im = comp(im, f)
    d = ImageDraw.Draw(im); 
    for x in (1420, 1520, 1650): vulture(d, x, 560 + (x % 50), .9, "#030102", -1)
    save(im, "murder")

def letter():
    im = sky([(0, "#120a0a"), (1, "#2a1308")])
    im = glow(im, 1200, 700, 900, "#ff9a30", 170, 1.8)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([420, 420, 1980, 980], radius=40, fill=(222, 190, 120, 255), outline=(120, 80, 30, 255), width=10)
    for y in (470, 930): d.line([(480, y), (1920, y)], fill=(170, 130, 70, 255), width=5)
    f = ImageFont.truetype(FONT, 230)
    d.text((1200, 700), "अ  प्र  सी  ख", font=f, fill=(70, 22, 8, 255), anchor="mm")
    im = diya(im, 300, 1150, 1.6, 255); im = diya(im, 2100, 1150, 1.6, 255)
    save(im, "letter", vig=.55)

def home():
    im = sky([(0, "#2b2a5e"), (.4, "#b8607a"), (.7, "#f09a6a"), (1, "#ffd08a")])
    c = layer(); d = ImageDraw.Draw(c)
    temple(d, 300, 900, 200, 480, "#3a2030")
    for x in range(520, 2400, 130): dome_house(d, x, 920, 100, random.Random(x).randint(80, 170), "#3a2030", "#ffcf6b")
    im = comp(im, c, 1.2)
    g = layer(); rect_ground(g, 920, hexc("#24141e") + (255,)); im = comp(im, g)
    h = layer(); d = ImageDraw.Draw(h); dome_house(d, 1700, 1080, 420, 420, "#4a2a34", "#ffb84a"); d.polygon([(1470, 660), (1930, 660), (1990, 560), (1410, 560)], fill=hexc("#2a1620") + (255,))
    d.rectangle([1650, 880, 1750, 1080], fill=(255, 190, 90, 255)); im = comp(im, h)
    im = diya(im, 1560, 1100, 1.0, 200)
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 1500, 1260, 420, "#1a0f18", head="turban", cloth2="#7a3b2a", arms="namaste"); person(d, 1840, 1250, 400, "#f0e4cc", head="tilak"); person(d, 1960, 1250, 380, "#b0306a", head="bare")
    person(d, 600, 1250, 400, "#1b1020", head="turban", cloth2="#7a3b2a", arms="up", facing=1)
    im = comp(im, f); save(im, "home")

def durbar(angry=False, name="durbar", dawn=False):
    top, mid = ("#2a0c0c", "#5a1810") if angry else ("#1a1230", "#3a2418")
    if dawn: top, mid = "#3a2848", "#7a4a40"
    im = sky([(0, top), (1, mid)])
    d = ImageDraw.Draw(im)
    for x in range(200, W, 400): pillar(d, x, 120, 1000, 100, "#6a4426" if not angry else "#5a2418", "#d9a93a")
    for x0 in range(200, W - 400, 400): arch(d, x0, x0 + 400, 120, "#d9a93a", 18)
    d.rectangle([0, 1000, W, H], fill=(86, 40, 28, 255)); 
    for i in range(0, W, 120): d.line([(i, 1000), (i - 200 + (i - 1200) // 2, H)], fill=(120, 60, 40, 255), width=3)
    d.rectangle([700, 1010, 1700, 1050], fill=(150, 20, 30, 255))     # carpet
    d.rectangle([1000, 560, 1400, 1010], fill=(215, 160, 50, 255)); d.rectangle([1030, 590, 1370, 700], fill=(150, 20, 30, 255))   # throne
    d.ellipse([1070, 460, 1330, 640], outline=(235, 190, 70, 255), width=14)
    for x in (540, 1860):
        im = diya(im, x, 760, 1.2, 190); d = ImageDraw.Draw(im)
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 1200, 1000, 400, "#c01a2a", head="crown", cloth2="#f0c040", arms=("up" if angry else "down"))
    cols = ["#e8d0a0", "#4a6a9a", "#3a8a6a", "#9a5a8a", "#c08a3a", "#d0d0d0", "#7a5a3a", "#a04030", "#5a7a2a"]
    for i in range(9):
        side = -1 if i < 5 else 1; k = i if i < 5 else i - 5
        x = 1200 + side * (360 + (k if side < 0 else k) * 150); y = 1085 + (k % 2) * 30
        person(d, x, y, 270, cols[i], head=("turban" if i % 2 else "tilak"), cloth2="#c9a227", sit=True, arms=("namaste" if i % 3 == 0 else "down"))
    person(d, 760, 1290, 300, "#d8d0c0", head="tilak", arms="namaste")   # the old father
    im = comp(im, f)
    if dawn:
        d = ImageDraw.Draw(im)
    save(im, name, tint=((1.1, .85, .8) if angry else None))

def flee():
    im = sky([(0, "#06091d"), (.7, "#14243a"), (1, "#1a2a28")]); stars(im, 200)
    im = moon(im, 600, 280, 85)
    for i, (y, c, b) in enumerate([(780, "#0d1a28", 3), (880, "#08130f", 1.5)]):
        l = layer(); hills(l, 31 + i, y, 70, hexc(c) + (255,)); im = comp(im, l, b)
    t = layer(); 
    for x, s in [(300, .8), (1900, .9), (2250, .7), (1500, .6)]: banyan(t, x, 1060, s, "#05100a", roots=False, seed=x)
    im = comp(im, t, 1.5)
    g = layer(); d = ImageDraw.Draw(g); d.polygon([(0, 1100), (W, 1080), (W, H), (0, H)], fill=hexc("#07100a") + (255,))
    d.polygon([(1100, 1085), (1260, 1082), (1750, H), (700, H)], fill=hexc("#2a2018") + (255,)); im = comp(im, g)
    f = layer(); d = ImageDraw.Draw(f)
    for i, (x, y, h) in enumerate([(900, 1180, 230), (1080, 1210, 260), (1280, 1190, 240), (1500, 1250, 300), (700, 1250, 310)]):
        person(d, x, y, h, ["#d8c8a0", "#5a7aa0", "#a04a40", "#7a9a5a", "#c0a050"][i], head=("turban" if i % 2 else "tilak"), cloth2="#a07a2a")
    im = comp(im, f); save(im, "flee")

def drytree():
    im = sky([(0, "#04061a"), (.6, "#12203a"), (1, "#1a2a2e")]); stars(im, 260)
    im = moon(im, 1750, 330, 150, "#fff0c4", "#ffd98a")
    for i, (y, c, b) in enumerate([(900, "#0a1624", 3), (990, "#07110f", 1.5)]):
        l = layer(); hills(l, 41 + i, y, 60, hexc(c) + (255,)); im = comp(im, l, b)
    t = layer(); dry_tree(t, 1050, 1160, 1.55); im = comp(im, t)
    g = layer(); rect_ground(g, 1160, hexc("#040a06") + (255,)); im = comp(im, g)
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 760, 1270, 300, "#14101a", head="tilak", sit=True)
    im = comp(im, f); d = ImageDraw.Draw(im)
    vulture(d, 1180, 480, 1.2, "#080605", 1); vulture(d, 1450, 520, 1.1, "#0a0807", -1)
    save(im, "drytree")

def vultures():
    im = sky([(0, "#0a0e2a"), (.7, "#2a2a4a"), (1, "#3a3040")]); stars(im, 150)
    im = moon(im, 1200, 560, 360, "#fff2cc", "#ffe0a0")
    t = layer(); d = ImageDraw.Draw(t); d.line([(0, 1010), (W, 960)], fill=hexc("#050304") + (255,), width=60)
    im = comp(im, t); d = ImageDraw.Draw(im)
    vulture(d, 900, 520, 3.4, "#050304", 1); vulture(d, 1620, 560, 3.0, "#070405", -1)
    save(im, "vultures")

def run():
    im = sky([(0, "#080b22"), (.6, "#1e2c4a"), (1, "#3a3a4a")]); stars(im, 150)
    im = moon(im, 1900, 260, 70)
    for i, (y, c, b) in enumerate([(820, "#0f1c2c", 3), (920, "#0a1510", 1.5)]):
        l = layer(); hills(l, 51 + i, y, 70, hexc(c) + (255,)); im = comp(im, l, b)
    g = layer(); d = ImageDraw.Draw(g); d.polygon([(0, 1060), (W, 1000), (W, H), (0, H)], fill=hexc("#08100a") + (255,))
    d.polygon([(0, 1250), (W, 1120), (W, 1220), (0, H)], fill=hexc("#3a2a1c") + (255,)); im = comp(im, g)
    sh = layer(); d = ImageDraw.Draw(sh)
    for x in range(100, W, 330): d.rectangle([x, 560, x + 34, 1050], fill=hexc("#050b07") + (255,))
    im = comp(im, sh, 2)
    # streak: Kalidasa running left-to-right, motion trail
    f = layer(); d = ImageDraw.Draw(f)
    for k in range(6, 0, -1): person(d, 1200 - k * 70, 1180 - k * 3, 360, "#3a3a5a", head="tilak", arms="up")
    im = comp(im, f, 7); f = layer(); d = ImageDraw.Draw(f)
    person(d, 1200, 1180, 360, "#d8c8a8", head="tilak", arms="up"); im = comp(im, f)
    save(im, "run")

def justice():
    im = sky([(0, "#2a1a10"), (.5, "#a86a28"), (1, "#ffc870")])
    d = ImageDraw.Draw(im)
    for x in range(200, W, 400): pillar(d, x, 120, 1000, 100, "#7a4a24", "#f0c050")
    for x0 in range(200, W - 400, 400): arch(d, x0, x0 + 400, 120, "#f0c050", 18)
    im = glow(im, 1200, 600, 1100, "#ffe9a0", 190, 1.6); d = ImageDraw.Draw(im)
    d.rectangle([0, 1000, W, H], fill=(110, 60, 30, 255)); d.rectangle([700, 1010, 1700, 1050], fill=(150, 20, 30, 255))
    d.rectangle([1000, 560, 1400, 1010], fill=(235, 180, 60, 255))
    f = layer(); d = ImageDraw.Draw(f)
    person(d, 1200, 1000, 400, "#c01a2a", head="crown", cloth2="#f0c040", arms="up")
    person(d, 700, 1290, 360, "#e8d0a0", head="tilak", arms="namaste"); person(d, 560, 1280, 340, "#b0306a", head="bare", arms="namaste")
    person(d, 1700, 1290, 380, "#3a6a8a", head="tilak", arms="namaste")     # Kalidasa honoured
    person(d, 1950, 1280, 300, "#222222", head="turban", cloth2="#555555", arms="down")
    im = comp(im, f); im = diya(im, 1200, 1250, 1.8, 220); save(im, "justice")

def endcard():
    im = sky([(0, "#1a0c06"), (1, "#3a1a08")]); im = glow(im, 1200, 760, 900, "#ff9a30", 200, 1.6)
    d = ImageDraw.Draw(im)
    d.pieslice([880, 640, 1520, 1000], 0, 180, fill=(180, 90, 30, 255)); d.pieslice([880, 640, 1520, 1000], 0, 180, outline=(240, 180, 80, 255), width=10)
    d.ellipse([1130, 380, 1270, 660], fill=(255, 150, 40, 255)); d.ellipse([1165, 450, 1235, 650], fill=(255, 235, 150, 255))
    im = glow(im, 1200, 520, 500, "#ffcf70", 180, 2.0); save(im, "endcard")

if __name__ == "__main__":
    which = sys.argv[1:] or ["ujjain", "farewell", "road", "kashi", "study", "forest_rest", "murder", "letter", "home", "durbar", "durbar_angry", "flee", "drytree", "vultures", "run", "durbar_dawn", "justice", "endcard"]
    for w in which:
        if w == "durbar": durbar()
        elif w == "durbar_angry": durbar(True, "durbar_angry")
        elif w == "durbar_dawn": durbar(False, "durbar_dawn", dawn=True)
        else: globals()[w]()
