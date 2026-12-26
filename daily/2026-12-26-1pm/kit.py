import math, random
from PIL import ImageDraw
from engine import *

CX = W / 2

def sc_sign(d, fx, lt, dur, subs, part):
    p = eo(prog(lt, 0, .6))
    rings(d, CX, 760, lt, CYAN, n=3, rmax=480, period=2.2, w=3)
    d.line([(CX - 380 * p, 900), (CX + 380 * p, 900)], fill=col(CYAN), width=5)
    name = "ANKIT JHA"; f = F("anton", 170)
    n = int(len(name) * clamp(prog(lt, 0.1, 0.9)) + .999)
    text(d, (CX, 770), name[:n], f, col(WHITE), spacing=10)
    q = eo(prog(lt, .9, 1.5))
    text(d, (CX, 990 + 30 * (1 - q)), "STAY TUNED FOR MORE", F("black", 60), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.5, 2.0))
    pill(d, CX, 1130, part, F("bold", 40), col(WHITE, 255 * q2), col(MAG, 230 * q2))
    for i in range(3):
        a = 0.3 + 0.7 * (math.sin(lt * 5 - i) > 0)
        d.ellipse([CX - 60 + i * 50 - 10, 1240 - 10, CX - 60 + i * 50 + 10, 1240 + 10], fill=col(GOLD, 255 * a * q2))
    return {"warp": 0.6, "nocap": True}

def curve_draw(d, x0, y0, x1, y1, p, k=8, colA=CYAN, colB=MAG, width=12, head=True, t=0):
    pts = []
    n = 160
    for i in range(int(n * p) + 1):
        x = i / n
        y = (math.exp(k * x) - 1) / (math.exp(k) - 1)
        pts.append((lerp(x0, x1, x), lerp(y0, y1, y), x))
    for i in range(1, len(pts)):
        c = mix(colA, colB, clamp((pts[i][2] - .6) / .4))
        d.line([pts[i - 1][:2], pts[i][:2]], fill=col(c), width=width)
    if head and pts:
        hx, hy = pts[-1][:2]; r = 20 + 6 * math.sin(t * 10)
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=col(WHITE))
        d.ellipse([hx - r * 2, hy - r * 2, hx + r * 2, hy + r * 2], outline=col(colB, 160), width=4)
    return pts[-1][:2] if pts else (x0, y0)

def v1_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 720), "ELON MUSK", F("anton", int(230 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .9, 1.3))
    if q > 0:
        text(d, (CX, 900 + 40 * (1 - q)), "MADE A CLAIM", F("anton", 120), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.7, 2.1))
    if q2 > 0:
        text(d, (CX, 1050), "THAT SHOOK TECH", F("black", 62), col(GOLD, 255 * q2), spacing=4)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}

def blackhole(d, cx, cy, lt, R=170, spin=1.0):
    for front_pass in (False, True):
        r = random.Random(3)
        for i in range(420):
            rad = R * (1.25 + r.random() ** 1.6 * 2.3)
            ang = r.random() * math.tau + lt * spin * (2.4 * R / rad)
            x = cx + math.cos(ang) * rad; y = cy + math.sin(ang) * rad * 0.28
            front = math.sin(ang) > 0
            c = mix(GOLD, ORANGE, r.random()) if rad < R * 2.2 else mix(ORANGE, MAG, r.random())
            s = 2 + r.random() * 4
            if front == front_pass: d.ellipse([x - s, y - s, x + s, y + s], fill=col(c, 230 if front else 200))
        if not front_pass:
            d.ellipse([cx - R * 1.08, cy - R * 1.08, cx + R * 1.08, cy + R * 1.08], outline=col((255, 230, 180)), width=10)
            d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(0, 0, 0, 255))

def v1_quote(d, fx, lt, dur, subs):
    blackhole(d, CX, 760, lt + 3, R=150 + 20 * eo(prog(lt, 0, 1)), spin=1.5)
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 400), "WELCOME TO THE", F("black", 64), col(WHITE, 255 * q), spacing=10)
    s = eback(prog(lt, .25, .7))
    if s > 0:
        text(d, (CX, 1130), "SINGULARITY", F("anton", int(180 * s)), col(GOLD), spacing=int(4 + 20 * (1 - s)))
    return {"warp": 4.0}

def v1_tweet(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    y0 = 430 + 80 * (1 - q)
    text(d, (CX, 360), "THE POST  ·  NOV 22, 2026", F("bold", 38), col(GREY, 255 * q), spacing=3)
    d.rounded_rectangle([70, y0, 1010, y0 + 640], radius=34, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=4)
    d.ellipse([120, y0 + 50, 230, y0 + 160], fill=col((40, 50, 80), 255 * q))
    text(d, (175, y0 + 105), "EM", F("black", 44), col(WHITE, 255 * q))
    d.text((260, y0 + 82), "Elon Musk", font=F("black", 50), fill=col(WHITE, 255 * q), anchor="lm")
    d.text((260, y0 + 135), "@elonmusk · 11:26 UTC", font=F("semi", 36), fill=col(GREY, 255 * q), anchor="lm")
    body = "Unequivocal super intelligence has arrived. Welcome to the Singularity."
    n = int(len(body) * prog(lt, .4, 3.6))
    shown = body[:n]
    f = F("bold", 60); lines, cur = [], ""
    for w in shown.split(" "):
        tst = (cur + " " + w).strip()
        if d.textlength(tst, font=f) > 820: lines.append(cur); cur = w
        else: cur = tst
    lines.append(cur)
    for i, ln in enumerate(lines):
        d.text((120, y0 + 230 + i * 78), ln, font=f, fill=col(WHITE, 255 * q), anchor="lm")
    if n < len(body) and int(lt * 3) % 2 == 0 and lines:
        x = 120 + d.textlength(lines[-1], font=f) + 6
        d.rectangle([x, y0 + 200 + (len(lines) - 1) * 78, x + 6, y0 + 262 + (len(lines) - 1) * 78], fill=col(CYAN))
    v = eo(prog(lt, 2.2, 4.4)) * 2.6
    if lt > 2.2:
        d.line([(120, y0 + 560), (960, y0 + 560)], fill=col((50, 60, 90)), width=2)
        d.text((120, y0 + 600), f"{v:.1f}M views", font=F("black", 46), fill=col(GOLD), anchor="lm")
        d.text((960, y0 + 600), "next day", font=F("semi", 36), fill=col(GREY), anchor="rm")
    return {"warp": 0.8}

def v1_what(d, fx, lt, dur, subs):
    pulse = 1 + .05 * math.sin(lt * 8)
    for i, rr in enumerate([260, 330, 400]):
        a0 = lt * (60 + i * 40) * (1 if i % 2 else -1)
        for k in range(12):
            st = a0 + k * 30
            d.arc([CX - rr, 760 - rr, CX + rr, 760 + rr], st, st + 16, fill=col([CYAN, MAG, GOLD][i], 200), width=6)
    s = eback(prog(lt, 0, .4))
    text(d, (CX, 790), "?", F("anton", int(420 * s * pulse)), col(WHITE))
    q = eo(prog(lt, .3, .7))
    text(d, (CX, 1240), "WHAT IS THE SINGULARITY", F("black", 58), col(WHITE, 255 * q), spacing=2)
    return {"warp": 1.2}

def v1_curve(d, fx, lt, dur, subs):
    x0, y0, x1, y1 = 150, 1180, 950, 420
    q = eo(prog(lt, 0, .4))
    d.line([(x0, y0), (x1 + 20, y0)], fill=col(GREY, 255 * q), width=4)
    d.line([(x0, y0), (x0, y1 - 40)], fill=col(GREY, 255 * q), width=4)
    d.text((x1 + 10, y0 + 50), "TIME", font=F("bold", 36), fill=col(GREY, 255 * q), anchor="rm")
    d.text((x0 + 20, y1 - 40), "PROGRESS", font=F("bold", 36), fill=col(GREY, 255 * q), anchor="lm")
    bend = subs[1] if len(subs) > 1 else dur * .6
    p = .78 * eio(prog(lt, .3, bend)) + .22 * eo(prog(lt, bend, dur - .2))
    curve_draw(d, x0, y0, x1, y1, p, t=lt)
    for lab, xx in (("10,000 BC", 0.0), ("1900", .62), ("2026", 1.0)):
        if p >= xx - .01:
            d.text((lerp(x0, x1, xx), y0 + 50), lab, font=F("bold", 32), fill=col(WHITE), anchor="mm" if xx > 0 else "lm")
    if lt < bend:
        text(d, (CX + 60, 980), "CRAWLING...", F("black", 56), col(CYAN, 200))
    else:
        q2 = eback(prog(lt, bend, bend + .4))
        text(d, (600, 560), "THEN IT BENDS", F("anton", int(96 * q2)), col(MAG))
    return {"warp": 0.6 + 3 * prog(lt, bend, dur)}

def v1_define(d, fx, lt, dur, subs):
    base_y = 1180; hl = 760
    ph = eo(prog(lt, 0, .8)); pa = eio(prog(lt, .6, 2.4))
    hh = (base_y - hl) * ph; ah = (base_y - 470) * pa
    d.rectangle([250, base_y - hh, 450, base_y], fill=col(CYAN, 220))
    d.rectangle([630, base_y - ah, 830, base_y], fill=col(MAG, 230))
    for x in range(150, 940, 40): d.line([(x, hl), (x + 20, hl)], fill=col(WHITE, 200), width=4)
    d.text((940, hl - 30), "HUMAN LEVEL", font=F("bold", 30), fill=col(WHITE), anchor="rm")
    text(d, (350, base_y + 50), "HUMANS", F("black", 46), col(CYAN))
    text(d, (730, base_y + 50), "AI", F("black", 46), col(MAG))
    if pa > .55:
        q = eback(prog(lt, 1.6, 2.0))
        pill(d, 730, base_y - ah - 60, "SMARTER", F("black", int(44 * max(q, .01))), col(WHITE), col(MAG))
    q3 = eo(prog(lt, 3.0, 3.5))
    if q3 > 0:
        cx, cy, r = 350, 470, 60
        a = lt * 300
        d.arc([cx - r, cy - r, cx + r, cy + r], a, a + 290, fill=col(GOLD, 255 * q3), width=12)
        ex = cx + r * math.cos(math.radians(a + 290)); ey = cy + r * math.sin(math.radians(a + 290))
        d.ellipse([ex - 14, ey - 14, ex + 14, ey + 14], fill=col(GOLD, 255 * q3))
        text(d, (cx, cy + 120), "IMPROVES", F("black", 50), col(GOLD, 255 * q3), spacing=3)
        text(d, (cx, cy + 180), "ITSELF", F("black", 50), col(GOLD, 255 * q3), spacing=3)
    return {"warp": 1.0}

def v1_loop(d, fx, lt, dur, subs):
    cx, cy, R = CX, 800, 330
    n = 8
    ang = 2 * math.pi * (math.exp(lt * 0.62) - 1) / 1.4
    for i in range(n):
        a = -math.pi / 2 + i * math.tau / n
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        da = (ang - (i * math.tau / n)) % math.tau
        lit = math.exp(-da * 1.4)
        c = mix((60, 70, 110), CYAN, lit)
        d.ellipse([x - 52, y - 52, x + 52, y + 52], fill=col((12, 16, 30)), outline=col(c), width=6)
        text(d, (x, y), "AI", F("black", 38), col(c))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col((60, 70, 110), 120), width=3)
    for k in range(14):
        a2 = ang - math.pi / 2 - k * 0.05 * min(3, 1 + lt * .4)
        tx, ty = cx + R * math.cos(a2), cy + R * math.sin(a2)
        s = 22 - k * 1.3
        d.ellipse([tx - s, ty - s, tx + s, ty + s], fill=col(MAG, 255 - k * 16))
    gen = max(1, int(2 ** (ang / math.tau)))
    text(d, (cx, cy - 95), "AI GENERATION", F("bold", 38), col(GREY))
    text(d, (cx, cy + 20), f"{gen:,}", F("anton", 130), col(WHITE))
    sp = 2 ** int(ang / math.tau)
    pill(d, cx, 1250, f"SPEED  x{sp:,}", F("black", 48), col(DARK), col(GOLD))
    return {"warp": 1 + lt * .6}

def v1_history(d, fx, lt, dur, subs):
    t2 = subs[1] if len(subs) > 1 else dur * .6
    d.line([(170, 380), (170, 380 + 900 * eo(prog(lt, 0, 1.2)))], fill=col((70, 80, 120)), width=6)
    cards = [(0.1, 420, "1965", "I. J. GOOD", "“Intelligence explosion”", CYAN),
             (t2, 720, "2045", "RAY KURZWEIL", "Predicted the Singularity", MAG),
             (dur - 0.9, 1020, "2026", "ELON MUSK", "“It's already here”", GOLD)]
    for st, y, yr, who, what, c in cards:
        q = eo(prog(lt, st, st + .45))
        if q <= 0: continue
        x = 230 + 200 * (1 - q)
        d.ellipse([170 - 20, y + 110 - 20, 170 + 20, y + 110 + 20], fill=col(c))
        d.rounded_rectangle([x, y, x + 790, y + 220], radius=26, fill=(14, 18, 32, int(240 * q)), outline=col(c, 255 * q), width=4)
        d.text((x + 40, y + 70), yr, font=F("anton", 96), fill=col(c, 255 * q), anchor="lm")
        d.text((x + 290, y + 70), who, font=F("black", 46), fill=col(WHITE, 255 * q), anchor="lm")
        d.text((x + 40, y + 165), what, font=F("semi", 44), fill=col(WHITE, 230 * q), anchor="lm")
    return {"warp": 0.7}

def v1_now(d, fx, lt, dur, subs):
    s = eo(prog(lt, 0, .25))
    text(d, (CX, 620), "2045", F("anton", 230), col(GREY, 255 * s))
    st = eo(prog(lt, .35, .55))
    if st > 0: d.line([(250, 640), (250 + 580 * st, 600)], fill=col(RED), width=22)
    q = eback(prog(lt, .6, 1.0))
    if q > 0:
        text(d, (CX, 960), "2026", F("anton", int(330 * q)), col(GOLD))
        pill(d, CX, 1200, "ALREADY HERE?", F("black", 54), col(WHITE), col(MAG))
    sh = int(18 * clamp(1 - (lt - .6) / .5)) if lt > .6 else 0
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)) if sh else (0, 0), "warp": 3.0}

CODE = ["$ ai.solve --problem 'open_conjecture'", "> searching proof space ...", "> lemma 1 verified ✓",
        "> lemma 2 verified ✓", "$ ai.build --app 'full_stack'", "> writing 48 modules ...", "> tests passed 1,204/1,204",
        "> deployed ✓", "$ ai.next --improve self"]
def v1_why(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .35))
    text(d, (CX, 400), "WHY NOW?", F("anton", 120), col(WHITE, 255 * q), spacing=4)
    y0 = 500
    d.rounded_rectangle([70, y0, 1010, y0 + 640], radius=24, fill=(8, 12, 20, 245), outline=col(GREEN, 200), width=3)
    for i, c in enumerate([RED, GOLD, GREEN]): d.ellipse([110 + i * 40, y0 + 28, 134 + i * 40, y0 + 52], fill=col(c))
    chars = int(lt * 46)
    yy = y0 + 100; f = F("mono", 34); s = ""
    for ln in CODE:
        if chars <= 0: break
        s = ln[:chars]; chars -= len(ln) + 4
        c = GREEN if ln.startswith(">") else WHITE
        d.text((110, yy), s, font=f, fill=col(c), anchor="lm"); yy += 58
    if int(lt * 3) % 2 == 0: d.rectangle([110 + (d.textlength(s, font=f) if chars < 0 else 0), yy - 80, 128 + (d.textlength(s, font=f) if chars < 0 else 0), yy - 38], fill=col(GREEN))
    for i, (lab, st) in enumerate((("MATH", 1.4), ("CODE", 3.2))):
        b = eback(prog(lt, st, st + .35))
        if b > 0:
            pill(d, 330 + i * 420, 1240, f"{lab}  ✓", F("black", int(56 * b)), col(DARK), col(GREEN))
    return {"warp": 1.4}

def v1_catch(d, fx, lt, dur, subs):
    a = .5 + .5 * math.sin(lt * 10)
    d.rectangle([0, 0, W, H], outline=col(RED, 120 + 120 * a), width=26)
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 470), "THE CATCH", F("anton", int(170 * q)), col(RED), spacing=6)
    rows = [("MODEL NAMED", .9), ("TEST GIVEN", 2.1)]
    for i, (lab, st) in enumerate(rows):
        p = eo(prog(lt, st, st + .35))
        if p <= 0: continue
        y = 760 + i * 230
        d.rounded_rectangle([110, y - 85, 970, y + 85], radius=24, fill=(30, 8, 12, int(240 * p)), outline=col(RED, 255 * p), width=4)
        d.text((170, y), lab, font=F("black", 64), fill=col(WHITE, 255 * p), anchor="lm")
        cross(d, 880, y, 38 * p, col(RED), w=16)
    return {"warp": 0.5, "tint": (70, 0, 0)}

def v1_outro(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    text(d, (CX, 520), "IS HE RIGHT?", F("anton", int(150 * q)), col(WHITE), spacing=4)
    st = 1.5
    p = eo(prog(lt, st, st + .45))
    if p > 0:
        y = 760 + 60 * (1 - p)
        d.rounded_rectangle([110, y, 970, y + 460], radius=30, fill=(14, 18, 32, int(245 * p)), outline=col(MAG, 255 * p), width=5)
        d.text((170, y + 90), "PART 2", font=F("anton", 110), fill=col(MAG, 255 * p), anchor="lm")
        arrow(d, 560, y + 95, 880 + 20 * math.sin(lt * 8), y + 95, col(MAG, 255 * p), w=14, head=44)
        for i, it in enumerate(["THE CRITICS", "WHAT IT MEANS FOR YOUR JOB"]):
            pi = eo(prog(lt, st + .5 + i * .6, st + .9 + i * .6))
            d.ellipse([170, y + 225 + i * 110 - 14, 198, y + 225 + i * 110 + 14], fill=col(GOLD, 255 * pi))
            d.text((225, y + 225 + i * 110), it, font=F("black", 48), fill=col(WHITE, 255 * pi), anchor="lm")
    return {"warp": 1.0}

V1S = {"hook": v1_hook, "quote": v1_quote, "tweet": v1_tweet, "what": v1_what, "curve": v1_curve,
       "define": v1_define, "loop": v1_loop, "history": v1_history, "now": v1_now, "why": v1_why,
       "catch": v1_catch, "outro": v1_outro, "sign": lambda *a: sc_sign(*a, "PART 1 OF 2")}
