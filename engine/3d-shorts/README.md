# 3D Shorts kit (Ankit's "Aapka Haq 3D" format)
Vertical 1080x1920, 30 fps, 30 to 50 s, Hinglish voice, 3D cartoon characters on a round stage, word-highlighted captions, music. No paid video tools: three.js in headless Chromium, ffmpeg, Gemini voices. Made the 10 law Shorts, 5 AI news Shorts and 10 AI basics Shorts of Dec 2026.

Two looks, one engine:
- **Law** (Simply Legal India): bright backgrounds. Scripts without a `src` field. Last scene shows "legal advice नहीं".
- **AI** (Simply AI India): dark tech backgrounds, robots and chips. Scripts with `brand` and `src`; `src` is the small source line in the last scene.

## Files
kit.js = characters and props. scenes.js (law 1-5), scenes2.js (law 6-10), scenes3.js (AI news; also exports robot, chip, brain, rack, hacker, shield), scenes4.js (AI basics). Each file adds to one table `A[id]` and imports the one before. scripts/*.json = scripts. page.html draws a frame. render.py, sound.py (voice + music + effects), finish.sh (join, loudness, Drive version), clips.sh, voice_workbench.py.

## Make a new batch (up to 10 videos)
1. **Script**: scripts/<batch>.json = `[{"id":"1-topic-name","voice":"Kore","brand":"Simply AI India","src":"Source: ...","lines":[["spoken","caption"], ...]}]`. Each id starts with a different digit (1-9, then 0 for the tenth). 6 or 7 lines: hook question, short story with a name, the rule, what to do, caution, teaser "अगला video: ... को follow करें।". Spoken text has numbers as Hindi words; caption text has digits. English words stay in Latin letters. The two must otherwise match.
2. **Scenes**: new scenes<N>.js that imports from the last one, adds `A['<id>']=[...]`, one function per line: `(G,w)=>{ build objects, G.add(...); return t=>{ animate } }`. `w('word')` is the time that word of the caption is spoken. Visible area about x -1.9..1.9, y 0..3.6. Last scene: `end(()=>upd(object,scale,y),'teaser')`. Import path to export: `export {A}`.
3. **Push** the scripts file, then record voices with voice_workbench.py and commit them.
4. Copy this folder to a work folder and there: `bash setup.sh`; `export REPO=<repo> SC=scripts/<batch>.json SCENES=scenes<N>.js`; `bash clips.sh $SC legal3d-samples/<batch>`.
5. **Look first**: `python3 render.py still` (all) or `still 10 23` (video 1 line 0, video 2 line 3) writes st/*.jpg, two per scene. Tile and check every one before the render.
6. **Render**: two workers in the background, e.g. `python3 render.py 1 2 3` and `REV=1 python3 render.py 5 4 3`. About 3 minutes a video on 2 cores. Scenes already in o/ are skipped, so delete a scene's file to redo it.
7. `python3 sound.py`, then `bash finish.sh $SC "1 2 3 4 5"` -> out/ (full quality) and drive/ (about 6.4 MB).
8. Copy out/ to videos/<batch>/ here, commit, push. Upload drive/ files with the Google Drive connector's create_file (base64Content = `sha256:<hash>:<path>`; limit about 7 MB).

Old batches: law-1 clips are in legal3d-samples/<id>, law-2 too, ai-news in legal3d-samples/ai, ai-basics in legal3d-samples/ai-basics.

## Lessons
- **Never use gemini-3.8-flash-lite-tts**: Hindi words come out wrong (Ankit, 29 Dec 2026). Use gemini-3.1-flash-tts-preview. Leave gemini-2.5-flash-preview-tts for his daily automations.
- Send only the line as the prompt. With style instructions the newer models read the instructions aloud.
- 100 requests a day and 10 a minute per model, reset 1:30 PM IST; 10 videos need 60 to 70. Both accounts run out together.
- Short lines only: long audio is over the tool's response limit.
- The workbench is shared with other automations: functions with unique names, no global variables.
- Flags: `court()` has an Indian flag on top; hide it (see `nf` in scenes3.js) for other countries.
- No bar charts that imply data you do not have. Do not draw real people.

## Horizontal format
Set `FMT=wide` when running render.py for 1920x1080 (long YouTube videos). Without it, output stays 1080x1920. Scenes can read `fmt` from the page address to move objects (see scenes5.js).

## Long YouTube video (6-7 min)
Example: `scripts/ai-2027.json` + `scenes6.js`, `FMT=wide`. Each script line may carry a third and fourth value: chapter label (top right) and source (bottom right). Scenes are lists of `[object, [x,y,z,turn,size], time or spoken word, motion]` through `sc()`. Split rendering over workers with `PART=0/4` ... `PART=3/4`. Kit buildings carry an Indian flag: wrap with `nf()` for other countries.

## Devotional look (Simply Devotional India)
Example: `scripts/dev-2027.json` + `scenes7.js` (New Year 2027: long video `1-` with `FMT=wide`, reel `2-` vertical).
- Script keys: `"look":"dev"` gives warm saffron/gold backgrounds (PAL3 in page.html) and a drum-free music bed in sound.py (drone, bells, Bhupali plucks). `src` is shown small on the line that has "follow करें".
- `"vo":{"60":"Charon"}` sets another voice for single lines (Charon for mantras); voice_workbench.py reads it.
- scenes7.js props: diya/diyas, kalash (with sprouts), lotus, om, bell, temple, sun, moon, tulsi, thali, shankh, flute+feather, trishul, bow, flag, gada, modak, laddu, kite, gulal+puff, rakhi, mala, rangoli, petals, sparks, gudi, lingam, matki, wheel, soop, cane, water, hands, stars, orbit, chapter card, calendar dates. Symbols only, no deity figures.
- Do not spin the sun (`slow`/`spin`): its rays are flat and vanish edge-on.
- Record the reel's lines before the long video's: the daily limit (100 per model, shared by both keys) can end mid-batch.

## Thumbnail
`thumb.html` + `thumb.py` draw a 1920x1080 thumbnail (t.jpg) with the same characters; scale to 1280x720. Change the text in thumb.html.
- When gemini-3.1-flash-tts has no daily room and Ankit allows the paid key, gemini-2.5-pro-preview-tts works (50/day). Re-record a whole part on it rather than mixing models inside a part. It returns no audio (finishReason OTHER) for very short Sanskrit lines: record a mantra as one take and split it at the pauses.
- The Drive connector refuses files over about 7 MB. A 5-minute 1080p video goes in full to videos/ here; Drive gets a low-quality preview unless a bigger upload route exists.
