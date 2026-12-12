LABEL = "भक्त की कहानी"
F = ((2.0, .50, .40), (2.0, .50, .40))
SCENES = {
 "cover": dict(kind="cover2", img="durga_gac.jpg", kb=F, lines=["गरीब भक्त के भंडारे में", "माँ स्वयं आईं!"],
               top="भक्त की कहानी", sub="  पंडित श्रीधर और माँ वैष्णो  ", glow=(.5, .4)),
 "s1": dict(img="durga_standing.jpg", kb=((1.0, .5, .5), (1.5, .5, .3)), chip="हंसली गाँव, कटरा"),
 "s2": dict(img="durga_standing.jpg", kb=((1.1, .5, .6), (1.4, .5, .5)), chip="भंडारे की चिंता"),
 "s3": dict(img="durga_gac.jpg", kb=((1.0, .5, .5), (1.4, .5, .35)), chip="तेजस्वी कन्या"),
 "s4": dict(img="durga_gac.jpg", kb=((1.6, .35, .5), (1.2, .5, .5)), chip="सबने भोजन किया"),
 "s5": dict(img="durga_standing.jpg", kb=((1.5, .5, .3), (1.8, .5, .28))),
 "s6": dict(img="durga_gac.jpg", kb=((1.3, .5, .4), (1.0, .5, .5)), chip="त्रिकुटा पर्वत की गुफा"),
 "end": dict(kind="end", img="durga_standing.jpg", kb=((1.0, .5, .5), (1.15, .5, .4)), dim=.55,
             big="शुभ रात्रि, जय माता दी", sub="  कमेंट में लिखें: जय माता दी  "),
}
