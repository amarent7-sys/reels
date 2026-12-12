LABEL = "सुबह का मंत्र · शनिवार"
F = ((1.5, .5, .31), (1.5, .5, .31))
I = "bhakta_hanuman.jpg"
SCENES = {
 "cover": dict(kind="cover2", img=I, kb=F, lines=["बल, बुद्धि और विद्या", "का मंत्र सुनिए"],
               top="सुबह का मंत्र", sub="  शनिवार · हनुमान जी  ", glow=(.5, .35)),
 "v1": dict(img="hanuman_darbar.jpg", kb=((2.2, .52, .3), (1.6, .5, .4)), chip="हनुमान चालीसा"),
 "m1": dict(img="hanuman_mountain.jpg", kb=((1.2, .5, .5), (1.8, .5, .3)), chip="अर्थ"),
 "m2": dict(img="hanuman_lifts.jpg", kb=((1.0, .5, .5), (1.8, .5, .3)), chip="अर्थ"),
 "wish": dict(img="hanuman_idol.jpg", kb=((1.0, .5, .5), (1.5, .46, .35)), chip="आपका दिन शुभ हो"),
 "end": dict(kind="end", img="bhakta_hanuman.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="जय बजरंगबली", sub="  कमेंट में लिखें: जय बजरंगबली  "),
}
