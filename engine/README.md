# Reel engine

Renders a faceless 1080x1920, 30fps Reel (AI voice, animated scenes, word-highlighted captions, music bed) from a spec JSON.

## Setup (once per session)
```bash
pip install --break-system-packages kokoro-onnx soundfile pillow numpy   # ffmpeg must be installed
mkdir -p ~/kokoro ~/fonts
curl -sSL -o ~/kokoro/kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSL -o ~/kokoro/voices.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
curl -sSL -o /tmp/inter.zip https://github.com/rsms/inter/releases/download/v4.0/Inter-4.0.zip
unzip -q -j /tmp/inter.zip 'extras/otf/*.otf' -d ~/fonts
```

## Render
```bash
KOKORO_DIR=~/kokoro FONT_DIR=~/fonts python3 engine/reel.py specs/<id>.json videos/
```

## Spec format (see specs/ for examples)
`{"id", "badge", "series" ("11/15" shows "PART 11/15"), "beats": [{"t": spoken + caption line, "s": scene, "a": scene args}]}`

Scenes: compare {bad, good} · big {l1, l2, c: red|green|yel|pink|white} · list {items} · field {label, from, to, count} ·
search {q, results, sub} · link {url, from, msg} · timer {from} · delete {items} · grid {mixed} · calendar · calendar10 ·
clock · comments · chat {q, r} · chart {sorted, crown} · loop {center, sub} · save · follow {sub} · profile {bio, hl}

## Publish
Push the MP4 to videos/, wait ~1 min for GitHub Pages, then post
https://amarent7-sys.github.io/reels/videos/<id>.mp4 as a Reel (IG user id 17841412380756527).
