"""The critic's side of igm.py: what the critic gets to see, and whether a report lets a post out."""
import hashlib, json, shutil, struct, subprocess, tempfile, wave, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PASS = 9
BOTH = {'stop': 'does slide 1 or frame 0 stop a thumb?', 'idea': 'is it an idea, and one nobody else could post?', 'clarity': 'understood at once, without sound or caption', 'design': 'composition, type, colour, variety', 'craft': 'edges, alignment, sharpness, leftovers', 'truth': 'matches the app and the sources', 'words': 'slide text and voice; does the caption talk to the reader and make them want to answer, or does it only describe?', 'pull': 'makes you swipe or watch on, then get the app or follow'}
def categories(kind): return {**BOTH, **({'motion': 'timing, easing, transitions, rhythm, hold at the end'} if kind == 'reel' else {})}

def ffmpeg(engine, *args): # it only finds its libraries from inside its own folder
    home = next(engine.glob('node_modules/@remotion/compositor-*/ffmpeg*')); subprocess.run([str(home), '-hide_banner', '-loglevel', 'error', '-y', *map(str, args)], cwd=home.parent, check=True)
def board(node, engine, out, files, cols=8, h=390): subprocess.run([str(node), str(engine / 'render.mjs'), 'board', str(out), '--cols', str(cols), '--h', str(h), *map(str, files)], check=True, stdout=subprocess.DEVNULL); return out
def gray(f): # a tiny grey PNG as bytes
    b = f.read_bytes(); p, data = 8, b''
    while p < len(b):
        n = struct.unpack('>I', b[p:p + 4])[0]; t = b[p + 4:p + 8]
        if t == b'IHDR': w, h = struct.unpack('>II', b[p + 8:p + 16])
        if t == b'IDAT': data += b[p + 8:p + 8 + n]
        p += n + 12
    raw = zlib.decompress(data); up = bytearray(w); px = bytearray()
    for y in range(h):
        k = raw[y * (w + 1)]; row = bytearray(raw[y * (w + 1) + 1:(y + 1) * (w + 1)])
        for x in range(w):
            a = row[x - 1] if x else 0; u = up[x]; c = up[x - 1] if x else 0
            if k == 1: row[x] = (row[x] + a) & 255
            elif k == 2: row[x] = (row[x] + u) & 255
            elif k == 3: row[x] = (row[x] + (a + u) // 2) & 255
            elif k == 4: e = a + u - c; pa, pb, pc = abs(e - a), abs(e - u), abs(e - c); row[x] = (row[x] + (a if pa <= pb and pa <= pc else u if pb <= pc else c)) & 255
        px += row; up = row
    return px
def spans(flags): # runs of True as (first, last)
    out = []; s = None
    for i, v in enumerate([*flags, False]):
        if v and s is None: s = i
        if not v and s is not None: out.append((s, i - 1)); s = None
    return out

def watch(node, engine, video, d): # a Reel as pictures and numbers, taken from the finished file
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); ffmpeg(engine, '-i', video, '-vf', 'scale=432:768', '-q:v', '3', t / 'f%04d.jpg'); ffmpeg(engine, '-i', video, '-vf', 'scale=27:48,format=gray', '-c:v', 'png', t / 't%04d.png'); ffmpeg(engine, '-i', video, '-ac', '1', '-ar', '12000', '-c:a', 'pcm_s16le', t / 'a.wav')
        big = sorted(t.glob('f*.jpg')); small = [gray(f) for f in sorted(t.glob('t*.png'))]; n = len(big); named = []
        for i, f in enumerate(big): named.append(f.rename(t / f'frame {i}.jpg'))
        move = [0.0] + [sum(abs(a - b) for a, b in zip(p, q)) / len(p) for p, q in zip(small, small[1:])]
        every = [named[i] for i in range(0, n, 6)]
        tops = []
        for i in sorted(range(n), key=lambda i: -move[i]):
            if move[i] > 2 and all(abs(i - x) > 12 for x in tops) and len(tops) < 6: tops.append(i)
        near = [named[min(n - 1, max(0, k + o))] for k in sorted(tops) for o in range(-3, 5)]
        jobs = [(d / f'{name}-{k // 24 + 1}.jpg', fs[k:k + 24]) for name, fs in (('watch', every), ('cuts', near)) for k in range(0, len(fs), 24)]
        with ThreadPoolExecutor(3) as pool: sheets = list(pool.map(lambda x: board(node, engine, *x), jobs))
        with wave.open(str(t / 'a.wav')) as w: pcm = struct.unpack(f'<{w.getnframes()}h', w.readframes(w.getnframes()))
        loud = [max((abs(v) for v in pcm[i * 400:(i + 1) * 400]), default=0) / 32768 for i in range(n)]
        peaks = [i for i in range(n) if loud[i] > .08 and loud[i] == max(loud[max(0, i - 4):i + 5])]
    still = [s for s in spans([m < .05 for m in move]) if s[1] - s[0] >= 20]
    return sheets, f'{n} frames at 30 a second, {n / 30:.1f} s.\nBiggest changes at frames: {", ".join(map(str, sorted(tops)))}.\nNothing moves in frames: {", ".join(f"{a} to {b}" for a, b in still) or "never longer than 20 frames"}.\nLoudest sound moments (frame: level 0 to 1): {", ".join(f"{i}: {loud[i]:.2f}" for i in peaks) or "none"}. You cannot hear the Reel, so judge only whether sounds land with what is seen.'

def stamp(w, p): # a score belongs to exactly these files and words
    h = hashlib.sha256()
    for f in sorted([*(w / 'out').glob('[0-9][0-9].png'), *(x for x in (w / 'out/cover.png', w / 'out/reel.mp4') if x.exists())]): h.update(f.name.encode() + f.read_bytes())
    h.update(json.dumps({k: p.get(k) for k in ('format', 'caption', 'hashtags', 'alt', 'first_comment', 'music')}, sort_keys=True).encode()); return h.hexdigest()
def state(w): f = w / 'review/state.json'; return json.loads(f.read_text()) if f.exists() else {'rounds': []}
def keep(w, s): (w / 'review/state.json').write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding='utf-8')

def packet(node, engine, w, d, j, p):
    r = w / 'review'; r.mkdir(exist_ok=True); [f.unlink() for f in r.glob('*.jpg')]; out = w / 'out'; reel = p['format'] == 'reel'; app = j['apps'].get(p['app'], {}); lines = []
    made = {x.name: x / 'out' / n for x in w.parent.iterdir() if x != w for n in ('cover.png', '01.png') if (x / 'out' / n).exists()} # posts still being made: their newest version
    covers = [x for x in ((d / 'posts' / o['folder'] / ('cover.png' if o['format'] == 'reel' else '01.png')) for o in j['posts'][-11:] if o['slug'] != w.name and o['slug'] not in made) if x.exists()] + list(made.values())
    mine = out / ('cover.png' if reel else '01.png')
    with tempfile.TemporaryDirectory() as t: # how it sits beside its neighbours in the profile
        names = [shutil.copy2(mine, Path(t) / 'THIS POST.png')] + [shutil.copy2(c, Path(t) / f'{c.parent.parent.name if c.parent.name == "out" else c.parent.name[11:40]}.png') for c in covers]; board(node, engine, r / 'neighbours.jpg', names, 6, 400)
    if reel: sheets, facts = watch(node, engine, out / 'reel.mp4', r); lines += ['## The Reel', facts, 'Every 6th frame, in order: ' + ', '.join(str(s) for s in sheets if 'watch' in s.name), 'Single frames around the biggest changes: ' + ', '.join(str(s) for s in sheets if 'cuts' in s.name), f'Cover at full size: {mine}']
    else: slides = sorted(out.glob('[0-9][0-9].png')); board(node, engine, r / 'phone.jpg', slides, 4, 540); lines += ['## The carousel', f'All slides at about phone size: {r / "phone.jpg"}', 'Full size: ' + ', '.join(map(str, slides))]
    lines += [f'Beside the other posts of this account: {r / "neighbours.jpg"}', '', '## The words people see', p['caption'], ' '.join(p['hashtags']), f'First comment: {p.get("first_comment") or "none"}', 'Picture descriptions:', *(f'{i + 1}. {t}' for i, t in enumerate(p['alt'])), '', '## What is true', f'{app.get("name")}: {app.get("what")} Status: {app.get("status")}. Store name: {app.get("store_name")}.']
    lines += [f'- {f["says"]} (seen: {f["seen"]})' for f in [*app.get('facts', []), *p['claims']]] + ([f'Not known: {", ".join(app["unknown"])}'] if app.get('unknown') else []) + [f'Untouched source pictures: {w / "public"}', '', '## The account', f'{j["account"].get("brand")}, voice "{j["account"].get("voice")}", goal: {j["account"].get("goal")}. Look of this app: {json.dumps(app.get("look"), ensure_ascii=False)}', *(f'Decided by the owner, not open to criticism: {x}' for x in j.get('rules', [])), f'What this post is for: {p["kind"]}. {p["idea"]}']
    (r / 'packet.md').write_text('\n'.join(lines) + '\n', encoding='utf-8'); s = state(w); s['shown'] = stamp(w, p); keep(w, s); n = len(s['rounds']) + 1
    print(f'packet for round {n}: {r / "packet.md"}\nreport goes to: {r / f"round-{n}.json"}\ncategories: ' + '; '.join(f'{k} ({v})' for k, v in categories(p['format']).items()))

def record(w, p, report):
    x = json.loads(Path(report).read_text(encoding='utf-8')); s = state(w); need = categories(p['format']); bad = []
    if s.get('shown') != stamp(w, p): bad.append('the files or words changed after the critic was shown them: make a new packet')
    for k in need:
        v = x.get('scores', {}).get(k)
        if not isinstance(v, (int, float)) or not 0 <= v <= 10: bad.append(f'no score for {k}'); continue
        if len(str(x.get('evidence', {}).get(k, ''))) < 25: bad.append(f'no evidence for {k}')
        if v < PASS and not any(f.get('category') == k for f in x.get('faults', [])): bad.append(f'{k} is {v} but no fault explains it')
    if bad: print('send this back to the critic:\n- ' + '\n- '.join(bad)); return False
    low = min(x['scores'][k] for k in need); heavy = [f for f in x['faults'] if f.get('severity') in ('blocker', 'major')]; ok = low >= PASS and not heavy
    s['rounds'].append({'stamp': s['shown'], 'score': low, 'ok': ok, 'scores': x['scores']}); keep(w, s)
    print(f'round {len(s["rounds"])}: {low}/10, ' + ('PASS' if ok else 'not yet') + '\n' + ', '.join(f'{k} {x["scores"][k]}' for k in need))
    for f in sorted(x['faults'], key=lambda f: ['blocker', 'major', 'minor'].index(f.get('severity', 'minor'))): print(f'- [{f.get("severity")}] {f.get("category")}, {f.get("where")}: {f.get("what")} FIX: {f.get("fix")}')
    return ok
def passed(w, p): # None if it may go out, else the reason
    r = state(w)['rounds']
    if not r: return 'no critic has seen this post yet'
    if r[-1]['stamp'] != stamp(w, p): return 'it changed after the critic scored it: new packet, new round'
    if not r[-1]['ok']: return f'the critic gave it {r[-1]["score"]}/10 in round {len(r)}'
