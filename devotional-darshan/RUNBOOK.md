# Daily darshan Shorts: runbook (Simply Devotional India)

Two Shorts a day in the "daily darshan" style that Ankit approved on 17 Dec 2026: temple doors open on the
deity of the day, a short Hindi line, the day's mantra chanted 3 times with a lamp counter, a blessing,
the comment ask, then "Simply Devotional India को फ़ॉलो कीजिए" and the doors close so the Short loops.
Voice: Gemini TTS, voice Charon (Ankit: Kokoro's pronunciation was poor). Everything else is made in code.

| Slot | Run starts (IST) | What changes |
|---|---|---|
| `10am` | 09:30 | Morning darshan: the day's main print, fresh lines n2 + n3 |
| `6pm`  | 17:30 | Evening "संध्या दर्शन": second print first, night colours, fresh lines n1 + n2 + n3 |

Fully separate from `legal/`, `daily/` and the old `devotional/` kit. Never touch those folders.

## Hard rules
- Publish ONLY to YouTube with Composio account `youtube_conin-dayal` (channel Simply Devotional India,
  `UCTCbFhw59wii3WHC_KKtZdA`). Always pass `account` explicitly. After the upload, check that the answer's
  `snippet.channelId` is `UCTCbFhw59wii3WHC_KKtZdA`; if not, stop and report. Never use youtube_scot-cholic,
  youtube_modoc-rubine or youtube_bedaze-bethel. YouTube only (no Instagram for this channel yet).
- Gemini is only for the voice. Free key `gemini_tue-dedo` first; the paid key `gemini_gally-godet` only after
  a quota error (the voice script does this by itself). No Gemini images, never AI video.
- Pictures: only the files in `assets/images/` (public domain or CC0, credits in `plan.json`). No other images.
- Lines are pure Hindi in Devanagari (the only Latin words are "Simply Devotional India" in the stored follow line).
  Respectful and simple: no fear ("share or bad luck"), no promises of money, cures or results, no politics,
  no claims that the video is a priest or astrologer. Blessings are wishes ("... बनाए रखें", "... दूर करें").
- Never repeat lines: read the last 14 rows of `LOG.md`; today's n2 and n3 must differ from every earlier row
  for this deity and from the stored lines in `plan.json`.
- Shorts are 1080x1920 and at most 59 s. Never speed the voice up; shorten the lines instead.
- Look at `stills/contact.jpg` before the full render.

## Steps (every run)
1. **Setup.** Attach `amarent7-sys/reels` with push access (add_repo), clone it (`--depth 50` is fine), read this file.
   Install: `pip install --break-system-packages numpy scipy soundfile pillow` (add `imageio-ffmpeg` if `ffmpeg`
   is missing). Check: `python3 -c "from PIL import features; assert features.check('raqm')"` must pass
   (Hindi text shaping); if not, `pip install --break-system-packages --upgrade pillow`.
   Load Composio (ToolSearch → COMPOSIO_SEARCH_TOOLS with a new session; reuse its session id).
2. **Today.** IST date and slot decide everything: `RUN=devotional-darshan/runs/<YYYY-MM-DD>-<slot>`.
   The weekday picks the deity, mantra, pictures and stored takes in `plan.json` (Mon Shiv, Tue Hanuman,
   Wed Ganesh, Thu Vishnu, Fri Lakshmi, Sat Shani, Sun Surya). If `LOG.md` already has a row for this date and
   slot with a video id, stop: it was posted.
3. **Catch-up.** If a `LOG.md` row is marked `PENDING` (upload failed earlier), upload that MP4 first (step 9),
   oldest first, one per run, and fill in its video id.
4. **Write fresh lines** into `$RUN/lines.json` (UTF-8, `ensure_ascii=False`):
   - `n2`: who the deity is, 4 to 10 words, names and epithets from well-known tradition, ends with the deity's name
     and "।". Example (Tue): `अंजनी के लाल, राम दूत, महाबली हनुमान।`
   - `n3`: a gentle blessing wish, 6 to 12 words, ends with "।". Example: `हनुमान जी हर डर दूर करें, और हर काम में विजय दें।`
   - 6pm only, `n1`: exactly `आज <day> की संध्या है। रुकिए... <deity> के दर्शन कीजिए।` with the day and deity
     names from `plan.json` (`day_hi`, `deity_hi`), e.g. `आज मंगलवार की संध्या है। रुकिए... बजरंगबली के दर्शन कीजिए।`
     (the doors open on "रुकिए...", so keep that word with its three dots).
   Commas make the pauses the captions follow, so put one at each natural breath.
5. **Record the voice** in the Composio workbench (COMPOSIO_REMOTE_WORKBENCH), one cell, exactly:
   ```python
   import requests
   OUT_DIR = "devotional-darshan/runs/<YYYY-MM-DD>-<slot>/voice"
   REQS = [{"take": "n2", "kind": "narration", "text": "<n2>"},
           {"take": "n3", "kind": "narration", "text": "<n3>"}]          # 6pm: add {"take": "n1", ...} first
   exec(requests.get("https://raw.githubusercontent.com/amarent7-sys/reels/main/devotional-darshan/engine/tts_workbench.py", timeout=30).text)
   ```
   It records with Charon (free key first), commits the FLAC takes to GitHub and prints one line per take.
   If the cell says helpers like `run_composio_tool` are missing, run `import os; os._exit(0)` once and run it again.
   Then in the container: `git pull --rebase origin main`.
   If the voice can't be recorded (both keys fail, or 3 tries time out), delete `$RUN/lines.json` and go on:
   the build then uses the weekday's stored takes and the video still goes out. Note "stored lines" in the LOG.
6. **Build**: `python3 devotional-darshan/engine/build.py prepare $RUN`
   - It checks each take's length and pace. "record it again": re-record that take once (step 5 with only it).
   - "too long": shorten n2/n3 by 2-3 words and record again once; if still too long, delete `lines.json`.
   Then `python3 devotional-darshan/engine/build.py mix $RUN` and `... stills $RUN`, and LOOK at
   `$RUN/stills/contact.jpg` (10 frames): the deity's face visible and not cut at the forehead, no text cut off
   or overlapping. Then `... video $RUN` (about 3-4 minutes on 4 cores; run it in the background with a long
   timeout), `... post $RUN` (writes `post.json`: title, description, tags) and `... check $RUN`, which must print PASS.
   Pull 3 frames of the MP4 (`ffmpeg -ss 10 -i $RUN/out/short.mp4 -frames:v 1 f10.jpg`, also 30 and 50 s) and look.
7. **Save**: `mkdir -p videos/devotional-darshan && cp $RUN/out/short.mp4 videos/devotional-darshan/<YYYY-MM-DD>-<slot>.mp4`.
   Commit `$RUN` (lines.json, day.json, post.json, voice/, stills/contact.jpg) and the MP4 (the folder's
   `.gitignore` keeps wav files out). `git pull --rebase origin main`, then `git push origin HEAD:main`
   (retry the pull/push once if another routine pushed at the same time).
8. **Upload**: `GITHUB_GET_RAW_REPOSITORY_CONTENT` (owner amarent7-sys, repo reels, ref main, path
   `videos/devotional-darshan/<YYYY-MM-DD>-<slot>.mp4`) gives `data.content.s3url`; the s3key is that URL's path
   without the host and without the query string. Then `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with account
   `youtube_conin-dayal`, `videoFile {name: "<YYYY-MM-DD>-<slot>.mp4", mimetype: "video/mp4", s3key}` and title,
   description, tags, categoryId "22", privacyStatus "public" from `post.json`.
   Uploads take 1-4 minutes. If the call times out, look at the channel's latest uploads before trying again,
   so the video is never posted twice.
9. **Quota**: YouTube's daily quota resets at 1:30 PM IST. On `quotaExceeded` (403) don't retry in this run:
   log the row as `PENDING` with the MP4 path, commit and push; the next run posts it first.
10. **Verify** `snippet.channelId` (hard rules), then add a row to `LOG.md`:
    `| date | slot | weekday | n2 | n3 | picture | video id or PENDING | notes |` (notes: stored lines, paid key, retakes).
    Commit and push.
11. **Final message**, 1-3 lines: the title and `https://youtube.com/shorts/<id>`, or exactly what failed and why.
    Never leave a half-posted duplicate.

## Files
- `plan.json`: the 7 days (deity, mantra, greeting, colours, pictures with credits, stored lines, mantra word times).
- `engine/`: `build.py` (steps), `align.py` (word times from the known text, no speech model needed), `cfg.py`,
  `mix.py` (tanpura, pad, flute, bells, conch, chorus on the chant: all made in code), `comp.py` (frames: 3D temple
  doors rendered once in Blender, the deity print, light rays, petals, diyas, captions, mantra karaoke, comment box,
  follow card), `tts_workbench.py` (voice, runs in the Composio workbench).
- `voice/<weekday>/`: stored Charon takes n1-n4 and the mantra `m` (chanted once; the build plays it 3 times).
  `voice/common/n5.flac`: the follow line. `assets/`: temple frame, doors, bell, `images/`. `fonts/`: Noto + Playfair (OFL).
- `runs/<date>-<slot>/`: one folder per video. `LOG.md`: every run.

## Changing things
- A new picture: put a public-domain or CC0 file in `assets/images/`, add it to the day in `plan.json` with
  `focus` (x, y of the face as fractions of the picture) and `credit`, run `stills` and look.
- A stored take that sounds wrong: record it again with step 5 using `OUT_DIR = "devotional-darshan/voice/<weekday>"`.
  A mantra retake needs new `mantra_words` times in `plan.json` (word start/end in seconds).
