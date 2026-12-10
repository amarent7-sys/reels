LABEL = "सुबह का मंत्र · मंगलवार"
F = ((3.2, .53, .31), (3.2, .53, .31))
SCENES = {
 "cover": dict(kind="cover2", img="hanuman_darbar.jpg", kb=F, lines=["किसी से डरना क्या,", "जब रक्षक हनुमान हों"],
               top="सुबह का मंत्र", sub="  मंगलवार · हनुमान जी  ", glow=(.5, .33)),
 "v1": dict(img="hanuman_darbar.jpg", kb=((2.6, .53, .32), (2.9, .53, .31)), chip="हनुमान चालीसा"),
 "m1": dict(img="hanuman_mountain.jpg", kb=((1.05, .5, .45), (1.3, .5, .3)), chip="अर्थ"),
 "v2": dict(img="hanuman_lifts.jpg", kb=((1.0, .5, .5), (1.2, .5, .4)), chip="हनुमान चालीसा"),
 "m2": dict(img="hanuman_mountain.jpg", kb=((1.3, .5, .3), (1.05, .5, .5)), chip="अर्थ"),
 "wish": dict(img="hanuman_darbar.jpg", kb=((1.6, .5, .5), (1.3, .5, .4)), chip="आपका दिन मंगलमय हो"),
 "end": dict(kind="end", img="hanuman_mountain.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="जय हनुमान", sub="  कमेंट में लिखें: जय हनुमान  "),
}
