# Series intro (template for every Supreme Court Short). In scenes.py: from intro import s_intro; add "intro": s_intro to V1S.
# In scripts.py the first line is ("intro", "सर्वोच्च न्यायालय के फ़ैसले।").
from engine import *
from kit import CX

def s_intro(d, fx, lt, dur, subs):
    p = eback(prog(lt, 0, .35)); q = eo(prog(lt, .15, .5))
    rings(d, CX, 640, lt, GOLD, n=3, rmax=360, period=1.4, w=3)
    scales(d, CX, 640, 170 * max(p, .05), GOLD)
    text(d, (CX, 880), "सर्वोच्च न्यायालय", F("black", 104), col(WHITE, 255 * q))
    text(d, (CX, 1010), "के फ़ैसले", F("black", 92), col(GOLD, 255 * q))
    w = 380 * eo(prog(lt, .3, .7))
    d.line([(CX - w, 1100), (CX + w, 1100)], fill=col(GOLD), width=5)
    return {"warp": 0.5, "nocap": True}

