LABEL = "भक्त की कहानी"
F = ((2.3, .86, .36), (2.3, .86, .36))
SCENES = {
 "cover": dict(kind="cover2", img="krishna_envoy.jpg", kb=F, lines=["जब कृष्ण ने खाए", "केले के छिलके"],
               top="भक्त की कहानी", sub="  विदुर की पत्नी का प्रेम  ", glow=(.5, .4)),
 "s1": dict(img="krishna_envoy.jpg", kb=((1.0, .5, .5), (1.3, .75, .45)), chip="हस्तिनापुर"),
 "s2": dict(img="sudama_welcome.jpg", kb=((1.1, .3, .45), (1.5, .2, .45)), chip="द्वार पर प्रभु"),
 "s3": dict(img="sudama_mural.jpg", kb=((1.0, .5, .5), (1.3, .5, .4)), chip="केले के छिलके"),
 "s4": dict(img="sudama_welcome.jpg", kb=((1.5, .2, .4), (1.9, .18, .38))),
 "s5": dict(img="vishnu_shesha.jpg", kb=((1.1, .5, .5), (1.4, .5, .45)), chip="भाव का स्वाद"),
 "s6": dict(img="krishna_envoy.jpg", kb=((1.5, .8, .4), (1.2, .7, .5)), chip="भक्त का भाव"),
 "end": dict(kind="end", img="krishna_envoy.jpg", kb=((1.0, .5, .5), (1.08, .6, .5)), dim=.55,
             big="शुभ रात्रि, जय श्रीकृष्ण", sub="  कमेंट में लिखें: राधे राधे  "),
}
