from lib import *
from cover4 import cover4
import engine
engine.CITE = "2026 INSC 1322"
FACE = "/home/user/reels/legal/faces/relieved-man-1.jpg"
V1S = {"intro": cover4(FACE, "पुराना चेक,\nनई तारीख़? नहीं!", "सुप्रीम कोर्ट: तारीख़ बदलना बेकार", "आपराधिक अपील 5465/2026", "7 दिसंबर 2026", cy=0.3),
 "case": casecard("आपराधिक अपील", "5465 / 2026", ["न्यायमूर्ति संदीप मेहता", "न्यायमूर्ति देवेंद्र कुमार उपाध्याय"]),
 "hook": stampcard(["पुराना चेक"], "नई तारीख़ बेकार!", c=RED),
 "cheque": bignum("3", "अगस्त 2013", "चेक की असली तारीख़", c=GOLD),
 "change": stampcard(["तारीख़ बदली", "9 नवंबर 2015"], "बिना सहमति"),
 "bounce": bignum("₹16.26", "लाख का चेक", "बिना भुगतान लौटा", c=GOLD),
 "hc": stampcard(["उच्च न्यायालय"], "सज़ा बहाल", c=RED),
 "sc": court("7 दिसंबर 2026", "चेक तीन महीने में ही लगाएँ"),
 "rule": quote(["तारीख़ बदलने का हक़", "सिर्फ़ चेक देने वाले का"]),
 "order": stampcard(["सज़ा रद्द"], "बरी का आदेश बहाल", ok=True),
 "outro": outro("पुराना चेक लिया है?", "अपनी राय बताइए"),
 "sign": s_sign}
V2S = {}
