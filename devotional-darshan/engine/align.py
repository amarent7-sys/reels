# Word timings for a voice take whose words we already know (no speech model needed).
# Finds the voiced stretches, lines up phrase breaks (commas, full stops) with the longer pauses,
# and shares each stretch among its words by their syllable weight. Good to about 0.1-0.2 s,
# which is enough for word-by-word captions.
import re, numpy as np, soundfile as sf

def load_mono(path):
    a, sr = sf.read(path)
    if a.ndim > 1: a = a.mean(1)
    return a.astype(np.float64), sr

def weight(w):
    core = re.sub(r'[,।.!?…"\']', '', w)
    if core.startswith('ॐ'): return 2.0 + 0.5 * len(core[1:])
    n = 0.0
    for i, ch in enumerate(core):
        o = ord(ch)
        if 0x904 <= o <= 0x914: n += 1                      # independent vowel
        elif 0x915 <= o <= 0x939 or 0x958 <= o <= 0x95F:     # consonant (a conjunct counts once)
            n += 0.35 if (i + 1 < len(core) and ord(core[i + 1]) == 0x94D) else 1
        elif ch.isascii() and ch.isalpha(): n += 0.4          # Latin letters (e.g. Simply)
    return max(n, 1.0) + (0.6 if '...' in w else 0)

def voiced(a, sr, hop=0.01, min_gap=0.16, min_len=0.06):
    h = int(sr * hop); n = len(a) // h
    rms = np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms / (rms.max() + 1e-12))
    on = db > -38
    segs, i = [], 0
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]: j += 1
            segs.append([i * hop, j * hop]); i = j
        else: i += 1
    merged = []
    for s in segs:
        if merged and s[0] - merged[-1][1] < min_gap: merged[-1][1] = s[1]
        else: merged.append(s)
    return [s for s in merged if s[1] - s[0] >= min_len]

def phrases(words, per_word=False):
    if per_word: return [[w] for w in words]
    out, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r'[,।.!?…]$', w): out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def spread(ws, a, b):
    tot = sum(weight(w) for w in ws); t = a; out = []
    for w in ws:
        d = (b - a) * weight(w) / tot; out.append([w, round(t, 2), round(t + d, 2)]); t += d
    return out

def align(path, text, per_word=False):
    """returns [[word, start, end], ...] in seconds from the start of the file, and the speech end time"""
    words = text.split(); a, sr = load_mono(path); segs = voiced(a, sr)
    if not segs: raise RuntimeError(f'no speech found in {path}')
    ph = phrases(words, per_word)
    if len(segs) > len(ph):   # join the shortest gaps until the counts match
        while len(segs) > len(ph):
            gi = min(range(len(segs) - 1), key=lambda k: segs[k + 1][0] - segs[k][1])
            segs[gi][1] = segs[gi + 1][1]; del segs[gi + 1]
    out = []
    if len(segs) == len(ph):
        for p, (s, e) in zip(ph, segs): out += spread(p, s, e)
    else:                      # fewer pauses than phrases: share the voiced time as one stretch
        tot = sum(e - s for s, e in segs); wts = [weight(w) for w in words]; W = sum(wts); acc = 0.0
        def at(x):             # voiced-time offset -> file time
            for s, e in segs:
                if x <= e - s: return s + x
                x -= e - s
            return segs[-1][1]
        for w, k in zip(words, wts):
            a0 = acc; acc += tot * k / W; out.append([w, round(at(a0), 2), round(at(acc), 2)])
    if per_word and len(out) > 1: out = refine(out, a, sr)
    return out, segs[-1][1], segs[0][0]

def refine(out, a, sr, win=0.6):
    """move each word boundary to the quietest point near its first guess (used for the chanted mantra)"""
    h = int(sr * 0.01); n = len(a) // h
    e = np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1)); e = np.convolve(e, np.ones(5) / 5, 'same')
    for k in range(len(out) - 1):
        g = out[k][2]; lo = max(int((g - win) * 100), int(out[k][1] * 100) + 15); hi = min(int((g + win) * 100), int(out[k + 1][2] * 100) - 15)
        if hi > lo:
            b = (lo + int(np.argmin(e[lo:hi]))) / 100; out[k][2] = round(b, 2); out[k + 1][1] = round(b, 2)
    return out
