import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX
SERIES = "CYBER THREAT WATCH"

def card(d, x0, y0, x1, y1, c, a=255, fill=(14, 18, 32), w=4):
    d.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=col(fill, 240 * a / 255), outline=col(c, a), width=w)

def firewall(d, cx, cy, lt, c=CYAN, a=255, scale=1.0):
    w, h = 520 * scale, 360 * scale
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=20, fill=col((18, 24, 44), a), outline=col(c, a), width=5)
    rh = h / 5
    for r in range(5):
        off = (w / 4) * (0.5 if r % 2 else 0)
        d.line([(x0, y0 + r * rh), (x0 + w, y0 + r * rh)], fill=col(c, a * .5), width=3)
        xs = x0 + off
        while xs < x0 + w:
            if xs > x0 + 4: d.line([(xs, y0 + r * rh), (xs, y0 + (r + 1) * rh)], fill=col(c, a * .5), width=3)
            xs += w / 4
    for i in range(4):
        on = (math.sin(lt * 6 + i * 1.7) > -.2)
        d.ellipse([x0 + 24 + i * 40 - 9, y0 + h + 30 - 9, x0 + 24 + i * 40 + 9, y0 + h + 30 + 9], fill=col(GREEN if on else (40, 60, 50), a))

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  CRITICAL ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 800, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 780), "10/10", F("anton", int(330 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .7, 1.1))
    if q > 0: text(d, (CX, 1010 + 40 * (1 - q)), "FOR HACKERS", F("anton", 120), col(RED, 255 * q), spacing=6)
    sh = int(14 * max(0, 1 - lt / 1.2)); r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def s_what(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    text(d, (CX, 380), "DEC 16, 2026", F("bold", 44), col(GREY, 255 * q), spacing=4)
    firewall(d, CX, 760, lt, CYAN, 255 * q, 1.2)
    p = eback(prog(lt, .5, 1.0))
    if p > 0:
        pill(d, CX, 1090, "ASA  ·  FTD  FIREWALLS", F("black", 50), col(WHITE), col((12, 16, 30), 255 * p), outline=col(CYAN))
    q2 = eo(prog(lt, 1.6, 2.2))
    if q2 > 0:
        pill(d, CX, 1200, "CRITICAL FLAW DISCLOSED", F("black", 44), col(WHITE, 255 * q2), col(RED, 255 * q2))
    return {"warp": 1.0}

def s_score(d, fx, lt, dur, subs):
    cx, cy, R = CX, 840, 330
    d.arc([cx - R, cy - R, cx + R, cy + R], 180, 360, fill=col((40, 48, 76)), width=44)
    p = eo(prog(lt, .2, 1.8))
    for i in range(int(90 * p)):
        a0 = 180 + i * 2
        c = mix(GREEN, RED, i / 90)
        d.arc([cx - R, cy - R, cx + R, cy + R], a0, a0 + 3, fill=col(c), width=44)
    ang = math.radians(180 + 180 * p)
    d.line([(cx, cy), (cx + math.cos(ang) * (R - 60), cy + math.sin(ang) * (R - 60))], fill=col(WHITE), width=10)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=col(WHITE))
    text(d, (cx, cy + 190), f"{10 * p:.1f}", F("anton", 260), col(WHITE if p < 1 else RED))
    text(d, (cx, cy + 370), "CVSS SEVERITY  ·  MAX", F("black", 52), col(GOLD), spacing=3)
    q = eo(prog(lt, 1.8, 2.3))
    if q > 0: pill(d, cx, 360, "  CRITICAL  ", F("black", 50), col(WHITE), col(RED, 255 * q))
    return {"warp": 1.2, "tint": (50, 0, 0) if p >= 1 else None}

def s_noauth(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    card(d, 120, 420, 960, 700, CYAN, 255 * q)
    text(d, (CX, 480), "VPN LOGIN", F("bold", 40), col(GREY, 255 * q), spacing=4)
    d.rounded_rectangle([180, 540, 900, 640], radius=18, outline=col(GREY, 255 * q), width=3, fill=col((6, 8, 16), 255 * q))
    text(d, (260, 590), "PASSWORD", F("mono", 42), col(GREY, 200 * q), anchor="lm")
    p = eo(prog(lt, .8, 1.4))
    if p > 0:
        d.line([(200, 590), (200 + 680 * p, 590)], fill=col(RED), width=10)
        text(d, (CX, 810), "NOT REQUIRED", F("anton", 100), col(RED, 255 * p), spacing=6)
    a = eo(prog(lt, 1.4, 2.4))
    if a > 0:
        d.ellipse([CX - 90, 990, CX + 90, 1170], fill=col((40, 8, 24), 255 * a), outline=col(MAG, 255 * a), width=6)
        text(d, (CX, 1080), "ATTACKER", F("black", 34), col(WHITE, 255 * a))
        arrow(d, CX, 990, CX, 990 - 120 * a, col(MAG, 255 * a), w=12, head=44)
    text(d, (CX, 1240), "JUST NETWORK ACCESS", F("black", 56), col(CYAN, 255 * eo(prog(lt, 2.2, 2.8))), spacing=3)
    return {"warp": 1.2}

def s_impact(d, fx, lt, dur, subs):
    a = eo(prog(lt, 0, .4))
    card(d, 90, 400, 490, 820, RED, 255 * a)
    text(d, (290, 490), "CRASH", F("anton", 90), col(RED, 255 * a), spacing=4)
    text(d, (290, 600), "FIREWALL", F("bold", 40), col(WHITE, 255 * a))
    text(d, (290, 660), "GOES DOWN", F("bold", 40), col(WHITE, 255 * a))
    if int(lt * 5) % 2 == 0: cross(d, 290, 750, 30, col(RED, 255 * a), w=12)
    b = eo(prog(lt, 1.2, 1.7))
    card(d, 530, 400, 990, 820, MAG, 255 * b)
    text(d, (760, 490), "RUN CODE", F("anton", 90), col(MAG, 255 * b), spacing=4)
    text(d, (760, 580), "AS ROOT", F("anton", 70), col(WHITE, 255 * b), spacing=4)
    lines = ["# whoami", "root", "# full control"]
    for i, ln in enumerate(lines):
        n = int(len(ln) * prog(lt, 1.8 + i * .45, 2.2 + i * .45))
        text(d, (570, 670 + i * 48), ln[:n], F("mono", 34), col(GREEN, 255 * b), anchor="lm")
    c = eo(prog(lt, 3.0, 3.5))
    if c > 0: text(d, (CX, 1000), "COMPLETE DEVICE TAKEOVER", F("black", 52), col(GOLD, 255 * c), spacing=2)
    return {"warp": 1.4, "shake": (int(4 * math.sin(lt * 60)), 0) if lt < .3 else (0, 0)}

def s_exploited(d, fx, lt, dur, subs):
    x0, x1, y = 180, 900, 800
    q = eo(prog(lt, 0, .5))
    d.line([(x0, y), (x0 + (x1 - x0) * q, y)], fill=col(GREY), width=8)
    p1 = eback(prog(lt, .4, .9))
    if p1 > 0:
        r = 36 * p1
        d.ellipse([x0 - r, y - r, x0 + r, y + r], fill=col(RED))
        rings(d, x0, y, lt, RED, n=2, rmax=110, period=1.1, w=4)
        text(d, (x0, y - 130), "NOVEMBER", F("anton", 76), col(RED, 255 * p1))
        text(d, (x0, y - 70), "ATTACKS SEEN", F("bold", 34), col(WHITE, 255 * p1))
    p2 = eback(prog(lt, 2.4, 2.9))
    if p2 > 0:
        r = 36 * p2
        d.ellipse([x1 - r, y - r, x1 + r, y + r], fill=col(CYAN))
        text(d, (x1, y + 120), "DEC 16", F("anton", 76), col(CYAN, 255 * p2))
        text(d, (x1, y + 180), "DISCLOSED", F("bold", 34), col(WHITE, 255 * p2))
    g = eo(prog(lt, 1.0, 2.4))
    if g > 0:
        d.rounded_rectangle([x0 + 40, y - 14, x0 + 40 + (x1 - x0 - 80) * g, y + 14], radius=14, fill=col(RED, 150))
        text(d, (CX, y + 330), "ALREADY EXPLOITED", F("black", 50), col(GOLD, 255 * g), spacing=2)
    return {"warp": 1.0, "tint": (45, 0, 0)}

def s_unknown(d, fx, lt, dur, subs):
    for i, (lab, x) in enumerate((("WHO?", 300), ("HOW MANY?", 780))):
        a = eback(prog(lt, .2 + i * .9, .7 + i * .9))
        if a <= 0: continue
        card(d, x - 230, 480, x + 230, 900, GOLD, 255)
        text(d, (x, 640), "?", F("anton", int(300 * min(a, 1.1))), col(GOLD))
        text(d, (x, 810), lab, F("black", 52), col(WHITE), spacing=2)
    q = eo(prog(lt, 2.4, 3.0))
    if q > 0:
        pill(d, CX, 1060, "  NOT DISCLOSED  ", F("black", 54), col(WHITE), col(RED, 255 * q))
    return {"warp": 0.8}

def s_cisa(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    card(d, 90, 400, 990, 1010, CYAN, 255 * q)
    text(d, (CX, 470), "CISA  ·  KNOWN EXPLOITED LIST", F("black", 40), col(CYAN, 255 * q), spacing=2)
    d.line([(130, 520), (950, 520)], fill=col(GREY, 120 * q), width=2)
    rows = [("CVE-2026-131524", "ADDED  DEC 16"), ("ASA / FTD VPN", "ACTIVE EXPLOIT")]
    for i, (a_, b_) in enumerate(rows):
        r = eo(prog(lt, .5 + i * .5, 1.0 + i * .5))
        text(d, (140, 590 + i * 90), a_, F("mono", 38), col(WHITE, 255 * r), anchor="lm")
        text(d, (950, 590 + i * 90), b_, F("bold", 34), col(RED, 255 * r), anchor="rm")
    b = eback(prog(lt, 1.8, 2.4))
    if b > 0:
        text(d, (CX, 840), "FEDERAL DEADLINE", F("bold", 40), col(GREY, 255 * b), spacing=3)
        text(d, (CX, 930), "DEC 19", F("anton", int(150 * b)), col(GOLD))
    return {"warp": 1.0}

def s_nofix(d, fx, lt, dur, subs):
    a = eback(prog(lt, 0, .5))
    card(d, 110, 420, 970, 700, RED, 255 * min(a, 1))
    text(d, (600, 560), "NO WORKAROUND", F("anton", int(104 * a)), col(RED))
    cross(d, 175, 560, 30, col(RED), w=14) if a > .9 else None
    b = eo(prog(lt, 1.8, 2.4))
    if b > 0:
        card(d, 110, 800, 970, 1080, GREEN, 255 * b)
        text(d, (600, 940), "UPDATE THE SOFTWARE", F("anton", 70), col(GREEN, 255 * b))
        check(d, 175, 940, 30, col(GREEN, 255 * b), w=14, p=prog(lt, 2.2, 2.8))
    return {"warp": 1.0}

def s_affected(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    firewall(d, CX, 700, lt, CYAN, 255 * q, 1.0)
    sw = eo(prog(lt, .8, 1.3))
    d.rounded_rectangle([CX - 150, 1040, CX + 150, 1130], radius=45, fill=col(mix((40, 48, 76), RED, sw)), outline=col(WHITE, 200), width=4)
    kx = CX - 105 + 210 * sw
    d.ellipse([kx - 36, 1085 - 36, kx + 36, 1085 + 36], fill=col(WHITE))
    text(d, (CX, 985), "REMOTE ACCESS VPN", F("black", 44), col(WHITE, 255 * q), spacing=2)
    if sw > .9:
        pill(d, CX, 1215, "  ON  =  AT RISK  ", F("black", 56), col(WHITE), col(RED, 255 * eo(prog(lt, 1.3, 1.8))))
        rings(d, CX, 700, lt, RED, n=3, rmax=380, period=1.4, w=4)
    return {"warp": 1.0}

def checklist(d, lt, title, items, c=GREEN):
    q = eo(prog(lt, 0, .4))
    pill(d, CX, 400, title, F("black", 52), col(WHITE, 255 * q), col((12, 16, 30), 255 * q), outline=col(c))
    for i, it in enumerate(items):
        a = eo(prog(lt, .4 + i * .9, .9 + i * .9))
        y = 600 + i * 220
        card(d, 90, y - 80, 990, y + 80, c, 255 * a)
        check(d, 170, y, 34, col(c, 255 * a), w=14, p=prog(lt, .7 + i * .9, 1.2 + i * .9))
        text(d, (240, y), it, F("anton", 74), col(WHITE, 255 * a), anchor="lm", spacing=2)

def s_safe1(d, fx, lt, dur, subs):
    checklist(d, lt, "  STAY SAFE  ", ["PATCH NOW", "SAVE YOUR LOGS FIRST"])
    return {"warp": 1.0}

def s_safe2(d, fx, lt, dur, subs):
    checklist(d, lt, "  THEN  ", ["ROTATE PASSWORDS", "ROTATE CERTIFICATES", "ASK YOUR IT TEAM"], c=CYAN)
    return {"warp": 1.0}

V1S = {"hook": s_hook, "what": s_what, "score": s_score, "noauth": s_noauth, "impact": s_impact,
       "exploited": s_exploited, "unknown": s_unknown, "cisa": s_cisa, "nofix": s_nofix, "affected": s_affected,
       "safe1": s_safe1, "safe2": s_safe2,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
