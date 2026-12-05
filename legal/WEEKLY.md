# Weekly roundup runbook (इस सप्ताह के फ़ैसले, Simply Legal India)

One Hindi roundup every **Friday, published around 6 PM IST**, covering Supreme Court of India rulings from the previous Saturday up to Friday afternoon.
It follows `legal/RUNBOOK.md` (accounts, language rules, sources, kit, publishing calls). This file lists only what is different for the weekly.

## Format (decided 5 Dec 2026, Ankit: "most viewers will see it on mobile")
- Vertical 1080x1920, **2:30 to 2:55 (hard max 2:58 / 178 s)**. Under 3 minutes it still counts as a YouTube Short and an Instagram Reel, so it reaches mobile feeds.
- Pure Hindi voiceover and on-screen text (same rules as the dailies), free Kokoro voice hm_omega, speed 1.15. About 330-360 Hindi words.
- Header pill: "सर्वोच्च न्यायालय के फ़ैसले · साप्ताहिक"; citation chip = the date range (e.g. "28 नवंबर – 4 दिसंबर 2026").
- Opens with the series intro (scales + "सर्वोच्च न्यायालय के फ़ैसले"), ends with the अंकित झा card ("हर शुक्रवार, हफ़्ते के फ़ैसले").

## Format v2 additions (5 Dec 2026)
- Frame 0 = cover/thumbnail: use `cover(hook, sub, top="सुप्रीम कोर्ट: इस हफ़्ते के बड़े फ़ैसले")` from legal/kit/lib.py as the first scene (render.py skips the wipe on scene 1); save frame 0 as cover.jpg; Instagram cover_url + try YOUTUBE_UPDATE_THUMBNAIL.
- Each case segment shows/says its case number and bench briefly (on screen at least; spoken "पीठ: न्यायमूर्ति X और Y").
- Post text: list each case with case no., bench and full-judgement link (YouTube/LinkedIn); LinkedIn detailed and escaped as in RUNBOOK.md FORMAT v2 item 7.

## FINAL FORMAT (locked by Ankit, 5 Dec 2026). Same rules as RUNBOOK "FORMAT v2" + "COVER FACES", weekly version
Change nothing in this format unless Ankit asks for it himself.
1. **Face cover = frame 0 (thumbnail).** Scene `intro` is `("cover", dict(photo=FACE, hook="<2 lines, \n>", sub="इस हफ़्ते के 3 बड़े फ़ैसले", weekrange="<range>", cy=<face cy>))` from wkit.py (it reuses `legal/kit/cover4.py`, so copy cover4.py and lib.py into the build folder). Pick the face from `legal/faces/faces.json` by the week's main mood, use its `cy`, copy it as `face.jpg` next to scenes.py, and don't reuse a face from the last 3 LOG rows (note the face file in the LOG row). Save `ffmpeg -i weekly.mp4 -frames:v 1 -q:v 2 cover.jpg` and commit it beside weekly.mp4.
2. **Opening voice:** line 1 is `("intro", "सर्वोच्च न्यायालय के फ़ैसले, साधारण भाषा में।")` on the cover scene. Then the title line.
3. **Case numbers:** every `story` scene gets `caseno="<type in Hindi> <no>/<year>"` (e.g. "दीवानी अपील 5747/2012", "विशेष अनुमति याचिका 22237/2026", "रिट याचिका (दीवानी) 310/1996"), taken from the judgement header (advocatekhoj judgement page or sci.gov.in PDF). Each story's first spoken line names the bench (न्यायमूर्ति X और न्यायमूर्ति Y). Post texts list case no. + citation + bench + date for every case.
4. **Titles/captions:** stakes-first hook in the first line, then 👉 bullets (one per story, quick bite, next week), ONE comment question, the cases, full-judgement links, sources, disclaimer, 4-5 hashtags (`legal/example/post-text-v2.md` style). YouTube title ends ` #Shorts`.
5. **Full judgement link for every case:** advocatekhoj.com judgement page or sci.gov.in PDF, else LiveLaw. YouTube description: links. Instagram: site names (links aren't clickable). LinkedIn: links at the end.
6. **LinkedIn:** detailed write-up (1,200-2,800 chars): hook line, then per story "मामला/पीठ/तारीख़" + 2-3 bullets on what the court said + "आम आदमी के लिए मतलब", the quick bite, next week, question, "पूरा फ़ैसला पढ़ें:" links, sources, disclaimer, hashtags. Escape ( ) [ ] { } < > @ * _ ~ | with a backslash before posting (not # in hashtags); avoid URLs containing _. Max 3,000 chars. On LinkedIn 429 share limit: don't retry, mark PENDING and add the post to `legal/linkedin-pending.json`.
7. **Instagram:** pass `cover_url` = raw.githubusercontent URL of cover.jpg. **YouTube:** after upload try `YOUTUBE_UPDATE_THUMBNAIL` with cover.jpg; if it fails, frame 0 already shows the cover.
8. Header citation chip stays the week range; length limit stays ≤ 178 s.

## Running order (scene ids → templates in `legal/weekly-kit/wkit.py`)
| Time | Segment | Template |
|---|---|---|
| 0:00 | Series intro | `intro` (automatic) |
| 0:03 | Title: इस सप्ताह के फ़ैसले + date range | `title` |
| 0:08 | Cold open: the week in one line | `point` |
| 0:15 | The three headlines (one spoken line each) | `glance` |
| 0:25 | Story 1 + deep dive: background timeline, the rule, what it means for you (~65 s) | `story`, `point`, `timeline`, `stamp` |
| 1:30 | Story 2 (~35 s) | `story`, `point`, `stamp` |
| 2:05 | Story 3 (~25 s) | `story`, `point` |
| 2:30 | 1-2 quick bites, prefer "your rights / your wallet" items (~15 s) | `bite`, `stamp` |
| 2:45 | Next week to watch (listed hearings) | `next` |
| 2:50 | Takeaway, comment question, sign-off | `point`, `question`, `sign` |

Rules for picking: at least one of the three stories, and the quick bites, should be rulings the daily Shorts did NOT cover (check `legal/LOG.md`). For stories already covered by a daily, add something new (background, what happens next, who else is affected).

## Steps
1. Setup as in RUNBOOK §1, folder `legal/weekly/<Friday date>` (IST). Copy `legal/kit/*.py`, `legal/weekly-kit/wkit.py` and `legal/kit/fonts-hi` (→ `fonts`) into a scratch build folder.
2. Research the week: advocatekhoj.com judgement list, lawchakra.in/supreme-court, livelaw weekly digest, verdictum weekly overview, barandbench, lawbeat. Two sources for every fact; drop anything you can't confirm. Note next week's listed Constitution Bench / big hearings.
3. Write `scripts.py` (start from `legal/weekly/2026-12-04-test/scripts.py`) and `scenes.py` (only the `SPEC` dict changes; each scene id maps to `(template, kwargs)`). Keep each on-screen line short (≤ 22 characters per line, 2-3 lines).
4. `python3 tts.py`; check `v1_segs.json` duration ≤ 178 s; trim and rerun if over.
5. `FONT_DIR=$PWD/fonts python3 render.py v1 still 0.7`, montage the stills, LOOK at them, fix overlaps. Then `python3 mk.py . weekly.mp4` (~7 min). ffprobe: 1080x1920, ≤ 178 s, audio present.
6. Copy the MP4 to `videos/legal/weekly/<date>/weekly.mp4` and `/mnt/project-files/videos/weekly/<date>.mp4` if that folder exists. Commit `legal/weekly/<date>`, `videos/legal/weekly/<date>`, `legal/LOG.md`; push to main.
7. Publish exactly as RUNBOOK §8 (same three accounts only, failure on one must not stop the others), with these texts:
   - YouTube title: `इस सप्ताह के फ़ैसले (<date range>): <top story in ≤ 4 words> #Shorts` (≤ 90 chars). Description: one Hindi line per story with case name + date, a "अगले हफ़्ते" line, Sources line, the standard disclaimer, 5 hashtags incl. #SupremeCourt #SimplyLegalIndia #WeeklyRoundup.
   - Instagram caption: hook line, numbered stories (1 line each), quick bites, next week, the comment question, cases + Sources, disclaimer, 5 hashtags.
   - LinkedIn commentary: same as Instagram, with numbered key points and a discussion question.
   - Format reference: `legal/weekly/2026-12-04-test/post-text.md`.
8. Log a row in `legal/LOG.md` with slot `weekly`, commit, push. Final message: 1-3 lines with the title and the three links, or exactly what failed and why.
