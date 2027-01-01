import math
from PIL import ImageDraw
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "AI & TECH DAILY"


def _shield_pts(cx, top, bot):
    return [(cx, top), (cx + 200, top + 60), (cx + 200, top + 260), (cx, bot), (cx - 200, top + 260), (cx - 200, top + 60)]


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 430, "  BREAKING  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 760, lt, RED, n=4, rmax=520, period=1.2, w=5)
    k = int(min(5, eo(prog(lt, 0.1, 0.9)) * 5.99))
    glitch_text(d, (CX, 740), str(k), F("anton", 330), col(WHITE), lt, amt=1.3 - lt * .3)
    q = eo(prog(lt, 1.0, 1.4))
    if q > 0:
        text(d, (CX, 1010 + 30 * (1 - q)), "STATES", F("anton", 150), col(CYAN, 255 * q), spacing=8)
    q2 = eo(prog(lt, 1.5, 1.9))
    if q2 > 0:
        text(d, (CX, 1130), "DECLARE CYBER EMERGENCY", F("black", 54), col(GOLD, 255 * q2), spacing=2)
    sh = int(14 * max(0, 1 - lt / 1.0))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 3.0, "tint": (50, 0, 0)}


def s_what(d, fx, lt, dur, subs):
    text(d, (CX, 520), "THIS MONTH", F("black", 60), col(WHITE), spacing=6)
    codes = ["VA", "WY", "MD", "MO", "KS"]
    tw, gap = 168, 20
    x0 = CX - (5 * tw + 4 * gap) / 2
    for i, c in enumerate(codes):
        p = eback(prog(lt, 0.2 + i * 0.35, 0.6 + i * 0.35))
        x = x0 + i * (tw + gap)
        y = 700 - 20 * (1 - p)
        lit = prog(lt, 0.5 + i * 0.35, 0.9 + i * 0.35)
        d.rounded_rectangle([x, y, x + tw, y + 200], radius=22,
                            fill=col(mix((18, 22, 40), RED, lit), 255 * min(1, p)),
                            outline=col(RED, 255 * p), width=5)
        text(d, (x + tw / 2, y + 100), c, F("anton", 110), col(WHITE, 255 * p))
    q = eo(prog(lt, 2.2, 2.7))
    if q > 0:
        text(d, (CX, 1010), "FIFTH STATE", F("anton", 130), col(CYAN, 255 * q), spacing=6)
    q2 = eo(prog(lt, 2.8, 3.2))
    if q2 > 0:
        pill(d, CX, 1130, "OFFICIALS POINT TO A.I.", F("bold", 44), col(WHITE, 255 * q2), col(MAG, 230 * q2))
    return {"warp": 1.2}


def s_gov(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    d.rounded_rectangle([170, 600, 910, 1010], radius=30, fill=col((14, 18, 34), 235),
                        outline=col(CYAN, 255 * p), width=5)
    text(d, (CX, 520), "EXECUTIVE ORDER", F("bold", 46), col(GREY, 255 * p), spacing=4)
    days = int(eo(prog(lt, .2, .8)) * 45)
    text(d, (CX, 700), f"{days}-DAY", F("anton", 170), col(WHITE, 255 * p), spacing=6)
    text(d, (CX, 850), "EMERGENCY", F("bold", 56), col(CYAN, 255 * p), spacing=6)
    amt = int(12 * eo(prog(lt, 1.0, 1.8)))
    text(d, (CX, 955), f"UP TO ${amt}M", F("anton", 110), col(GOLD, 255 * p), spacing=4)
    q = eo(prog(lt, 2.2, 2.7))
    if q > 0:
        pill(d, CX, 1120, "NATIONAL GUARD ACTIVATED", F("bold", 42), col(WHITE, 255 * q), col(CYAN, 220 * q))
    return {"warp": 1.0}


def s_wy(d, fx, lt, dur, subs):
    text(d, (CX, 500), "WYOMING", F("anton", 120), col(WHITE), spacing=10)
    xs = [150, CX, 930]
    p = eo(prog(lt, 0.2, 1.0))
    d.line([(xs[0], 800), (xs[0] + (xs[2] - xs[0]) * p, 800)], fill=col(CYAN), width=8)
    dates = ["DEC 8", "DEC 20", "DEC 28"]
    notes = ["FIRST SIGNS", "PAYROLL HIT", "EMERGENCY"]
    for i, x in enumerate(xs):
        q = eback(prog(lt, 0.4 + i * 0.7, 0.8 + i * 0.7))
        if q <= 0:
            continue
        r = 28 * q
        c = GOLD if i == 2 else RED
        d.ellipse([x - r, 800 - r, x + r, 800 + r], fill=col(c), outline=col(WHITE), width=4)
        text(d, (x, 700), dates[i], F("anton", 72), col(WHITE, 255 * min(1, q)), spacing=3)
        text(d, (x, 900), notes[i], F("bold", 40), col(c, 255 * min(1, q)), spacing=2)
    return {"warp": 1.0}


def s_states(d, fx, lt, dur, subs):
    text(d, (CX, 480), "EARLIER THIS MONTH", F("bold", 48), col(GREY), spacing=4)
    names = ["MARYLAND", "MISSOURI", "KANSAS"]
    for i, n in enumerate(names):
        p = eback(prog(lt, 0.3 + i * 0.6, 0.7 + i * 0.6))
        y = 680 + i * 190
        if p <= 0:
            continue
        pill(d, CX - 40, y, n, F("anton", 96), col(WHITE, 255 * min(1, p)), col((30, 20, 50), 240 * min(1, p)),
             padx=46, pady=24, outline=col(RED, 255 * min(1, p)))
        check(d, CX + 270, y, 46, col(GREEN, 255 * min(1, p)), w=14, p=prog(lt, 0.9 + i * 0.6, 1.3 + i * 0.6))
    return {"warp": 1.0}


def s_cloud(d, fx, lt, dur, subs):
    text(d, (CX, 480), "CLOUDFLARE", F("bold", 52), col(GREY), spacing=6)
    val = int(3000 * eo(prog(lt, 0.3, 1.7)))
    text(d, (CX, 760), f"{val:,}%", F("anton", 220), col(GOLD), spacing=2)
    text(d, (CX, 930), "INCIDENT RESPONSE CALLS", F("bold", 46), col(WHITE), spacing=2)
    pill(d, CX, 985, "SINCE DEC 1", F("bold", 42), col(WHITE), col(MAG, 230))
    base = 1230
    for i in range(5):
        h = 40 + i * 30
        p = eo(prog(lt, 0.4 + i * 0.25, 1.0 + i * 0.25))
        x = 220 + i * 130
        d.rectangle([x, base - h * p, x + 80, base], fill=col(mix(CYAN, RED, i / 4), 230))
    return {"warp": 1.0}


def s_tools(d, fx, lt, dur, subs):
    pill(d, CX, 400, "AI AGENTS", F("bold", 48), col(WHITE), col(MAG, 240))
    labels = ["SCAN", "EXPLOIT", "ESCALATE", "STEAL DATA"]
    cols = [CYAN, ORANGE, GOLD, RED]
    for i, (lab, c) in enumerate(zip(labels, cols)):
        p = eback(prog(lt, 0.2 + i * 0.4, 0.6 + i * 0.4))
        y = 470 + i * 190
        if p <= 0:
            continue
        d.rounded_rectangle([290, y, 790, y + 120], radius=24, fill=col((18, 22, 40), 240),
                            outline=col(c, 255 * min(1, p)), width=5)
        text(d, (CX, y + 60), lab, F("anton", 80), col(WHITE, 255 * min(1, p)), spacing=4)
        if i < 3:
            q = prog(lt, 0.6 + i * 0.4, 0.9 + i * 0.4)
            if q > 0:
                arrow(d, CX, y + 126, CX, y + 126 + 60 * eo(q), col(c, 255 * q), w=8, head=22)
    return {"warp": 1.0}


def s_va(d, fx, lt, dur, subs):
    text(d, (CX, 500), "VIRGINIA", F("anton", 110), col(WHITE), spacing=8)
    for i, lab in enumerate(["UNEMPLOYMENT", "SOCIAL SERVICES"]):
        p = eback(prog(lt, 0.3 + i * 0.6, 0.7 + i * 0.6))
        y = 640 + i * 200
        if p <= 0:
            continue
        d.rounded_rectangle([170, y, 910, y + 150], radius=24, fill=col((18, 22, 40), 240),
                            outline=col(RED, 255 * min(1, p)), width=5)
        text(d, (CX - 60, y + 75), lab, F("anton", 90), col(WHITE, 255 * min(1, p)), spacing=3)
        cross(d, 820, y + 75, 38 * min(1, p), col(RED, 255 * min(1, p)), w=14)
    q = eo(prog(lt, 1.4, 1.9))
    if q > 0:
        pill(d, CX, 1080, "SYSTEMS HIT DEC 24-25", F("bold", 42), col(WHITE, 255 * q), col(RED, 230 * q))
    return {"warp": 1.0, "shake": (0, 0)}


def s_payroll(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    d.rounded_rectangle([230, 600, 850, 960], radius=30, fill=col((18, 22, 40), 240),
                        outline=col(CYAN, 255 * p), width=5)
    text(d, (CX, 680), "PAYROLL", F("anton", 140), col(WHITE, 255 * p), spacing=8)
    for i in range(3):
        d.rounded_rectangle([300, 780 + i * 36, 780, 800 + i * 36], radius=8, fill=col(GREY, 140 * p))
    q = eback(prog(lt, 1.0, 1.5))
    if q > 0:
        pill(d, CX, 1080, "BENEFIT PAYMENTS DELAYED", F("bold", 44), col(WHITE, 255 * min(1, q)), col(RED, 240 * min(1, q)))
    return {"warp": 1.0}


def s_fbi(d, fx, lt, dur, subs):
    pill(d, CX, 400, "FBI WARNING", F("bold", 48), col(WHITE), col(RED, 240))
    cx, cy, R = CX, 800, 260
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col(CYAN, 255), width=10)
    ang = -math.pi / 2 + lt * 2.2
    d.line([(cx, cy), (cx + math.cos(ang) * (R - 30), cy + math.sin(ang) * (R - 30))], fill=col(GOLD), width=10)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=col(GOLD))
    text(d, (CX, cy + 70), "< 3 HRS", F("anton", 120), col(WHITE), spacing=4)
    q = eo(prog(lt, 1.2, 1.7))
    if q > 0:
        text(d, (CX, 1160), "TO PRIVILEGED ACCESS", F("bold", 50), col(GOLD, 255 * q), spacing=3)
    return {"warp": 1.0}


def s_safe1(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    pts = _shield_pts(CX, 540, 1000)
    d.polygon(pts, fill=col((14, 30, 46), 240 * p), outline=col(CYAN, 255 * p))
    for i in range(len(pts)):
        d.line([pts[i], pts[(i + 1) % len(pts)]], fill=col(CYAN, 255 * p), width=8)
    check(d, CX, 760, 120, col(GREEN, 255 * p), w=24, p=prog(lt, 0.5, 1.1))
    q = eback(prog(lt, 1.2, 1.7))
    if q > 0:
        pill(d, CX, 1110, "MULTI-FACTOR SIGN-IN", F("bold", 46), col(DARK, 255 * min(1, q)), col(CYAN, 240 * min(1, q)))
    return {"warp": 1.0}


def s_safe2(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .4))
    d.rounded_rectangle([200, 580, 880, 960], radius=30, fill=col((18, 22, 40), 240), outline=col(GOLD, 255 * p), width=5)
    text(d, (CX, 660), "URGENT", F("anton", 150), col(RED, 255 * p), spacing=8)
    text(d, (CX, 810), "BENEFITS ON HOLD", F("bold", 56), col(WHITE, 255 * p), spacing=2)
    text(d, (CX, 890), "VERIFY NOW", F("bold", 56), col(WHITE, 255 * p), spacing=2)
    a = 1 if int(lt * 3) % 2 == 0 else .5
    q = eback(prog(lt, 1.0, 1.5))
    if q > 0:
        pill(d, CX, 1100, "SUSPICIOUS", F("black", 80), col(WHITE), col(RED, 255 * a * min(1, q)), padx=40, pady=18)
    return {"warp": 1.0}


def s_q(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, CYAN, n=3, rmax=480, period=2.0, w=4)
    q1 = eo(prog(lt, 0, .4))
    text(d, (CX, 560), "IS YOUR", F("anton", 150), col(WHITE, 255 * q1), spacing=6)
    s = eback(prog(lt, 0.4, 0.9))
    if s > 0:
        text(d, (CX, 780), "STATE", F("anton", int(210 * s)), col(CYAN), spacing=6)
    q2 = eback(prog(lt, 1.0, 1.5))
    if q2 > 0:
        text(d, (CX, 980), "NEXT?", F("anton", int(210 * q2)), col(GOLD), spacing=6)
    return {"warp": 1.5}


V1S = {
    "hook": s_hook,
    "what": s_what,
    "gov": s_gov,
    "wy": s_wy,
    "states": s_states,
    "cloud": s_cloud,
    "tools": s_tools,
    "va": s_va,
    "payroll": s_payroll,
    "fbi": s_fbi,
    "safe1": s_safe1,
    "safe2": s_safe2,
    "q": s_q,
    "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY"),
}
V2S = {}
