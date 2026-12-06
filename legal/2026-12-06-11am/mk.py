import os, sys, subprocess
os.chdir(sys.argv[1]); env = dict(os.environ, FONT_DIR=os.path.abspath("fonts"))
def run(c): subprocess.run(c, env=env, check=True)
run([sys.executable, "music.py", "v1"]); run([sys.executable, "render.py", "v1", "full"])
MIX = ("[1:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,volume=1.6,asplit=2[vo][sc];"
       "[2:a]volume=0.32[mu];[mu][sc]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=300[duck];"
       "[vo][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "parts_v1/list.txt", "-c", "copy", "vid_v1.mp4"])
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "vid_v1.mp4", "-i", "v1_voice.wav", "-i", "v1_music.wav", "-filter_complex", MIX,
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", sys.argv[2]])
print("built", sys.argv[2])
