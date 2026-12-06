# LOCKED FORMAT (Ankit, 5 Dec 2026)
Ankit approved the final format and asked to lock it. Scheduled runs must follow this runbook exactly and must NOT change the format, kit (legal/kit), face library (legal/faces), covers, titles/post style, schedule or this runbook. Only Ankit can unlock it by asking explicitly for a change to the Supreme Court judgement videos. Allowed per run: new case folders, LOG.md rows, linkedin-pending.json updates.
Reference final video: legal/2026-12-06-dda (YouTube PQU3Z6iPiXs).

# Legal Shorts runbook (सर्वोच्च न्यायालय के फ़ैसले, Simply Legal India)

Two Hindi Shorts a day about recent Supreme Court of India judgements. Slots: `11am` and `8pm` IST.
This adapts the `animated-news-short` skill / `daily/RUNBOOK.md` to the legal series. Where they differ, this file wins.

## Accounts (Composio). Use ONLY these
- YouTube: `youtube_scot-cholic` (Simply Legal India).
- Instagram: `instagram_arcate-atwin` (@simplylegalindia, ig_user_id 29215653794764461).
- LinkedIn: `linkedin_adenia-fangle` ("Simplylegal India" profile).
- NEVER: youtube_modoc-rubine, youtube_bedaze-bethel, youtube_conin-dayal (Simply Devotional India, now Composio's DEFAULT YouTube account), instagram_bowed-anay, linkedin_souter-stract (other series / personal).
- SAFETY: pass `account` explicitly on EVERY Composio call (uploads, thumbnails, publish, permalink, LinkedIn), including inside workbench `run_composio_tool(..., account=...)`. Never rely on the default account. After a YouTube upload, check the response's `channelTitle` is "Simply Legal India"; if not, stop, don't post elsewhere, and report it.


## FORMAT v2 (Ankit, 5 Dec 2026) — applies to every Short from 6 Dec
1. **Cover first frame (thumbnail):** scene 1 is `cover3(hook, sub, mood=...)` (illustrated expressive face: shock|worry|surprise + gavel; never a real person). Older `cover(hook, sub)` from `legal/kit/lib.py`: red banner "सुप्रीम कोर्ट का बड़ा फ़ैसला", scales, a 2-line bold hook with a number or stakes (e.g. "18 साल बाद\nमिला ब्याज", "पट्टा ख़त्म,\nज़मीन वापस!") and a short sub-line. It is fully drawn at frame 0 (render.py skips the wipe on scene 1), so frame 0 = thumbnail. Save it: `ffmpeg -i part-1.mp4 -frames:v 1 -q:v 2 cover.jpg` and commit it next to part-1.mp4. Hooks must be true to the judgement (no exaggeration).
2. **Opening voice (pure Hindi):** line 1 `("intro", "सर्वोच्च न्यायालय के फ़ैसले, साधारण भाषा में।")` on the cover scene; line 2 `("case", "आज का मामला: <type> <no>/<year>। पीठ: न्यायमूर्ति X और न्यायमूर्ति Y।", <spoken with numbers in Hindi words>)` on `casecard(type, "no / year", [full judge names])`. Get the case number (Civil Appeal / SLP / WP no.) and bench from the judgement header (advocatekhoj.com judgement page or sci.gov.in PDF). Types in Hindi: दीवानी अपील, आपराधिक अपील, विशेष अनुमति याचिका (दीवानी/आपराधिक), रिट याचिका (दीवानी/आपराधिक), स्थानांतरण याचिका.
3. Then the story (no separate hook line; the cover is the hook). Keep total ≤ 58.5 s: cut lines rather than speeding the voice.
4. `engine.CITE` = neutral citation (2026 INSC nnnn) if known, else the LiveLaw citation.
5. **Titles/captions (viral-style but factual):** stakes-first hook in the first line (before the "more" cut), e.g. "18 साल बाद मिला टैक्स रिफंड का ब्याज! सुप्रीम कोर्ट का बड़ा फ़ैसला #Shorts". Then 3-5 👉 bullet facts, ONE comment question, case no. + citation + bench + date, full-judgement link, sources, disclaimer, 4-5 hashtags. Template: `legal/example/post-text-v2.md`.
6. **Full judgement link** on every platform: prefer the advocatekhoj.com judgement page (full text) or the sci.gov.in PDF; else the LiveLaw judgement page. YouTube description: link. Instagram: links aren't clickable, so write the site name. LinkedIn: link at the end.
7. **LinkedIn:** detailed text (1,200-2,500 chars): hook line, मामला/पीठ/तारीख़, "क्या हुआ था?" bullets, "सुप्रीम कोर्ट ने क्या कहा?" bullets, "आम आदमी के लिए मतलब", question, "पूरा फ़ैसला पढ़ें: <url>", sources, disclaimer, hashtags. BEFORE posting, escape ( ) [ ] { } < > @ * _ ~ | with a backslash (LinkedIn's text format cuts the post at an unescaped one). Don't escape # in hashtags. Avoid URLs containing _ ; pick another source link. Max 3,000 chars.
8. **Instagram cover:** pass `cover_url` = raw.githubusercontent URL of cover.jpg in INSTAGRAM_POST_IG_USER_MEDIA. **YouTube:** after upload, try `YOUTUBE_UPDATE_THUMBNAIL` with the cover.jpg raw URL; if it fails (Shorts/unverified channel), the first frame already shows the cover.

## 1. Setup
- Clone this repo (push access). Folder: `legal/<YYYY-MM-DD>-<slot>` (IST date).
- `pip install --break-system-packages kokoro-onnx soundfile`. Models from
  `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/` (`kokoro-v1.0.onnx` -> `kokoro.onnx`, `voices-v1.0.bin` -> `voices.bin`).
- Copy `legal/kit/*.py` into the folder, and `legal/kit/fonts-hi` to `<folder>/fonts`.

## 2. Catch-up
- If `legal/LOG.md` has a PENDING row, post that MP4 to the missing platform first, once.
- LinkedIn backlog: `legal/linkedin-pending.json` holds ready, already-escaped LinkedIn posts. Post today's new Short first, then at most ONE backlog item per run (`LINKEDIN_CREATE_VIDEO_POST` with its video_urn; if the URN is rejected, re-upload the mp4 raw URL with `LINKEDIN_UPLOAD_VIDEO`). On success remove it from the file and fill the LinkedIn cell in LOG.md.
- LinkedIn 429 "share limit has been reached for unverified members": the profile has a daily share cap. Don't retry in the same run; mark LinkedIn PENDING and add the post to `legal/linkedin-pending.json`.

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
- Scheduled runs start on a `claude/project-thread-*` branch, so a plain push never reaches main (the 6 Dec 11am run was found only on its branch, and the next run could repeat the case). ALWAYS finish with `git fetch origin main && git rebase origin/main && git push origin HEAD:main`, then confirm with `git log origin/main -1`. If main rejects the push, fix and retry; do not leave the work only on the branch.

## 8. Publish (failure on one platform must not stop the others)
- YouTube: `GITHUB_GET_RAW_REPOSITORY_CONTENT` for the MP4 s3key, then `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with account youtube_scot-cholic, public, categoryId "27", Hindi title <= 70 chars ending ` #Shorts`, description: 2-3 Hindi lines, case name + citation, `Sources:` line, "यह वीडियो केवल जानकारी के लिए है, कानूनी सलाह नहीं। आवाज़ AI से बनाई गई है।", 4-5 hashtags; 8-12 tags (Hindi + English). On quota/429: don't retry, mark PENDING.
- Instagram (account instagram_arcate-atwin on every call): `INSTAGRAM_POST_IG_USER_MEDIA` (REELS, share_to_feed true, video_url = raw.githubusercontent URL) then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (max_wait_seconds 300), then `INSTAGRAM_GET_IG_MEDIA` for the permalink. Caption: hook, 3-4 bullet points, the question, case + Sources, disclaimer, 4-5 plain `#` hashtags. Retry once with a new container on failure.
- LinkedIn: `LINKEDIN_UPLOAD_VIDEO` (video_url = raw URL) then `LINKEDIN_CREATE_VIDEO_POST` (PUBLIC) with account linkedin_adenia-fangle. Commentary: Hindi summary with numbered key points, a discussion question, case + Sources, disclaimer, 4-5 hashtags.
- Format reference: `legal/example/post-text.md`.

## 9. Log and report
- Add a row to `legal/LOG.md`: date | slot | case + topic | YouTube | Instagram | LinkedIn | sources. Commit, push.
- Final message: 1-3 lines with the title and three links, or exactly why something didn't publish.

## COVER FACES (from 6 Dec 2026, Ankit's own Gemini faces)
- Cover = `legal/kit/cover4.py` `cover4(photo, hook, sub, caseno, date, cy=...)`: photo face under the red banner, gold chip with the short case number in Hindi (e.g. "दीवानी अपील 5747/2012", "एसएलपी 2388/2025", "रिट याचिका 783/2025"), "फ़ैसला: <date in Hindi month>" line, then hook + pill. Copy cover4.py next to lib.py in the build folder.
- Pick the face from `legal/faces/faces.json` by the story's mood (shocked / surprised-happy / happy / relieved / worried / sad / angry / annoyed / thinking / confused / skeptical); use that entry's `cy` (crop centre). Don't reuse the face used in the last 3 logged Shorts (note the face file in the LOG row).
- These replace the illustrated face (cover3). Never use real people's photos.
