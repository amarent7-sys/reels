import os
os.environ["LANDSCAPE"]="1"
from cover2 import *
base = compose_right("images/gajendra_wide.jpg", (.45,.08,.95,.95), (1280,720), frac=.58)
im = make(base, dict(lines=["जब सब साथ छूटे,", "तब प्रभु आए!"], top="गुरुवार की पावन कथा", sub="गजेंद्र मोक्ष", glow=(.7,.4), layout="left"))
im.save("thumb.jpg", quality=92)
