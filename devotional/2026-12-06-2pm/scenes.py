LABEL = "क्या आप जानते हैं?"
SCENES = {
 "cover": dict(kind="cover2", img="surya_horses.jpg", kb=((2.0, .45, .26), (2.0, .45, .26)),
               lines=["पत्थर की घड़ी में", "सूर्य देव का रथ!"], top="क्या आप जानते हैं?",
               sub="  कोणार्क · रविवार विशेष  ", glow=(.5, .25)),
 "s1": dict(img="surya_horses.jpg", kb=((1.0, .5, .5), (1.25, .45, .35)), chip="रविवार · सूर्य देव"),
 "s2": dict(img="surya_horses.jpg", kb=((1.5, .5, .4), (1.2, .5, .5)), chip="सात घोड़ों का रथ"),
 "s3": dict(img="konark_wheel.jpg", kb=((1.0, .5, .5), (1.3, .5, .45)), chip="चौबीस पत्थर के पहिए"),
 "s4": dict(img="konark_wheel.jpg", kb=((1.6, .5, .42), (1.9, .5, .42)), chip="आठ पहर की घड़ी"),
 "s5": dict(img="surya_konark.jpg", kb=((1.0, .5, .5), (1.25, .5, .38)), chip="सूर्य मंत्र"),
 "end": dict(kind="end", img="surya_horses.jpg", kb=((1.0, .5, .5), (1.08, .45, .45)), dim=.55,
             big="जय सूर्य देव", sub="  कमेंट में लिखें: ओम सूर्याय नमः  "),
}
