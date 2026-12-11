LABEL = "सुबह का मंत्र · गुरुवार"
F = ((2.4, .235, .39), (2.4, .235, .39))
SCENES = {
 "cover": dict(kind="cover2", img="sudama_welcome.jpg", kb=F, lines=["मन को शांति देने वाला", "विष्णु मंत्र सुनिए"],
               top="सुबह का मंत्र", sub="  गुरुवार · भगवान विष्णु  ", glow=(.5, .38)),
 "v1": dict(img="sudama_welcome.jpg", kb=((1.8, .25, .4), (2.0, .27, .4)), chip="विष्णु मंत्र"),
 "m1": dict(img="sudama_welcome.jpg", kb=((1.5, .6, .45), (1.3, .75, .5)), chip="अर्थ"),
 "v2": dict(img="sudama_welcome.jpg", kb=((1.3, .3, .5), (1.1, .5, .5)), chip="विष्णु मंत्र"),
 "m2": dict(img="sudama_welcome.jpg", kb=((1.1, .5, .5), (1.8, .25, .42)), chip="अर्थ"),
 "wish": dict(img="sudama_welcome.jpg", kb=((1.0, .5, .5), (1.4, .3, .45)), chip="आपका दिन मंगलमय हो"),
 "end": dict(kind="end", img="sudama_welcome.jpg", kb=((1.0, .5, .5), (1.08, .5, .5)), dim=.55,
             big="जय श्री हरि", sub="  कमेंट में लिखें: जय श्री हरि  "),
}
