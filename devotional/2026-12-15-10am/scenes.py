LABEL = "सुबह का मंत्र · मंगलवार"
F = ((1.5, .5, .31), (1.5, .5, .31))
I = "bhakta_hanuman.jpg"
SCENES = {
 "cover": dict(kind="cover2", img=I, kb=F, lines=["संकट के समय", "यही पंक्ति पढ़ें"],
               top="सुबह का मंत्र", sub="  मंगलवार · हनुमान जी  ", glow=(.5, .35)),
 "v1": dict(img="hanuman_mountain.jpg", kb=((1.3, .5, .5), (1.8, .5, .35)), chip="हनुमान चालीसा"),
 "m1": dict(img="ramapanchayan.jpg", kb=((1.0, .5, .5), (1.6, .55, .6)), chip="अर्थ"),
 "m2": dict(img="hanuman_darbar.jpg", kb=((2.0, .52, .3), (1.5, .5, .4)), chip="अर्थ"),
 "v2": dict(img="bhakta_hanuman.jpg", kb=((1.2, .5, .4), (1.7, .5, .3)), chip="हनुमान चालीसा"),
 "wish": dict(img="hanuman_lifts.jpg", kb=((1.0, .5, .5), (1.6, .46, .35)), chip="आपका दिन शुभ हो"),
 "end": dict(kind="end", img="hanuman_darbar.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="जय हनुमान", sub="  कमेंट में लिखें: जय हनुमान  "),
}
