from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"


def _tile(d, cx, cy, p, abbr, name, c):
    if p <= 0:
        return
    dy = 30 * (1 - p)
    d.rounded_rectangle([cx - 170, cy - 105 + dy, cx + 170, cy + 105 + dy], radius=26,
                        fill=(14, 18, 32, int(245 * p)), outline=col(c, 255 * p), width=4)
    d.text((cx, cy - 22 + dy), abbr, font=F("anton", 96), fill=col(c, 255 * p), anchor="mm")
    d.text((cx, cy + 62 + dy), name, font=F("semi", 30), fill=col(WHITE, 230 * p), anchor="mm")


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    s = eback(prog(lt, 0, .35))
    glitch_text(d, (CX, 690), "4", F("anton", int(430 * (0.6 + .4 * s))), col(WHITE), lt, amt=1.4 - lt * .3)
    q = eo(prog(lt, .6, 1.0))
    if q > 0:
        text(d, (CX, 960 + 40 * (1 - q)), "STATES", F("anton", 150), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 1.3, 1.7))
    if q2 > 0:
        text(d, (CX, 1110), "SUE THE TOP A.I. LABS", F("black", 58), col(GOLD, 255 * q2), spacing=2)
    sh = int(16 * max(0, 1 - lt / 1.2))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.2, "tint": (60, 0, 0)}


def s_who(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 400), "FEDERAL COURT", F("bold", 44), col(GREY, 255 * q), spacing=4)
    pill(d, CX, 480, "DEC 16", F("black", 46), col(DARK), col(GOLD, 255 * q))
    tiles = [(CX - 185, 720, "RI", "RHODE ISLAND", CYAN), (CX + 185, 720, "KY", "KENTUCKY", MAG),
             (CX - 185, 980, "NM", "NEW MEXICO", GOLD), (CX + 185, 980, "NH", "NEW HAMPSHIRE", GREEN)]
    for i, (x, y, ab, nm, c) in enumerate(tiles):
        _tile(d, x, y, eo(prog(lt, .3 + i * .35, .75 + i * .35)), ab, nm, c)
    return {"warp": 1.0}


def s_defs(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    text(d, (CX, 400), "DEFENDANTS", F("bold", 44), col(GREY, 255 * q), spacing=4)
    names = [("OPENAI", CYAN), ("ANTHROPIC", CYAN), ("GOOGLE", CYAN), ("META", CYAN),
             ("SPACEX", CYAN), ("DEEPSEEK", MAG)]
    for i, (nm, c) in enumerate(names):
        p = eback(prog(lt, .2 + i * .3, .6 + i * .3))
        if p <= 0:
            continue
        y = 530 + i * 120
        dx = 260 * (1 - eo(prog(lt, .2 + i * .3, .6 + i * .3)))
        pill(d, CX + dx, y, nm, F("black", 50), col(WHITE), col((14, 18, 32), 245 * min(1, p)), outline=col(c, 255 * min(1, p)))
    return {"warp": 1.0}


def s_ask(d, fx, lt, dur, subs):
    d.rounded_rectangle([CX - 300, 560, CX + 300, 720], radius=30, fill=(14, 18, 32, 245), outline=col(CYAN), width=4)
    text(d, (CX, 640), "HIGH-RISK A.I.", F("anton", 100), col(WHITE), spacing=3)
    p = eo(prog(lt, .2, 1.3))
    for x in range(180, 920, 70):
        d.rectangle([x, 780, x + 22, 780 + 330 * p], fill=col(GOLD, 230))
    d.rectangle([150, 780 + 330 * p - 10, 930, 780 + 330 * p + 10], fill=col(GOLD, 230))
    q = eback(prog(lt, 1.5, 1.9))
    if q > 0:
        pill(d, CX, 1200, "UNTIL VERIFIED", F("black", int(54 * max(q, .01))), col(DARK), col(GOLD))
    return {"warp": 1.0}


def s_money(d, fx, lt, dur, subs):
    s = eback(prog(lt, 0, .35))
    text(d, (CX, 680), "$", F("anton", int(420 * s)), col(GOLD, 255 * min(1, s)))
    p = eo(prog(lt, .6, 1.1))
    if p > 0:
        cross(d, CX, 680, 220 * p, col(RED), w=28)
    q = eo(prog(lt, 1.5, 1.9))
    if q > 0:
        pill(d, CX, 1080, "NO PENALTIES", F("black", 56), col(DARK), col(CYAN, 255 * q))
    q2 = eo(prog(lt, 2.4, 2.8))
    if q2 > 0:
        pill(d, CX, 1210, "NOT ANTI-AI", F("black", 56), col(WHITE), col(MAG, 255 * q2))
    return {"warp": 1.0}


def s_filing(d, fx, lt, dur, subs):
    n = int(111 * eo(prog(lt, 0, 1.3)))
    text(d, (CX, 600), f"{n}", F("anton", 300), col(CYAN))
    q = eo(prog(lt, 1.0, 1.4))
    text(d, (CX, 800), "PAGE COMPLAINT", F("black", 52), col(WHITE, 255 * q), spacing=3)
    q2 = eo(prog(lt, 1.6, 2.0))
    d.rounded_rectangle([120, 1000, 960, 1080], radius=40, outline=col(GREY, 255 * q2), width=4)
    frac = 0.10 * eo(prog(lt, 2.2, 3.4))
    if frac > 0:
        d.rounded_rectangle([120, 1000, 120 + 840 * frac, 1080], radius=40, fill=col(MAG, 255 * q2))
    text(d, (CX, 950), "COMPUTING POWER", F("bold", 40), col(GREY, 255 * q2), spacing=3)
    text(d, (CX, 1140), "10% TO SAFETY", F("black", 56), col(MAG, 255 * q2), spacing=2)
    return {"warp": 1.0}


def s_formella(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .4))
    d.rounded_rectangle([70, 560, 1010, 1010], radius=30, fill=(14, 18, 32, int(245 * q)), outline=col(CYAN, 255 * q), width=4)
    d.text((110, 640), "JOHN FORMELLA", font=F("anton", 96), fill=col(WHITE, 255 * q), anchor="lm")
    d.text((110, 800), "NEW HAMPSHIRE", font=F("black", 56), fill=col(CYAN, 255 * q), anchor="lm")
    d.text((110, 880), "ATTORNEY GENERAL", font=F("black", 56), fill=col(CYAN, 255 * q), anchor="lm")
    q2 = eback(prog(lt, 1.2, 1.6))
    if q2 > 0:
        pill(d, CX, 1160, "CATASTROPHIC", F("black", int(70 * max(q2, .01))), col(WHITE), col(RED))
    return {"warp": 1.0}


def s_joint(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    pill(d, CX, 560, "AI COMPANIES", F("black", 54), col(WHITE, 255 * q), col(CYAN, 255 * q))
    arrow(d, CX, 620, CX, 780, col(GREY, 255 * q), w=10, head=34)
    p = eo(prog(lt, .8, 1.4))
    if p > 0:
        d.ellipse([CX - 130, 800, CX + 130, 1060], outline=col(GOLD, 255 * p), width=12)
    q2 = eo(prog(lt, 1.9, 2.4))
    if q2 > 0:
        cross(d, CX, 930, 170 * q2, col(RED), w=26)
    text(d, (CX, 1160), "NOT THEIR OWN INSPECTORS", F("black", 46), col(WHITE, 255 * q2), spacing=2)
    return {"warp": 1.0}


def s_anthropic(d, fx, lt, dur, subs):
    q = eo(prog(lt, 0, .3))
    pill(d, CX, 520, "ANTHROPIC", F("black", 60), col(WHITE, 255 * q), col(MAG, 255 * q))
    p1 = eo(prog(lt, .5, 1.1))
    check(d, CX - 220, 770, 110, col(GREEN), w=22, p=p1)
    text(d, (CX - 220, 980), "OVERSIGHT", F("black", 46), col(GREEN, 255 * p1))
    p2 = eo(prog(lt, 1.6, 2.2))
    if p2 > 0:
        cross(d, CX + 220, 770, 100 * p2, col(RED), w=22)
    text(d, (CX + 220, 980), "THE CLAIMS", F("black", 46), col(RED, 255 * p2))
    return {"warp": 1.0}


def s_why(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    d.rounded_rectangle([CX - 220, 620, CX + 220, 920], radius=30, fill=(10, 13, 24, 245), outline=col(CYAN, 255 * p), width=5)
    text(d, (CX, 770), "MODEL", F("anton", 110), col(WHITE, 255 * p), spacing=3)
    lk = eo(prog(lt, .6, 1.2))
    y = 1010 - 40 * (1 - lk)
    d.arc([CX - 55, y - 110, CX + 55, y - 10], 180, 360, fill=col(GOLD, 255 * lk), width=16)
    d.rectangle([CX - 75, y - 20, CX + 75, y + 110], fill=col(GOLD, 255 * lk))
    q = eback(prog(lt, 1.6, 2.0))
    if q > 0:
        pill(d, CX, 1230, "COURT LIMITS", F("black", int(54 * max(q, .01))), col(WHITE), col(MAG))
    return {"warp": 1.0}


def s_q(d, fx, lt, dur, subs):
    q = eback(prog(lt, 0, .35))
    rings(d, CX, 740, lt, CYAN, n=3, rmax=420, period=1.6, w=4)
    glitch_text(d, (CX, 740), "PAUSE", F("anton", int(190 * max(q, .01))), col(WHITE), lt, amt=1.0)
    p = eo(prog(lt, 1.2, 1.7))
    if p > 0:
        text(d, (CX, 1000), "BEFORE LAUNCH", F("black", 66), col(CYAN, 255 * p), spacing=3)
    return {"warp": 1.0}


def s_sign(*a):
    return sc_sign(*a, SERIES)


V1S = {"hook": s_hook, "who": s_who, "defs": s_defs, "ask": s_ask, "money": s_money,
       "filing": s_filing, "formella": s_formella, "joint": s_joint, "anthropic": s_anthropic,
       "why": s_why, "q": s_q, "sign": s_sign}
V2S = {}
