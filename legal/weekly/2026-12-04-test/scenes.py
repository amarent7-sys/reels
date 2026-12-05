# Weekly roundup scenes: only SPEC changes each week. Templates live in wkit.py (legal/weekly-kit).
import engine
from wkit import build, SERIES
import os
FACE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "face.jpg")  # copy the chosen legal/faces/*.jpg here as face.jpg (thinking-woman-1 for this sample)
engine.CITE = "28 नवंबर – 4 दिसंबर 2026"
SERIES = SERIES + "  ·  साप्ताहिक"
SPEC = {
 "intro":  ("cover", dict(photo=FACE, hook="पुलिस प्रमुख से\nचुनाव आयोग तक", sub="इस हफ़्ते के 3 बड़े फ़ैसले", weekrange="28 नवंबर – 4 दिसंबर 2026", cy=0.3)),
 "title":  ("title", dict(title=["इस सप्ताह", "के फ़ैसले"], sub="28 नवंबर – 4 दिसंबर 2026", pill_text="हर शुक्रवार")),
 "hook":   ("point", dict(lines=["पुलिस प्रमुख का चयन", "शिक्षकों की परीक्षा", "चुनाव आयुक्तों पर सुनवाई"], ico="scales")),
 "glance": ("glance", dict(head="इस हफ़्ते की तीन बड़ी ख़बरें", items=["पुलिस प्रमुख: नए नियम", "संविदा शिक्षक: टेट ज़रूरी", "चुनाव आयुक्त: संविधान पीठ"])),
 "s1":     ("story", dict(num=1, title=["पुलिस प्रमुख की", "नियुक्ति के नए नियम"], date="1 दिसंबर 2026", ico="badge", caseno="रिट याचिका (दीवानी) 310/1996")),
 "s1a":    ("point", dict(lines=["मुख्य न्यायाधीश", "सूर्यकांत की पीठ"], ico="pillars", tag="पूरे देश पर लागू", tag_c="maroon")),
 "s1b":    ("timeline", dict(head="कहानी अब तक", items=[("2006", "प्रकाश सिंह फ़ैसला"), ("नियम", "तीन वरिष्ठ में से चयन"), ("अवधि", "कम से कम 2 साल"), ("फिर", "कार्यवाहक प्रमुख"), ("2026", "नए निर्देश")])),
 "s1c":    ("point", dict(lines=["पहले सबसे वरिष्ठ", "स्तर के अधिकारी"], ico="badge", tag="पहली प्राथमिकता", tag_c="teal")),
 "s1d":    ("point", dict(lines=["नीचे वालों की बारी", "तभी, जब ऊपर कोई न हो"], ico="people")),
 "s1e":    ("stamp", dict(word="सूची बंद", sub="भेजने के बाद बदलाव नहीं", c="red")),
 "s1f":    ("point", dict(lines=["आयोग: 8 हफ़्ते में", "नए दिशानिर्देश"], ico="book")),
 "s1g":    ("point", dict(lines=["नियमों से चयन,", "पसंद से नहीं"], ico="scales", tag="आपके लिए मतलब", tag_c="teal")),
 "s2":     ("story", dict(num=2, title=["संविदा शिक्षक:", "टेट ज़रूरी"], date="1 दिसंबर 2026", ico="book", c="teal")),
 "s2a":    ("point", dict(lines=["त्रिपुरा के", "संविदा शिक्षक"], ico="people")),
 "s2b":    ("stamp", dict(word="फ़ैसला पलटा", sub="उच्च न्यायालय का आदेश रद्द", c="red", ico="pillars")),
 "s2c":    ("point", dict(lines=["पहले टेट,", "फिर पक्की नौकरी"], ico="book", tag="अंतिम तिथि: 31 अगस्त 2028", tag_c="maroon")),
 "s2d":    ("point", dict(lines=["5 साल से कम नौकरी?", "छूट, पर पदोन्नति नहीं"], ico="people", c="teal")),
 "s3":     ("story", dict(num=3, title=["चुनाव आयुक्तों की", "नियुक्ति का क़ानून"], date="4 दिसंबर 2026", ico="ballot", c="maroon")),
 "s3a":    ("point", dict(lines=["पाँच न्यायाधीशों की", "संविधान पीठ"], ico="pillars")),
 "s3b":    ("point", dict(lines=["2023 का क़ानून:", "मुख्य न्यायाधीश बाहर,", "केंद्रीय मंत्री अंदर"], ico="ballot", c="maroon")),
 "s3c":    ("point", dict(lines=["तीन में से दो", "सदस्य सरकार के"], ico="scales", tag="क्या ये ठीक?", tag_c="maroon")),
 "b1":     ("bite", dict(num=1, title=["ज़मानत मिली,", "फिर भी जेल में"], line="काग़ज़ भरने वाला कोई नहीं मिला", ico="bars", c="maroon")),
 "b1b":    ("stamp", dict(word="रिहाई", sub="3 दिसंबर: सज़ा निलंबित", c="teal", ico="bars")),
 "next":   ("next", dict(date_lbl="8 दिसं.", title=["चुनाव आयुक्त क़ानून:", "सुनवाई शुरू"], sub="पाँच न्यायाधीशों की संविधान पीठ")),
 "take":   ("point", dict(lines=["इस हफ़्ते का सार:", "नियुक्तियाँ नियमों से"], ico="scales", c="gold")),
 "outro":  ("question", dict(lines=["सबसे अहम फ़ैसला", "कौन सा? टिप्पणी में बताइए"])),
 "sign":   ("sign", dict()),
}
V1S = build(SPEC)
V2S = {}
