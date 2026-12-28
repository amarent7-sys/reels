# Daily darshan Short builder.
#   python3 engine/build.py prepare RUN_DIR      -> RUN_DIR/day.json (picks the weekday, voice takes, word times, timeline)
#   python3 engine/build.py mix RUN_DIR          -> RUN_DIR/out/mix_ln.wav (music, bells, voice; loudness -14 LUFS)
#   python3 engine/build.py stills RUN_DIR       -> RUN_DIR/stills/*.jpg + contact.jpg (look at these before the video)
#   python3 engine/build.py video RUN_DIR        -> RUN_DIR/out/short.mp4
#   python3 engine/build.py post RUN_DIR         -> RUN_DIR/post.json (YouTube title, description, tags)
#   python3 engine/build.py check RUN_DIR        -> prints PASS/FAIL (size, length, resolution, audio)
#   python3 engine/build.py all RUN_DIR          -> all of the above in order
# RUN_DIR is devotional-darshan/runs/<YYYY-MM-DD>-<slot>; its name gives the date and slot (10am or 6pm).
# Optional RUN_DIR/lines.json {"n1": "...", "n2": "...", "n3": "..."} = fresh lines recorded into RUN_DIR/voice/<key>.flac.
import json, os, re, subprocess, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from align import align
ENGINE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(ENGINE)
PLAN = json.load(open(os.path.join(KIT, 'plan.json')))
MAX_DUR = 59.0

def ffmpeg_bin():
    for b in ('ffmpeg',):
        if subprocess.run(['which', b], capture_output=True).returncode == 0: return b
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()

def run_info(run):
    name = os.path.basename(os.path.normpath(run)); m = re.match(r'(\d{4}-\d{2}-\d{2})-(10am|6pm)', name)
    if not m: sys.exit(f'run folder must be named YYYY-MM-DD-10am or YYYY-MM-DD-6pm, got {name}')
    d = datetime.date.fromisoformat(m.group(1)); return d, m.group(2), d.strftime('%A').lower()

def take(run, wd, key, lines, plan_day):
    """fresh take in RUN/voice if it exists and lines.json has its text, else the weekday's stored take"""
    fresh = os.path.join(run, 'voice', f'{key}.flac')
    if key in lines and os.path.exists(fresh): return fresh, lines[key], 'fresh'
    if key == 'n5': return os.path.join(KIT, 'voice', 'common', 'n5.flac'), PLAN['n5'], 'stored'
    return os.path.join(KIT, 'voice', wd, f'{key}.flac'), plan_day['lines'][key], 'stored'

def prepare(run):
    d, slot, wd = run_info(run); P = dict(PLAN['days'][wd]); evening = slot == '6pm'
    lines = json.load(open(os.path.join(run, 'lines.json'))) if os.path.exists(os.path.join(run, 'lines.json')) else {}
    import soundfile as sf
    T = {}
    for key in ('n1', 'n2', 'n3', 'n4', 'n5'):
        path, text, src = take(run, wd, key, lines, P)
        if key == 'n5':
            words, end, start = [list(w) for w in PLAN['n5_words']], PLAN['n5_words'][-1][2], PLAN['n5_words'][0][1]
        else:
            words, end, start = align(path, text)
        dur = sf.info(path).duration
        if not (1.5 <= end - start <= 12): sys.exit(f'{key}: speech is {end - start:.1f}s long, which looks wrong: record it again')
        rate = len(text.split()) / (end - start)
        if not (0.8 <= rate <= 3.6): sys.exit(f'{key}: {rate:.1f} words a second does not fit the text: record it again')
        T[key] = dict(path=path, text=text, src=src, words=words, start=start, end=end, dur=dur)
    mpath = os.path.join(KIT, 'voice', wd, 'm.flac'); MW = P['mantra_words']
    m0, m1 = MW[0][1], MW[-1][2]
    rk = [i for i, w in enumerate(T['n1']['words']) if w[0].startswith('रुकिए')]
    if not rk: sys.exit('n1 must contain the word "रुकिए..." (the temple doors open on it)')
    def layout(g):
        at = {}; t = 0.6
        at['n1'] = t - T['n1']['start']; t = at['n1'] + T['n1']['end'] + 0.8 * g
        at['n2'] = t - T['n2']['start']; t = at['n2'] + T['n2']['end'] + 1.0 * g
        reps = []
        for k in range(3):
            reps.append((t, t + (m1 - m0))); t += (m1 - m0) + 1.1 * g
        t += 0.1 * g
        at['n3'] = t - T['n3']['start']; t = at['n3'] + T['n3']['end'] + 0.7 * g
        at['n4'] = t - T['n4']['start']; t = at['n4'] + T['n4']['end'] + 0.6 * g
        at['n5'] = t - T['n5']['start']; t = at['n5'] + T['n5']['end'] + 2.8
        return at, reps, round(t, 2)
    g = 1.0
    at, reps, dur = layout(g)
    while dur > MAX_DUR and g > 0.45:
        g -= 0.05; at, reps, dur = layout(g)
    if dur > MAX_DUR: sys.exit(f'too long ({dur:.1f}s): shorten n2 or n3 (at most 12 words each) and record again')
    imgs = P['images']
    if evening and 'alt' in imgs: imgs = {'hero': imgs['alt'], 'alt': imgs['hero']}
    if 'alt' not in imgs: imgs = {'hero': imgs['hero'], 'alt': dict(imgs['hero'], focus=[imgs['hero']['focus'][0], min(0.6, imgs['hero']['focus'][1] + 0.2)])}
    day = dict(date=d.isoformat(), slot=slot, weekday=wd, mode='evening' if evening else 'morning', channel=PLAN['channel'],
               day_hi=P['day_hi'], deity_hi=P['deity_hi'], greeting=P['greeting'], comment_text=P['comment_text'], mantra=P['mantra'],
               sa_hz=P['sa_hz'], accent=P['accent'], glow=P['glow'], bg_in=P['bg_in'], bg_out=P['bg_out'], images=imgs,
               hook_top=('शुभ संध्या' if evening else f'आज {P["day_hi"]} है'), chip=(f'{P["day_hi"]} संध्या दर्शन' if evening else f'{P["day_hi"]} विशेष'),
               mantra_title='मंत्र जाप', dur=dur, rukiye_index=rk[0],
               voice={k: dict(file=T[k]['path'], at=round(at[k], 3), src=T[k]['src'], text=T[k]['text']) for k in T},
               mantra_file=mpath, mantra_offset=m0,
               words={k: [[w, round(at[k] + a, 3), round(at[k] + b, 3)] for w, a, b in T[k]['words']] for k in T},
               mantra_words=[[w, round(a - m0, 3), round(b - m0, 3)] for w, a, b in MW],
               reps=[[round(a, 3), round(b, 3)] for a, b in reps], gap_scale=round(g, 2))
    if evening:
        day.update(bg_in=[40, 30, 90], bg_out=[5, 4, 18], glow=[255, 200, 140])
    json.dump(day, open(os.path.join(run, 'day.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'prepared {wd} {slot}: {dur:.1f}s, gaps x{g:.2f}; takes: ' + ', '.join(f'{k}={T[k]["src"]}' for k in T))


TITLES_AM = ['{day} {deity} दर्शन 🙏 {mantra} | {greet}', '{greet} 🙏 आज {day} के दर्शन | {mantra}', '{day} सुबह के दर्शन 🌺 {deity} | {mantra} (3 बार)',
             'आज {day} है, {deity} के दर्शन कीजिए 🙏 {mantra}']
TITLES_PM = ['{day} संध्या दर्शन 🪔 {deity} | {mantra}', 'शुभ संध्या 🪔 {deity} के दर्शन | {greet}', '{day} शाम की आरती दर्शन 🙏 {mantra}',
             'संध्या दर्शन: {deity} 🪔 {mantra} | {greet}']
def post(run):
    day = json.load(open(os.path.join(run, 'day.json'))); P = PLAN['days'][day['weekday']]
    d = datetime.date.fromisoformat(day['date']); wk = d.isocalendar()[1]
    tl = (TITLES_PM if day['slot'] == '6pm' else TITLES_AM)[wk % 4]
    title = tl.format(day=day['day_hi'], deity=day['deity_hi'], mantra=day['mantra'], greet=day['greeting'])
    if len(title) > 90: title = f"{day['day_hi']} {day['deity_hi']} दर्शन 🙏 {day['mantra']}"
    title += ' #Shorts'
    v = day['voice']
    desc = '\n'.join([
        f"आज {day['day_hi']} है, {day['deity_hi']} के दर्शन कीजिए 🙏",
        v['n2']['text'],
        f"{day['mantra']} ॥ (3 बार जाप)",
        v['n3']['text'],
        f"कमेंट में \"{day['comment_text']}\" लिखकर अपनी हाज़िरी लगाइए और अपने परिवार को भेजिए।",
        "🙏 रोज़ दर्शन और मंत्र जाप के लिए Simply Devotional India को फ़ॉलो करें।", "",
        ' '.join('#' + t for t in P['tags'] + ['bhakti', 'darshan', 'shorts']), "",
        "चित्र: " + '; '.join(dict.fromkeys(im['credit'] for im in day['images'].values())) + '.',
        "आवाज़ AI (Gemini TTS) से बनाई गई है। संगीत, घंटियाँ और मंदिर के दरवाज़े कोड से बनाए गए हैं।"])
    tags = P['tags'] + ['bhakti', 'darshan', 'mantra jaap', 'Simply Devotional India', day['weekday']]
    out = dict(title=title, description=desc, tags=tags, categoryId='22', privacyStatus='public')
    json.dump(out, open(os.path.join(run, 'post.json'), 'w'), ensure_ascii=False, indent=1)
    print(title); print(desc)

def sh(args, **kw):
    print('+', ' '.join(args[:6]), '...' if len(args) > 6 else ''); subprocess.run(args, check=True, **kw)

def main():
    cmd, run = sys.argv[1], os.path.abspath(sys.argv[2]); env = dict(os.environ, RUN=run)
    os.makedirs(os.path.join(run, 'out'), exist_ok=True)
    if cmd == 'prepare': prepare(run)
    elif cmd == 'mix':
        sh([sys.executable, os.path.join(ENGINE, 'mix.py')], env=env)
        sh([ffmpeg_bin(), '-y', '-loglevel', 'error', '-i', os.path.join(run, 'out', 'mix.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000',
            os.path.join(run, 'out', 'mix_ln.wav')])
    elif cmd == 'stills':
        ts = sys.argv[3:] or None; sh([sys.executable, os.path.join(ENGINE, 'comp.py'), 'stills'] + (ts or []), env=env)
    elif cmd == 'video': sh([sys.executable, os.path.join(ENGINE, 'comp.py'), 'video', os.path.join(run, 'out', 'short.mp4')], env=env)
    elif cmd == 'post': post(run)
    elif cmd == 'all':
        for c in ('prepare', 'mix', 'stills', 'video', 'post', 'check'):
            sh([sys.executable, __file__, c, run])
    elif cmd == 'check':
        mp4 = os.path.join(run, 'out', 'short.mp4'); day = json.load(open(os.path.join(run, 'day.json')))
        err = subprocess.run([ffmpeg_bin(), '-hide_banner', '-i', mp4], capture_output=True, text=True).stderr
        mm = re.search(r'Duration: (\d+):(\d+):([\d.]+)', err); dur = int(mm.group(1)) * 3600 + int(mm.group(2)) * 60 + float(mm.group(3))
        wh = re.search(r'Video:.*?(\d{3,4})x(\d{3,4})', err); vs = {'width': int(wh.group(1)), 'height': int(wh.group(2))}
        has_a = 'Audio:' in err; mb = os.path.getsize(mp4) / 1e6
        ok = vs['width'] == 1080 and vs['height'] == 1920 and has_a and 20 < dur <= 59.5 and mb < 60
        print(f'{"PASS" if ok else "FAIL"}: {vs["width"]}x{vs["height"]}, {dur:.1f}s, audio {has_a}, {mb:.1f} MB')
        sys.exit(0 if ok else 1)
    else: sys.exit('unknown command')

if __name__ == '__main__': main()
