"""Original devotional music bed, synthesised (no samples, no copyright): tanpura drone, temple bells at
scene changes, conch swell at the start; STYLE 'bhajan' adds dholak + harmonium, 'katha' adds a soft bansuri line."""
import json, sys, numpy as np, soundfile as sf
SR = 44100
style = sys.argv[1] if len(sys.argv) > 1 else "katha"
info = json.load(open("segs.json")); DUR = info["duration"]
starts, last = [], None
for s in info["segs"]:
    if s["scene"] != last: starts.append(max(0, s["start"] - 0.12)); last = s["scene"]
n = int(DUR * SR); t = np.arange(n) / SR; out = np.zeros(n)
rng = np.random.default_rng(3)
SA = 146.83  # D3
def hz(semi, base=SA): return base * 2 ** (semi / 12)

def pluck(f, L, decay=1.6, bright=1.0):
    tt = np.arange(L) / SR; y = np.zeros(L)
    for h in range(1, 12):
        amp = (1 / h) * (1 + 0.6 * np.sin(h * 1.7)) * (bright if h > 3 else 1)
        y += amp * np.sin(2 * np.pi * f * h * tt * (1 + 0.0004 * h)) * np.exp(-tt * decay * (1 + h * .12))
    return y * np.minimum(1, tt / 0.01)

# tanpura: Pa Sa' Sa' Sa, 0.55 s apart, cycle 2.4 s
cyc = [hz(-5), hz(0), hz(0), hz(-12)]
k = 0; ts = 0.0
while ts < DUR:
    f = cyc[k % 4]; i0 = int(ts * SR); L = min(n - i0, int(3.0 * SR))
    if L > 0: out[i0:i0 + L] += 0.06 * pluck(f, L, decay=0.9, bright=1.4)
    k += 1; ts += 0.6

def bell(at, f=880, amp=0.18):
    i0 = int(at * SR); L = min(n - i0, int(3.5 * SR))
    if L <= 0: return
    tt = np.arange(L) / SR; y = np.zeros(L)
    for r, a, dcy in ((1, 1, 1.1), (2.0, .5, 1.8), (2.76, .45, 2.2), (5.4, .25, 3.5), (8.9, .12, 5)):
        y += a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * dcy)
    out[i0:i0 + L] += amp * y * np.minimum(1, tt / 0.003)

for st in starts[1:]: bell(st, 1046.5 if style != "katha" else 880, 0.10)

# conch (shankh) swell at the very start
L = int(2.2 * SR); tt = np.arange(L) / SR
env = np.sin(np.pi * np.clip(tt / 2.2, 0, 1)) ** 1.5
f0 = 233.1 * (1 + 0.004 * np.sin(2 * np.pi * 5 * tt)) * (1 + 0.02 * np.minimum(1, tt / .4))
ph = 2 * np.pi * np.cumsum(f0) / SR
sh = sum((1 / h ** 1.2) * np.sin(h * ph) for h in range(1, 9))
out[:L] += 0.22 * env * sh
bell(0.05, 1046.5, 0.16)

if style == "bhajan":
    BPM = 92; beat = 60 / BPM
    # keherwa-ish: dha ge na ti | na ka dhi na
    pat = [(0, 'low'), (0.5, 'slap'), (1, 'mid'), (1.5, 'slap'), (2, 'low'), (2.75, 'mid'), (3, 'slap'), (3.5, 'mid')]
    bar = 4 * beat; b = 2.0
    while b < DUR - 2.5:
        for off, kind in pat:
            at = b + off * beat; i0 = int(at * SR); L = min(n - i0, int(0.4 * SR))
            if L <= 0: continue
            tt = np.arange(L) / SR
            if kind == 'low':
                y = np.sin(2 * np.pi * np.cumsum(70 + 80 * np.exp(-tt * 25)) / SR) * np.exp(-tt * 7) * .5
            elif kind == 'mid':
                y = np.sin(2 * np.pi * 220 * tt) * np.exp(-tt * 18) * .25
            else:
                nz = rng.standard_normal(L); y = nz * np.exp(-tt * 45) * .12 + np.sin(2 * np.pi * 400 * tt) * np.exp(-tt * 30) * .12
            out[i0:i0 + L] += y
        b += bar
    # harmonium chords, two bars each: Sa-Ga-Pa, Ma-Dha-Sa', Pa-Ni-Re', Sa-Ga-Pa
    chords = [[0, 4, 7], [5, 9, 12], [7, 11, 14], [0, 4, 7]]
    for ci in range(int(DUR / (2 * bar)) + 1):
        a0 = 1.2 + ci * 2 * bar; i0 = int(a0 * SR); L = min(n - i0, int((2 * bar + .3) * SR))
        if L <= 0: break
        tt = np.arange(L) / SR; env = np.minimum(1, tt / .15) * np.minimum(1, (2 * bar + .3 - tt) / .3)
        y = np.zeros(L)
        for s in chords[ci % 4]:
            f = hz(s + 12)
            for h in range(1, 7): y += (0.5 ** h) * np.sign(np.sin(2 * np.pi * f * h * tt + h)) * 0.25 + (0.6 / h) * np.sin(2 * np.pi * f * h * tt)
        out[i0:i0 + L] += 0.018 * env * y
else:
    # bansuri: slow phrases in Yaman-like scale, breathy sine with vibrato
    scale = [0, 2, 4, 6, 7, 9, 11, 12]
    phrase = [4, 6, 7, 6, 4, 2, 0, None, 7, 9, 11, 12, 11, 9, 7, None, 4, 2, 4, 6, 7, 4, 2, 0, None, None]
    at = 3.0; step = 1.1; j = 0
    while at < DUR - 3:
        s = phrase[j % len(phrase)]; j += 1
        if s is not None:
            i0 = int(at * SR); L = min(n - i0, int(step * 1.4 * SR)); tt = np.arange(L) / SR
            f = hz(s + 12) * (1 + 0.006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt / .4))
            ph = 2 * np.pi * np.cumsum(f) / SR
            env = np.minimum(1, tt / .12) * np.exp(-np.maximum(0, tt - step) * 5)
            y = np.sin(ph) + .18 * np.sin(2 * ph) + .02 * rng.standard_normal(L)
            out[i0:i0 + L] += 0.05 * env * y
        at += step

fo = int(2.0 * SR); out[-fo:] *= np.linspace(1, 0, fo)
out = np.tanh(out * 1.2) / np.tanh(1.2); out = out / np.max(np.abs(out)) * 0.8
sf.write("music.wav", np.c_[out, out].astype(np.float32), SR)
print("music", style, round(DUR, 1))
