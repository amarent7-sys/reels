import os
os.environ["LANDSCAPE"]="1"
from cover2 import *
base = compose_right("images/durga_standing.jpg", (.12,.17,.88,.50), (1280,720), frac=.58)
im = make(base, dict(lines=["जब देवता हारे,", "तब माँ आईं!"], top="शुक्रवार की पावन कथा", sub="शुम्भ निशुम्भ वध", glow=(.76,.45), layout="left"))
im.save("thumb.jpg", quality=92)
