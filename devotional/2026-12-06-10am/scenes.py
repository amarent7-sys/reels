LABEL = "सुबह का मंत्र · रविवार"
F = ((2.3, .48, .30), (2.3, .48, .30))
SCENES = {
 "cover": dict(kind="cover2", img="ramapanchayan.jpg", kb=F, lines=["राम नाम का दीप", "मन में जलाइए"],
               top="सुबह का मंत्र", sub="  रविवार · श्री राम  ", glow=(.5, .36)),
 "v1": dict(img="ramapanchayan.jpg", kb=((1.9, .48, .32), (2.2, .48, .30)), chip="रामचरितमानस · दोहा"),
 "m1": dict(img="ram_bharat.jpg", kb=((1.05, .5, .45), (1.3, .5, .3)), chip="अर्थ"),
 "m2": dict(img="ramapanchayan.jpg", kb=((1.0, .5, .5), (1.25, .45, .4)), chip="अर्थ"),
 "wish": dict(img="ram_bharat.jpg", kb=((1.5, .5, .25), (1.3, .5, .32)), chip="आपका दिन मंगलमय हो"),
 "end": dict(kind="end", img="ramapanchayan.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="जय श्री राम", sub="  कमेंट में लिखें: जय श्री राम  "),
}
