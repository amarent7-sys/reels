import json, re, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import scripts
V1 = getattr(scripts, "V1", []); V2 = getattr(scripts, "V2", [])
LANG = getattr(scripts, "LANG", "en")
k = Kokoro("kokoro.onnx", "voices.bin")
if LANG == "hi":
    VOICE, SPEED = "hm_omega", 1.15
    PRON = {"Ankit Jha": "अंकित झा", "हाँ": "हां"}
else:
    VOICE, SPEED = "am_michael", 1.2
    PRON = {"Jha": "Jhaa", "TET": "T.E.T.", "Sarva Shiksha Abhiyan": "Sarvaa Shiksha Abhi-yaan", "regularised": "regularized"}
import os
SPEED = float(os.environ.get("SPEED", SPEED))
NUM = {}
def phon(say):
    # Latin runs (English words) get en-us phonemes, Devanagari runs get Hindi phonemes
    parts = re.findall(r"[A-Za-z][A-Za-z .'-]*[A-Za-z.]|[A-Za-z]|[^A-Za-z]+", say)
    out = []
    for p in parts:
        if not p.strip(): out.append(" "); continue
        lang = "en-us" if re.match(r"[A-Za-z]", p) else "hi"
        ph = k.tokenizer.phonemize(p, lang)
        out.append(re.sub(r"\((en|hi)\)", "", ph))
    r = " ".join(x.strip() for x in out if x.strip())
    for a_, b_ in PHFIX.items(): r = r.replace(a_, b_)
    return r
PHFIX = {"pˈẽːʃən": "pˈɛnʃən", "ĩtzˈaːɾ": "ɪntəzˈaːɾ", "xˈʌtmə": "xˈʌtəm"}
def synth(say):
    if LANG == "hi":
        for a_, b_ in NUM.items(): say = say.replace(a_, b_)
        say = say.replace("DDA", "D. D. A.")
        return k.create(phon(say), voice=VOICE, speed=SPEED, is_phonemes=True)
    return k.create(say, voice=VOICE, speed=SPEED, lang="en-us")
for name, lines in (("v1", V1), ("v2", V2)):
    if not lines: continue
    out, t, segs = [], 0.15, []
    sr = 24000
    out.append(np.zeros(int(0.15 * sr), np.float32))
    for i, item in enumerate(lines):
        scene, text = item[0], item[1]
        say = item[2] if len(item) > 2 else text
        for x, y in PRON.items(): say = say.replace(x, y)
        a, sr = synth(say)
        nz = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, nz[0] - 600): nz[-1] + 1200]
        d = len(a) / sr
        segs.append({"scene": scene, "text": text, "start": t, "end": t + d})
        out.append(a.astype(np.float32))
        gap = 0.18 if scene == lines[min(i + 1, len(lines) - 1)][0] else 0.22
        if i == len(lines) - 1: gap = 1.0
        out.append(np.zeros(int(gap * sr), np.float32)); t += d + gap
    audio = np.concatenate(out)
    audio = audio / np.max(np.abs(audio)) * 0.89
    sf.write(f"{name}_voice.wav", audio, sr)
    json.dump({"duration": len(audio) / sr, "segs": segs}, open(f"{name}_segs.json", "w"), indent=1, ensure_ascii=False)
    print(name, round(len(audio) / sr, 2))
