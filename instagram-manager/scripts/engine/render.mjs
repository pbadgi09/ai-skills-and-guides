// render: turns a design folder into pictures and video, and measures them.
//   node render.mjs sheet  WORK            overview pictures only (cheap; look at these first)
//   node render.mjs frames WORK 50,55,60   those Reel frames side by side
//   node render.mjs final  WORK            slides, cover and video into WORK/out, with the measured faults
//   node render.mjs board  OUT.jpg [--cols 5 --h 326] FILES   any pictures side by side, to look through many at once
import {bundle} from '@remotion/bundler';
import {ensureBrowser, getCompositions, openBrowser, renderMedia, renderStill} from '@remotion/renderer';
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';

const opt = (n, d) => { const i = process.argv.indexOf(n); return i < 0 ? d : Number(process.argv.splice(i, 2)[1]); }, cols = opt('--cols', 5), high = opt('--h', 326);
const here = path.dirname(fileURLToPath(import.meta.url)), [cmd, target, ...rest] = process.argv.slice(2);
if (!cmd || !target) { console.log('usage: render.mjs sheet|frames|final WORK  |  board OUT.jpg FILES'); process.exit(2); }
let work = path.resolve(target); const files = cmd === 'board' ? rest.map((f) => path.resolve(f)) : [], outFile = path.resolve(target);
// Everything a run makes besides `out` is thrown away again, also when it fails or is stopped. Webpack's cache alone once grew to 48 GB, a new 278 MB copy per render.
const sweep = () => { for (const d of [path.join(here, 'node_modules/.cache'), ...(cmd === 'board' ? [work] : ['.bundle', '.check'].map((x) => path.join(work, x)))]) try { fs.rmSync(d, {recursive: true, force: true}); } catch {} };
process.on('exit', sweep); for (const s of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(s, () => process.exit(1));
process.chdir(here); // Remotion keeps its browser in the folder it is run from: this must never be the user's project

if (cmd === 'board') { // a throwaway design that only lays pictures out
  work = fs.mkdtempSync(path.join(here, 'work', 'board-')); fs.mkdirSync(path.join(work, 'public'));
  const names = files.map((f, i) => { const n = i + path.extname(f); fs.copyFileSync(f, path.join(work, 'public', n)); return [n, path.basename(f)]; });
  const rows = Math.ceil(names.length / cols);
  fs.writeFileSync(path.join(work, 'design.tsx'), `import React from 'react'; import {Img, staticFile, AbsoluteFill} from '../../kit';
export const design = {stills: [{id: 'board', w: 1700, h: ${rows * (high + 44) + 20}, View: () => <AbsoluteFill style={{background: '#222', display: 'grid', gridTemplateColumns: 'repeat(${cols}, 1fr)', gap: 12, padding: 12}}>
  {${JSON.stringify(names)}.map(([f, n], i) => <div key={f} style={{height: ${high + 32}, minWidth: 0, color: '#fff', font: '17px sans-serif'}}><Img src={staticFile(f)} style={{width: '100%', height: ${high}, objectFit: 'contain'}} /><div style={{whiteSpace: 'nowrap', overflow: 'hidden'}}>{n.replace(/\\.\\w+$/, '')}</div></div>)}</AbsoluteFill>}]};`);
}
const entry = path.join(work, 'index.tsx');
fs.writeFileSync(entry, `import {registerRoot} from 'remotion'; import {root} from '../../kit'; import {design} from './design'; registerRoot(root(design as any));\n`);
const out = path.join(work, 'out'); fs.mkdirSync(out, {recursive: true}); fs.mkdirSync(path.join(work, 'public'), {recursive: true});

await ensureBrowser({logLevel: 'error'});
const serveUrl = await bundle({entryPoint: entry, publicDir: path.join(work, 'public'), outDir: path.join(work, '.bundle'), enableCaching: false});
const browser = await openBrowser('chrome', {logLevel: 'error'});
const audits = [], onBrowserLog = (l) => { if (process.env.IGM_LOG) console.log(l.type, l.text.slice(0, 400)); if (l.text.startsWith('AUDIT')) audits.push(JSON.parse(l.text.slice(5))); else if (l.type === 'error') console.log('page error:', l.text.slice(0, 300)); };
const common = {serveUrl, puppeteerInstance: browser, onBrowserLog, logLevel: 'error', timeoutInMilliseconds: 25000};
const still = async (id, file, inputProps = {}, frame = 0, png = true) => {
  const comps = await getCompositions(serveUrl, {inputProps, puppeteerInstance: browser, logLevel: 'error', timeoutInMilliseconds: 12000}), composition = comps.find((c) => c.id === id);
  if (!composition) return null;
  await renderStill({...common, composition, output: file, inputProps, frame, imageFormat: png ? 'png' : 'jpeg', ...(png ? {} : {jpegQuality: 85})}); return file; };
const comps = await getCompositions(serveUrl, {puppeteerInstance: browser, onBrowserLog, logLevel: 'error', timeoutInMilliseconds: 12000}), has = (id) => comps.some((c) => c.id === id);

// PNG pixels without any library, for measuring contrast behind words
const pixels = (file) => { const b = fs.readFileSync(file); let p = 8, W, H, ch, data = [];
  while (p < b.length) { const n = b.readUInt32BE(p), t = b.toString('latin1', p + 4, p + 8), d = b.subarray(p + 8, p + 8 + n); if (t === 'IHDR') { W = d.readUInt32BE(0); H = d.readUInt32BE(4); ch = d[9] === 6 ? 4 : 3; } if (t === 'IDAT') data.push(d); p += n + 12; }
  const raw = zlib.inflateSync(Buffer.concat(data)), s = W * ch, px = Buffer.alloc(H * s);
  for (let y = 0; y < H; y++) { const f = raw[y * (s + 1)]; for (let x = 0; x < s; x++) { const v = raw[y * (s + 1) + 1 + x], a = x >= ch ? px[y * s + x - ch] : 0, u = y ? px[(y - 1) * s + x] : 0, c = x >= ch && y ? px[(y - 1) * s + x - ch] : 0;
    let q = 0; if (f === 1) q = a; else if (f === 2) q = u; else if (f === 3) q = (a + u) >> 1; else if (f === 4) { const e = a + u - c, pa = Math.abs(e - a), pb = Math.abs(e - u), pc = Math.abs(e - c); q = pa <= pb && pa <= pc ? a : pb <= pc ? u : c; } px[y * s + x] = (v + q) & 255; } }
  return {W, H, at: (x, y) => { const i = Math.min(H - 1, Math.max(0, y | 0)) * s + Math.min(W - 1, Math.max(0, x | 0)) * ch; return [px[i], px[i + 1], px[i + 2]]; }}; };
const lum = (c) => { const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const faults = (a, file) => { const list = [], img = pixels(file), reel = a.kind === 'reel', s = reel ? {l: 64, r: 1016, t: 230, b: 1500} : {l: 64, r: 1016, t: 64, b: 1286}, words = a.text.reduce((n, t) => n + t.words, 0);
  for (const t of a.text) { const say = (m) => list.push(`"${t.t.slice(0, 34)}" ${m}`);
    if (!t.bleed) { if (t.x < 0 || t.r > img.W || t.y < 0 || t.b > img.H) say('is cut off by the edge'); else if (t.x < s.l - 2 || t.r > s.r + 2 || t.y < s.t - 2 || t.b > s.b + 14) say(`leaves the safe area (x ${t.x | 0}-${t.r | 0}, y ${t.y | 0}-${t.b | 0})`); else if (reel && t.b > 960 && t.r > 930) say('sits under the Reels buttons on the right'); }
    if (t.px < (t.small ? 26 : 34)) say(`is too small to read on a phone (${t.px | 0} px)`);
    if (t.hidden) say(`is partly covered by ${t.by}`);
    const m = t.color.match(/[\d.]+/g)?.map(Number); if (m && (m[3] ?? 1) > 0.05) { const L = lum(m), bad = []; // the strip just around the words is their background
      for (let i = 0; i <= 24; i++) for (const y of [t.y - 3, t.b + 3]) { const q = lum(img.at(t.x + ((t.r - t.x) * i) / 24, y)); bad.push((Math.max(L, q) + 0.05) / (Math.min(L, q) + 0.05)); }
      const far = bad.filter((v) => v > 1.25); // the same colour as the words is a neighbouring line, unless nearly everything is
      const use = (far.length > bad.length * 0.3 ? far : bad).sort((x, y) => x - y), c = use[Math.floor(use.length * 0.15)], need = t.px >= 60 ? 3 : 4.5; if (c < need) say(`has weak contrast (${c.toFixed(1)}, needs ${need})`); } }
  if (words > 45) list.push(`${words} words on one ${reel ? 'frame' : 'slide'}: too many`); return list; };

let bad = 0; const report = (name, list) => { bad += list.length; console.log(list.length ? `${name}\n  - ${list.join('\n  - ')}` : `${name}: fine`); };
if (cmd === 'board') { await still('board', outFile, {}, 0, false); console.log(outFile); }
if (cmd === 'sheet') for (const id of ['carousel-sheet', 'reel-sheet', ...comps.map((c) => c.id).filter((i) => !/^(carousel|reel|cover)/.test(i))]) if (has(id)) console.log(await still(id, path.join(out, id + '.jpg'), {}, 0, false));
if (cmd === 'frames') console.log(await still('reel-sheet', path.join(out, 'frames.jpg'), {frames: rest[0].split(',').map(Number)}, 0, false));
if (cmd === 'final') {
  const total = comps.find((c) => c.id === 'carousel')?.durationInFrames ?? 0;
  for (const f of fs.readdirSync(out)) if (/^\d\d\.png$/.test(f) && Number(f.slice(0, 2)) > total) fs.rmSync(path.join(out, f)); // slides of a longer, earlier version
  for (let i = 0; i < total; i++) { const f = await still('carousel', path.join(out, `${String(i + 1).padStart(2, '0')}.png`), {audit: true}, i), a = audits.findLast((x) => x.kind === 'carousel' && x.frame === i); report(`slide ${i + 1}`, a ? faults(a, f) : ['was not measured']); }
  for (const c of comps.filter((x) => !/^(carousel|reel|cover)/.test(x.id))) console.log(await still(c.id, path.join(out, c.id + '.png')));
  if (has('reel')) {
    const f = await still('cover', path.join(out, 'cover.png'), {audit: true}); report('cover', faults(audits.findLast((x) => x.kind === 'reel'), f));
    const composition = comps.find((c) => c.id === 'reel'), n = composition.durationInFrames, tmp = path.join(work, '.check'); fs.mkdirSync(tmp, {recursive: true});
    const pics = {}; for (const k of [n - 60, n - 30, n - 1]) { pics[k] = await still('reel', path.join(tmp, k + '.png'), {audit: true}, k); report(`frame ${k}`, faults(audits.findLast((x) => x.kind === 'reel' && x.frame === k), pics[k])); }
    const same = (a, b) => fs.readFileSync(pics[a]).equals(fs.readFileSync(pics[b])); report('last two seconds', same(n - 60, n - 1) && same(n - 60, n - 30) ? [] : ['still move: hold them so people can read']);
    const t0 = Date.now(); await renderMedia({...common, composition, codec: 'h264', crf: 16, pixelFormat: 'yuv420p', colorSpace: 'bt709', audioCodec: 'aac', enforceAudioTrack: true, outputLocation: path.join(out, 'reel.mp4')});
    console.log(`reel.mp4: ${n} frames, ${(n / 30).toFixed(1)} s, ${(fs.statSync(path.join(out, 'reel.mp4')).size / 1e6).toFixed(1)} MB, made in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
  }
  console.log(bad ? `${bad} faults to fix` : 'no measured faults');
}
await browser.close({silent: true}); fs.rmSync(path.join(work, '.bundle'), {recursive: true, force: true}); if (cmd === 'board') fs.rmSync(work, {recursive: true, force: true});
