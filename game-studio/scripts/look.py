"""Tested Blender (5.x, EEVEE) plumbing for stylised looks. It saves re-deriving node graphs; it is not the art.
Shapes, painted textures, palettes and light still come from the style file and the game's bible.

In a scene script:   import sys; sys.dont_write_bytecode = True; sys.path.insert(0, "<skill>/scripts"); import look
Finish a picture:    Blender -b --factory-startup -P look.py -- finish IN OUT [--grain .04] [--halation .3 --tint "#FF8C5A"] [--vignette .15]
                     [--pixel 4 --colors "#..,#.." --dither .5] [--ascii 12 --ink "#3CFF88" --paper "#030B06"] [--paper-grain .06] [--misprint 1.5]
"""
import math, sys
import bpy
import numpy as np


def rgba(c, a=1.0):
    """sRGB hex to the linear colour Blender's sockets expect."""
    if not isinstance(c, str): return tuple(c)[:3] + (a,)
    c = c.lstrip("#"); v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v) + (a,)


def setup(w=1920, h=1080, samples=32, world="#8FB7E8", ambient=0.0, raytrace=False, transparent=False):
    """Empty scene; call it first, because it wipes every material and object made before it. 'Standard' view keeps chosen colours exact; Blender's default AgX greys them.
    ambient is how much the sky lights the scene. Leave it at 0 for toon(): sky light lifts everything past the split and the
    painted shadows vanish. Use about 0.6 to 1 for clay() and faceted looks."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; r = s.render
    r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    r.film_transparent = transparent; r.image_settings.file_format = "PNG"
    s.view_settings.view_transform = "Standard"; s.view_settings.look = "None"
    s.eevee.taa_render_samples = samples; s.eevee.use_raytracing = raytrace; s.eevee.use_shadows = True
    s.world = bpy.data.worlds.new("World")
    if s.world.node_tree is None: s.world.use_nodes = True
    t = s.world.node_tree; bg = t.nodes["Background"]; bg.inputs[0].default_value = rgba(world)
    see = t.nodes.new("ShaderNodeLightPath"); mr = t.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = ambient
    t.links.new(see.outputs["Is Camera Ray"], mr.inputs["Value"]); t.links.new(mr.outputs[0], bg.inputs[1])
    return s


def _mat(name):
    m = bpy.data.materials.new(name)
    if m.node_tree is None: m.use_nodes = True
    t = m.node_tree; t.nodes.clear(); return m, t, t.nodes.new("ShaderNodeOutputMaterial")


def toon(name, lit, shade, deep=None, split=0.35, deep_at=0.08, soft=0.01, wobble=0.0, wobble_scale=6.0, texture=None):
    """Light cut into painted steps. shade and deep are chosen colours, never 'lit but darker'.
    wobble makes the shadow edge waver like a brush. texture: optional image multiplied over the steps."""
    m, t, out = _mat(name); n, l = t.nodes, t.links
    d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1)
    s2r = n.new("ShaderNodeShaderToRGB"); bw = n.new("ShaderNodeRGBToBW"); ramp = n.new("ShaderNodeValToRGB")
    l.new(d.outputs[0], s2r.inputs[0]); l.new(s2r.outputs[0], bw.inputs[0]); v = bw.outputs[0]
    if wobble:
        z = n.new("ShaderNodeTexNoise"); z.inputs["Scale"].default_value = wobble_scale
        c = n.new("ShaderNodeTexCoord"); l.new(c.outputs["Object"], z.inputs["Vector"])
        a = n.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = wobble; a.inputs[2].default_value = -wobble / 2
        b = n.new("ShaderNodeMath"); b.operation = "ADD"
        l.new(z.outputs[0], a.inputs[0]); l.new(v, b.inputs[0]); l.new(a.outputs[0], b.inputs[1]); v = b.outputs[0]
    l.new(v, ramp.inputs[0]); e = ramp.color_ramp.elements
    steps = [(0.0, deep or shade)] + ([(deep_at, deep), (deep_at + soft, shade)] if deep else []) + [(split, shade), (split + soft, lit)]
    while len(e) < len(steps): e.new(0.5)
    for el, (pos, col) in zip(e, steps): el.position = pos
    for el, (pos, col) in zip(sorted(e, key=lambda x: x.position), steps): el.color = rgba(col)
    em = n.new("ShaderNodeEmission"); col = ramp.outputs[0]
    if texture:
        im = n.new("ShaderNodeTexImage"); im.image = texture if not isinstance(texture, str) else bpy.data.images.load(texture)
        mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1
        l.new(col, mx.inputs[6]); l.new(im.outputs[0], mx.inputs[7]); col = mx.outputs[2]
    l.new(col, em.inputs[0]); l.new(em.outputs[0], out.inputs[0]); return m


def flat(name, color, strength=1.0):
    m, t, out = _mat(name); em = t.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = rgba(color); em.inputs[1].default_value = strength; t.links.new(em.outputs[0], out.inputs[0]); return m


def clay(name, color, rough=0.62, prints=0.12, lumps=0.25, coat=0.0):
    """Plasticine: broad thumb dents, fine fingerprint ridges, a little light under the skin. coat>0 for glossy eyes."""
    m, t, out = _mat(name); n, l = t.nodes, t.links
    b = n.new("ShaderNodeBsdfPrincipled"); b.inputs["Base Color"].default_value = rgba(color); b.inputs["Roughness"].default_value = rough
    b.inputs["Subsurface Weight"].default_value = 0.12; b.inputs["Subsurface Scale"].default_value = 0.05; b.inputs["Coat Weight"].default_value = coat
    c = n.new("ShaderNodeTexCoord"); big = n.new("ShaderNodeTexNoise"); big.inputs["Scale"].default_value = 3.5
    patch = n.new("ShaderNodeTexNoise"); patch.inputs["Scale"].default_value = 2.2
    w = n.new("ShaderNodeTexWave"); w.wave_type = "RINGS"; w.inputs["Scale"].default_value = 14; w.inputs["Distortion"].default_value = 9
    mask = n.new("ShaderNodeMath"); mask.operation = "MULTIPLY"
    b1 = n.new("ShaderNodeBump"); b1.inputs["Strength"].default_value = lumps; b1.inputs["Distance"].default_value = 0.1
    b2 = n.new("ShaderNodeBump"); b2.inputs["Strength"].default_value = prints; b2.inputs["Distance"].default_value = 0.01
    for x in (big, patch, w): l.new(c.outputs["Object"], x.inputs["Vector"])
    l.new(big.outputs[0], b1.inputs["Height"]); l.new(w.outputs[1], mask.inputs[0]); l.new(patch.outputs[0], mask.inputs[1])
    l.new(mask.outputs[0], b2.inputs["Height"]); l.new(b1.outputs[0], b2.inputs["Normal"]); l.new(b2.outputs[0], b.inputs["Normal"])
    l.new(b.outputs[0], out.inputs[0]); return m


def paint(obj, mat):
    obj.data.materials.clear(); obj.data.materials.append(mat); return obj


def outline(obj, width=0.02, color="#1A1420", vary=0.0, seed=0):
    """Ink contour as an inverted hull; it follows the figure and costs little in a game too. vary 0-1 breaks up the line weight."""
    key = "ink" + (color if isinstance(color, str) else str(color)); ink = bpy.data.materials.get(key) or flat(key, color)
    ink.use_backface_culling = True; ink.use_backface_culling_shadow = True
    if not obj.data.materials: raise ValueError("give the object a material before outlining it")
    obj.data.materials.append(ink); m = obj.modifiers.new("Ink", "SOLIDIFY")
    m.thickness = width; m.offset = 1; m.use_flip_normals = True; m.use_rim = False; m.material_offset = len(obj.data.materials) - 1
    if vary:
        g = obj.vertex_groups.new(name="Ink"); rng = np.random.default_rng(seed); ph = rng.uniform(0, 6.28, 3)
        for v in obj.data.vertices:
            k = 0.5 + 0.5 * math.sin(v.co.x * 3 + ph[0]) * math.sin(v.co.y * 3 + ph[1] + v.co.z * 2 + ph[2]); g.add([v.index], 1 - vary * k, "REPLACE")
        m.vertex_group = "Ink"
    return obj


def sun(rot=(50, 0, 35), strength=3.0, color="#FFFFFF", soft=0.5):
    d = bpy.data.lights.new("Sun", "SUN"); d.energy = strength; d.color = rgba(color)[:3]; d.angle = math.radians(soft)
    o = bpy.data.objects.new("Sun", d); o.rotation_euler = [math.radians(x) for x in rot]; bpy.context.scene.collection.objects.link(o); return o


def area(loc, target=(0, 0, 0), size=4.0, power=400.0, color="#FFFFFF"):
    from mathutils import Vector
    d = bpy.data.lights.new("Area", "AREA"); d.energy = power; d.size = size; d.color = rgba(color)[:3]
    o = bpy.data.objects.new("Area", d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o); return o


def camera(loc, target, lens=35, ortho=None):
    from mathutils import Vector
    d = bpy.data.cameras.new("Cam"); d.lens = lens
    if ortho: d.type = "ORTHO"; d.ortho_scale = ortho
    o = bpy.data.objects.new("Cam", d); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; return o


def render(path):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True); return path


# ---- finishing, on the saved picture (values are sRGB 0..1) ----
def read(path):
    import OpenImageIO as oiio
    b = oiio.ImageBuf(path)
    if not b.read() or b.has_error: raise OSError(f"cannot read {path}: {b.geterror()}")
    a = np.asarray(b.get_pixels(oiio.FLOAT)); return np.repeat(a[..., :1], 3, 2) if a.shape[2] < 3 else a[..., :3].copy()


def write(path, a):
    import OpenImageIO as oiio
    a = np.ascontiguousarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)); b = oiio.ImageBuf(a)
    if not b.write(path): raise OSError(b.geterror())


def blur(a, r):
    if r < 1: return a
    for ax in (0, 1):
        for _ in range(3):
            p = np.concatenate([np.repeat(a.take([0], ax), r + 1, ax), a, np.repeat(a.take([-1], ax), r, ax)], ax); c = np.cumsum(p, ax, dtype=np.float64)
            n = a.shape[ax]; a = (c.take(range(2 * r + 1, 2 * r + 1 + n), ax) - c.take(range(0, n), ax)) / (2 * r + 1)
    return a


def lum(a): return a @ np.array([0.2126, 0.7152, 0.0722])


def grain(a, k=0.04, size=2, seed=1):
    """Film grain: soft clumps, strongest in the mid tones, absent in pure black and white."""
    rng = np.random.default_rng(seed); h, w = a.shape[:2]
    n = rng.normal(size=(h // size + 1, w // size + 1)).repeat(size, 0).repeat(size, 1)[:h, :w] * 0.6 + rng.normal(size=(h, w)) * 0.4
    y = lum(a); return a + (n * k * (0.35 + 2.6 * y * (1 - y)))[..., None]


def halation(a, k=0.3, threshold=0.78, radius=None, tint=(1.0, 0.55, 0.35)):
    r = radius or max(2, a.shape[1] // 90); hot = a * np.clip((lum(a) - threshold) / (1 - threshold), 0, 1)[..., None]
    return 1 - (1 - a) * (1 - np.clip(blur(hot, r) * np.array(tint) * k, 0, 1))


def vignette(a, k=0.15):
    h, w = a.shape[:2]; y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; return a * (1 - k * np.clip((x * x + y * y) / 2, 0, 1) ** 1.4)[..., None]


def paper(a, k=0.06, seed=3):
    """Uncoated stock: fibres, plus ink that sits unevenly in solid areas."""
    rng = np.random.default_rng(seed); h, w = a.shape[:2]; f = rng.normal(size=(h, w)); g = blur(rng.normal(size=(h, w)), 1); g /= g.std()
    s = blur(rng.normal(size=(h, w)), max(8, w // 40)); s /= s.std(); return a * (1 + k * (0.55 * f + 0.4 * g + 0.12 * s))[..., None]


def misprint(a, px=1.5):
    """Printing plates that do not quite line up."""
    p = int(round(px)); b = a.copy(); b[..., 0] = np.roll(a[..., 0], p, 1); b[..., 2] = np.roll(a[..., 2], -p, 0); return b


def pixelate(a, size=4, colors=None, dither=0.5):
    """Area-average to a small canvas, snap to a fixed palette with ordered dithering, scale back by whole pixels."""
    h, w = (a.shape[0] // size) * size, (a.shape[1] // size) * size
    s = a[:h, :w].reshape(h // size, size, w // size, size, 3).mean((1, 3))
    if colors:
        P = np.array([[int(c.strip().lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)] for c in colors])
        B = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - 0.47
        t = np.tile(B, (s.shape[0] // 4 + 1, s.shape[1] // 4 + 1))[:s.shape[0], :s.shape[1], None]
        W = np.array([0.55, 0.77, 0.33]); q = s + t * dither * 0.22; s = P[(((q[:, :, None] - P) * W) ** 2).sum(-1).argmin(-1)]
    return s.repeat(size, 0).repeat(size, 1)


def glyphs(chars, w, h, font="/System/Library/Fonts/Supplemental/Courier New Bold.ttf"):
    """Each character as a w x h coverage map, drawn large and averaged down."""
    import blf, imbuf
    f, k, out = blf.load(font), 8, []
    if f < 0: f = blf.load("/System/Library/Fonts/Menlo.ttc")
    blf.size(f, int(h * k * 1.02)); blf.color(f, 1, 1, 1, 1)
    for c in chars:
        im = imbuf.new((w * k, h * k)); tw = blf.dimensions(f, c)[0] if c != " " else 0
        with blf.bind_imbuf(f, im):
            blf.position(f, (w * k - tw) / 2, h * k * 0.22, 0); blf.draw_buffer(f, c)
        with im.with_buffer() as b: g = np.asarray(b).reshape(h * k, w * k, 4)[::-1, :, 0].astype(np.float64)
        out.append((g / (255 if g.max() > 1.001 else 1)).reshape(h, k, w, k).mean((1, 3)))
    return np.array(out)


def ascii_art(a, cell=12, ink="#3CFF88", paper_="#030B06", hot="#E8FFF0", chars=" .:-=+*#%@", contrast=1.35, scan=0.18, glow=0.7):
    """Brightness picks the character and its colour. Characters are sorted by how much ink they really have."""
    cw, ch = max(4, int(round(cell * 0.6))), cell; G = glyphs(chars, cw, ch); G = G[np.argsort(G.mean((1, 2)))]
    H, W = a.shape[0] // ch, a.shape[1] // cw; y = lum(a[:H * ch, :W * cw]).reshape(H, ch, W, cw).mean((1, 3))
    lo, hi = np.percentile(y, 2), np.percentile(y, 99.5); y = np.clip((y - lo) / max(hi - lo, 1e-4), 0, 1); y = np.clip(0.5 + (y - 0.5) * contrast, 0, 1)
    k = np.clip((y * len(G)).astype(int), 0, len(G) - 1); m = G[k].transpose(0, 2, 1, 3).reshape(H * ch, W * cw)
    f = lambda c: np.array([int(c.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]); I, P, T = f(ink), f(paper_), f(hot)
    yy = y.repeat(ch, 0).repeat(cw, 1)[..., None]; col = np.where(yy < 0.7, I * (0.35 + 0.93 * yy), I + (T - I) * (yy - 0.7) / 0.3)
    o = P + (col - P) * m[..., None]; o = o + blur(o * m[..., None], max(1, cell // 5)) * glow
    o[::3] *= 1 - scan; return o


def finish(src, dst, **k):
    a = read(src)
    if k.get("halation"): a = halation(a, k["halation"], tint=[max(.05, c) for c in rgba(k["tint"])[:3]] if k.get("tint") else (1.0, 0.55, 0.35))
    if k.get("pixel"): a = pixelate(a, k["pixel"], k.get("colors"), k.get("dither", 0.5))
    if k.get("ascii"): a = ascii_art(a, k["ascii"], k.get("ink", "#3CFF88"), k.get("paper", "#030B06"))
    if k.get("misprint"): a = misprint(a, k["misprint"])
    if k.get("paper_grain"): a = paper(a, k["paper_grain"])
    if k.get("grain"): a = grain(a, k["grain"])
    if k.get("vignette"): a = vignette(a, k["vignette"])
    write(dst, a); return dst


if __name__ == "__main__" and "--" in sys.argv:
    import argparse
    p = argparse.ArgumentParser(); p.add_argument("cmd", choices=["finish"]); p.add_argument("src"); p.add_argument("dst")
    for f in ("halation", "grain", "vignette", "paper-grain", "misprint", "dither"): p.add_argument("--" + f, type=float)
    for f in ("pixel", "ascii"): p.add_argument("--" + f, type=int)
    for f in ("colors", "ink", "paper", "tint"): p.add_argument("--" + f)
    a = vars(p.parse_args(sys.argv[sys.argv.index("--") + 1:])); a.pop("cmd"); a = {k: v for k, v in a.items() if v is not None}
    if "colors" in a: a["colors"] = a["colors"].split(",")
    print("wrote", finish(a.pop("src"), a.pop("dst"), **a))
