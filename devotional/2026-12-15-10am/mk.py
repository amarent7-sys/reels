"""python3 mk.py <style bhajan|katha> <out.mp4> [music_vol]  (run inside a sample folder)"""
import os, sys, subprocess
style, outp = sys.argv[1], sys.argv[2]; mv = sys.argv[3] if len(sys.argv) > 3 else "0.30"
def run(c): subprocess.run(c, check=True)
run([sys.executable, "music.py", style]); run([sys.executable, "render.py", "full"])
MIX = ("[1:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,volume=1.5,asplit=2[vo][sc];"
       f"[2:a]aresample=48000,volume={mv}[mu];[mu][sc]sidechaincompress=threshold=0.05:ratio=4:attack=30:release=400[duck];"
       "[vo][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "parts/list.txt", "-c", "copy", "vid.mp4"])
run(["ffmpeg", "-y", "-loglevel", "error", "-i", "vid.mp4", "-i", "voice.wav", "-i", "music.wav", "-filter_complex", MIX,
     "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", outp])
print("built", outp)
