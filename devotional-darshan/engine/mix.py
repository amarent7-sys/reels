import sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from cfg import *
SR = 48000; rng = np.random.default_rng(11); N = int(DUR * SR); t = np.arange(N) / SR; SA = C['sa_hz']
def ir(sec, decay, seed):
    r = np.random.default_rng(seed); n = int(sec * SR); x = r.standard_normal((n, 2)) * np.exp(-np.arange(n) / SR * decay)[:, None]
    x = sosfilt(butter(2, 5000, 'low', fs=SR, output='sos'), x, axis=0); return x / np.sqrt((x ** 2).sum(0))
def reverb(x, sec=3.0, decay=2.2, wet=0.35, seed=1):
    if x.ndim == 1: x = np.stack([x, x], 1)
    h = ir(sec, decay, seed); y = np.stack([fftconvolve(x[:, c], h[:, c])[:len(x)] for c in range(2)], 1)
    return x * (1 - wet) + y * wet
def pluck(f, dur=3.4):
    n = int(dur * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for h in range(1, 16):
        amp = (1 / h ** 0.9) * (1 + 0.6 * np.sin(2 * np.pi * 0.7 * tt * h / 4 + h))
        y += amp * np.sin(2 * np.pi * f * h * tt * (1 + 0.0004 * h)) * np.exp(-tt * (0.6 + 0.12 * h))
    return y * np.minimum(1, tt / 0.01)
tan = np.zeros(N); cyc = [SA * 0.75, SA, SA, SA * 0.5]; k = 0; pos = 0.3
while pos < DUR:
    p = pluck(cyc[k % 4]); i = int(pos * SR); m = min(len(p), N - i); tan[i:i + m] += p[:m]; pos += 0.85; k += 1
tan /= np.abs(tan).max()
pad = sum(a * np.sin(2 * np.pi * f * t + ph) for f, a, ph in ((SA * .5, .7, 0), (SA, 1, 0), (SA * 1.5, .5, 1), (SA * 2.003, .35, 2)))
pad *= 0.6 + 0.4 * np.sin(2 * np.pi * t / 8.0); pad /= np.abs(pad).max()
# soft bansuri-like phrases (Yaman-ish scale degrees) in the gaps
SC = {'S': 1, 'R': 9 / 8, 'G': 5 / 4, 'M': 45 / 32, 'P': 3 / 2, 'D': 5 / 3, 'N': 15 / 8, "S'": 2}
def flute(notes, at, gain):
    out = np.zeros(N); pos = at
    for n_, d in notes:
        f = SA * 2 * SC[n_]; n = int(d * SR); tt = np.arange(n) / SR
        vib = 1 + 0.008 * np.sin(2 * np.pi * 5.0 * tt) * np.clip(tt / 0.3, 0, 1)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        y = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
        br = sosfilt(butter(2, [f * 0.8, f * 3], 'band', fs=SR, output='sos'), rng.standard_normal(n)) * 0.18
        env = np.clip(tt / 0.08, 0, 1) * np.clip((d - tt) / 0.15, 0, 1)
        i = int(pos * SR); m = min(n, N - i)
        if m > 0: out[i:i + m] += ((y + br) * env)[:m] * gain
        pos += d * 0.92
    return out
fl = flute([('P', .5), ('D', .4), ('N', .5), ("S'", 1.4), ('N', .4), ('D', .5), ('P', 1.6)], 0.9, 1.0)
fl += flute([('G', .5), ('M', .5), ('P', .7), ('D', .5), ('P', 1.8)], SEG['intro'][0] + 2.8, 0.8)
fl += flute([('P', .4), ('D', .4), ('N', .4), ("S'", .5), ('N', .4), ("S'", 2.2)], SEG['bless'][0] + 0.2, 0.9)
fl += flute([('G', .4), ('P', .5), ('D', .5), ('P', .5), ('G', .5), ('R', .4), ('S', 2.0)], SEG['cta'][0] + 1.0, 0.8)
fl += flute([('P', .5), ('N', .5), ("S'", .6), ('N', .4), ('D', .5), ('P', 2.4)], SEG['end'][0] + 3.4, 0.7)
fl /= np.abs(fl).max()
def bell(f0=560, dur=5.0, seed=0):
    n = int(dur * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for r, a, d in ((0.5, .5, .8), (1, 1, 1.2), (1.183, .5, 1.6), (1.506, .45, 2), (2, .35, 2.4), (2.74, .28, 3.2), (3.76, .2, 4.5), (5.4, .12, 6)):
        y += a * np.sin(2 * np.pi * f0 * r * tt + seed) * np.exp(-tt * d) * (1 + .15 * np.sin(2 * np.pi * 3.1 * tt))
    y += 0.3 * rng.standard_normal(n) * np.exp(-tt * 60); return y / np.abs(y).max()
def conch(dur=2.2, f=SA * 2):
    n = int(dur * SR); tt = np.arange(n) / SR
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * tt) * np.minimum(1, tt / .6); gl = 1 - 0.06 * np.exp(-tt * 6)
    ph = 2 * np.pi * np.cumsum(f * vib * gl) / SR; y = sum((1 / h) * np.sin(h * ph) for h in range(1, 12))
    y = sosfilt(butter(2, [300, 2600], 'band', fs=SR, output='sos'), y)
    br = sosfilt(butter(2, [800, 3000], 'band', fs=SR, output='sos'), rng.standard_normal(n)) * .25
    env = np.minimum(1, tt / .35) * np.minimum(1, (dur - tt) / .5) ** 1.5
    y = (y / np.abs(y).max() + br) * env; return y / np.abs(y).max()
def shimmer(dur=2.0):  # ghungroo / chime sparkle for door opening
    n = int(dur * SR); y = np.zeros(n)
    for j in range(40):
        st = int(rng.uniform(0, dur * 0.7) * SR); f = rng.uniform(3000, 7000); m = n - st; tt = np.arange(m) / SR
        y[st:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * rng.uniform(6, 14)) * rng.uniform(.3, 1)
    return y / np.abs(y).max()
def whoosh(dur=1.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    y = sosfilt(butter(2, 900, 'low', fs=SR, output='sos'), rng.standard_normal(n)); return y / np.abs(y).max() * np.sin(np.pi * tt / dur) ** 2
def creak(dur=1.5):  # soft wooden door creak (low rubbing)
    n = int(dur * SR); tt = np.arange(n) / SR; f = 90 + 25 * np.sin(2 * np.pi * 0.7 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR; y = np.sign(np.sin(ph)) * 0.3 + sosfilt(butter(2, [150, 900], 'band', fs=SR, output='sos'), rng.standard_normal(n))
    y = sosfilt(butter(2, 1200, 'low', fs=SR, output='sos'), y); return y / np.abs(y).max() * np.sin(np.pi * tt / dur)
# voice
vo = np.zeros(N); mask = np.zeros(N)
def load(fn):
    a, sr = sf.read(fn)
    if a.ndim > 1: a = a.mean(1)
    return np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a)
def put(a, at, g=1.0):
    i = int(max(at, 0) * SR); a = a[int(max(-at, 0) * SR):]; m = min(len(a), N - i)
    if m > 0: vo[i:i + m] += a[:m] * g
    return i, max(m, 0)
for key in ('n1', 'n2', 'n3', 'n4', 'n5'):
    a_ = load(C['voice'][key]['file']); put(a_ / (np.abs(a_).max() + 1e-9) * 0.8, C['voice'][key]['at'])
M = load(C['mantra_file']); M = M / np.abs(M).max() * 0.82
def shift(a, ratio):  # tiny pitch/tempo variation for chorus voices
    n = int(len(a) / ratio); return np.interp(np.arange(n) * ratio, np.arange(len(a)), a)
for k, (ra, rb) in enumerate(REPS):
    at = ra - C['mantra_offset']
    i, m = put(M, at); mask[i:i + m] = 1
    if k >= 1:  # build-up: a soft chorus joins in rounds 2 and 3
        voices = [(1.006, 0.023), (0.994, 0.041)] + ([(1.012, 0.031), (0.989, 0.055)] if k == 2 else [])
        for r, d in voices: put(shift(M, r), at + d, 0.22 if k == 1 else 0.2)
vo /= np.abs(vo).max(); mask = np.convolve(mask, np.ones(4800) / 4800, 'same')
vo_mix = reverb(vo, 1.8, 3.5, 0.16, 3) * (1 - mask[:, None]) + reverb(vo, 3.5, 1.5, 0.38, 4) * mask[:, None]
env = np.convolve(np.abs(vo), np.ones(4800) / 4800, 'same'); env /= env.max(); duck = 1 - 0.5 * np.clip(env * 4, 0, 1)
mus = np.stack([tan * .5 + pad * .25 + fl * .30, tan * .45 + pad * .28 + fl * .26], 1)
mus = reverb(mus, 3.0, 1.8, 0.32, 5)
fade = np.clip(t / 0.4, 0, 1) * np.clip((DUR - t) / 1.2, 0, 1); mus *= (duck * fade)[:, None]
fx = np.zeros((N, 2))
def place(sig, at, g, pan=0.0):
    i = int(at * SR); m = min(len(sig), N - i)
    if m > 0: fx[i:i + m, 0] += sig[:m] * g * (1 - pan); fx[i:i + m, 1] += sig[:m] * g * (1 + pan)
for j, b in enumerate(BELLS): place(bell(560 if j % 2 == 0 else 640, seed=j), max(b, 0), .55 if j else .6, .2 if j % 2 else -.2)
place(conch(), CONCH, .5)
place(creak(), DOOR_OPEN[0], .22); place(shimmer(), DOOR_OPEN[0] + 0.3, .25); place(whoosh(), DOOR_OPEN[0] + 0.2, .35)
place(creak(), DOOR_CLOSE[0], .18)
for r in REPS: place(shimmer(1.5), r[0] - 0.3, .12)
place(shimmer(2.5), SEG['bless'][0], .2)
def ting(f=2900, dur=0.9, seed=0):
    n = int(dur * SR); tt = np.arange(n) / SR; r = np.random.default_rng(seed)
    y = sum(a * np.sin(2 * np.pi * f * m * tt + r.uniform(0, 6)) * np.exp(-tt * d) for m, a, d in ((1, 1, 7), (1.51, .5, 9), (2.33, .35, 12), (3.1, .2, 16)))
    return y / np.abs(y).max()
# manjira on the beat in rounds 2 and 3, aarti hand bell in round 3
for k in (1, 2):
    a, b = REPS[k]; tb = a
    while tb < b:
        place(ting(5200, 0.5, int(tb * 10)), tb, .07 if k == 1 else .09, .3); tb += 1.05
a, b = REPS[2]; tb = a - 0.4
while tb < N3[-1][2]:
    place(ting(1850 + 60 * np.sin(tb), 0.35, int(tb * 37)), tb, .05, -.35); tb += 0.16
fx = reverb(fx, 3.5, 1.4, 0.35, 6) * np.clip((DUR - t) / 0.6, 0, 1)[:, None]
mix = vo_mix * 0.95 + mus * 0.30 + fx * 0.40
mix /= np.abs(mix).max() / 0.89
sf.write(os.path.join(RUN, 'out', 'mix.wav'), mix.astype(np.float32), SR); print('mix ok', round(len(mix) / SR, 2))
