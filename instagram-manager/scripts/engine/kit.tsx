// kit: the parts every carousel and Reel is built from. Designs import from here and add their own look.
// Everything is driven by useCurrentFrame(); CSS transitions and animations do not render.
import React, {useEffect, useRef, useState} from 'react';
import {AbsoluteFill, Composition, Easing, Freeze, Img, Sequence, cancelRender, continueRender, delayRender, getInputProps, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {Audio} from '@remotion/media';

export {AbsoluteFill, Easing, Freeze, Img, Sequence, interpolate, staticFile, useCurrentFrame};

export const POST = {w: 1080, h: 1350};
export const REEL = {w: 1080, h: 1920};
// Where words may go. Outside this, Instagram's grid crop or its own buttons cover them.
export const SAFE = {
  carousel: {left: 64, right: 1016, top: 64, bottom: 1286},
  reel: {left: 64, right: 1016, top: 230, bottom: 1500, lowRight: 930, lowFrom: 960},
};

// ---------- waiting: nothing is photographed until fonts, fitted text and cut-outs are done
const w = globalThis as any;
w.__busy ??= 0;
const useBusy = (label: string, work: () => Promise<void>, deps: any[]) => {
  useEffect(() => {
    const h = delayRender(label); w.__busy++;
    work().then(() => { w.__busy--; continueRender(h); }).catch((e) => cancelRender(e));
  }, deps);
};
let fontsReady: Promise<unknown> = Promise.resolve();
/** Load font files that `igm.py font` put in public/fonts. Call once, at the top of the design. */
export const loadFonts = (list: {family: string; file: string; weight?: string; style?: string}[]) => {
  const h = delayRender('fonts');
  fontsReady = Promise.all(list.map(async (f) => {
    const face = new FontFace(f.family, `url(${staticFile('fonts/' + f.file)})`, {weight: f.weight ?? '400', style: f.style ?? 'normal'});
    document.fonts.add(await face.load());
  })).then(() => continueRender(h)).catch((e) => cancelRender(new Error('font: ' + e)));
};

// ---------- words
/** Headline that fills a width exactly. Put line breaks in `text` as \n; all lines share one size. */
export const Fit: React.FC<{text: string; width: number; max?: number; style?: React.CSSProperties; lineStyle?: (i: number) => React.CSSProperties}> = ({text, width, max = 420, style, lineStyle}) => {
  const ref = useRef<HTMLDivElement>(null); const [size, setSize] = useState(100);
  useBusy('fit', async () => {
    await fontsReady; const el = ref.current; if (!el) return;
    const probe = el.cloneNode(true) as HTMLElement;
    Object.assign(probe.style, {position: 'fixed', left: '-9999px', top: '0', width: 'max-content', fontSize: '100px', scale: '1', rotate: '0deg'});
    document.body.appendChild(probe); const wide = Math.max(...[...probe.children].map((c) => (c as HTMLElement).offsetWidth)); probe.remove();
    setSize(Math.min(max, (100 * width) / wide));
  }, [text, width]);
  return <div ref={ref} style={{lineHeight: 0.95, ...style, fontSize: size}}>{text.split('\n').map((l, i) => <div key={i} style={{whiteSpace: 'nowrap', width: 'max-content', ...lineStyle?.(i)}}>{l}</div>)}</div>;
};

// ---------- pictures from the app. Never redraw a screen: crop it, frame it, move over it.
type Box = {x: number; y: number; w: number; h: number};
/** Part of a screenshot. `size` is the screenshot's real size, `crop` is in its pixels. */
export const Crop: React.FC<{src: string; size: [number, number]; crop: Box; width: number; radius?: number; style?: React.CSSProperties; pixelated?: boolean}> = ({src, size, crop, width, radius = 0, style, pixelated}) => {
  const k = width / crop.w;
  return <div style={{position: 'relative', overflow: 'hidden', width, height: crop.h * k, borderRadius: radius, ...style}}>
    <Img src={staticFile(src)} style={{position: 'absolute', left: -crop.x * k, top: -crop.y * k, width: size[0] * k, height: size[1] * k, maxWidth: 'none', imageRendering: pixelated ? 'pixelated' : 'auto'}} /></div>;
};
/** Screenshot in a plain phone body. Put children in screenshot fractions with <On>. */
export const Phone: React.FC<{src: string; size: [number, number]; width: number; style?: React.CSSProperties; island?: boolean; body?: string; children?: React.ReactNode}> = ({src, size, width, style, island = true, body = '#0b0b0d', children}) => {
  const b = width * 0.03, sw = width - 2 * b, sh = (sw * size[1]) / size[0], r = width * 0.155;
  return <div style={{position: 'relative', width, height: sh + 2 * b, borderRadius: r, background: body, boxShadow: `inset 0 0 0 ${Math.max(2, width * 0.005)}px rgba(255,255,255,.22), 0 ${width * 0.07}px ${width * 0.16}px rgba(0,0,0,.42)`, ...style}}>
    <div style={{position: 'absolute', left: b, top: b, width: sw, height: sh, borderRadius: r - b, overflow: 'hidden'}}>
      <Img src={staticFile(src)} style={{width: sw, height: sh, display: 'block'}} />{children}
      {island ? <div style={{position: 'absolute', left: '50%', top: sw * 0.028, width: sw * 0.3, height: sw * 0.088, translate: '-50% 0', borderRadius: 999, background: '#000'}} /> : null}
    </div></div>;
};
/** A subject lifted off a smooth background (sprite, mascot, icon). Floods in from the crop's edge; `tol` is the biggest step between neighbouring pixels still seen as background, `holes` are extra start points inside the crop, `trim` eats that many pixels of fringe off the edge. */
export const Cutout: React.FC<{src: string; crop: Box; width: number; tol?: number; trim?: number; holes?: [number, number][]; pixelated?: boolean; style?: React.CSSProperties}> = ({src, crop, width, tol = 5, trim = 1, holes = [], pixelated, style}) => {
  const ref = useRef<HTMLCanvasElement>(null);
  useBusy('cutout', async () => {
    const im = new Image(); im.src = staticFile(src); await im.decode();
    const c = ref.current; if (!c) return; const {w: W, h: H} = crop; c.width = W; c.height = H;
    const g = c.getContext('2d', {willReadFrequently: true})!; g.drawImage(im, crop.x, crop.y, W, H, 0, 0, W, H);
    const d = g.getImageData(0, 0, W, H), p = d.data, out = new Uint8Array(W * H), q: number[] = [];
    const add = (i: number) => { if (!out[i]) { out[i] = 1; q.push(i); } };
    for (let x = 0; x < W; x++) { add(x); add((H - 1) * W + x); } for (let y = 0; y < H; y++) { add(y * W); add(y * W + W - 1); }
    holes.forEach(([x, y]) => add(y * W + x));
    while (q.length) { const i = q.pop()!, x = i % W;
      for (const j of [x > 0 ? i - 1 : -1, x < W - 1 ? i + 1 : -1, i - W, i + W]) {
        if (j < 0 || j >= W * H || out[j]) continue; const a = i * 4, b = j * 4;
        if (Math.abs(p[a] - p[b]) <= tol && Math.abs(p[a + 1] - p[b + 1]) <= tol && Math.abs(p[a + 2] - p[b + 2]) <= tol) add(j);
      } }
    for (let k = 0; k < trim; k++) { const edge: number[] = []; for (let i = 0; i < W * H; i++) if (!out[i] && (out[i - 1] || out[i + 1] || out[i - W] || out[i + W])) edge.push(i); edge.forEach((i) => { out[i] = 1; }); }
    for (let i = 0; i < W * H; i++) if (out[i]) p[i * 4 + 3] = 0;
    g.putImageData(d, 0, 0);
  }, [src, JSON.stringify(crop), tol, trim]);
  return <canvas ref={ref} style={{width, height: (width * crop.h) / crop.w, display: 'block', imageRendering: pixelated ? 'pixelated' : 'auto', ...style}} />;
};

// ---------- movement
export const ease = {inOut: Easing.bezier(0.65, 0, 0.35, 1), out: Easing.bezier(0.16, 1, 0.3, 1), in: Easing.bezier(0.7, 0, 0.84, 0)};
/** Value between keyframes: at(frame, [[0, 1], [30, 1.6]]). Holds before the first and after the last. */
export const at = (f: number, keys: [number, number][], easing = ease.inOut) => keys.length < 2 ? keys[0][1]
  : interpolate(f, keys.map((k) => k[0]), keys.map((k) => k[1]), {easing, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
export const spring = (f: number, from: number, bounce = 12) => f < from ? 0 : interpolate(f, [from, from + 30], [0, 1], {easing: Easing.spring({damping: bounce}), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
/** A camera over a screenshot. Keys are [frame, x, y, zoom]: the screenshot pixel to look at and output pixels per screenshot pixel. It never shows past the screenshot's edge. `point` says where a screenshot pixel is on the video, so taps and reveals sit on the real button. */
export const camera = (size: [number, number], keys: [number, number, number, number][], easing = ease.inOut, view = REEL) => {
  const look = (f: number) => { const g = (i: 1 | 2 | 3, m = (v: number) => v) => at(f, keys.map((k) => [k[0], m(k[i])] as [number, number]), easing), z = Math.max(Math.exp(g(3, Math.log)), view.w / size[0], view.h / size[1]);
    const keep = (v: number, half: number, all: number) => Math.min(all - half, Math.max(half, v)); return {z, x: keep(g(1), view.w / 2 / z, size[0]), y: keep(g(2), view.h / 2 / z, size[1])}; };
  return {look, point: (f: number, x: number, y: number) => { const c = look(f); return {x: (x - c.x) * c.z + view.w / 2, y: (y - c.y) * c.z + view.h / 2, z: c.z}; }}; };
export const Screen: React.FC<{src: string; size: [number, number]; cam: ReturnType<typeof camera>; style?: React.CSSProperties}> = ({src, size, cam, style}) => { const f = useCurrentFrame(), p = cam.point(f, 0, 0);
  return <AbsoluteFill style={{overflow: 'hidden', ...style}}><Img src={staticFile(src)} style={{position: 'absolute', left: 0, top: 0, width: size[0], height: size[1], maxWidth: 'none', transformOrigin: '0 0', transform: `translate(${p.x}px, ${p.y}px) scale(${p.z})`}} /></AbsoluteFill>; };
/** Shows its children through a circle that grows from a point: the button becomes the next screen. */
export const Iris: React.FC<{from: number; frames?: number; x: number; y: number; r?: number; children: React.ReactNode}> = ({from, frames = 18, x, y, r = 40, children}) => { const f = useCurrentFrame(); if (f < from) return null;
  const far = Math.hypot(Math.max(x, REEL.w - x), Math.max(y, REEL.h - y)) + 20; return <AbsoluteFill style={f >= from + frames ? undefined : {clipPath: `circle(${at(f, [[from, r], [from + frames, far]], ease.inOut)}px at ${x}px ${y}px)`}}>{children}</AbsoluteFill>; };
/** The whole picture shrinks into a box (a calendar day, a list row, a thumbnail), then lets the real one show. */
export const ShrinkInto: React.FC<{from: number; frames?: number; box: {x: number; y: number; w: number; h: number; r: number}; children: React.ReactNode}> = ({from, frames = 20, box, children}) => { const f = useCurrentFrame(), p = at(f, [[from, 0], [from + frames, 1]]); if (f > from + frames + 5) return null;
  const mix = (a: number, b: number) => a + (b - a) * p, W = mix(REEL.w, box.w), H = mix(REEL.h, box.h), k = Math.max(W / REEL.w, H / REEL.h);
  return <div style={{position: 'absolute', left: mix(REEL.w / 2, box.x) - W / 2, top: mix(REEL.h / 2, box.y) - H / 2, width: W, height: H, borderRadius: box.r * p + 110 * Math.sin(Math.PI * Math.min(1, p)), boxShadow: `0 30px 90px rgba(0,0,0,${0.45 * Math.sin(Math.PI * p)})`, overflow: 'hidden', opacity: at(f, [[from + frames, 1], [from + frames + 5, 0]])}}>
    <div style={{position: 'absolute', left: W / 2 - REEL.w / 2, top: H / 2 - REEL.h / 2, width: REEL.w, height: REEL.h, transform: `scale(${k})`}}>{children}</div></div>; };
/** A finger press at a point: lands on frame `on`, so the ring starts exactly when the sound does. */
export const Tap: React.FC<{on: number; x: number; y: number; r?: number; color?: string}> = ({on, x, y, r = 70, color = '#fff'}) => {
  const f = useCurrentFrame(); if (f < on - 14 || f > on + 20) return null;
  const come = at(f, [[on - 14, 0], [on - 3, 1]], ease.out), go = at(f, [[on, 0], [on + 18, 1]], ease.out);
  return <><div style={{position: 'absolute', left: x - r / 2, top: y - r / 2, width: r, height: r, borderRadius: r, background: color, opacity: 0.3 * come * (1 - go), scale: String(1.5 - 0.5 * come - (f >= on ? 0.12 * (1 - go) : 0))}} />
    {f >= on ? <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: r, border: `${6 * (1 - go)}px solid ${color}`, opacity: 1 - go, scale: String(0.45 + 0.9 * go)}} /> : null}</>;
};
// ---------- sound, made by sfx.py. PEAK is where each file is loudest, so `at` is the frame you hear it.
const PEAK: Record<string, number> = {whoosh: 0.2, rise: 0.55};
export const Sfx: React.FC<{name: 'tap' | 'pop' | 'whoosh' | 'rise' | 'chime' | 'thud' | string; at: number; volume?: number}> = ({name, at: on, volume = 0.7}) =>
  <Sequence from={Math.round(on - (PEAK[name] ?? 0) * 30)} layout="none"><Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} /></Sequence>;

// ---------- what a design exports
export type Carousel = {slides: React.FC[]; Behind?: React.FC; Over?: React.FC};
export type Reel = {frames: number; Video: React.FC; Cover?: React.FC; coverFrame?: number; check: number[]};
export type Design = {carousel?: Carousel; reel?: Reel; stills?: {id: string; w: number; h: number; View: React.FC}[]};

const Audit: React.FC<{kind: string; w: number; h: number}> = ({kind, w: W, h: H}) => {
  const f = useCurrentFrame();
  useEffect(() => {
    if (!(getInputProps() as any).audit) return; const h = delayRender('audit'); let quiet = 0;
    const look = () => {
      quiet = w.__busy === 0 && [...document.images].every((i) => i.complete) ? quiet + 1 : 0;
      if (quiet < 4) { setTimeout(look, 40); return; }
      const out: any[] = [], walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      while (walk.nextNode()) { const n = walk.currentNode as Text, t = (n.textContent ?? '').trim(), el = n.parentElement!; if (!t || el.closest('script,style,[data-decor]')) continue; // data-decor: letters that are part of a picture, like a postmark
        const cs = getComputedStyle(el); let o = 1; for (let e: HTMLElement | null = el; e; e = e.parentElement) o *= Number(getComputedStyle(e).opacity); if (o < 0.25 || cs.visibility === 'hidden') continue;
        const r = document.createRange(); r.selectNodeContents(n); const q = r.getBoundingClientRect(), rows = [...r.getClientRects()], cut = (v: DOMRect) => Math.max(0, v.height / 2 - 0.42 * parseFloat(cs.fontSize)); // letters, not the empty space a font reserves
        const b = new DOMRect(q.x, q.y + cut(rows[0]), q.width, q.height - cut(rows[0]) - cut(rows[rows.length - 1])); if (b.right <= 0 || b.left >= W || b.bottom <= 0 || b.top >= H || !b.width) continue;
        const k = el.offsetWidth ? el.getBoundingClientRect().width / el.offsetWidth : 1, pts = [[0.1, 0.5], [0.5, 0.5], [0.9, 0.5]];
        const seen = (e: Element, x: number, y: number) => { for (let p = e.parentElement; p; p = p.parentElement) { if (getComputedStyle(p).overflow !== 'visible') { const c = p.getBoundingClientRect(); if (x < c.left || x > c.right || y < c.top || y > c.bottom) return false; } } return true; }; // the cropped-away part of a tilted picture covers nothing
        const cover = pts.map(([a, c]) => { const x = b.left + a * b.width, y = b.top + c * b.height, top = document.elementFromPoint(x, y); return top && top !== el && !el.contains(top) && !top.contains(el) && seen(top, x, y) ? top : null; }).filter(Boolean) as Element[], hidden = cover.length;
        out.push({t: t.slice(0, 60), words: t.split(/\s+/).length, x: b.left, y: b.top, r: b.right, b: b.bottom, px: parseFloat(cs.fontSize) * (Math.abs(k - 1) < 0.02 ? 1 : k), color: cs.color, hidden, small: !!el.closest('[data-small]'), bleed: !!el.closest('[data-bleed]'), by: cover[0]?.outerHTML.slice(0, 90)}); }
      console.log('AUDIT' + JSON.stringify({kind, frame: f, text: out})); continueRender(h);
    }; look();
  }, [f]);
  return null;
};
const Slide: React.FC<{c: Carousel; i: number}> = ({c, i}) => <div style={{position: 'absolute', width: POST.w, height: POST.h, overflow: 'hidden'}}>
  <div style={{position: 'absolute', left: -i * POST.w, top: 0, width: POST.w * c.slides.length, height: POST.h}}>{c.Behind ? <c.Behind /> : null}
    {c.slides.map((S, k) => <div key={k} style={{position: 'absolute', left: k * POST.w, top: 0, width: POST.w, height: POST.h, overflow: 'hidden'}}><S /></div>)}{c.Over ? <c.Over /> : null}</div></div>;
const Mini: React.FC<{k: number; w: number; h: number; dx?: number; label?: string; children: React.ReactNode}> = ({k, w: W, h: H, dx = 0, label, children}) =>
  <div><div style={{position: 'relative', overflow: 'hidden', width: (W - 2 * dx) * k, height: H * k}}><div style={{position: 'absolute', left: -dx * k, width: W, height: H, transform: `scale(${k})`, transformOrigin: '0 0'}}>{children}</div></div>
    {label ? <div style={{font: '600 20px sans-serif', color: '#fff', padding: '6px 2px 14px'}}>{label}</div> : null}</div>;
const board: React.CSSProperties = {background: '#26262b', padding: 20, display: 'flex', flexDirection: 'row', flexWrap: 'wrap', gap: 14, alignContent: 'flex-start', overflow: 'hidden'};
const One: React.FC<{c: Carousel}> = ({c}) => { const i = useCurrentFrame(); return <><Slide c={c} i={i} /><Audit kind="carousel" {...POST} /></>; };
const Lines: React.FC = () => { const s = SAFE.reel; return <div style={{position: 'absolute', left: s.left, top: s.top, width: s.right - s.left, height: s.bottom - s.top, outline: '5px dashed rgba(255,60,120,.9)'}} />; };

/** Registers everything a design exports, plus overview sheets for checking it. Components are made once, outside the root: new ones on every pass would make Remotion loop. */
export const root = (d: Design) => { const c = d.carousel, r = d.reel, n = c?.slides.length ?? 1, rows = Math.ceil(n / 4);
  const Cover = r ? (r.Cover ?? (() => <Freeze frame={r.coverFrame ?? 0}><r.Video /></Freeze>)) : null;
  const Slides = () => (c ? <One c={c} /> : null), SlideSheet = () => (c ? <AbsoluteFill style={board}>
    {c.slides.map((_, i) => <Mini key={i} k={0.37} {...POST} label={`${i + 1}`}><Slide c={c} i={i} /></Mini>)}
    <div style={{flexBasis: '100%', height: 0}} />
    <Mini k={0.13} dx={34} {...POST} label="in the grid"><Slide c={c} i={0} /></Mini></AbsoluteFill> : null);
  const Video = () => (r ? <><r.Video /><Audit kind="reel" {...REEL} /></> : null), CoverView = () => <>{Cover ? <Cover /> : null}<Audit kind="reel" {...REEL} /></>;
  const VideoSheet: React.FC<{frames?: number[]}> = ({frames}) => (r ? <AbsoluteFill style={board}>
    {(frames ?? r.check).map((f) => <Mini key={f} k={0.245} {...REEL} label={`frame ${f}`}><Freeze frame={f}><r.Video /></Freeze><Lines /></Mini>)}</AbsoluteFill> : null);
  return () => <>
    {c ? <><Composition id="carousel" component={Slides} width={POST.w} height={POST.h} fps={30} durationInFrames={n} />
      <Composition id="carousel-sheet" component={SlideSheet} width={1690} height={rows * 555 + 260} fps={30} durationInFrames={1} /></> : null}
    {r ? <><Composition id="reel" component={Video} width={REEL.w} height={REEL.h} fps={30} durationInFrames={r.frames} />
      <Composition id="cover" component={CoverView} width={REEL.w} height={REEL.h} fps={30} durationInFrames={1} />
      <Composition id="reel-sheet" component={VideoSheet as any} width={1720} height={600} fps={30} durationInFrames={r.frames} calculateMetadata={({props}: any) => ({height: Math.ceil((props.frames ?? r.check).length / 6) * 530 + 20})} /></> : null}
    {d.stills?.map((s) => <Composition key={s.id} id={s.id} component={s.View} width={s.w} height={s.h} fps={30} durationInFrames={1} />)}
  </>; };
