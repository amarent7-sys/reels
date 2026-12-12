import os
os.environ["LANDSCAPE"]="1"
from cover2 import *
base = compose_right("images/hanuman_mountain.jpg", (.20,.05,.80,.40), (1280,720), frac=.58)
im = make(base, dict(lines=["शनिदेव को किसने", "छुड़ाया?"], top="शनिवार की पावन कथा", sub="हनुमान और शनिदेव", glow=(.76,.40), layout="left"))
im.save("thumb.jpg", quality=92)
