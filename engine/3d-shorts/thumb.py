import base64
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8123/thumb.html');g.wait_for_function('window.ok',timeout=30000)
    open('t.jpg','wb').write(base64.b64decode(g.evaluate('thumb()')))
