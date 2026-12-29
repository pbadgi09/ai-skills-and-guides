#!/usr/bin/env python3
"""Keeps a game project honest and small: saved state, critic gates, cleanup. Standard library only.

  studio.py init DIR --name N --style S --perspective P --platforms a,b --min "iOS 26" --tools "..." --idea "..."
  studio.py show DIR                       short summary, read this first when resuming
  studio.py set DIR key=value ...          update a setting (stage, engine, blend, ...)
  studio.py score DIR report.json          file one critic's or the play agent's report
  studio.py gate DIR renders|build|play    PASS or FAIL with reasons (exit code 0 or 1)
  studio.py approve DIR "user's words"     record that the user approved the renders now on disk
  studio.py ready DIR                      may game code start? (exit code 0 or 1)
  studio.py unused DIR                     list assets no source file mentions (deletes nothing)
  studio.py clean DIR [--apply] [--final]  remove rebuildable leftovers; without --apply only lists them
"""
import argparse, hashlib, json, os, plistlib, re, shutil, subprocess, sys, time
from pathlib import Path

CATEGORIES = {
    "renders": ["style", "characters", "environment", "composition", "light_colour", "interface", "consistency", "craft"],
    "build": ["look_match", "animation", "gameplay", "controls", "interface", "sound", "performance", "stability", "code", "tests"],
    "play": ["fun", "clarity", "difficulty", "pacing", "feel", "variety", "polish", "bugs"],
}
FOLDER = {"renders": "Renders", "build": "Game", "play": "Game"}
SKIP_DIRS = {".git", "node_modules", ".build", "build", "DerivedData", "__pycache__", "xcuserdata", ".vite", "dist"}
CODE = {".swift", ".metal", ".js", ".mjs", ".ts", ".tsx", ".jsx", ".html", ".css", ".glsl", ".wgsl", ".json", ".plist", ".py", ".h", ".cpp", ".cs", ".yml"}
ASSET = {".png", ".jpg", ".jpeg", ".webp", ".heic", ".ktx2", ".astc", ".usdz", ".usda", ".usdc", ".reality", ".glb", ".gltf", ".obj", ".fbx",
         ".wav", ".mp3", ".m4a", ".caf", ".ogg", ".bin", ".ttf", ".otf", ".woff2"}


def die(msg):
    print(msg, file=sys.stderr); sys.exit(2)


def root(d):
    p = Path(d).expanduser().resolve()
    if p in (Path("/"), Path.home(), Path.home() / "Desktop", Path.home() / "Documents", Path.home() / "Downloads"):
        die(f"refusing to treat {p} as a game project")
    return p


def load(d):
    p = root(d); f = p / ".studio" / "state.json"
    if not f.is_file():
        die(f"{p} has no .studio/state.json; run init first")
    return p, json.loads(f.read_text())


def store(p, s):
    s["updated"] = time.strftime("%Y-%m-%d %H:%M")
    f = p / ".studio" / "state.json"; t = f.with_suffix(".tmp")
    t.write_text(json.dumps(s, indent=1, ensure_ascii=False)); t.replace(f)


def walk(base):
    for r, ds, fs in os.walk(base, followlinks=False):
        ds[:] = sorted(x for x in ds if x not in SKIP_DIRS and not x.startswith("_"))
        for n in sorted(fs):
            f = Path(r) / n
            if n != ".DS_Store" and not f.is_symlink():
                yield f


def fingerprint(p, gate):
    """Scores belong to exact files. If anything changes afterwards, the score is out of date."""
    h = hashlib.sha256(); base = p / FOLDER[gate]
    for f in walk(base):
        h.update(str(f.relative_to(base)).encode()); h.update(hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()[:16]


def init(a):
    p = root(a.dir)
    if (p / ".studio" / "state.json").exists():
        die("already a game project; use show or set")
    for x in ("Renders", "Art", "Game", ".studio/reports", ".studio/tmp", ".studio/shots"):
        (p / x).mkdir(parents=True, exist_ok=True)
    store(p, {"name": a.name, "idea": a.idea, "style": a.style, "perspective": a.perspective, "platforms": a.platforms.split(","),
              "min_version": a.min, "tools": a.tools, "stage": "bible", "approved": None, "scores": {}, "runs": 0, "skip": []})
    g = p / ".gitignore"
    if not g.exists():
        g.write_text(".DS_Store\n.build/\nbuild/\nDerivedData/\nxcuserdata/\nnode_modules/\ndist/\n__pycache__/\n*.blend1\n*.blend2\n.studio/tmp/\n.studio/shots/\nRenders/_rounds/\n")
    print(f"created {p}")


def show(a):
    p, s = load(a.dir)
    print(f"{s['name']}  |  {s['style']}  |  {s['perspective']}  |  {', '.join(s['platforms'])}, {s['min_version']}  |  {s['tools']}")
    print(f"idea: {s['idea']}\nstage: {s['stage']}   updated {s['updated']}   automated runs so far: {s['runs']}")
    ap = s["approved"]
    print("renders approved: " + (f"yes ({ap['when']}): {ap['words']}" + ("" if ap["files"] == fingerprint(p, "renders") else "  [renders CHANGED since]") if ap else "no"))
    for g in CATEGORIES:
        for who, r in sorted(s["scores"].get(g, {}).items()):
            low = sorted((v, k) for k, v in r["scores"].items())[:3]
            print(f"{g:8} {who:5} round {r['round']}: overall {r['overall']}  lowest: " + ", ".join(f"{k} {v}" for v, k in low) + f"  open faults: {r['open']}")
    extra = {k: v for k, v in s.items() if k not in ("name", "idea", "style", "perspective", "platforms", "min_version", "tools", "stage", "updated", "runs", "approved", "scores")}
    if extra: print("other: " + json.dumps(extra, ensure_ascii=False))


def set_(a):
    p, s = load(a.dir)
    for kv in a.pairs:
        k, eq, v = kv.partition("=")
        if not eq or k in ("scores", "approved"): die(f"cannot set {kv!r}")
        try: v = json.loads(v)
        except ValueError: pass
        s[k] = v
    store(p, s); print("saved")


def score(a):
    p, s = load(a.dir)
    try: r = json.loads(Path(a.report).read_text())
    except (OSError, ValueError) as e: die(f"cannot read report: {e}")
    g, who = r.get("gate"), r.get("critic")
    if g not in CATEGORIES or who not in (("PLAY",) if g == "play" else ("A", "B")): die("report needs gate (renders, build, play) and critic (A, B, or PLAY)")
    bad, sc, ev, faults = [], r.get("scores", {}), r.get("evidence", {}), r.get("faults", [])
    for c in CATEGORIES[g]:
        if c in s["skip"]: continue
        v = sc.get(c)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 <= v <= 10: bad.append(f"{c}: missing or not 0-10"); continue
        if len(str(ev.get(c, ""))) < 25: bad.append(f"{c}: evidence missing or too thin (name the file, screen, number or test you looked at)")
        if v >= 9 and any(f.get("category") == c and f.get("severity") in ("blocker", "major") for f in faults): bad.append(f"{c}: scored {v} with an open blocker or major fault")
        if v < 9 and not any(f.get("category") == c for f in faults): bad.append(f"{c}: scored {v} but no fault says what to fix")
    if g == "renders":
        seen, have = set(r.get("reviewed", [])), {str(f.relative_to(p / "Renders")) for f in walk(p / "Renders") if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".mp4", ".mov", ".gif")}
        if have - seen: bad.append(f"not reviewed: {', '.join(sorted(have - seen)[:8])}")
    if g == "play" and int(r.get("runs", 0)) < 1: bad.append("runs: how many plays this report is based on")
    if bad: print("REPORT REJECTED, send it back to the critic:\n- " + "\n- ".join(bad)); sys.exit(1)
    used = {c: sc[c] for c in CATEGORIES[g] if c not in s["skip"]}
    s["scores"].setdefault(g, {})[who] = {"round": int(r.get("round", 1)), "scores": used, "overall": r.get("overall", min(used.values())), "files": fingerprint(p, g),
        "open": len(faults), "serious": sum(f.get("severity") in ("blocker", "major") for f in faults)}
    if g == "play": s["runs"] += int(r["runs"])
    keep = p / ".studio" / "reports" / f"{g}-{who}.json"; keep.write_text(json.dumps(r, indent=1, ensure_ascii=False))
    store(p, s); print(f"filed {g} {who}: lowest {min(used.values())}")


def gate_reasons(p, s, g):
    out, need = [], ("PLAY",) if g == "play" else ("A", "B")
    now = fingerprint(p, g)
    for who in need:
        r = s["scores"].get(g, {}).get(who)
        if not r: out.append(f"{who} has not scored yet"); continue
        if r["files"] != now: out.append(f"{who}'s score is out of date: files changed since round {r['round']}")
        out += [f"{who}: {k} {v}" for k, v in r["scores"].items() if v < 9]
        if r["serious"]: out.append(f"{who}: {r['serious']} blocker or major faults open")
        if g == "play" and r["overall"] < 9.5: out.append(f"overall {r['overall']}, needs 9.5")
    if g == "play" and s["runs"] < 200: out.append(f"only {s['runs']} plays recorded, needs at least 200")
    return out


def gate(a):
    p, s = load(a.dir); why = gate_reasons(p, s, a.gate)
    print("FAIL\n- " + "\n- ".join(why) if why else "PASS"); sys.exit(1 if why else 0)


def approve(a):
    p, s = load(a.dir); why = gate_reasons(p, s, "renders")
    if why: print("note, the critics' gate is not green:\n- " + "\n- ".join(why))
    s["approved"] = {"when": time.strftime("%Y-%m-%d %H:%M"), "words": a.words, "files": fingerprint(p, "renders")}
    s["stage"] = "build"; store(p, s); print("approval recorded")


def ready(a):
    p, s = load(a.dir)
    if not s["approved"]: print("NO: the user has not approved the renders"); sys.exit(1)
    if s["approved"]["files"] != fingerprint(p, "renders"): print("NO: renders changed after the approval, show them again"); sys.exit(1)
    print("YES")


def unused(a):
    p, _ = load(a.dir); files = list(walk(p / "Game"))
    text = "\n".join(f.read_text(errors="ignore") for f in files if f.suffix in CODE and f.stat().st_size < 4_000_000)
    out = []
    for f in files:
        if f.suffix.lower() not in ASSET: continue
        names = {f.name, f.stem, re.sub(r"[@_-]?\d+x?$", "", f.stem)}
        for q in f.parents:
            if q.suffix in (".imageset", ".appiconset", ".dataset", ".spriteatlas"): names.add(q.stem)
            if q.suffix == ".appiconset": names.add("AppIcon")
        if not any(n and n in text for n in names): out.append(f)
    for f in out: print(f"{f.stat().st_size / 1e6:8.2f} MB  {f.relative_to(p)}")
    print(f"{len(out)} not mentioned by name in any source. Names can be built in code, so check before deleting.")


def size(f):
    if f.is_symlink() or f.is_file(): return f.lstat().st_size
    return sum((Path(r) / n).lstat().st_size for r, _, ns in os.walk(f) for n in ns)


def clean(a):
    p, s = load(a.dir); hits = []
    names = {".build", "DerivedData", "__pycache__", ".vite", ".parcel-cache", ".cache", "xcuserdata"}
    for r, ds, fs in os.walk(p, followlinks=False):
        if ".git" in ds: ds.remove(".git")
        for d in list(ds):
            f = Path(r) / d
            if f.is_symlink(): ds.remove(d); continue
            if d in names or d.endswith(".xcresult"): hits.append(f); ds.remove(d)
        for n in fs:
            if n == ".DS_Store" or n.endswith((".blend1", ".blend2", ".pyc", ".tmp")) or (n.endswith(".log") and ".studio" in r): hits.append(Path(r) / n)
    for x in (".studio/tmp", ".studio/shots"):
        if (p / x).is_dir(): hits += [c for c in (p / x).iterdir() if a.final or x.endswith("tmp") or time.time() - c.stat().st_mtime > 3600]
    old = sorted((p / "Renders" / "_rounds").glob("*"), key=lambda f: ([int(x) for x in re.findall(r"\d+", f.name)], f.stat().st_mtime)) if (p / "Renders" / "_rounds").is_dir() else []
    hits += old if a.final else old[:-1]
    shared = Path.home() / "Library/Developer/Xcode/DerivedData"     # only folders Xcode made for this very project
    for d in shared.glob("*") if shared.is_dir() else []:
        try: w = Path(plistlib.loads((d / "info.plist").read_bytes())["WorkspacePath"]).resolve()
        except (OSError, KeyError, ValueError, plistlib.InvalidFileException): continue
        if p in w.parents: hits.append(d)
    total = 0
    for f in sorted(set(hits)):
        if not f.exists(): continue
        n = size(f); total += n; print(f"{n / 1e6:9.1f} MB  {f}")
        if a.apply: shutil.rmtree(f) if f.is_dir() and not f.is_symlink() else f.unlink()
    if a.final and a.apply and shutil.which("xcrun"):                 # simulators this project created, by name
        try: devs = json.loads(subprocess.run(["xcrun", "simctl", "list", "devices", "-j"], capture_output=True, text=True).stdout or "{}").get("devices", {})
        except ValueError: devs = {}
        for x in (d for v in devs.values() for d in v if d["name"].startswith(f"Studio {s['name']} ")):
            subprocess.run(["xcrun", "simctl", "delete", x["udid"]]); print(f"removed simulator {x['name']}")
    print(f"{'freed' if a.apply else 'could free'} {total / 1e6:.1f} MB")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest="cmd", required=True)
def cmd(name, fn, *pos):
    c = sub.add_parser(name); c.set_defaults(fn=fn); c.add_argument("dir")
    for x in pos: c.add_argument(x)
    return c
c = cmd("init", init)
for k in ("name", "style", "perspective", "platforms", "min", "tools", "idea"): c.add_argument("--" + k, required=True)
cmd("show", show); c = cmd("set", set_); c.add_argument("pairs", nargs="+")
cmd("score", score, "report"); c = cmd("gate", gate); c.add_argument("gate", choices=list(CATEGORIES))
cmd("approve", approve, "words"); cmd("ready", ready); cmd("unused", unused)
c = cmd("clean", clean); c.add_argument("--apply", action="store_true"); c.add_argument("--final", action="store_true")
if __name__ == "__main__":
    a = ap.parse_args(); a.fn(a)
