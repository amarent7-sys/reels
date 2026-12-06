# Devotional runbook (Simply Devotional India, 4 posts a day)

Started 6 Dec 2026 on Ankit's go-ahead. Fully separate from `legal/` (locked): never touch legal/, its kit, faces, logs or accounts.

## Hard rules
- Publish ONLY to YouTube Composio account `youtube_conin-dayal` (channel Simply Devotional India, UCTCbFhw59wii3WHC_KKtZdA). Always pass `account` explicitly. NEVER youtube_scot-cholic, youtube_modoc-rubine, youtube_bedaze-bethel. After each upload check the response `snippet.channelId` is UCTCbFhw59wii3WHC_KKtZdA; if not, stop and report.
- YouTube only for now (no Instagram/LinkedIn for devotional).
- Pure Hindi in Devanagari. Mantra/verse lines in Devanagari too. No English words or Latin letters in voice or on screen.
- Respectful and non-political: no communal or sectarian comparisons, no fear-selling ("share or bad luck"), no miracle cures or money/health promises, no claims that the video is a priest or astrologer. Stories only from well-known scripture and folk tradition, told faithfully.
- Images: only from `devotional/images/` (see CREDITS.json) or newly added Wikimedia Commons files that are CC0, public domain, CC BY or CC BY-SA at 1800px+ on the long side. Never AI-faces, never other people's photos from the web, never film stills or calendar-art from random sites. Ankit's own library (when he sends it, it will be in `devotional/library/`) is used FIRST.
- Voice: free Kokoro. Female `hf_alpha` at 10 AM and 10 PM, male `hm_omega` at 2 PM and 6 PM.
- Variety (YouTube inauthentic-content policy): never the same title pattern, same story, same image order or same opening line twice in a week. Check `devotional/LOG.md` first and skip anything already made.

## Daily plan (IST). Weekday decides the deity of the day
Mon Shiv/Mahadev, Tue Hanuman, Wed Ganesh, Thu Vishnu/Sai Baba/Krishna, Fri Mata Rani (Durga, Lakshmi, Santoshi), Sat Shani/Hanuman, Sun Surya/Ram.

| Slot | Run starts | Format | Voice | Length |
|---|---|---|---|---|
| 10 AM | 9:27 | "सुबह का मंत्र" Short: day's deity, a 2-line verse/mantra (Chalisa, aarti, stotra), simple meaning, blessing. Reference: `s1-hanuman-bhajan` | female | 35-50 s |
| 2 PM | 13:27 | "क्या आप जानते हैं?" Short: one true, interesting fact or story-question about the deity/festival/temple. Reference: `s2-ganesh-fact` | male | 45-58 s |
| 6 PM | 17:12 | Long 16:9 bhakti katha on the deity of the day (or the festival nearby), about 3.5-4 min. Reference: `s4-markandeya-katha` | male | 200-240 s |
| 10 PM | 21:27 | "भक्त की कहानी" Short: one emotional devotee story, ends with a calm "शुभ रात्रि" blessing. Reference: `s3-sudama-story` | female | 45-58 s |

Shorts are vertical 1080x1920 and must be under 60 s (aim 45-58). The long video is 1920x1080.
If a festival or tithi falls today or tomorrow (check a panchang site), use it for the 6 PM katha and the 10 AM mantra.

## Steps (every run)
1. Clone amarent7-sys/reels (push access). `git pull`. Read this file and the last 12 rows of `devotional/LOG.md`.
2. Pick the topic: IST date and weekday decide the deity; the slot decides the format. Confirm the story/verse text against 2 sources (for example Gita Press, Wikipedia/Wikisource, a reputable bhajan/stotra site). Drop anything you can't confirm. Keep verses exact; the "meaning" lines in simple Hindi.
3. `bash devotional/kit/newrun.sh <YYYY-MM-DD>-<slot>` (slot: 10am, 2pm, 6pm, 10pm). Add `LANDSCAPE=1` when building the 6 PM katha.
4. Write `scripts.py` in that folder (`VOICE`, `SPEED` 0.92-0.95, `GAP`, `LINES=[(scene, caption, spoken?)]`) and `scenes.py` (`LABEL`, `SCENES`, per scene `img=`, `kb=` Ken Burns, `chip=`; first scene `kind="cover"` with `top`, `hook`, `sub`; last `kind="end"` with `big`, `sub` asking for a comment). Copy the reference sample's structure. COVER STYLE (Ankit 6 Dec: covers must stop the scroll): scene 1 of every Short is `kind="cover2"` (see kit/cover2.py, examples in videos/devotional/covers-v2/): a TIGHT close-up of the deity's face from the picture (use `kb=((zoom, cx, cy), (zoom, cx, cy))` with the same start/end so it is static, zoom 1.6-2.4 on the face), warm glow and rays, 2 hook lines of 8 words or fewer in big white+gold type, a red top tag (`top`), a gold sub pill (`sub`), and `glow=(fx, fy)` = face centre as fractions of the frame. Spec keys: img, kb, lines=[..], top, sub, glow. The hook must be true to the content, emotional, a question or a promise ("संकट कटै मिटै सब पीरा", "द्वारका के राजा रो पड़े!"), never fear-selling. Look at the frame-0 still before the full build; the face must be large, uncropped at the forehead and not covered by text. The 10 AM/2 PM/10 PM Shorts use it; the 6 PM katha also needs a 16:9 thumbnail made with cover2 (`compose_right` + `make(..., layout="left")`, 1280x720) saved as `thumb.jpg`.
   - Only `img` names that exist in `devotional/images/`. Use a different painting/crop order than the last videos with that deity. If the deity has no suitable image, see "New images" below, else use the closest library image and keep the label honest.
   - Spoken text: digits as Hindi words. Fix mispronunciations with `PHFIX` in scripts.py.
5. `python3 tts.py`, check `segs.json` length (Short <= 58.5 s; cut lines, don't speed up). 
6. `FONT_DIR=$PWD/fonts python3 render.py still 0.6` (add `LANDSCAPE=1` for the katha). LOOK at the stills (montage them) and fix cut-off text, wrong chips or heads cropped.
7. Build: `FONT_DIR=$PWD/fonts python3 mk.py katha out.mp4 0.30` (music style `bhajan` for aarti/bhajan feel). For the 16:9 katha, render in 4 parallel shards: `LANDSCAPE=1 SHARD=k/4 python3 render.py full` for k=0..3 (in background, `wait`), run `python3 music.py katha`, then the concat and mix steps of mk.py (see how it was done for s4; mk.py's concat/mix part works on `parts/list.txt`) with music volume 0.28.
   `ffprobe`: Short 1080x1920 and < 60 s; katha 1920x1080. Look at 4-5 frames.
8. Save the cover: for Shorts `ffmpeg -ss 0 -i <mp4> -frames:v 1 -q:v 2 videos/devotional/daily/<folder>.jpg` (frame 0 is the cover); for the katha use the cover2 `thumb.jpg` copied to the same path. Copy the final MP4 to `videos/devotional/daily/<folder>.mp4` (create dir) and to `/mnt/project-files/videos/devotional/daily/` if that exists. Commit (never models, wav, segs, parts, stills) and push to the branch you were given; if you can only push to main, push to main.
9. Upload: `GITHUB_GET_RAW_REPOSITORY_CONTENT` (path of the mp4, ref = branch) returns `data.content.s3url`; the s3key is the URL path without host or query. Then `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with account `youtube_conin-dayal`, categoryId "22", privacyStatus "public", Hindi title <= 70 chars (Shorts end with ` #Shorts`), description, tags. Uploads can take 1-4 minutes; if the call returns a timeout, check the channel's recent uploads (YOUTUBE search forMine) before retrying so you never double-post. After upload try `YOUTUBE_UPDATE_THUMBNAIL` (account youtube_conin-dayal, public raw GitHub URL of the committed cover/thumb.jpg, JPG under 2 MB) for every video. If it returns 403 (channel not verified for custom thumbnails yet; the Simply Devotional India channel itself reported longUploadsStatus "eligible" on 6 Dec, "allowed" means verified) skip it and note "thumb pending" in LOG.md. At the start of each run, retry the thumbnail of every LOG row marked "thumb pending" (the cover jpg is next to the mp4, or `videos/devotional/covers-v2/c1..c5.jpg` for the 5 sample videos 051CvSJMmTM=c1, hI-KaErg4B0=c2, CQJghdXo9yE=c3, 1NloGivyAko=c4, UBn5C-fTZY0=c5) and remove the note on success; the thumbnail call costs only 50 quota units; the first frame already is the cover for Shorts.
   Description template: 2-3 Hindi lines about the video; a comment question; "🙏 रोज़ भक्ति के लिए Simply Devotional India को सब्सक्राइब करें।"; 4-6 hashtags; "आवाज़ AI से बनाई गई है।"; picture credits for every image used (Wikimedia Commons title + author + licence, from CREDITS.json; BY-SA/BY images must name the author).
10. Verify `snippet.channelId` (see rules). Add a row to `devotional/LOG.md`: date | slot | deity | topic | video id | images used | notes. Commit and push.
10b. QUOTA: the YouTube API daily quota (10,000 units, an upload costs 1,600) resets at midnight Pacific = 1:30 PM IST. On `quotaExceeded` (403) do NOT retry in the same run and do NOT re-upload: add the MP4 to `devotional/LOG.md` as PENDING (slot, path `videos/devotional/daily/<folder>.mp4`, title and description text saved as `<folder>/post.json`), commit and push. At the start of every run (step 1) post any PENDING row first (oldest first, one per run so quota is left for today's video), then fill the video id in the LOG row. Avoid wasting quota: no searches or list calls beyond the one channelId check on the upload response.
11. Final message, 1-3 lines: title + YouTube link, or exactly what failed and why. A failure must not leave a half-posted duplicate; if the build can't finish in time, still publish a shorter version rather than skip the slot, but never a broken video.

## New images (only when the deity has no good picture)
The container cannot reach commons.wikimedia.org. Use the Composio workbench (COMPOSIO_REMOTE_WORKBENCH): search the Commons API for the deity, filter licences (CC0, public domain, CC BY, CC BY-SA), prefer paintings, murals, sculptures and temple idols with the deity clearly shown, width 1800+. Download via `https://upload.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<name>/<w>px-<name>` (h = md5 of the underscored file name, width 2560), with a descriptive User-Agent and short sleeps (429s are common). Push the file to `devotional/images/` on the branch with the GitHub contents API (`proxy_execute` PUT) and `git pull`. Add title, page URL, licence and author to `images/CREDITS.json`. Add at most 3 new images per run. Long workbench cells time out at 60 s: run downloads in a background thread and poll a log file.
If the workbench helper functions are missing, run `import os; os._exit(0)` once; the next call gets a fresh sandbox with helpers.

## Per-slot style notes
- 10 AM mantra: cover top "सुबह का मंत्र", chip rows "<deity> चालीसा/आरती/मंत्र", "अर्थ", end "कमेंट में लिखिए, <जयकारा>".
- 2 PM fact: cover top "क्या आप जानते हैं?", a question hook, 5-7 short lines, end with the jaikara.
- 6 PM katha: title card, 10-14 scenes, mantra scene, end card with the jaikara and a "like and subscribe" line in Hindi. Add one short intro line "आज की कथा".
- 10 PM story: opening line with the emotional hook, short sentences, last spoken line is "शुभ रात्रि, जय <देव>।"
