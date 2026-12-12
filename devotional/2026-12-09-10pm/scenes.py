LABEL = "भक्त की कहानी"
F = ((2.2, .5, .4), (2.2, .5, .4))
SCENES = {
 "cover": dict(kind="cover2", img="ganapati.jpg", kb=F, lines=["जब गणेश जी खुद", "खीर माँगने आए"],
               top="भक्त की कहानी", sub="  गणेश जी और बुढ़िया माँ  ", glow=(.5, .4)),
 "s1": dict(img="ganesha_eco.jpg", kb=((1.0, .5, .5), (1.25, .5, .45))),
 "s2": dict(img="ganpati_idol.jpg", kb=((1.2, .5, .4), (1.5, .5, .45)), chip="चावल और दूध"),
 "s3": dict(img="shiva_parvati_ganesha.jpg", kb=((1.0, .5, .5), (1.25, .5, .6)), chip="और बड़ा बर्तन"),
 "s4": dict(img="riddhi_siddhi.jpg", kb=((1.1, .5, .45), (1.4, .5, .4))),
 "s5": dict(img="ganapati.jpg", kb=((1.3, .5, .45), (1.7, .5, .4)), chip="श्रद्धा से पेट भरा"),
 "s6": dict(img="ganesha_eco.jpg", kb=((1.3, .5, .4), (1.05, .5, .5)), chip="सच्ची श्रद्धा"),
 "end": dict(kind="end", img="ganpati_idol.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="शुभ रात्रि, जय गणेश", sub="  कमेंट में लिखें: गणपति बप्पा मोरया  "),
}
