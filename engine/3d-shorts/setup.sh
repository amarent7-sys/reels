#!/bin/bash
# Once per session, run inside a working copy of this folder.
npm i --silent 2>&1 | tail -1
python3 -c "import scipy,soundfile,numpy" 2>/dev/null || pip install -q --break-system-packages scipy soundfile numpy
python3 -c "import playwright" 2>/dev/null || { pip install -q --break-system-packages playwright && python3 -m playwright install chromium; }
curl -s -o /dev/null localhost:8123/kit.js || (setsid python3 -m http.server 8123 >/dev/null 2>&1 &)
sleep 1; curl -s -o /dev/null -w "page server: %{http_code}\n" localhost:8123/page.html
