# Simply Devotional India, daily darshan: record Gemini TTS takes (voice Charon) and commit them to GitHub.
#
# RUN THIS WHOLE FILE AS code_to_execute IN COMPOSIO_REMOTE_WORKBENCH (not in the build container):
# the Gemini keys live in Composio, and Composio file links can't be downloaded from the container.
# The takes travel through GitHub: this cell commits them as FLAC to amarent7-sys/reels, branch main,
# at OUT_DIR/<take>.flac. Then in the container: git pull --rebase.
#
# Ankit's rules: free key first (Composio account gemini_tue-dedo). Only after a quota error, retry
# that take ONCE on the paid key gemini_gally-godet, and keep using paid for the rest of that quota day
# (resets 08:00 UTC = 1:30 PM IST; the flag file is shared with his other channels).
# Always name the account (Composio's default is the PAID key). Gemini is used only for the voice.
# Paid cost is tiny (about $0.0003 a take); print it.
#
# Set OUT_DIR and REQS before running (either edit the two lines below, or set them in the cell and then
# exec(requests.get(RAW_URL_OF_THIS_FILE).text)). REQS entries: {"take": "n2", "kind": "narration"|"mantra", "text": "..."}
OUT_DIR = globals().get("OUT_DIR", "devotional-darshan/runs/YYYY-MM-DD-10am/voice")
REQS = globals().get("REQS", [])
ALLOW_PAID = globals().get("ALLOW_PAID", True)

import base64, datetime, os, subprocess
OWNER, REPO, BRANCH = "amarent7-sys", "reels", "main"
FREE, PAID = "gemini_tue-dedo", "gemini_gally-godet"
FLAG = "/mnt/files/simply_legal_gemini_free_exhausted.txt"
MODELS = ["gemini-2.5-pro-preview-tts", "gemini-2.5-flash-preview-tts"]   # pro first; flash if pro's daily limit is used up
VOICE = "Charon"
PROMPTS = {
    "narration": "Read in Hindi in a warm, deep, calm and reverent devotional voice, slow and unhurried, "
                 "like a temple storyteller, with soft pauses at commas:\n",
    "mantra": "Chant this Sanskrit mantra exactly one time, reverently like a temple priest, at a calm steady pace, "
              "about five seconds in total. Pronounce every syllable clearly. Say nothing else:\n",
}
FFMPEG = "ffmpeg"
try:
    import static_ffmpeg  # the workbench ships ffmpeg here
    FFMPEG = os.path.join(os.path.dirname(static_ffmpeg.__file__), "bin", "linux", "ffmpeg")
except Exception:
    pass

def quota_day():
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)).date().isoformat()
def free_exhausted():
    try: return open(FLAG).read().strip() == quota_day()
    except OSError: return False
def mark_exhausted():
    os.makedirs(os.path.dirname(FLAG), exist_ok=True); open(FLAG, "w").write(quota_day())
def is_quota(err):
    e = str(err).lower(); return any(k in e for k in ("429", "resource_exhausted", "quota", "rate limit", "ratelimit"))

def tts(text, kind, account):
    last = None
    for model in MODELS:
        for attempt in range(3):
            res, err = run_composio_tool("GEMINI_GENERATE_CONTENT", {"model": model, "voice_name": VOICE,
                                         "prompt": PROMPTS[kind] + text}, account=account)
            if not err:
                dd = res.get("data", res)
                if dd.get("audio_data"): return dd, None, model
                last = f"no audio in the answer: {str(dd)[:200]}"; continue   # empty answer (finishReason OTHER): try again
            last = err; break
        if not is_quota(last) and "no audio" not in str(last): return None, last, model
    return None, last, MODELS[-1]
def record(req):
    if free_exhausted():
        if not ALLOW_PAID: raise RuntimeError("free key used up today and ALLOW_PAID is False")
        accounts = [PAID]
    else:
        accounts = [FREE, PAID] if ALLOW_PAID else [FREE]
    for acc in accounts:
        dd, err, model = tts(req["text"], req["kind"], acc)
        if dd is not None: return dd, acc, model
        if acc == FREE and is_quota(err):
            mark_exhausted(); print(f"free key quota used up ({quota_day()}); retrying {req['take']} once on the paid key"); continue
        raise RuntimeError(f"{req['take']} on {acc}: {str(err)[:300]}")
    raise RuntimeError(f"{req['take']}: no key worked")

assert REQS and "YYYY" not in OUT_DIR, "fill in OUT_DIR and REQS first"
ups, report, paid_s = [], [], 0.0
for req in REQS:
    assert len(req["text"].split()) <= 40, f"{req['take']} is too long"
    dd, acc, model = record(req)
    pcm = base64.b64decode(dd["audio_data"]); rate = 24000
    if "rate=" in (dd.get("mime_type") or ""): rate = int(dd["mime_type"].split("rate=")[1].split(";")[0])
    raw, flac = f"/home/user/{req['take']}.pcm", f"/home/user/{req['take']}.flac"
    open(raw, "wb").write(pcm)
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", raw, flac], check=True)
    secs = len(pcm) / 2 / rate
    if acc == PAID: paid_s += secs
    ups.append({"path": f"{OUT_DIR}/{req['take']}.flac", "encoding": "base64", "content": base64.b64encode(open(flac, "rb").read()).decode()})
    report.append(f"{req['take']}: {secs:.1f}s, {model}, key {'free' if acc == FREE else 'PAID'}")
res, err = run_composio_tool("GITHUB_COMMIT_MULTIPLE_FILES", {"owner": OWNER, "repo": REPO, "branch": BRANCH, "upserts": ups,
                             "message": f"devotional-darshan: voice takes {OUT_DIR} ({len(ups)} files)"})
assert not err, err
print("\n".join(report))
print(f"paid audio: {paid_s:.1f}s, about ${paid_s * 25 * 10 / 1e6:.4f}")
print(f"TAKES COMMITTED to {OUT_DIR}/ : now git pull --rebase in the container")
