"""python3 render.py still [pos]  -> stills/*.jpg ;  python3 render.py full -> parts/*.mp4
Reads segs.json (from tts.py) and scenes.py (SCENES dict, LABEL, DUR override optional)."""
import sys, json, os, subprocess, math
from PIL import Image, ImageDraw
from engine import *
import scenes

mode = sys.argv[1]
info = json.load(open("segs.json")); DUR = info["duration"]; segs = info["segs"]
groups = build_words(segs)
SC = scenes.SCENES; LABEL = scenes.LABEL

sc = []
for s in segs:
    if sc and sc[-1]["scene"] == s["scene"]: continue
    sc.append({"scene": s["scene"], "start": max(0, s["start"] - 0.12)})
sc[0]["start"] = 0
for i, s in enumerate(sc):
    s["end"] = sc[i + 1]["start"] if i + 1 < len(sc) else DUR
    s["f0"] = round(s["start"] * FPS); s["f1"] = round(s["end"] * FPS)

def cover(img, spec, d):
    """Thumbnail frame: saffron banner, big hook, sub pill. Fully drawn at frame 0."""
    d.rectangle([0, 215, W, 365], fill=col(MAROON, 235))
    d.line([(0, 215), (W, 215)], fill=GOLD, width=5); d.line([(0, 365), (W, 365)], fill=GOLD, width=5)
    text(d, (W / 2, 290), spec["top"], F("serif", 74), CREAM, stroke=3)
    lines = spec["hook"].split("\n")
    y0 = 1250
    for i, l in enumerate(lines):
        fs = 118 if len(l) <= 13 else 96
        text(d, (W / 2, y0 + i * 132), l, F("serif", fs), GOLD if i == len(lines) - 1 else WHITE, stroke=9)
    if spec.get("sub"):
        pill(d, W / 2, y0 + len(lines) * 132 + 20, spec["sub"], F("bold", 50), WHITE, col(DEEP, 240), outline=GOLD)

def chip(d, s, lt, y=330):
    q = eback(prog(lt, .05, .45))
    if q <= 0: return
    f = F("bold", int(50 * (0.7 + .3 * q)))
    pill(d, W / 2, y, s, f, INK, col(GOLD, 245), outline=(120, 50, 0))

def endcard(img, spec, lt, d):
    q = eo(prog(lt, 0, .6))
    k_ = 0.72 if LAND else 1.0; oy = H * (0.30 if LAND else 0.396)
    r = (170 + 10 * math.sin(lt * 3)) * k_
    for k in range(6, 0, -1):
        d.ellipse([W / 2 - r - k * 14, oy - r - k * 14, W / 2 + r + k * 14, oy + r + k * 14], fill=(255, 150, 30, int(14 * q)))
    text(d, (W / 2, oy), "ॐ", F("serif", 260 * k_), col(GOLD, 255 * q), stroke=6)
    text(d, (W / 2, oy + 250 * k_), spec["big"], F("serif", 104 * k_), col(WHITE, 255 * q), stroke=8)
    q2 = eo(prog(lt, .6, 1.1))
    if spec.get("sub"):
        pill(d, W / 2, oy + 390 * k_, spec["sub"], F("bold", 46 * k_), col(WHITE, 255 * q2), col(DEEP, 230 * q2), outline=col(GOLD, 255 * q2))

def frame(t, s):
    spec = SC[s["scene"]]; lt = t - s["start"]; dur = s["end"] - s["start"]
    p = clamp(lt / max(dur, .01))
    if spec.get("kind") == "cover2":
        # scroll-stopping first frame (see cover2.py): tight deity face + glow + big hook. Static, so frame 0 = thumbnail.
        import cover2
        return cover2.make(kenburns(spec["img"], 0.0, spec["kb"]), spec)
    img = kenburns(spec["img"], p, spec["kb"])
    if spec.get("dim"): img = Image.blend(img, Image.new("RGB", (W, H), (20, 6, 0)), spec["dim"])
    img = atmosphere(img, t, petals=spec.get("petals", True))
    d = ImageDraw.Draw(img, "RGBA")
    kind = spec.get("kind", "img")
    if kind == "cover": cover(img, spec, d)
    elif kind == "end": endcard(img, spec, lt, d)
    if spec.get("chip"): chip(d, spec["chip"], lt, spec.get("chip_y", 330))
    if kind not in ("cover", "end"): captions(img, groups, t)
    header(img, t, DUR, LABEL)
    if s is not sc[0]: img = flash(img, lt)
    return img

if mode == "still":
    os.makedirs("stills", exist_ok=True)
    pos = float(sys.argv[2]) if len(sys.argv) > 2 else .7
    for s in sc:
        t = s["start"] + (s["end"] - s["start"]) * pos if s is not sc[0] or pos > 0 else 0
        frame(t, s).save(f"stills/{s['f0']:05d}_{s['scene']}.jpg", quality=85)
    print("ok", len(sc))
else:
    os.makedirs("parts", exist_ok=True); lst = []
    for i, s in enumerate(sc):
        out = f"parts/{i:02d}.mp4"; lst.append(os.path.basename(out))
        if os.path.exists(out): continue
        if os.environ.get("SHARD"):
            a_, n_ = map(int, os.environ["SHARD"].split("/"))
            if i % n_ != a_: continue
        tmp = out.replace(".mp4", ".tmp.mp4")
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                               "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for f in range(s["f0"], s["f1"]): pr.stdin.write(frame(f / FPS, s).tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.rename(tmp, out)
        print(s["scene"], flush=True)
    open("parts/list.txt", "w").write("".join(f"file '{x}'\n" for x in lst))
    print("done")
