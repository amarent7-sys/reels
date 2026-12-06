"""Builds part-1.mp4 and part-2.mp4 for the video code in this folder.
Usage: python build.py <output_folder_name>"""
import os, sys, glob, shutil, zipfile, subprocess, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
REPO = HERE
while not os.path.isdir(os.path.join(REPO, ".git")) and os.path.dirname(REPO) != REPO:
    REPO = os.path.dirname(REPO)
OUT = os.path.join(REPO, "videos", sys.argv[1] if len(sys.argv) > 1 else os.path.basename(HERE))

ASSETS = {
    "kokoro.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx",
    "voices.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin",
    "fonts/Anton-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/anton/Anton-Regular.ttf",
    "inter.zip": "https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip",
}
os.makedirs("fonts", exist_ok=True)
for path, url in ASSETS.items():
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
with zipfile.ZipFile("inter.zip") as z:
    for n in z.namelist():
        if os.path.basename(n) in ("InterDisplay-Black.otf", "InterDisplay-Bold.otf", "InterDisplay-SemiBold.otf"):
            open(os.path.join("fonts", os.path.basename(n)), "wb").write(z.read(n))
mono = glob.glob("/usr/share/fonts/**/DejaVuSansMono-Bold.ttf", recursive=True)
shutil.copy(mono[0], "fonts/")
env = dict(os.environ, FONT_DIR=os.path.join(HERE, "fonts"))

def run(*cmds):
    ps = [subprocess.Popen(c, env=env) for c in cmds]
    for p in ps:
        if p.wait() != 0: sys.exit(f"failed: {p.args}")

run([sys.executable, "tts.py"])
PARTS = [v for v in ("1", "2") if os.path.exists(f"v{v}_segs.json")]
run(*[[sys.executable, "music.py", f"v{v}"] for v in PARTS])
run(*[[sys.executable, "render.py", f"v{v}", "full"] for v in PARTS])
os.makedirs(OUT, exist_ok=True)
MIX = ("[1:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,volume=1.6,asplit=2[vo][sc];"
       "[2:a]volume=0.32[mu];[mu][sc]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=300[duck];"
       "[vo][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
for v in PARTS:
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"parts_v{v}/list.txt", "-c", "copy", f"vid_v{v}.mp4"])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"vid_v{v}.mp4", "-i", f"v{v}_voice.wav", "-i", f"v{v}_music.wav",
         "-filter_complex", MIX, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-shortest", "-movflags", "+faststart", os.path.join(OUT, f"part-{v}.mp4")])
print("built", os.listdir(OUT))
