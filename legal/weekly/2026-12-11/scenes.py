# Weekly roundup scenes: only SPEC changes each week. Templates live in wkit.py (legal/weekly-kit).
import engine
from wkit import build, SERIES
import os
FACE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "face.jpg")  # happy-woman-1
engine.CITE = "5 दिसंबर – 11 दिसंबर 2026"
SERIES = SERIES + "  ·  साप्ताहिक"
SPEC = {
 "intro":  ("cover", dict(photo=FACE, hook="बैंक पेंशनरों को\nबड़ी जीत!", sub="इस हफ़्ते के 3 बड़े फ़ैसले", weekrange="5 दिसंबर – 11 दिसंबर 2026", cy=0.3)),
 "title":  ("title", dict(title=["इस सप्ताह", "के फ़ैसले"], sub="5 दिसंबर – 11 दिसंबर 2026", pill_text="हर शुक्रवार")),
 "hook":   ("point", dict(lines=["बैंक पेंशनरों का हक़", "सड़क हादसे का मुआवज़ा", "पुलिस पर मुक़दमा"], ico="scales")),
 "glance": ("glance", dict(head="इस हफ़्ते की तीन बड़ी ख़बरें", items=["बैंक पेंशन: रिज़र्व बैंक जैसी", "हादसा: पूरा मुआवज़ा", "पुलिस: मंज़ूरी ज़रूरी नहीं"])),
 "s1":     ("story", dict(num=1, title=["बैंक पेंशनरों को", "बड़ी राहत"], date="11 दिसंबर 2026", ico="rupee", caseno="दीवानी अपील 7993/2023")),
 "s1a":    ("point", dict(lines=["पंजाब नेशनल बैंक", "के रिटायर कर्मचारी"], ico="people", tag="पेंशन: रिज़र्व बैंक की तर्ज़ पर", tag_c="teal")),
 "s1b":    ("timeline", dict(head="कहानी अब तक", items=[("1993", "द्विपक्षीय समझौता"), ("खंड 12", "रिज़र्व बैंक जैसी पेंशन"), ("1994", "बैठक में सहमति"), ("2012-15", "उच्च न्यायालय: ना"), ("2026", "सर्वोच्च न्यायालय: हाँ")])),
 "s1c":    ("point", dict(lines=["सभी सदस्य बैंकों के", "पात्र पेंशनर"], ico="badge", tag="भारतीय बैंक संघ के सदस्य", tag_c="teal")),
 "s1d":    ("stamp", dict(word="3 महीने", sub="प्रक्रिया पूरी करने की समय-सीमा", c="teal", ico="book")),
 "s1e":    ("point", dict(lines=["बकाया: 1 मार्च 2019", "से, याचिकाकर्ताओं को"], ico="rupee")),
 "s1f":    ("point", dict(lines=["हर योजना अपने आप", "दूसरी जैसी नहीं"], ico="scales", tag="अदालत की सीमा", tag_c="maroon")),
 "s1g":    ("point", dict(lines=["रिटायर बैंककर्मियों के", "लिए राहत की राह"], ico="rupee", tag="आपके लिए मतलब", tag_c="teal")),
 "s2":     ("story", dict(num=2, title=["सड़क हादसा:", "पूरा मुआवज़ा"], date="9 दिसंबर 2026", ico="people", c="teal", caseno="विशेष अनुमति याचिका (दीवानी) 24338-24339/2026")),
 "s2a":    ("point", dict(lines=["बेंगलुरु: बस ने", "स्कूटर को मारी टक्कर"], ico="house")),
 "s2b":    ("stamp", dict(word="40% दोष", sub="उच्च न्यायालय ने महिला पर डाला", c="red", ico="pillars")),
 "s2c":    ("point", dict(lines=["तेज़ रफ़्तार ही", "लापरवाही नहीं"], ico="scales", tag="सर्वोच्च न्यायालय", tag_c="teal")),
 "s2d":    ("stamp", dict(word="₹33.38 लाख", sub="6% ब्याज के साथ मुआवज़ा बहाल", c="teal", ico="rupee")),
 "s3":     ("story", dict(num=3, title=["पुलिस अधिकारियों", "पर मुक़दमा"], date="7 दिसंबर 2026", ico="badge", c="maroon", caseno="विशेष अनुमति याचिका (आपराधिक) 15367/2023")),
 "s3a":    ("point", dict(lines=["असम: महिला का आरोप,", "रात भर हिरासत"], ico="people", c="maroon")),
 "s3b":    ("stamp", dict(word="मुक़दमा रद्द", sub="उच्च न्यायालय: मंज़ूरी नहीं थी", c="red", ico="pillars")),
 "s3c":    ("point", dict(lines=["मर्यादा भंग के अपराध:", "पहले मंज़ूरी ज़रूरी नहीं"], ico="scales", tag="सर्वोच्च न्यायालय", tag_c="teal")),
 "s3d":    ("stamp", dict(word="मुक़दमा चलेगा", sub="सच्चाई सुनवाई में तय होगी", c="teal", ico="pillars")),
 "b1":     ("bite", dict(num=1, title=["जोजरी नदी का", "प्रदूषण"], line="राजस्थान सरकार को फटकार", ico="pillars", c="maroon")),
 "b1b":    ("stamp", dict(word="20 जनवरी", sub="अगली सुनवाई, पहले 7 दिन में बैठक", c="teal", ico="book")),
 "next":   ("next", dict(date_lbl="अगला हफ़्ता", title=["सात राज्यसभा सांसदों", "के विलय पर सुनवाई"], sub="संजय सिंह की याचिका")),
 "take":   ("point", dict(lines=["इस हफ़्ते का सार:", "वादे निभवाती है अदालत"], ico="scales", c="gold")),
 "outro":  ("question", dict(lines=["सबसे अहम फ़ैसला", "कौन सा? टिप्पणी में बताइए"])),
 "sign":   ("sign", dict()),
}
V1S = build(SPEC)
V2S = {}
