"""Free Hindi voice (Kokoro). scripts.py: LINES = [(scene, caption, spoken?), ...], optional VOICE, SPEED, GAP."""
import json, re, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import scripts
MD = os.environ.get("KOKORO_DIR", "/home/user/models")
k = Kokoro(os.path.join(MD, "kokoro-v1.0.onnx"), os.path.join(MD, "voices-v1.0.bin"))
VOICE = getattr(scripts, "VOICE", "hm_omega"); SPEED = float(os.environ.get("SPEED", getattr(scripts, "SPEED", 1.0)))
GAP = getattr(scripts, "GAP", 0.30)
PHFIX = getattr(scripts, "PHFIX", {})

def phon(say):
    r = k.tokenizer.phonemize(say, "hi")
    r = re.sub(r"\((en|hi)\)", "", r)
    for a, b in PHFIX.items(): r = r.replace(a, b)
    return r

out, t, segs, sr = [], 0.25, [], 24000
out.append(np.zeros(int(0.25 * sr), np.float32))
L = scripts.LINES
for i, item in enumerate(L):
    scene, txt = item[0], item[1]
    say = item[2] if len(item) > 2 else txt
    a, sr = k.create(phon(say), voice=VOICE, speed=SPEED, is_phonemes=True)
    nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 600): nz[-1] + 1500]
    d = len(a) / sr
    segs.append({"scene": scene, "text": txt, "start": t, "end": t + d})
    out.append(a.astype(np.float32))
    nxt = L[i + 1][0] if i + 1 < len(L) else None
    gap = GAP if nxt == scene else GAP + 0.25
    if i == len(L) - 1: gap = 1.6
    out.append(np.zeros(int(gap * sr), np.float32)); t += d + gap
audio = np.concatenate(out); audio = audio / np.max(np.abs(audio)) * 0.89
sf.write("voice.wav", audio, sr)
json.dump({"duration": len(audio) / sr, "segs": segs}, open("segs.json", "w"), indent=1, ensure_ascii=False)
print("duration", round(len(audio) / sr, 2))
