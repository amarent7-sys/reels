"""Build a legal Short inside the Composio workbench and save it to main (no git login needed).
Use when the scheduled session cannot push: first commit scripts.py + scenes.py to legal/<folder>/ with the
Composio GitHub tools, then start this detached in the workbench:
  python3 workbench_build.py <source folder> <output mp4 path in repo> [weekly]
  e.g. python3 workbench_build.py legal/2027-01-02-11am videos/legal/2027-01-02-11am/part-1.mp4
It writes <work>/status.txt: RUNNING:<step>, DONE, or FAILED:<reason>. Result: <work>/out.mp4 and cover.jpg.
Then, in a workbench cell, commit both files with run_composio_tool (see tools/WORKBENCH.md)."""
import os, sys, subprocess, urllib.request, json, shutil, traceback
src, out = sys.argv[1], sys.argv[2]
weekly = len(sys.argv) > 3
W = "/home/user/legal_" + src.replace("/", "_"); os.makedirs(W + "/fonts", exist_ok=True); os.chdir(W)
RAW = "https://raw.githubusercontent.com/amarent7-sys/reels/main/"
REL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
def st(s): open("status.txt", "w").write(s); print(s, flush=True)
def get(u, p):
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        urllib.request.urlretrieve(u, p + ".tmp"); os.rename(p + ".tmp", p)
def run(c, env=None): subprocess.run(c, check=True, env=env)
try:
    st("RUNNING:setup")
    # the voice model peaks near 1.4 GB, the sandbox has 1 GB: add a swap file once
    if "/swapf" not in open("/proc/swaps").read():
        subprocess.run("(fallocate -l 2G /swapf || dd if=/dev/zero of=/swapf bs=1M count=2048) && chmod 600 /swapf && mkswap /swapf && swapon /swapf", shell=True)
    run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "kokoro-onnx", "soundfile", "imageio-ffmpeg", "pillow", "numpy"])
    import imageio_ffmpeg
    os.makedirs("bin", exist_ok=True)
    if not os.path.exists("bin/ffmpeg"): os.symlink(imageio_ffmpeg.get_ffmpeg_exe(), "bin/ffmpeg")
    env = dict(os.environ, PATH=W + "/bin:" + os.environ["PATH"], FONT_DIR=W + "/fonts")
    for f in ("cover4 engine intro kit lib mk music render tts").split(): get(RAW + f"legal/kit/{f}.py", f + ".py")
    if weekly: get(RAW + "legal/weekly-kit/wkit.py", "wkit.py")
    for f in "Display Black Bold Semi Caption Mono".split(): get(RAW + f"legal/kit/fonts-hi/{f}.ttf", f"fonts/{f}.ttf")
    for f in ("scripts.py", "scenes.py"): urllib.request.urlretrieve(RAW + src + "/" + f, f)
    get(REL + "kokoro-v1.0.int8.onnx", "kokoro.onnx"); get(REL + "voices-v1.0.bin", "voices.bin")
    # the workbench has about 1 GB RAM: no memory arena, one thread
    t = open("tts.py").read().replace('k = Kokoro("kokoro.onnx", "voices.bin")', """import onnxruntime as _o
_s = _o.SessionOptions(); _s.enable_cpu_mem_arena = False; _s.enable_mem_pattern = False; _s.intra_op_num_threads = 1; _s.inter_op_num_threads = 1
_s.graph_optimization_level = _o.GraphOptimizationLevel.ORT_ENABLE_BASIC
k = Kokoro.from_session(_o.InferenceSession("kokoro.onnx", _s, providers=["CPUExecutionProvider"]), "voices.bin")""")
    open("tts.py", "w").write(t)
    st("RUNNING:voice"); run([sys.executable, "tts.py"], env)
    d = json.load(open("v1_segs.json"))["duration"]
    if d > (178 if weekly else 59): raise SystemExit(f"too long: {d:.1f} s, shorten scripts.py")
    st("RUNNING:stills"); run([sys.executable, "render.py", "v1", "still", "0.8"], env)
    st("RUNNING:render"); run([sys.executable, "mk.py", ".", "full.mp4"], env)
    st("RUNNING:finish")
    run(["bin/ffmpeg", "-y", "-loglevel", "error", "-i", "full.mp4", "-frames:v", "1", "-q:v", "2", "cover.jpg"])
    shutil.copy("full.mp4", "out.mp4")
    # small.mp4: archive copy under the 4.7 MB request limit of the Composio GitHub tools
    vb = max(60, int(3.15e6 * 8 / d / 1000 - 72)); vf = ["-vf", "scale=540:-2"] if weekly else []
    b = ["bin/ffmpeg", "-y", "-loglevel", "error", "-i", "out.mp4", *vf, "-c:v", "libx264", "-preset", "veryfast", "-b:v", f"{vb}k"]
    run(b + ["-pass", "1", "-an", "-f", "null", "/dev/null"])
    run(b + ["-pass", "2", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", "small.mp4"])
    st(f"DONE {d:.1f}s {os.path.getsize('out.mp4')} bytes")
except BaseException as e:
    traceback.print_exc(); st("FAILED:" + str(e)[:400])
