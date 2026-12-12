import os
os.environ["LANDSCAPE"]="1"
from cover2 import *
base = compose_right("images/ganapati.jpg", (.12,.08,.88,.58), (1280,720), frac=.58)
im = make(base, dict(lines=["बुद्धि ने जीती", "पृथ्वी की दौड़!"], top="बुधवार की पावन कथा", sub="गणेश जी की परिक्रमा", glow=(.7,.4), layout="left"))
im.save("thumb.jpg", quality=92)
