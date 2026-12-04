import sys, json, os, subprocess
from PIL import ImageDraw
from engine import *
import scenes

name = sys.argv[1]  # v1 / v2
mode = sys.argv[2]  # still / full
info = json.load(open(f"{name}_segs.json"))
SC = scenes.V1S if name == "v1" else scenes.V2S
SERIES = getattr(scenes, "SERIES", "THE SINGULARITY")
TWO = os.path.exists("v2_segs.json")
LABEL = "     " + SERIES + (("  \u00b7  PART " + ("1" if name == "v1" else "2")) if TWO else "")
DUR = info["duration"]; segs = info["segs"]
groups = build_words(segs)

sc = []
for s in segs:
    if sc and sc[-1]["scene"] == s["scene"]:
        sc[-1]["subs"].append(s["start"]); continue
    sc.append({"scene": s["scene"], "start": max(0, s["start"] - 0.12), "subs": [s["start"]]})
sc[0]["start"] = 0
for i, s in enumerate(sc):
    s["end"] = sc[i + 1]["start"] if i + 1 < len(sc) else DUR
    s["f0"] = round(s["start"] * FPS); s["f1"] = round(s["end"] * FPS)
    s["subs"] = [x - s["start"] for x in s["subs"]]

def frame(t, s):
    lt = t - s["start"]; dur = s["end"] - s["start"]
    fx = new_layer(); d = ImageDraw.Draw(fx)
    o = SC[s["scene"]](d, fx, lt, dur, s["subs"]) or {}
    base = background(t, o.get("warp", 1.0), o.get("tint"))
    base = composite(base, fx, o.get("shake", (0, 0)))
    base = finish(base)
    if not o.get("nocap"): draw_captions(base, groups, t)
    header(base, t, LABEL, DUR)
    base = transition(base, lt)
    return base

if mode == "still":
    os.makedirs("stills", exist_ok=True)
    for s in sc:
        dur = s["end"] - s["start"]
        t = s["start"] + dur * float(sys.argv[3] if len(sys.argv) > 3 else .7)
        frame(t, s).save(f"stills/{name}_{s['f0']:04d}_{s['scene']}.jpg", quality=85)
    print("ok", len(sc))
else:
    os.makedirs(f"parts_{name}", exist_ok=True)
    lst = []
    k, N = map(int, os.environ.get("SHARD", "0/1").split("/"))
    for i, s in enumerate(sc):
        out = f"parts_{name}/{i:02d}.mp4"; lst.append(out)
        if os.path.exists(out) or i % N != k: continue
        tmp = out.replace(".mp4", ".tmp.mp4")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", os.environ.get("CRF", "18"), "-preset", "veryfast",
                              "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for f in range(s["f0"], s["f1"]):
            p.stdin.write(frame(f / FPS, s).tobytes())
        p.stdin.close()
        if p.wait() == 0: os.rename(tmp, out)
        print(name, s["scene"], flush=True)
    open(f"parts_{name}/list.txt", "w").write("".join(f"file '{os.path.basename(x)}'\n" for x in lst))
    print("done", name)
