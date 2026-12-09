import math, random
from engine import *
from kit import sc_sign, curve_draw, blackhole, CX

SERIES = "CYBER THREAT WATCH"
PANEL = (14, 18, 32)


def title(d, s, y, size, c=WHITE, a=255, name="anton"):
    text(d, (CX, y), s, fit_font(d, s, name, 940, size), col(c, a))


def panel(d, box, c, a=1.0, r=26, w=4):
    d.rounded_rectangle(box, radius=r, fill=(*PANEL, int(242 * a)), outline=col(c, 255 * a), width=w)


def padlock(d, cx, cy, s, c=CYAN, a=255, open_=0.0):
    lift = 60 * open_ * s / 200
    w = max(8, int(s * .11))
    top = cy - s * .85 - lift
    d.arc([cx - s * .36, top, cx + s * .36, top + s * .72], 180, 360, fill=col(c, a), width=w)
    d.line([(cx - s * .36 + w / 2, top + s * .36), (cx - s * .36 + w / 2, cy - s * .2)], fill=col(c, a), width=w)
    d.line([(cx + s * .36 - w / 2, top + s * .36), (cx + s * .36 - w / 2, cy - s * .2 - lift)], fill=col(c, a), width=w)
    d.rounded_rectangle([cx - s * .55, cy - s * .22, cx + s * .55, cy + s * .62], radius=s * .1,
                        fill=(*PANEL, int(250 * a / 255)), outline=col(c, a), width=max(5, int(s * .045)))
    d.ellipse([cx - s * .1, cy + s * .04, cx + s * .1, cy + s * .24], fill=col(c, a))
    d.polygon([(cx - s * .05, cy + s * .18), (cx + s * .05, cy + s * .18), (cx + s * .09, cy + s * .42), (cx - s * .09, cy + s * .42)], fill=col(c, a))


def crack(d, pts, p, c=RED, w=12):
    if p <= 0: return
    n = len(pts) - 1
    shown = [pts[0]]
    for i in range(n):
        q = clamp(p * n - i)
        if q <= 0: break
        shown.append((lerp(pts[i][0], pts[i + 1][0], q), lerp(pts[i][1], pts[i + 1][1], q)))
    d.line(shown, fill=col(c), width=w, joint="curve")
    d.line(shown, fill=col(WHITE, 220), width=max(2, w // 3))


def agent(d, cx, cy, c, a=255, blink=0.0):
    d.line([(cx, cy - 70), (cx, cy - 105)], fill=col(c, a), width=6)
    d.ellipse([cx - 11, cy - 124, cx + 11, cy - 102], fill=col(c, a))
    panel(d, [cx - 90, cy - 70, cx + 90, cy + 70], c, a / 255, r=30, w=6)
    for dx in (-35, 35):
        d.ellipse([cx + dx - 14, cy - 22, cx + dx + 14, cy + 6 + 0 * blink], fill=col(c, a))
    d.rounded_rectangle([cx - 36, cy + 26, cx + 36, cy + 40], radius=7, fill=col(c, a * .7))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55


def hdr(d, s, c, lt, y=360):
    q = eo(prog(lt, 0, .35))
    pill(d, CX, y, s, F("black", 38), col(WHITE, 255 * q), col(c if c != WHITE else GREY, 235 * q))


def key_icon(d, cx, cy, s, c, a=255):
    d.ellipse([cx - s, cy - s * .45, cx - s * .1, cy + s * .45], outline=col(c, a), width=max(4, int(s * .14)))
    d.line([(cx - s * .1, cy), (cx + s, cy)], fill=col(c, a), width=max(4, int(s * .14)))
    d.line([(cx + s * .65, cy), (cx + s * .65, cy + s * .35)], fill=col(c, a), width=max(4, int(s * .14)))
    d.line([(cx + s, cy), (cx + s, cy + s * .35)], fill=col(c, a), width=max(4, int(s * .14)))


def s_hook(d, fx, lt, dur, subs):
    a = 1 if int(lt * 4) % 2 == 0 else .55
    pill(d, CX, 350, "  ALERT  ", F("black", 50), col(WHITE), col(RED, 255 * a))
    rings(d, CX, 800, lt, RED, n=3, rmax=460, period=1.4, w=4)
    q = eback(prog(lt, .1, .6))
    agent(d, CX - 230, 820, RED, 255 * min(1, q))
    p = eo(prog(lt, .4, 1.2))
    padlock(d, CX + 230, 840, 190, CYAN, 255 * p, open_=eo(prog(lt, 1.4, 2.0)))
    d.line([(CX - 120, 820), (CX + 80, 840)], fill=col(RED, 200 * p), width=6)
    glitch_text(d, (CX, 1130), "A.I. VS LOGINS", fit_font(d, "A.I. VS LOGINS", "anton", 940, 140), col(WHITE), lt, amt=1.3)
    sh = int(12 * max(0, 1 - abs(lt - 1.5) / .3))
    r = random.Random(int(lt * 30))
    return {"shake": (r.randint(-sh, sh), r.randint(-sh, sh)), "warp": 2.4, "tint": (55, 0, 0)}


def s_what(d, fx, lt, dur, subs):
    hdr(d, "CROWDSTRIKE REPORT  ·  OCT 2026", GOLD, lt)
    p = eback(prog(lt, .2, .7))
    agent(d, CX, 600, RED, 255 * min(1, p))
    text(d, (CX, 740), "LLM-GUIDED ATTACKER", F("black", 44), col(RED, 255 * eo(prog(lt, .5, .9))))
    for i, x in enumerate((210, CX, 870)):
        st = 1.2 + i * .35
        pp = eo(prog(lt, st, st + .4))
        d.line([(CX, 760), (x, 960 - 20 * (1 - pp))], fill=col(RED, 150 * pp), width=4)
        if pp > 0:
            panel(d, [x - 120, 960, x + 120, 1090], ORANGE, pp, r=20, w=5)
            text(d, (x, 1025), "TARGET " + str(i + 1), F("black", 40), col(WHITE, 255 * pp))
    n = int(3 * eo(prog(lt, 1.2, 2.6)) + .999) if lt > 1.2 else 0
    title(d, f"{n} ORGANIZATIONS HIT", 1185, 100, GOLD, 255 * eo(prog(lt, 1.1, 1.5)))
    return {"warp": 1.0, "tint": (30, 5, 0)}


def s_vict(d, fx, lt, dur, subs):
    hdr(d, "THE VICTIMS", ORANGE, lt)
    rows = (("LOGISTICS FIRM", "OCT 4"), ("INSURER", "OCT 5"), ("INSURER", "OCT 9"))
    d.line([(160, 520), (160, 1120)], fill=col(GREY, 120), width=5)
    for i, (n, dt) in enumerate(rows):
        st = .3 + i * .8
        p = eo(prog(lt, st, st + .45))
        if p <= 0: continue
        y = 470 + i * 220 + 40 * (1 - p)
        d.ellipse([140, y + 62, 180, y + 102], fill=col(ORANGE, 255 * p))
        panel(d, [240, y, 1010, y + 165], ORANGE, p, r=24)
        d.text((290, y + 82), n, font=fit_font(d, n, "anton", 430, 70), fill=col(WHITE, 255 * p), anchor="lm")
        d.text((985, y + 82), dt, font=F("black", 52), fill=col(GOLD, 255 * p), anchor="rm")
    title(d, "OCT 4 → OCT 9", 1190, 90, CYAN, 255 * eo(prog(lt, 2.4, 2.9)))
    return {"warp": 0.9}


def s_human(d, fx, lt, dur, subs):
    hdr(d, "HUMAN-GUIDED  ·  A.I.-DRIVEN", MAG, lt)
    p = eo(prog(lt, .2, .6))
    panel(d, [70, 470, 1010, 900], CYAN, p, r=22)
    cmds = ["$ whoami", "$ ls /etc/cas", "$ cat config.xml", "$ tar czf out.tgz", "$ curl -T out.tgz", "$ history -c", "$ id", "$ ps aux"]
    n = int(lt * 5)
    for k in range(min(n, 8)):
        yy = 520 + k * 46
        text(d, (110, yy), cmds[k], F("mono", 34), col(GREEN, 255 * p), anchor="lm")
    if int(lt * 3) % 2 == 0: d.rectangle([110, 520 + min(n, 8) * 46 - 16, 130, 520 + min(n, 8) * 46 + 16], fill=col(GREEN))
    agent(d, 250, 1125, RED, 255 * p)
    text(d, (250, 1235), "A.I. AGENT", F("black", 34), col(RED, 255 * p))
    q = eback(prog(lt, 1.6, 2.2))
    if q > 0:
        d.ellipse([760 - 55, 1045 - 55 * q, 760 + 55, 1045 + 55 * q], outline=col(GOLD), width=8)
        d.line([(760, 1100), (760, 1185)], fill=col(GOLD), width=8)
        d.line([(700, 1135), (820, 1135)], fill=col(GOLD), width=8)
        text(d, (760, 1235), "HUMAN STEPS IN", F("black", 34), col(GOLD, 255 * q))
    text(d, (CX, 940), "MOST COMMANDS: A.I.", F("black", 42), col(WHITE, 255 * eo(prog(lt, 1.0, 1.4))))
    return {"warp": 1.1}


def s_door(d, fx, lt, dur, subs):
    hdr(d, "APEREO CAS  ·  LOGIN SERVER", CYAN, lt)
    p = eo(prog(lt, .1, .6))
    padlock(d, CX, 760, 300, CYAN, 255 * p, open_=eo(prog(lt, 2.2, 2.8)))
    cr = prog(lt, 1.6, 2.4)
    crack(d, [(CX - 160, 520), (CX - 60, 640), (CX - 120, 760), (CX + 20, 840), (CX - 40, 960)], cr)
    pp = eback(prog(lt, .9, 1.4))
    if pp > 0:
        panel(d, [150, 1060, 930, 1200], GREEN, pp, r=24)
        check(d, 250, 1130, 36, GREEN, 12)
        d.text((330, 1130), "PATCHED IN SEPTEMBER", font=fit_font(d, "PATCHED IN SEPTEMBER", "anton", 560, 60), fill=col(WHITE, 255 * pp), anchor="lm")
    return {"warp": 1.0, "tint": (20, 0, 0) if cr > 0 else None}


def s_loot(d, fx, lt, dur, subs):
    hdr(d, "FROM ONE INSURER", RED, lt)
    v = int(9000 * eo(prog(lt, .2, 2.3)))
    title(d, f"{v:,}", 640, 260, RED, 255 * eo(prog(lt, 0, .3)))
    text(d, (CX, 790), "MFA SECRETS STOLEN", F("black", 58), col(WHITE, 255 * eo(prog(lt, .3, .7))))
    r = random.Random(4)
    for i in range(30):
        x = 130 + (i % 10) * 90
        y = 900 + (i // 10) * 100
        st = .5 + i * .06
        pp = eo(prog(lt, st, st + .3))
        if pp > 0: key_icon(d, x, y, 22 * pp, RED if i % 5 else GOLD, 255 * pp)
    return {"warp": 1.4, "tint": (40, 0, 0)}


def s_speed(d, fx, lt, dur, subs):
    hdr(d, "STOLEN IN", GOLD, lt)
    cx, cy, R = CX, 760, 270
    pr = eio(prog(lt, .3, 2.6))
    d.arc([cx - R, cy - R, cx + R, cy + R], 0, 360, fill=col(GREY, 80), width=26)
    d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 360 * pr, fill=col(RED), width=26)
    sec = int(600 * pr)
    text(d, (cx, cy - 10), f"{sec // 60:02d}:{sec % 60:02d}", F("anton", 150), col(WHITE))
    text(d, (cx, cy + 100), "MIN : SEC", F("black", 36), col(GREY))
    title(d, "ABOUT 10 MINUTES", 1130, 110, GOLD, 255 * eo(prog(lt, 1.8, 2.3)))
    return {"warp": 1.8}


def s_forge(d, fx, lt, dur, subs):
    hdr(d, "WHAT THIEVES CAN DO", MAG, lt)
    p = eback(prog(lt, .2, .8))
    key_icon(d, CX - 120, 600, 150 * min(1, p), GOLD, 255 * min(1, p))
    for i, (s, c, y) in enumerate((("FORGE LOGINS", RED, 830), ("BYPASS MFA", ORANGE, 990))):
        st = 1.0 + i * .9
        pp = eo(prog(lt, st, st + .45))
        if pp <= 0: continue
        panel(d, [110, y, 970, y + 130], c, pp, r=24)
        cross(d, 205, y + 65, 30, c, 12)
        d.text((290, y + 65), s, font=fit_font(d, s, "anton", 620, 80), fill=col(WHITE, 255 * pp), anchor="lm")
    text(d, (CX, 1170), "+ SIGNING KEYS", F("black", 46), col(GOLD, 255 * eo(prog(lt, 2.8, 3.2))))
    return {"warp": 1.1, "tint": (25, 0, 20)}


def s_unk(d, fx, lt, dur, subs):
    rings(d, CX, 760, lt, GOLD, n=3, rmax=400, period=1.8, w=4)
    hdr(d, "STATUS", GREY, lt)
    p = eback(prog(lt, .1, .7))
    text(d, (CX, 740), "?", F("anton", max(10, int(560 * p))), col(GOLD))
    title(d, "USED? UNKNOWN", 1130, 120, WHITE, 255 * eo(prog(lt, .9, 1.4)))
    return {"warp": 0.8}


def s_patch(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  1", GREEN, lt)
    p = eback(prog(lt, .1, .7))
    cx, cy, s = CX, 700, 260 * min(1, p)
    d.polygon([(cx, cy - s), (cx + s * .85, cy - s * .55), (cx + s * .7, cy + s * .5), (cx, cy + s), (cx - s * .7, cy + s * .5), (cx - s * .85, cy - s * .55)],
              fill=(*PANEL, 250), outline=col(GREEN), width=10)
    check(d, cx, cy, 90 * min(1, p), GREEN, 22, p=eo(prog(lt, .6, 1.1)))
    for i, s_ in enumerate(("INSTALL SECURITY UPDATES", "PATCH FAST, NOT LATER")):
        pp = eo(prog(lt, 1.2 + i * .6, 1.6 + i * .6))
        if pp > 0:
            panel(d, [90, 1020 + i * 120, 990, 1120 + i * 120], GREEN, pp, r=20, w=4)
            d.text((CX, 1070 + i * 120), s_, font=fit_font(d, s_, "anton", 800, 56), fill=col(WHITE, 255 * pp), anchor="mm")
    return {"warp": 0.9, "tint": (0, 25, 10)}


def s_keys(d, fx, lt, dur, subs):
    hdr(d, "STAY SAFE  ·  2", CYAN, lt)
    p = eback(prog(lt, .1, .7))
    key_icon(d, CX - 40, 640, 200 * min(1, p), CYAN, 255 * min(1, p))
    title(d, "PASSKEYS", 880, 150, WHITE, 255 * eo(prog(lt, .6, 1.0)))
    title(d, "SECURITY KEYS", 1010, 110, CYAN, 255 * eo(prog(lt, 1.1, 1.5)))
    pp = eo(prog(lt, 1.9, 2.3))
    if pp > 0:
        panel(d, [150, 1100, 930, 1200], GOLD, pp, r=22, w=4)
        d.text((CX, 1150), "NOT JUST APP CODES", font=fit_font(d, "NOT JUST APP CODES", "anton", 700, 54), fill=col(WHITE, 255 * pp), anchor="mm")
    return {"warp": 1.0, "tint": (0, 15, 25)}


def s_outro(d, fx, lt, dur, subs):
    p = eo(prog(lt, 0, .5))
    d.rectangle([0, 520, CX, 1180], fill=(60, 0, 10, int(90 * p)))
    d.rectangle([CX, 520, 1080, 1180], fill=(0, 40, 60, int(90 * p)))
    d.line([(CX, 500), (CX, 1200)], fill=col(WHITE, 255 * p), width=6)
    agent(d, 270, 780, RED, 255 * p)
    text(d, (270, 940), "A.I. ATTACKERS", F("black", 38), col(RED, 255 * p))
    padlock(d, 810, 800, 150, CYAN, 255 * p)
    text(d, (810, 940), "DEFENDERS", F("black", 38), col(CYAN, 255 * p))
    text(d, (CX, 650), "VS", F("anton", 120), col(GOLD, 255 * eback(prog(lt, .5, 1.0))))
    pill(d, CX, 1090, "  COMMENT BELOW  ", F("black", 44), col(DARK), col(GOLD, 255 * eo(prog(lt, 1.4, 1.8))))
    return {"warp": 1.0}


V1S = {"hook": s_hook, "what": s_what, "vict": s_vict, "human": s_human, "door": s_door, "loot": s_loot,
       "speed": s_speed, "forge": s_forge, "unk": s_unk, "patch": s_patch, "keys": s_keys, "outro": s_outro,
       "sign": lambda *a: sc_sign(*a, "CYBER THREAT WATCH")}
V2S = {}
