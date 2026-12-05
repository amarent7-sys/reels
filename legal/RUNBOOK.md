# Legal Shorts runbook (सर्वोच्च न्यायालय के फ़ैसले, Simply Legal India)

Two Hindi Shorts a day about recent Supreme Court of India judgements. Slots: `11am` and `8pm` IST.
This adapts the `animated-news-short` skill / `daily/RUNBOOK.md` to the legal series. Where they differ, this file wins.

## Accounts (Composio). Use ONLY these
- YouTube: `youtube_scot-cholic` (Simply Legal India).
- Instagram: `instagram_arcate-atwin` (@simplylegalindia, ig_user_id 29215653794764461).
- LinkedIn: `linkedin_adenia-fangle` ("Simplylegal India" profile).
- NEVER: youtube_modoc-rubine, youtube_bedaze-bethel, instagram_bowed-anay, linkedin_souter-stract (other series / personal).

## 1. Setup
- Clone this repo (push access). Folder: `legal/<YYYY-MM-DD>-<slot>` (IST date).
- `pip install --break-system-packages kokoro-onnx soundfile`. Models from
  `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/` (`kokoro-v1.0.onnx` -> `kokoro.onnx`, `voices-v1.0.bin` -> `voices.bin`).
- Copy `legal/kit/*.py` into the folder, and `legal/kit/fonts-hi` to `<folder>/fonts`.

## 2. Catch-up
- If `legal/LOG.md` has a PENDING row, post that MP4 to the missing platform first, once.

## 3. Pick the judgement
- Search for Supreme Court of India judgements from the last 2-5 days (advocatekhoj.com judgement list, livelaw.in/sc-judgments, scconline.com blog, verdictum.in, barandbench.com, lawbeat, lawchakra).
- Prefer rulings that matter to ordinary people (jobs, pensions, police, property, consumers, family, exams, rights).
- Skip any case already in `legal/LOG.md` (including rows marked MADE), `daily/LOG.md` legal rows, or the channel's last 15 uploads.
- Confirm case name, citation, bench, date and every number in at least two sources. Drop what you can't confirm.
- No legal advice, no naming private victims, nothing sub judice framed as final.

## 4. Script (`scripts.py`, `LANG = "hi"`)
- `V1 = [(scene, caption, spoken?), ...]`. First entry is always `("intro", "सर्वोच्च न्यायालय के फ़ैसले।")`; last is `("sign", "मैं हूँ अंकित झा। जुड़े रहिए।")`.
- PURE HINDI voiceover and on-screen text: no English words, no Latin letters. Spell acronyms in Hindi (UPSC -> संघ लोक सेवा आयोग, DGP -> पुलिस महानिदेशक, HC -> उच्च न्यायालय). Speak numbers as Hindi words (3rd field); captions may show digits.
- Hook of 8 words or fewer, what the court decided, facts, why it matters, closing question.
- Total must stay at or under 59 s. About 120-135 Hindi words at Kokoro hm_omega speed 1.15. Run `python3 tts.py` and check `v1_segs.json`; trim and rerun if over 58 s.
- Mispronunciations: add phoneme fixes to `PHFIX` in tts.py (पेंशन is already fixed).

## 5. Scenes (`scenes.py`)
- Easiest: `from lib import *` (legal/kit/lib.py has ready scene factories: court, bignum, checklist, stampcard, vs, quote, timeline, icon, outro; see legal/2026-12-05-batch-*/scenes.py). Or start from `legal/example/scenes.py`: same imports, `engine.CITE = "<citation>"`, `SERIES = "सर्वोच्च न्यायालय के फ़ैसले"`, `from intro import s_intro`, the `s_sign` end card, `V1S` mapping every scene id, `V2S = {}`.
- One animation per sentence, in y 330-1250 (captions sit at y~1440). Navy-and-gold court look only. No starfield/tech look, no real logos, no photos of judges.
- Devanagari text must use `spacing=0`.

## 6. Render and check
- `FONT_DIR=$PWD/fonts python3 render.py v1 still 0.7` (and 0.3), montage stills, LOOK at them, fix overlaps/cut-offs.
- `python3 mk.py . part-1.mp4` (about 3-4 min). ffprobe: 1080x1920, <= 59 s, audio present. Look at 5-6 frames.
- Copy the MP4 to `videos/legal/<folder>/part-1.mp4` and to `/mnt/project-files/videos/daily-legal/<folder>.mp4` if that folder exists.

## 7. Commit and push
- `git add legal/<folder> videos/legal/<folder> legal/LOG.md`; never commit models, fonts/, wav, segs. Push to main.

## 8. Publish (failure on one platform must not stop the others)
- YouTube: `GITHUB_GET_RAW_REPOSITORY_CONTENT` for the MP4 s3key, then `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with account youtube_scot-cholic, public, categoryId "27", Hindi title <= 70 chars ending ` #Shorts`, description: 2-3 Hindi lines, case name + citation, `Sources:` line, "यह वीडियो केवल जानकारी के लिए है, कानूनी सलाह नहीं। आवाज़ AI से बनाई गई है।", 4-5 hashtags; 8-12 tags (Hindi + English). On quota/429: don't retry, mark PENDING.
- Instagram: `INSTAGRAM_POST_IG_USER_MEDIA` (REELS, share_to_feed true, video_url = raw.githubusercontent URL) then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (max_wait_seconds 300), then `INSTAGRAM_GET_IG_MEDIA` for the permalink. Caption: hook, 3-4 bullet points, the question, case + Sources, disclaimer, 4-5 plain `#` hashtags. Retry once with a new container on failure.
- LinkedIn: `LINKEDIN_UPLOAD_VIDEO` (video_url = raw URL) then `LINKEDIN_CREATE_VIDEO_POST` (PUBLIC) with account linkedin_adenia-fangle. Commentary: Hindi summary with numbered key points, a discussion question, case + Sources, disclaimer, 4-5 hashtags.
- Format reference: `legal/example/post-text.md`.

## 9. Log and report
- Add a row to `legal/LOG.md`: date | slot | case + topic | YouTube | Instagram | LinkedIn | sources. Commit, push.
- Final message: 1-3 lines with the title and three links, or exactly why something didn't publish.
