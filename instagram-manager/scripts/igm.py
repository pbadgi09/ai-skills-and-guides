#!/usr/bin/env python3
"""igm: the bookkeeping of the instagram-manager skill. Python 3.9+, nothing to install.

  setup [--yes]                         show what the picture tools need and how big it is; --yes installs it
  account DIR [--set key=value ...]     make or show an account folder; keys like brand, handle, site, voice, goal, status
  account DIR --rule "..." [--never "word, word"]   something the user decided for good; words in --never are refused from then on
  app DIR SLUG [--file app.json]        add, update or show an app in the account
  scan PROJECT                          what a project folder (or cloned repo) offers for posts
  start DIR SLUG --app SLUG [--from design.tsx]   open a work folder for one post: the app's pictures and sounds are put in,
                                        and with --from an earlier design and its fonts, to change it or build on it
  font SLUG "Family:wght" ...           fetch free Google Fonts into that work folder
  words DIR POST.json                   check caption, hashtags, descriptions, and likeness to earlier posts
  frames VIDEO OUT.jpg [--every 0.5] [--from 3 --to 4]   a screen recording as a sheet of frames, labelled in seconds
  packet DIR SLUG POST.json             everything the critic gets to see, made from the finished files
  review DIR SLUG POST.json REPORT.json file the critic's report: says PASS, or lists what to fix
  finish DIR SLUG POST.json             hand over: dated post folder, account.json updated, work folder deleted; refuses
                                        anything the critic has not passed; replaces an unposted post with the same slug
  posted DIR N [--on DATE] [--results '{"reach":..}']   record that post N went live, or how it did
  when DIR N "2027-01-05 18:00"         move a post; rewrites 'what to post next.txt'
  ok DIR N                              the user agreed to what post N reveals
  profile DIR SLUG PROFILE.json         hand over a new account's profile: pictures, name, bio, link, first steps
  idea DIR "text" [--app SLUG]          keep an idea for later
  clean [--drafts]                      delete leftovers and copied repos; unfinished posts only with --drafts (old caches go by themselves)
  uninstall --yes                       delete the picture tools"""
import argparse, datetime, difflib, hashlib, json, os, platform, re, shutil, subprocess, sys, tarfile, tempfile, time, urllib.parse, urllib.request, zipfile, io
from pathlib import Path
sys.dont_write_bytecode = True
import review as critic

HOME = Path(os.environ.get('IGM_HOME', Path.home() / '.instagram-manager')); ENGINE = HOME / 'engine'; WORK = ENGINE / 'work'
HERE = Path(__file__).resolve().parent
NODE, REMOTION = 'v26.15.1', '4.0.552'
DEPS = {**{f'@remotion/{p}': REMOTION for p in ('bundler', 'media', 'renderer')}, 'remotion': REMOTION, 'react': '19.3.1', 'react-dom': '19.3.1'}
die = lambda m: sys.exit(f'stop: {m}')
today = lambda: datetime.date.today().isoformat()
def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:48]
def fetch(url): return urllib.request.urlopen(urllib.request.Request(url), timeout=120).read()

# ---------- tools
def node_bin():
    own = HOME / 'node' / ('node.exe' if os.name == 'nt' else 'bin/node')
    if own.exists(): return own
    found = shutil.which('node')
    if found:
        v = subprocess.run([found, '-v'], capture_output=True, text=True).stdout.strip()
        if v and int(v[1:].split('.')[0]) >= 20: return Path(found)
def installed(): return node_bin() and (ENGINE / 'node_modules/remotion').exists()
def sync(): # the skill's own copies win, so a changed skill is used at once
    (ENGINE / 'kit').mkdir(parents=True, exist_ok=True); WORK.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / 'engine/kit.tsx', ENGINE / 'kit/index.tsx'); shutil.copy2(HERE / 'engine/render.mjs', ENGINE / 'render.mjs')
GUIDE = 'f5a5c35113cc558a1cadb5c2c1201adbdba368e3' # the version of github.com/remotion-dev/skills that was read and tried
def guide(): # Remotion's own instructions, about 1 MB; Reels can be made without them
    to = HOME / 'remotion-guide'
    if to.exists(): return
    try:
        data = fetch(f'https://codeload.github.com/remotion-dev/skills/tar.gz/{GUIDE}'); part = HOME / 'remotion-guide.part'; shutil.rmtree(part, ignore_errors=True)
        with tarfile.open(fileobj=io.BytesIO(data)) as z:
            for m in z.getmembers():
                q = m.name.split('/')[1:]
                if m.isfile() and q[:1] == ['skills'] and '..' not in q and q[-1].endswith('.md'): f = part.joinpath(*q[1:]); f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(z.extractfile(m).read())
        part.rename(to)
    except Exception as e: print(f'(Remotion guide not downloaded: {e}. Not needed for normal Reels.)')
def setup(a):
    if installed(): sync(); guide(); print(f'ready: {HOME}\nrender with: "{node_bin()}" "{ENGINE / "render.mjs"}" sheet|frames|final|board ...'); return
    need = ([] if node_bin() else ['Node.js, about 60 MB to download']) + ['Remotion with its hidden browser, about 200 MB to download (free for individuals and teams of up to 3; larger companies need a licence, see remotion.dev/license)']
    print('Not installed yet. It needs:\n- ' + '\n- '.join(need) + f'\nabout 850 MB on disk, all inside {HOME}; delete that folder to remove everything.')
    if not a.yes: print('Ask the user, then run: igm.py setup --yes'); return
    HOME.mkdir(exist_ok=True)
    if not node_bin():
        osname = {'Darwin': 'darwin', 'Linux': 'linux', 'Windows': 'win'}[platform.system()]; arch = 'arm64' if platform.machine().lower() in ('arm64', 'aarch64') else 'x64'
        name = f'node-{NODE}-{osname}-{arch}'; file = name + ('.zip' if osname == 'win' else '.tar.gz'); base = f'https://nodejs.org/dist/{NODE}/'
        data = fetch(base + file); want = next(l.split()[0] for l in fetch(base + 'SHASUMS256.txt').decode().splitlines() if l.endswith(file))
        if hashlib.sha256(data).hexdigest() != want: die('the Node download is damaged; nothing was installed')
        tmp = HOME / file; tmp.write_bytes(data)
        with (zipfile.ZipFile(tmp) if osname == 'win' else tarfile.open(tmp)) as z: z.extractall(HOME)
        tmp.unlink(); (HOME / name).rename(HOME / 'node')
        for extra in ('include', 'share', 'CHANGELOG.md'):
            p = HOME / 'node' / extra; shutil.rmtree(p) if p.is_dir() else p.unlink() if p.exists() else None
    ENGINE.mkdir(exist_ok=True); (ENGINE / 'package.json').write_text(json.dumps({'name': 'instagram-manager-engine', 'private': True, 'type': 'module', 'dependencies': DEPS}, indent=1))
    n = node_bin(); env = {**os.environ, 'PATH': f'{n.parent}{os.pathsep}{os.environ["PATH"]}'}; npm = shutil.which('npm', path=env['PATH'])
    subprocess.run([npm, 'install', '--ignore-scripts', '--no-fund', '--no-audit', '--loglevel=error', '--cache', str(HOME / 'npm-cache')], cwd=ENGINE, env=env, check=True)
    shutil.rmtree(HOME / 'npm-cache', ignore_errors=True); sync()
    subprocess.run([str(n), '--input-type=module', '-e', "import {ensureBrowser} from '@remotion/renderer'; await ensureBrowser({logLevel:'error'})"], cwd=ENGINE, env=env, check=True); setup(a)
def uninstall(a):
    if not a.yes: die(f'this deletes {HOME}; add --yes once the user agrees')
    shutil.rmtree(HOME, ignore_errors=True); print(f'deleted {HOME}. Posts and account folders were not touched.')
def weigh(p): return sum(f.lstat().st_size for f in p.rglob('*') if f.is_file() and not f.is_symlink()) if p.is_dir() else 0
def sweep(): # what can always be made again: runs before every command, so nothing piles up. A render in progress is less than an hour old and is left alone
    old = lambda p: p.is_dir() and time.time() - p.stat().st_mtime > 3600
    junk = [p for p in [ENGINE / 'node_modules/.cache', HOME / 'npm-cache', HOME / 'remotion-guide.part', HERE / 'engine/.remotion', *(WORK.glob('*/.bundle')), *(WORK.glob('*/.check')), *(WORK.glob('board-*'))] if old(p)]
    n = sum(map(weigh, junk)); [shutil.rmtree(p, ignore_errors=True) for p in junk]
    if n > 1e6: print(f'swept {n / 1e6:.0f} MB of old caches')
    return n
def clean(a): # unfinished posts are the user's work: name them, and delete them only when told to
    n = 0; kept = []
    for p in sorted(WORK.iterdir()) if WORK.exists() else []:
        if (p / 'design.tsx').exists() and not p.name.startswith(('board-', 'repo-')) and not a.drafts: kept.append(f'{p.name} ({weigh(p) / 1e6:.0f} MB)')
        elif p.is_dir(): n += weigh(p); shutil.rmtree(p, ignore_errors=True)
    print(f'freed {n / 1e6:.0f} MB' + (f'\nkept unfinished posts: {", ".join(kept)}\nonly if the user agrees: igm.py clean --drafts' if kept else ''))

# ---------- account
def load(d):
    f = Path(d).expanduser() / 'account.json'
    if not f.exists(): die(f'no account.json in {d}; make one with: igm.py account DIR --set brand="..."')
    return json.loads(f.read_text(encoding='utf-8'))
def save(d, j): f = Path(d).expanduser() / 'account.json'; t = f.with_suffix('.tmp'); t.write_text(json.dumps(j, indent=1, ensure_ascii=False) + '\n', encoding='utf-8'); t.replace(f)
def account(a):
    d = Path(a.dir).expanduser(); f = d / 'account.json'
    if not f.exists():
        d.mkdir(parents=True, exist_ok=True); save(d, {'version': 1, 'account': {'status': 'not created yet', 'handle': None, 'brand': None, 'site': None, 'voice': 'I', 'language': 'English', 'goal': 'app downloads first, then followers', 'pace': '3 a week: 2 carousels, 1 Reel'}, 'mark': None, 'apps': {}, 'posts': [], 'ideas': [], 'learned': []})
    j = load(d)
    for kv in a.set or []:
        k, v = kv.split('=', 1); (j if k in ('mark',) else j['account'])[k] = v
    if a.learned: j['learned'].append({'on': today(), 'what': a.learned})
    if a.rule: j.setdefault('rules', []).append(a.rule)
    if a.never: j['never_say'] = sorted({*j.get('never_say', []), *(w.strip().lower() for w in a.never.split(',') if w.strip())})
    if a.set or a.learned or a.rule or a.never: save(d, j)
    if a.rule or a.never: # a correction also counts for everything made before it
        for p in (x for x in j['posts'] if x['status'] != 'posted'):
            hit = [w for w in j.get('never_say', []) if re.search(r'(?<!\w)' + re.escape(w) + r's?(?!\w)', f'{p["hook"]} {p["caption"]} {" ".join(p["hashtags"])}'.lower())]
            print(f'CHECK post {p["n"]} {p["slug"]} against this' + (f': it says {", ".join(hit)}, so take its folder out of posts and remake it' if hit else ''))
    print(json.dumps(j['account'], ensure_ascii=False)); print('mark:', j['mark'])
    for r in j.get('rules', []): print('RULE from the user:', r)
    if j.get('never_say'): print('never say:', ', '.join(j['never_say']))
    for s, x in j['apps'].items(): print(f'app {s}: {x.get("name")} ({x.get("status")}), look: {json.dumps(x.get("look"), ensure_ascii=False)}')
    for p in j['posts']: print(f'post {p["n"]} [{p["status"]}, {p["when"]}] {p["app"]} {p["format"]} / {p["kind"]} / layout: {p.get("layout")} / hook: {p["hook"]}' + (f' / {json.dumps(p["results"])}' if p.get('results') else ''))
    for i in j['ideas']: print('idea:', i['idea'], f'({i.get("app") or "any"})')
    for l in j['learned']: print('learned:', l['what'])
def app(a):
    j = load(a.dir)
    if a.file: j['apps'][a.slug] = {**j['apps'].get(a.slug, {}), **json.loads(Path(a.file).read_text(encoding='utf-8'))}; save(a.dir, j)
    print(json.dumps(j['apps'].get(a.slug) or 'no such app yet', indent=1, ensure_ascii=False))
def idea(a): j = load(a.dir); j['ideas'].append({'idea': a.text, 'app': a.app, 'on': today()}); save(a.dir, j); print(len(j['ideas']), 'ideas kept')
def posted(a):
    j = load(a.dir); p = pick(j, a.n)
    p['status'] = 'posted'; p['posted_on'] = a.on or p.get('posted_on') or today()
    if a.results: p['results'] = {**p.get('results', {}), **json.loads(a.results)}
    save(a.dir, j); plan(a.dir, j); print(json.dumps(p, ensure_ascii=False))

def human(s): d = datetime.datetime.strptime(s, '%Y-%m-%d %H:%M'); return f'{d:%A} {d.day} {d:%B %Y}, {d:%H:%M}'
def plan(d, j): # one file that says what to do next, in order
    q = sorted((p for p in j['posts'] if p['status'] in ('ready', 'needs OK')), key=lambda p: p['when']); f = Path(d).expanduser() / 'what to post next.txt'
    f.write_text('\n\n'.join(f'{human(p["when"])}\n  {p["folder"]}' + (f'\n  WAIT: needs your OK first. {p["needs_ok"]}' if p['status'] == 'needs OK' else '') for p in q) + '\n' if q else 'Nothing waiting. Ask for the next batch.\n', encoding='utf-8')
def pick(j, n): return next((p for p in j['posts'] if p['n'] == n), None) or die(f'no post {n}')
def folder(n, at): return f'{n}-{at[5:7]}:{at[8:10]}:{at[2:4]}' # Finder shows each : as /, so this reads 3-01/02/27
def when(a):
    j = load(a.dir); p = pick(j, a.n); human(a.at); p['when'] = a.at; h = Path(a.dir).expanduser() / 'posts' / p['folder'] / 'how to post.txt'
    if h.exists(): # folders carry the posting date, so they sort in the order to post
        new = h.parent.with_name(folder(p['n'], a.at)); h.parent.rename(new); p['folder'] = new.name; h = new / h.name; h.write_text(re.sub(r'(?m)^When: .*$', f'When: {human(a.at)}', h.read_text(encoding='utf-8'), count=1), encoding='utf-8')
    save(a.dir, j); plan(a.dir, j); print(p['folder'], '->', human(a.at))
def ok(a): j = load(a.dir); p = pick(j, a.n); p['status'] = 'ready'; p.pop('needs_ok', None); save(a.dir, j); plan(a.dir, j); print(p['folder'], 'is ready')
def profile(a):
    p = json.loads(Path(a.profile).read_text(encoding='utf-8')); out = WORK / a.slug / 'out'; d = Path(a.dir).expanduser(); f = d / 'profile'; bad = []
    if len(p['bio']) > 150: bad.append(f'the bio is {len(p["bio"])} characters; the limit is 150')
    if len(p['name']) > 64: bad.append('the name is over 64 characters')
    bad += [f'handle not allowed: {h}' for h in p['handles'] if not re.fullmatch(r'[a-z0-9._]{1,30}', h) or h.endswith('.') or '..' in h]
    pics = [x for x in out.glob('profile*.png')]
    if not pics: bad.append('no profile*.png rendered')
    bad += [f'the user does not want this said: "{x}"' for x in load(d).get('never_say', []) if x in f'{p["bio"]} {p["name"]}'.lower()]
    if bad: die('; '.join(bad))
    f.mkdir(parents=True, exist_ok=True); [shutil.copy2(x, f / x.name) for x in pics]; (d / 'designs').mkdir(exist_ok=True); shutil.copy2(WORK / a.slug / 'design.tsx', d / 'designs' / f'{a.slug}.tsx')
    (f / 'bio.txt').write_text(p['bio'] + '\n', encoding='utf-8')
    (f / 'set up the account.txt').write_text('Handle, first one that is free:\n' + '\n'.join('  @' + h for h in p['handles']) + f'\n\nName (people can find you by these words): {p["name"]}\nBio: copy bio.txt\nLink: {p["link"]}\nPicture: profile.png\n\n' + '\n'.join(f'{i + 1}. {s}' for i, s in enumerate(p['steps'])) + '\n', encoding='utf-8')
    j = load(d); j['account'].update({'name': p['name'], 'bio': p['bio'], 'handle_ideas': p['handles']}); save(d, j); shutil.rmtree(WORK / a.slug); print(f)

# ---------- a project folder or repo
SKIP = {'.git', 'node_modules', 'build', 'DerivedData', 'Pods', '.build', 'dist', 'vendor', '.venv', 'venv', '__pycache__', '.next', 'target'}
def scan(a):
    r = Path(a.project).expanduser().resolve(); pics, clips, names, docs = [], [], set(), []
    for base, dirs, files in os.walk(r):
        dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith('.') and not d.endswith(('.xcassets', '.framework'))]
        for f in files:
            p = Path(base) / f; e = p.suffix.lower(); rel = p.relative_to(r).as_posix()
            if e in ('.png', '.jpg', '.jpeg', '.webp') and p.stat().st_size > 60_000: pics.append(rel)
            elif e in ('.mp4', '.mov', '.gif'): clips.append(rel)
            elif f.lower() in ('readme.md', 'changelog.md', 'release_notes.md', 'roadmap.md') or 'metadata/en-US' in rel: docs.append(rel)
            elif f in ('package.json', 'pubspec.yaml', 'build.gradle', 'build.gradle.kts', 'Cargo.toml', 'Package.swift') or f == 'project.pbxproj': names.add(rel)
    print('project:', r.name); print('read first:', docs[:12] or 'no README: read the main screen code'); print('built with:', sorted(names)[:8])
    print(len(pics), 'pictures over 60 KB:'); by = {}
    for p in sorted(pics): by.setdefault(str(Path(p).parent), []).append(Path(p).name)
    for d, n in by.items(): print(f'  {d}/ ({len(n)}):', ', '.join(n[:14]) + (' ...' if len(n) > 14 else ''))
    if clips: print('clips:', clips[:20])
    g = subprocess.run(['git', '-C', str(r), 'log', '-30', '--date=short', '--format=%ad %s'], capture_output=True, text=True)
    if g.returncode == 0: print('recent work:\n' + g.stdout)

# ---------- one post
def start(a):
    if not installed(): die('the picture tools are missing: igm.py setup')
    sync(); w = WORK / a.slug; (w / 'public/fonts').mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(HERE / 'sfx.py'), str(w / 'public/sfx')], check=True, stdout=subprocess.DEVNULL)
    for im in (load(a.dir)['apps'].get(a.app or '', {}).get('images') or []): # kept as places to fetch from, not as copies
        src, to = im['from'], w / 'public' / im['file']
        try: to.write_bytes(fetch(src)) if src.startswith('https://') else shutil.copy2(Path(src).expanduser(), to)
        except Exception as e: print(f'missing picture {im["file"]}: {src} ({e}); ask the user for it')
    if a.design:
        t = Path(a.design).expanduser().read_text(encoding='utf-8'); (w / 'design.tsx').write_text(t, encoding='utf-8')
        specs = [f'{f}:{n}' for f, n in re.findall(r"family: '([^']+)', file: '[^']+', weight: '(\d+)'", t)]
        if specs: a.fonts = specs; font(a)
    print(f'work folder: {w}\nput screenshots in {w / "public"}, write {w / "design.tsx"} (import from "../../kit")\nrender: "{node_bin()}" "{ENGINE / "render.mjs"}" sheet "{w}"')
def font(a):
    d = WORK / a.slug / 'public/fonts'
    if not d.exists(): die('start the post first')
    for spec in a.fonts:
        fam, wt = (spec.split(':') + ['400'])[:2]
        css = fetch(f'https://fonts.googleapis.com/css2?family={urllib.parse.quote_plus(fam)}:wght@{wt}').decode(); url = re.search(r'url\((https://fonts\.gstatic\.com/[^)]+)\)', css)
        if not url: die(f'{fam} {wt} is not on Google Fonts')
        f = d / f'{slugify(fam)}-{wt}{Path(url[1]).suffix}'; f.write_bytes(fetch(url[1])); print(f"{{family: '{fam}', file: '{f.name}', weight: '{wt}'}}  // {f.stat().st_size // 1024} KB")
alike = lambda x, y: difflib.SequenceMatcher(None, re.sub(r'\W+', ' ', (x or '').lower()), re.sub(r'\W+', ' ', (y or '').lower())).ratio()
def check_words(j, p, slides=None, slug=None):
    j = {**j, 'posts': [o for o in j['posts'] if o['slug'] != slug]}; bad = []; cap = p.get('caption', ''); tags = p.get('hashtags', [])
    for k in ('app', 'format', 'kind', 'idea', 'hook', 'layout', 'caption', 'hashtags', 'alt', 'when', 'claims'):
        if not p.get(k): bad.append(f'missing: {k}')
    first = cap.split('\n')[0]; said = ' '.join([cap, p.get('hook') or '', p.get('first_comment') or '', *tags, *(p.get('alt') or [])]).lower() # the descriptions repeat the words on the pictures
    bad += [f'the user does not want this said: "{w}"' for w in j.get('never_say', []) if re.search(r'(?<!\w)' + re.escape(w) + r's?(?!\w)', said)]
    if not re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d', p.get('when') or ''): bad.append('when must look like 2027-01-05 18:00')
    if len(first) > 125: bad.append(f'the first caption line is {len(first)} characters; only about 125 show before "more"')
    if len(cap) + sum(len(t) + 1 for t in tags) > 2200: bad.append('the caption is over 2,200 characters')
    if len(tags) > 5: bad.append(f'{len(tags)} hashtags; the limit is 5')
    if len({t.lower() for t in tags}) < len(tags) or any(not re.fullmatch(r'#\w+', t) for t in tags): bad.append('hashtags must be different and look like #word')
    if re.search(r'#\w', cap): bad.append('keep hashtags out of the caption field; they are added at the end')
    if re.search(r'https?://|www\.', cap): bad.append('links in captions cannot be tapped; point to the profile link or the store name')
    if slides and p['format'] != 'reel' and len(p.get('alt', [])) != slides: bad.append(f'{slides} slides but {len(p.get("alt", []))} picture descriptions')
    if (m := re.search(r'(?i)#1\b|\bbest app\b|\b\d[\d,.]*[km+]*\s*(users|downloads|reviews|ratings|stars?)\b|award', cap)) and not any(c.get('seen') for c in p.get('claims', []) if m[0].lower() in c.get('says', '').lower()): bad.append(f'"{m[0]}" needs a source in claims')
    bad += [f'claim without a source: {c.get("says")}' for c in p.get('claims', []) if not c.get('seen')]
    if p.get('app') not in j['apps']: bad.append(f'app "{p.get("app")}" is not in account.json')
    for o in j['posts']:
        for k, lim in (('hook', .7), ('idea', .75)):
            if (r := alike(p.get(k), o.get(k))) > lim: bad.append(f'{k} is {r:.0%} like post {o["n"]}: "{o[k]}"')
        if (r := alike(first, o.get('caption', '').split('\n')[0])) > .7: bad.append(f'caption opens like post {o["n"]}')
    if j['posts'] and j['posts'][-1].get('layout') == p.get('layout') and j['posts'][-1]['format'] == p.get('format'): bad.append(f'same layout as the post before it: {p["layout"]}')
    if any({t.lower() for t in tags} == {t.lower() for t in o.get('hashtags', [])} for o in j['posts'][-3:]): bad.append('same hashtags as a recent post')
    return bad
def frames(a):
    if not installed(): die('the picture tools are missing: igm.py setup')
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); critic.ffmpeg(ENGINE, *(['-ss', a.start] if a.start else []), *(['-to', a.end] if a.end else []), '-i', Path(a.video).expanduser().resolve(), '-vf', 'scale=-2:900', '-r', 1 / a.every, '-q:v', '3', t / '%05d.jpg'); fs = [f.rename(t / f'{(a.start or 0) + i * a.every:.2f} s.jpg') for i, f in enumerate(sorted(t.glob('*.jpg')))]
        out = Path(a.out).expanduser().resolve()
        for k in range(0, len(fs), 24): o = out if len(fs) <= 24 else out.with_name(f'{out.stem}-{k // 24 + 1}.jpg'); critic.board(node_bin(), ENGINE, o, fs[k:k + 24]); print(o)
def packet(a):
    j = load(a.dir); p = json.loads(Path(a.post).read_text(encoding='utf-8')); w = WORK / a.slug; slides = len(list((w / 'out').glob('[0-9][0-9].png')))
    if not slides and not (w / 'out/reel.mp4').exists(): die('nothing rendered yet: render.mjs final')
    if (bad := check_words(j, p, slides, a.slug)): die('fix the words first, a critic round is too dear for this:\n- ' + '\n- '.join(bad))
    critic.packet(node_bin(), ENGINE, w, Path(a.dir).expanduser(), j, p)
def review(a): sys.exit(not critic.record(WORK / a.slug, json.loads(Path(a.post).read_text(encoding='utf-8')), a.report))
def words(a):
    bad = check_words(load(a.dir), json.loads(Path(a.post).read_text(encoding='utf-8')), None, a.slug); print('\n'.join('- ' + b for b in bad) or 'words: fine'); sys.exit(bool(bad))
def finish(a):
    j = load(a.dir); p = json.loads(Path(a.post).read_text(encoding='utf-8')); w = WORK / a.slug; out = w / 'out'; slides = sorted(out.glob('[0-9][0-9].png')); reel = out / 'reel.mp4'
    if not slides and not reel.exists(): die('nothing rendered yet: render.mjs final')
    if (bad := check_words(j, p, len(slides), a.slug)): die('fix the words first:\n- ' + '\n- '.join(bad))
    if (why := critic.passed(w, p)): die(f'not ready for the user: {why}')
    old = next((x for x in j['posts'] if x['slug'] == a.slug), None)
    if old and old['status'] == 'posted': die('this one is already on Instagram; make a new post under another slug')
    n = old['n'] if old else p.get('n') or max((x['n'] for x in j['posts']), default=0) + 1; d = Path(a.dir).expanduser(); f = d / 'posts' / folder(n, p['when'])
    if old: shutil.rmtree(d / 'posts' / old['folder'], ignore_errors=True); j['posts'].remove(old)
    if f.exists():
        h = f / 'how to post.txt'
        if not (h.exists() and re.search(r'(?m)^(DRAFT|NEW): ', h.read_text(encoding='utf-8'))): die(f'{f.name} already exists; use another number or date')
        shutil.rmtree(f) # an unscored copy of this same post
    f.mkdir(parents=True)
    for x in slides: shutil.copy2(x, f / x.name)
    if reel.exists(): shutil.copy2(reel, f / 'reel.mp4'); shutil.copy2(out / 'cover.png', f / 'cover.png')
    (f / 'caption.txt').write_text(p['caption'].strip() + '\n\n' + ' '.join(p['hashtags']) + '\n', encoding='utf-8')
    alt = '\n'.join(f'{i + 1}. {t}' for i, t in enumerate(p['alt']))
    (f / 'how to post.txt').write_text(f'When: {human(p["when"])}\n' + ('Upload reel.mp4 and choose cover.png as the cover.\n' if reel.exists() else f'Select the {len(slides)} pictures in order, 01 first.\n') + (f'Music: {p["music"]}\n' if p.get('music') else '') + (f'First comment, pinned: {p["first_comment"]}\n' if p.get('first_comment') else '') + f'\nPicture descriptions (Advanced settings, Write alt text):\n{alt}\n', encoding='utf-8')
    (d / 'designs').mkdir(exist_ok=True); shutil.copy2(w / 'design.tsx', d / 'designs' / f'{a.slug}.tsx')
    seen = critic.state(w)['rounds']
    j['posts'].append({'n': n, 'made': today(), 'critic': {'score': seen[-1]['score'], 'rounds': len(seen), 'scores': seen[-1]['scores']}, 'status': 'needs OK' if p.get('needs_ok') else 'ready', 'folder': f.name, 'slug': a.slug, **({'needs_ok': p['needs_ok']} if p.get('needs_ok') else {}), **{k: p[k] for k in ('app', 'format', 'kind', 'idea', 'hook', 'layout', 'caption', 'hashtags', 'when', 'claims')}, 'results': {}})
    j['ideas'] = [i for i in j['ideas'] if alike(i['idea'], p['idea']) < .75]; j['posts'].sort(key=lambda x: x['n']); save(d, j); plan(d, j); size = sum(x.stat().st_size for x in w.rglob('*') if x.is_file()); shutil.rmtree(w)
    print(f'{f}\nfreed {size / 1e6:.0f} MB of working files, fonts included')

if __name__ == '__main__':
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = P.add_subparsers(dest='cmd', required=True)
    def c(name, fn, *args):
        x = s.add_parser(name); x.set_defaults(fn=fn)
        for g in args: x.add_argument(*g[0], **g[1])
    o = lambda *n, **k: (n, k)
    c('setup', setup, o('--yes', action='store_true')); c('uninstall', uninstall, o('--yes', action='store_true')); c('clean', clean, o('--drafts', action='store_true'))
    c('account', account, o('dir'), o('--set', nargs='+'), o('--learned'), o('--rule'), o('--never')); c('app', app, o('dir'), o('slug'), o('--file')); c('scan', scan, o('project'))
    c('start', start, o('dir'), o('slug'), o('--app'), o('--from', dest='design')); c('font', font, o('slug'), o('fonts', nargs='+')); c('words', words, o('dir'), o('post'), o('--slug')); c('packet', packet, o('dir'), o('slug'), o('post')); c('review', review, o('dir'), o('slug'), o('post'), o('report'))
    c('frames', frames, o('video'), o('out'), o('--every', type=lambda v: min(1.0, float(v)), default=.5), o('--from', dest='start', type=float), o('--to', dest='end', type=float)); c('finish', finish, o('dir'), o('slug'), o('post'))
    c('when', when, o('dir'), o('n', type=int), o('at')); c('ok', ok, o('dir'), o('n', type=int)); c('profile', profile, o('dir'), o('slug'), o('profile'))
    c('posted', posted, o('dir'), o('n', type=int), o('--on'), o('--results')); c('idea', idea, o('dir'), o('text'), o('--app'))
    a = P.parse_args(); sweep(); a.fn(a)
