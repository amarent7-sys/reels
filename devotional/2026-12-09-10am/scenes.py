LABEL = "सुबह का मंत्र · बुधवार"
F = ((3.0, .5, .385), (3.0, .5, .385))
SCENES = {
 "cover": dict(kind="cover2", img="ganpati_idol.jpg", kb=F, lines=["हर काम की शुरुआत", "इस मंत्र से कीजिए"],
               top="सुबह का मंत्र", sub="  बुधवार · गणेश जी  ", glow=(.5, .38)),
 "v1": dict(img="riddhi_siddhi.jpg", kb=((1.8, .52, .38), (2.0, .52, .36)), chip="गणेश मंत्र"),
 "m1": dict(img="ganapati.jpg", kb=((1.05, .5, .45), (1.3, .5, .35)), chip="अर्थ"),
 "v2": dict(img="shiva_parvati_ganesha.jpg", kb=((1.0, .5, .5), (1.2, .5, .6)), chip="गणेश मंत्र"),
 "m2": dict(img="ganpati_idol.jpg", kb=((1.3, .5, .4), (1.8, .5, .38)), chip="अर्थ"),
 "wish": dict(img="ganesha_eco.jpg", kb=((1.0, .5, .5), (1.2, .5, .45)), chip="आपका दिन मंगलमय हो"),
 "end": dict(kind="end", img="ganpati_idol.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="गणपति बप्पा मोरया", sub="  कमेंट में लिखें: गणपति बप्पा मोरया  "),
}
