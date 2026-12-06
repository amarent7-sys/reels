from lib import *
from cover4 import cover4
import engine
engine.CITE = "2026 INSC 1276"
FACE = "/home/user/reels/legal/faces/worried-woman-2.jpg"
V1S = {"intro": cover4(FACE, "बीमा कंपनी बोली:\nमाल आपका नहीं!", "सुप्रीम कोर्ट ने दिलाए ₹38 लाख", "दीवानी अपील 9051/2026", "26 नवंबर 2026", cy=0.3),
 "case": casecard("दीवानी अपील", "9051 / 2026", ["न्यायमूर्ति उज्जल भुइयाँ", "न्यायमूर्ति अतुल चांदूरकर"]),
 "hook": stampcard(["बीमा का दावा"], "माल आपका नहीं!", c=RED),
 "store": icon(ic_land, "डबरा, ग्वालियर", "किसानों की उपज का गोदाम", MAG),
 "storm": stampcard(["ओले और बारिश", "2007"], "उपज भीगी"),
 "insurer": checklist("बीमा कंपनी का तर्क", [("माल दूसरों की अमानत", False), ("इसलिए दावा नहीं", False)]),
 "ncdrc": vs("राज्य\nआयोग", "राष्ट्रीय\nआयोग", lose="right", pillt="उपज का दावा"),
 "sc": court("26 नवंबर 2026", "शुल्क लेकर रखा माल अमानत नहीं"),
 "bailee": quote(["माल दूसरों का होना", "अकेले रोक नहीं"]),
 "order": bignum("₹38", "लाख + 7% ब्याज", "बीमा कंपनी को देने होंगे", c=GOLD),
 "outro": outro("बीमा दावा अटका है?", "ये ख़बर भेजिए"),
 "sign": s_sign}
V2S = {}
