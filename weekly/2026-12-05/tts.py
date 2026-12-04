import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import scripts
V1 = getattr(scripts, "V1", []); V2 = getattr(scripts, "V2", [])
k = Kokoro("kokoro.onnx", "voices.bin")
VOICE, SPEED = sys.argv[1] if len(sys.argv) > 1 else "am_michael", 1.2
PRON = {"LeCun": "Luhkun", "Kurzweil": "Kurzwile", "Jha": "Jhaa", "deepfakes": "deep fakes", "WhiteArmor": "White Armor", "re:Invent": "re-Invent", "AWS": "A.W.S.", "G20": "G twenty", "CNN": "C.N.N.", "BBC": "B.B.C.", "Megaspeed": "Mega speed", "Anthropic's": "Anthropic's"}
for name, lines in (("v1", V1), ("v2", V2)):
    if not lines: continue
    out, t, segs = [], 0.35, []
    sr = 24000
    out.append(np.zeros(int(0.35 * sr), np.float32))
    for i, (scene, text) in enumerate(lines):
        say = text
        for x, y in PRON.items(): say = say.replace(x, y)
        a, sr = k.create(say, voice=VOICE, speed=SPEED, lang="en-us")
        nz = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, nz[0] - 600): nz[-1] + 1200]
        d = len(a) / sr
        segs.append({"scene": scene, "text": text, "start": t, "end": t + d})
        out.append(a.astype(np.float32))
        gap = 0.18 if scene == lines[min(i + 1, len(lines) - 1)][0] else 0.32
        if i == len(lines) - 1: gap = 1.4
        out.append(np.zeros(int(gap * sr), np.float32)); t += d + gap
    audio = np.concatenate(out)
    audio = audio / np.max(np.abs(audio)) * 0.89
    sf.write(f"{name}_voice.wav", audio, sr)
    json.dump({"duration": len(audio) / sr, "segs": segs}, open(f"{name}_segs.json", "w"), indent=1)
    print(name, round(len(audio) / sr, 2))
