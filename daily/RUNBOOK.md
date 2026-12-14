# Daily animated Shorts — runbook

Two videos a day for Ankit Jha's YouTube channel **"Between the Lines with Ankit"**
(Composio YouTube account `youtube_modoc-rubine`, alias "CMA Ankit Jha"), and **every video that goes to YouTube is
also posted as a Reel on Instagram @cyberwarriorindia007** (Composio account `instagram_dingar-malmy`, ig_user_id `29802038166069187`).

| Slot | Time (IST) | Topic |
|---|---|---|
| `1pm` | 13:00 | The biggest **AI & tech** story of the last 48 hours |
| `7pm` | 19:00 | The top **trending AI / cyber-security / threat** story (breaches, scams, deepfakes, attacks, AI risk) of the last 72 hours |

Style reference: `singularity/` (the two videos Ankit approved on 5 Dec 2026). Every video must look and feel like those:
vertical 1080x1920 @30fps, animated neon motion graphics on a dark starfield, one bespoke animated scene per sentence,
a 1-second pattern-interrupt hook, kinetic captions with the spoken word highlighted, Kokoro voice, generated music bed
ducked under the voice, and the sign-off scene **"This is Ankit Jha. Stay tuned for more."**

## Hard rules
- **Accuracy first.** Every claim, name, number and date must come from at least two reputable sources found by web search in this run (major outlets, official blogs/advisories, CERT-In/CISA, company statements). No invented statistics; on-screen numbers must appear in a source. If a detail can't be confirmed, drop it. Attribute quotes ("X said ...").
- No drawn likeness of real people, no logos or brand marks, no copyrighted images/footage/music. Names as text are fine.
- No financial, medical or political advice; no graphic content; no private individuals.
- Do not repeat a topic already in `daily/LOG.md` or in the channel's last 15 uploads.
- Duration **≤ 59 s** (WhatsApp status + Shorts). Aim for 140-155 spoken words.
- Upload **public** to `youtube_modoc-rubine` and Instagram `instagram_dingar-malmy` only. Never use `youtube_scot-cholic` (Simply Legal India) or `youtube_bedaze-bethel` (Amar Enterprises).

## Steps
1. **Setup.** Attach `amarent7-sys/reels` with push access (add_repo), clone, read this file. Load Composio (ToolSearch → COMPOSIO_SEARCH_TOOLS, reuse its session id).
2. **Catch-up.** If `daily/LOG.md` has a row marked `PENDING` on YouTube or Instagram (upload failed earlier), post that MP4 to that platform first (step 8 or 9), once.
3. **Pick the topic** for this slot (WebSearch, several queries, recent results). Check `daily/LOG.md` and the channel's recent uploads (YouTube list for `youtube_modoc-rubine`) to avoid repeats.
4. **Write `daily/<YYYY-MM-DD>-<slot>/scripts.py`**: `V1 = [(scene_id, sentence), ...]` only (no V2). 12-15 sentences: hook (≤8 words, curiosity/shock), what happened, why it matters, 2-3 concrete facts, what it means for viewers / how to stay safe, then the last entry must be `("sign", "This is Ankit Jha. Stay tuned for more.")`. Write "A.I." for AI in the narration. Add tricky names to `PRON` in `tts.py` if needed.
5. **Build the folder.** Copy `engine.py render.py build.py music.py tts.py` from `singularity/`, and copy `singularity/scenes_v1.py` to `kit.py` (for `sc_sign`, `curve_draw`, `blackhole`). Write `scenes.py` with:
   ```python
   from engine import *
   from kit import sc_sign, curve_draw, blackhole, CX
   SERIES = "AI & TECH DAILY"          # 1pm;  7pm: "CYBER THREAT WATCH"
   def s_hook(d, fx, lt, dur, subs): ...  # one function per scene id, same signature as singularity/scenes_v1.py
   V1S = {"hook": s_hook, ..., "sign": lambda *a: sc_sign(*a, "AI & TECH DAILY")}
   V2S = {}
   ```
   Each scene draws its own animated visual for what is being said (counters, alert cards, terminals, gauges, maps-as-shapes, timelines, shields, VS splits, etc.), in the y-range 330-1250 (captions sit at y≈1440; header at the top). Reuse the helpers in `engine.py` (`text`, `pill`, `glitch_text`, `rings`, `check`, `cross`, `arrow`, easing `eo/eio/eback/prog`). Return `{"warp": .., "shake": .., "tint": ..}` like the reference.
6. **Render and check locally** (inside the folder): `pip install --break-system-packages kokoro-onnx soundfile`, then `python3 build.py daily/<YYYY-MM-DD>-<slot>` (downloads models/fonts from GitHub, makes `videos/daily/<...>/part-1.mp4`). Before the full build, run `python3 tts.py` and `python3 render.py v1 still` (and `still 0.3`) and LOOK at the frames: no overlapping or cut-off text, nothing hidden under captions, every scene readable. Fix and re-check. After the build, confirm with ffprobe: 1080x1920, ≤59 s, audio present; pull 4-6 frames and look at them.
7. **Commit and push** the folder and the MP4 (`git add daily/<...> videos/daily/<...>`; never commit model files — `.gitignore` covers them). Commit messages end with `Co-Authored-By: Claude <noreply@anthropic.com>`.
8. **Upload.** `GITHUB_GET_RAW_REPOSITORY_CONTENT` (owner amarent7-sys, repo reels, ref main, path `videos/daily/<...>/part-1.mp4`) gives an `s3url`; the `s3key` is its path after the bucket host, without the query string. Then `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with account `youtube_modoc-rubine`, `videoFile {name, mimetype: "video/mp4", s3key}`, privacyStatus `public`, categoryId `28`, title ≤ 70 chars ending with ` #Shorts`, description: 2-3 lines on the story, a "Sources:" line with the outlet names, `Narration is an AI voice; visuals are animated graphics.`, then 3-5 hashtags; 8-12 tags. If YouTube returns a quota/429 error, don't retry: mark the row `PENDING` in the log.
9. **Instagram Reel** (same video, every time): `INSTAGRAM_POST_IG_USER_MEDIA` with account `instagram_dingar-malmy`, ig_user_id `29802038166069187`, media_type `REELS`, share_to_feed true, `video_url` = `https://raw.githubusercontent.com/amarent7-sys/reels/main/<path to the mp4>` (the repo is public; no query string), caption = 1-line hook + 2-3 lines on the story + "Sources: ..." + "Narration is an AI voice; visuals are animated graphics." + 4-5 hashtags written with a plain `#` (never `%23`). Then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` with max_wait_seconds 300, then `INSTAGRAM_GET_IG_MEDIA` for the permalink. If it fails, retry once with a NEW container; never publish the same container twice. A YouTube failure must not stop the Instagram post, and vice versa. Never post to `instagram_rox-bagdi` (Simply Legal India).
10. **Verify** with `YOUTUBE_GET_VIDEO_DETAILS_BATCH` (title, privacy public) and the Instagram permalink.
11. **Log** a row in `daily/LOG.md`: date, slot, topic, YouTube link, Instagram link (or PENDING + reason for either), sources (URLs). Commit and push.
12. **Final message** (1-3 lines): title + YouTube and Instagram links, or exactly why something was not published.
