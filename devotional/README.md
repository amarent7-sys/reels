# Hindi devotional channel: sample videos (5 Dec 2026)

Separate from `legal/`. Nothing here is posted or scheduled.

## Samples
| Folder | Format | Length | Slot it fits |
|---|---|---|---|
| `s1-hanuman-bhajan` | Short, "सुबह का मंत्र": two Chalisa lines + simple meaning + blessing (no singing), female voice | 42 s | 10 AM |
| `s2-ganesh-fact` | Short, "क्या आप जानते हैं?" why Ganesh ji is worshipped first | 53 s | 2 PM |
| `s3-sudama-story` | Short, emotional story of Krishna and Sudama, female voice | 56 s | 10 PM |
| `s4-markandeya-katha` | 16:9 long video, Monday katha of Markandeya and Mahadev, with thumbnail | 3 min | 6 PM |

## How a sample is built
1. `scripts.py`: `LINES = [(scene, caption, spoken?)]`, pure Hindi. `python3 tts.py` (free Kokoro voice `hm_omega`; models in `/home/user/models`).
2. `scenes.py`: `LABEL` and `SCENES` = per scene the painting, a Ken Burns move `kb=((zoom0, x0, y0), (zoom1, x1, y1))`, optional `chip`, `kind="cover"` (first frame = thumbnail) or `kind="end"`.
3. `FONT_DIR=$PWD/fonts python3 render.py still 0.6` to check frames, then `python3 mk.py bhajan|katha out.mp4`.
   Long 16:9 videos: prefix `LANDSCAPE=1`; render in parallel with `SHARD=k/4` before `mk.py`.
4. Music (`music.py`) is synthesised here, so there is no copyright risk: tanpura drone, temple bells, conch, plus dholak and harmonium (bhajan) or bansuri line (katha).

## Images
All from Wikimedia Commons, public domain (Raja Ravi Varma and Ravi Varma Press prints, Bhagavata Purana miniature). Sources in `images/CREDITS.json`. Ankit's own images or AI-generated art can be dropped into `images/` and used the same way.

Voices alternate by slot: female `hf_alpha` (10 AM, 10 PM), male `hm_omega` (2 PM, 6 PM katha).

## Daily schedule (from 6 Dec 2026)
See `RUNBOOK.md` and `LOG.md`. Four scheduled runs, each a fresh session: 9:27 (10 AM mantra), 13:27 (2 PM fact), 17:12 (6 PM katha), 21:27 (10 PM story).
