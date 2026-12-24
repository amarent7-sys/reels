import json, sys, numpy as np, soundfile as sf
SR = 48000
name = sys.argv[1]
info = json.load(open(f"{name}_segs.json")); DUR = info["duration"]
starts, last = [], None
for s in info["segs"]:
    if s["scene"] != last: starts.append(max(0, s["start"] - 0.12)); last = s["scene"]
sign_t = starts[-1]
n = int(DUR * SR); t = np.arange(n) / SR
rng = np.random.default_rng(1)
out = np.zeros(n)

def lp(x, a):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y

BPM = 115; beat = 60 / BPM; bar = beat * 4
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
f = lambda m: 440 * 2 ** ((m - 69) / 12)
pad = np.zeros(n)
for ci in range(int(DUR / (bar * 2)) + 1):
    a0 = ci * bar * 2; ch = chords[ci % 4]
    i0, i1 = int(a0 * SR), min(n, int((a0 + bar * 2 + 0.6) * SR))
    if i0 >= n: break
    tt = t[i0:i1] - a0
    env = np.minimum(1, tt / 0.8) * np.minimum(1, np.maximum(0, (bar * 2 + 0.6 - tt) / 0.6))
    for m in ch + [ch[0] - 12]:
        for det in (-0.12, 0.12):
            fr = f(m) * 2 ** (det / 12)
            pad[i0:i1] += env * (np.sin(2 * np.pi * fr * tt) + 0.35 * np.sin(4 * np.pi * fr * tt) + 0.15 * np.sin(6 * np.pi * fr * tt))
pad *= (0.75 + 0.25 * np.sin(2 * np.pi * t / (beat * 2)))
out += 0.035 * pad
roots = [45, 41, 36, 43]
bass = np.zeros(n)
for k in range(int(DUR / (beat / 2)) + 1):
    a0 = k * beat / 2; i0 = int(a0 * SR); i1 = min(n, i0 + int(beat / 2 * SR))
    if i0 >= n or a0 < 2.9 or a0 > sign_t: continue
    fr = f(roots[int(a0 / (bar * 2)) % 4])
    tt = t[i0:i1] - a0
    bass[i0:i1] += np.sin(2 * np.pi * fr * tt) * np.exp(-tt * 6) * (1 if k % 2 == 0 else .6)
out += 0.16 * bass
for k in range(int(DUR / beat) + 1):
    a0 = k * beat
    if a0 < 2.9 or a0 > sign_t: continue
    i0 = int(a0 * SR); L = min(n - i0, int(0.35 * SR))
    if L <= 0: continue
    tt = np.arange(L) / SR
    ph = 2 * np.pi * np.cumsum(45 + 90 * np.exp(-tt * 30)) / SR
    out[i0:i0 + L] += 0.42 * np.sin(ph) * np.exp(-tt * 9)
    h0 = int((a0 + beat / 2) * SR); HL = min(n - h0, int(0.05 * SR))
    if HL > 0:
        nz = rng.standard_normal(HL); nz = nz - lp(nz, 0.5)
        out[h0:h0 + HL] += 0.05 * nz * np.exp(-np.arange(HL) / SR * 70)
for st in starts:
    L = int(0.45 * SR); i0 = int((st - 0.45) * SR)
    if i0 > 0:
        nz = rng.standard_normal(L); sw = np.linspace(0, 1, L) ** 2
        w = lp(nz, 0.02) * 0.4 + (nz - lp(nz, 0.3)) * 0.15
        out[i0:i0 + L] += 0.25 * w * sw
    j0 = int(st * SR); L2 = min(n - j0, int(1.2 * SR)); tt = np.arange(L2) / SR
    out[j0:j0 + L2] += 0.30 * np.sin(2 * np.pi * np.cumsum(38 + 40 * np.exp(-tt * 12)) / SR) * np.exp(-tt * 3.5)
L = int(2 * SR); tt = np.arange(L) / SR
out[:L] += 0.5 * np.sin(2 * np.pi * np.cumsum(32 + 60 * np.exp(-tt * 8)) / SR) * np.exp(-tt * 2)
fo = int(1.2 * SR); out[-fo:] *= np.linspace(1, 0, fo)
out = np.tanh(out * 1.4) / np.tanh(1.4)
out = out / np.max(np.abs(out)) * 0.8
sf.write(f"{name}_music.wav", np.c_[out, out].astype(np.float32), SR)
print("music", name)
