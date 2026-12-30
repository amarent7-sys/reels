import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"

def _wrap(d, s, f, maxw):
    lines, cur = [], ""
    for w in s.split(" "):
        tst = (cur + " " + w).strip()
        if d.textlength(tst, font=f) > maxw:
            lines.append(cur); cur = w
        else:
            cur = tst
    lines.append(cur)
    return lines

def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 780, lt, MAG, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 700), "CALLED", F("anton", int(200 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.2 - lt * .2)
    q = eo(prog(lt, .6, 1.0))
    if q > 0:
        text(d, (CX, 880 + 30 * (1 - q)), "HUMANS", F("anton", 190), col(GOLD, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.4, 1.9))
    if q2 > 0:
        text(d, (CX, 1070), "STUPID", F("anton", 190), col(RED, 255 * q2), spacing=6)
    sh = int(14 * max(0, 1 - lt / 1.0))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (50, 0, 0)}

def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4)); y0 = 430 + 60 * (1 - q)
    d.rounded_rectangle([110, y0, 970, y0 + 700], radius=36, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=4)
    d.ellipse([170, y0 + 70, 410, y0 + 310], fill=col((40, 50, 80), 255 * q), outline=col(CYAN, 255 * q), width=5)
    text(d, (290, y0 + 190), "AW", F("anton", 120), col(WHITE, 255 * q))
    d.text((470, y0 + 150), "Alexandr Wang", font=F("black", 62), fill=col(WHITE, 255 * q), anchor="lm")
    d.text((470, y0 + 230), "Chief A.I. Officer, Meta", font=F("semi", 40), fill=col(CYAN, 255 * q), anchor="lm")
    q2 = eo(prog(lt, .8, 1.2))
    d.line([(170, y0 + 400), (910, y0 + 400)], fill=col((50, 60, 90), 255 * q), width=2)
    d.text((170, y0 + 470), "AGE", font=F("bold", 40), fill=col(GREY, 255 * q2), anchor="lm")
    n = int(29 * eo(prog(lt, 1.0, 2.0)))
    text(d, (540, y0 + 580), str(n), F("anton", 220), col(GOLD, 255 * q2))
    return {"warp": 0.7}

def s_retreat(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    cx, cy = CX, 760
    pill(d, CX, 380, "PRIVATE RETREAT  ·  SUMMER", F("bold", 40), col(WHITE, 255 * q), col(MAG, 230 * q))
    d.ellipse([cx - 220, cy - 220, cx + 220, cy + 220], outline=col(CYAN, 200 * q), width=6)
    for i in range(10):
        a = i / 10 * math.tau + lt * 0.2
        x = cx + math.cos(a) * 290 * q; y = cy + math.sin(a) * 290 * q
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=col(MAG, 255 * q))
    d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], fill=col(GOLD, 255 * q))
    p = prog(lt, .5, 2.5)
    if p > 0:
        d.arc([cx - 360, cy - 360, cx + 360, cy + 360], -90, -90 + 360 * p, fill=col(GOLD), width=14)
    n = int(45 * p)
    text(d, (CX, 1190), f"{n} MIN", F("anton", 120), col(WHITE))
    return {"warp": 0.8}

def s_record(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    pill(d, CX, 420, "  AUDIO OBTAINED  ", F("bold", 44), col(WHITE, 255 * q), col(MAG, 230 * q))
    for i in range(48):
        x = 90 + i * 19
        h = (60 + 240 * abs(math.sin(lt * 6 + i * 0.5)) * (0.5 + 0.5 * math.sin(i * 0.3))) * q
        d.rounded_rectangle([x, 800 - h / 2, x + 11, 800 + h / 2], radius=5, fill=col(CYAN if i % 2 else MAG, 230 * q))
    s = eback(prog(lt, .8, 1.3))
    if s > 0:
        check(d, CX, 1040, 70 * min(1, s), GREEN, w=14, p=1)
        text(d, (CX, 1160), "VERIFIED", F("anton", 96), col(GREEN, 255 * min(1, s)), spacing=4)
    q2 = eo(prog(lt, 1.2, 1.7))
    text(d, (CX, 1260), "THE NEW YORK TIMES", F("bold", 40), col(GREY, 255 * q2), spacing=3)
    return {"warp": 0.8}

def s_quote(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (150, 470), '"', F("anton", 300), col(GOLD, 255 * q))
    line = "A.I. is definitely going to be better at building businesses than humans."
    n = int(len(line) * prog(lt, .3, 2.8))
    f = F("black", 66)
    lines = _wrap(d, line[:n], f, 840)
    for i, ln in enumerate(lines):
        d.text((120, 640 + i * 92), ln, font=f, fill=col(WHITE), anchor="lm")
    q2 = eo(prog(lt, 2.8, 3.4))
    if q2 > 0:
        d.text((120, 1000), "ALEXANDR WANG, PRIVATE RETREAT", font=F("bold", 38), fill=col(GOLD, 255 * q2), anchor="lm")
    return {"warp": 0.6}

def s_replace(d, fx, lt, dur, subs):
    p = eo(prog(lt, .2, 1.2))
    d.text((90, 740), "HUMAN WORKERS", font=F("black", 56), fill=col(GREY), anchor="lm")
    L1 = 900 * (1 - 0.75 * p)
    d.rounded_rectangle([90, 790, 90 + L1, 850], radius=14, fill=col(GREY, 200))
    d.text((90, 1000), "A.I.", font=F("black", 56), fill=col(CYAN), anchor="lm")
    L2 = 900 * (0.25 + 0.75 * p)
    d.rounded_rectangle([90, 1050, 90 + L2, 1110], radius=14, fill=col(MAG, 230))
    q = eo(prog(lt, 1.0, 1.6))
    if q > 0:
        text(d, (CX, 1200), "REPLACE", F("anton", 110), col(GOLD, 255 * q), spacing=6)
    return {"warp": 0.9}

def s_contrast(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    d.rounded_rectangle([70, 520, 500, 1080], radius=30, fill=(14, 18, 32, int(240 * q)), outline=col(CYAN, 255 * q), width=4)
    d.rounded_rectangle([580, 520, 1010, 1080], radius=30, fill=(14, 18, 32, int(240 * q)), outline=col(MAG, 255 * q), width=4)
    text(d, (285, 600), "ZUCKERBERG", F("black", 44), col(CYAN, 255 * q))
    text(d, (285, 700), "EMPOWER", F("anton", 84), col(WHITE, 255 * q))
    text(d, (285, 790), "WORKERS", F("anton", 84), col(WHITE, 255 * q))
    text(d, (285, 960), "PUBLIC PITCH", F("bold", 36), col(GREY, 255 * q))
    text(d, (795, 600), "WANG", F("black", 44), col(MAG, 255 * q))
    text(d, (795, 700), "REPLACE", F("anton", 84), col(WHITE, 255 * q))
    text(d, (795, 790), "WORKERS", F("anton", 84), col(WHITE, 255 * q))
    text(d, (795, 960), "PRIVATE TALK", F("bold", 36), col(GREY, 255 * q))
    s = eback(prog(lt, .8, 1.3))
    if s > 0:
        d.ellipse([500, 760, 580, 840], fill=col(GOLD, 255 * min(1, s)))
        text(d, (540, 800), "VS", F("black", 44), col(DARK, 255 * min(1, s)))
    return {"warp": 0.7}

def s_statement(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4)); y0 = 430
    d.rounded_rectangle([110, y0, 970, y0 + 540], radius=24, fill=(240, 242, 248, int(245 * q)))
    ink = (20, 24, 40, int(255 * q))
    text(d, (540, y0 + 90), "STATEMENT", F("black", 52), ink, spacing=4)
    line1 = "These excerpts are"
    n1 = int(len(line1) * prog(lt, .3, 1.0))
    d.text((160, y0 + 230), line1[:n1], font=F("bold", 56), fill=ink, anchor="lm")
    line2 = "clearly taken out of context."
    p2 = prog(lt, 1.3, 2.3)
    n2 = int(len(line2) * p2)
    w_full = d.textlength(line2, font=F("bold", 56))
    if p2 > 0:
        d.rectangle([156, y0 + 300, 156 + w_full * p2 + 8, y0 + 370], fill=(255, 204, 40, int(230 * q)))
    d.text((160, y0 + 335), line2[:n2], font=F("bold", 56), fill=ink, anchor="lm")
    q3 = eo(prog(lt, 2.6, 3.2))
    if q3 > 0:
        d.text((160, y0 + 480), "Wang, Meta's chief A.I. officer", font=F("semi", 38), fill=(70, 80, 110, int(255 * q3)), anchor="lm")
    return {"warp": 0.6}

def s_apology(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    pill(d, CX, 470, "  AFTER THE RECORDING  ", F("bold", 40), col(WHITE, 255 * q), col(CYAN, 200 * q))
    s = eback(prog(lt, .4, .9))
    if s > 0:
        text(d, (CX, 690), "I APOLOGIZE", F("anton", int(130 * min(1, s))), col(WHITE, 255 * min(1, s)), spacing=4)
    q2 = eo(prog(lt, 1.4, 1.9))
    if q2 > 0:
        text(d, (CX, 860), "TOTALLY DUMB", F("anton", 104), col(GOLD, 255 * q2), spacing=4)
    q3 = eo(prog(lt, 2.2, 2.7))
    if q3 > 0:
        text(d, (CX, 990), "AND WRONG", F("anton", 104), col(RED, 255 * q3), spacing=4)
    return {"warp": 0.7}

def s_mehta(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    pill(d, CX, 420, "  OFF-THE-RECORD EVENT  ", F("bold", 40), col(WHITE, 255 * q), col(MAG, 230 * q))
    text(d, (CX, 560), "DELIBERATE", F("anton", 110), col(WHITE, 255 * q), spacing=4)
    text(d, (CX, 680), "PROVOCATIVE", F("anton", 110), col(GOLD, 255 * q), spacing=4)
    root = (CX, 860)
    labels = [(230, "OUTRUN"), (540, "REPLACE"), (850, "REDISTRIBUTE")]
    for i, (x, lab) in enumerate(labels):
        pi = prog(lt, .8 + i * .25, 1.6 + i * .25)
        if pi > 0:
            ex = lerp(root[0], x, pi); ey = lerp(root[1], 1040, pi)
            d.line([root, (ex, ey)], fill=col(CYAN, 220), width=6)
        if pi >= 1:
            d.ellipse([x - 20, 1040 - 20, x + 20, 1040 + 20], fill=col(CYAN))
            q2 = eo(prog(lt, 1.6 + i * 0.15, 2.1 + i * 0.15))
            text(d, (x, 1130), lab, F("black", 40), col(WHITE, 255 * q2))
    d.ellipse([root[0] - 26, root[1] - 26, root[0] + 26, root[1] + 26], fill=col(GOLD, 255 * q))
    return {"warp": 0.8}

def s_takeaway(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    d.rounded_rectangle([200, 560, 880, 860], radius=50, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=6)
    d.polygon([(330, 858), (330, 930), (410, 858)], fill=col((14, 18, 32), 245 * q))
    for i in range(5):
        x = 300 + i * 90
        h = (60 + 90 * abs(math.sin(lt * 5 + i))) * q
        d.rounded_rectangle([x - 16, 710 - h / 2, x + 16, 710 + h / 2], radius=12, fill=col(CYAN if i % 2 else MAG, 255 * q))
    s = eback(prog(lt, .6, 1.1))
    if s > 0:
        text(d, (CX, 1020), "CANDID", F("anton", int(150 * min(1, s))), col(GOLD, 255 * min(1, s)), spacing=6)
    p = prog(lt, 1.5, 2.1)
    if p > 0:
        check(d, CX, 1170, 70, GREEN, w=16, p=p)
    return {"warp": 0.7}

def s_question(d, fx, lt, dur, subs):
    rings(d, CX, 700, lt, CYAN, n=3, rmax=420, period=1.8, w=3)
    pulse = 1 + .05 * math.sin(lt * 6)
    text(d, (CX, 700), "?", F("anton", int(360 * pulse)), col(WHITE))
    q = eo(prog(lt, .6, 1.1))
    if q > 0:
        text(d, (CX, 1000), "TRUST", F("black", 70), col(WHITE, 255 * q), spacing=4)
        text(d, (CX, 1110), "THEM?", F("anton", 150), col(GOLD, 255 * q), spacing=6)
    return {"warp": 1.0}

V1S = {
    "hook": s_hook, "who": s_who, "retreat": s_retreat, "record": s_record,
    "quote": s_quote, "replace": s_replace, "contrast": s_contrast,
    "statement": s_statement, "apology": s_apology, "mehta": s_mehta,
    "takeaway": s_takeaway, "question": s_question,
    "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY"),
}
V2S = {}
