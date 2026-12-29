# Sci-fi fantasy

Neon reflections in a midnight world, where machines and magic are the same thing. The reference is built from flat, angular planes in near-dark blue; a single cyan line crosses the eye, a pink beam cuts the frame, and the distant towers are only rows of tiny lights. Darkness does most of the work. Light is rare, thin and always has a source.

## Master prompt
Create a cinematic {camera} game about {game}, set in {setting}, with the feeling of {mood}, in a neon science-fantasy style where ancient power runs through engineered things.

**Shape.** Design with long tapers, chiselled planes and confident diagonals. Break faces, cloth and rock into clear angular facets with crisp edges, more carved than modelled. Architecture climbs: spires, ribs, buttresses, rails and gantries that vanish upward into dark. Mix the two worlds in every design: a rune cut by a machine tool, a crystal seated in a bolted clamp, a robe with a pressure seal.

**Darkness.** Let two thirds or more of the frame sit in deep, coloured night. Separate dark planes by small steps in value and temperature so silhouettes stack clearly: near-black foreground, deep mid, hazier and slightly lighter distance. Black is never empty; a rim, a seam or a row of lights hints at what is there.

**Light.** Choose two opposing glow colours for {setting}, one for the world's power and one for threat, tools or travel. Each glow comes from a visible thing: a crystal, a blade, a rail, a visor, a glyph. Keep the core almost white, the colour in a thin band around it, and the halo tight, about 1 to 2% of frame height. Glows light what is near them: a cyan edge on the knuckles, a pink streak down a handle, colour sliding across a cheek as something passes.

**Surface.** Contrast three finishes: matte stone and cloth that swallow light, satin alloy with one clean highlight, and wet or polished floors that hold long, broken, vertical reflections. Crystals are opaque at the core with bright, slightly softened edges and four-pointed glints that fire one at a time.

**Characters.** Lean, readable silhouettes with one signature light: a visor line, a collar, a tool. Skin and clothes take the colour of the scene, built from violet, blue and rose planes instead of natural flesh tones. Hands and faces stay the clearest shapes on screen.

**Environment.** Show scale with tiny repeated lights: dashed windows, beacons, slow traffic, drifting motes. Stage distance in three to five silhouette layers with thin mist between them. Give each region its own power source, material and light rhythm.

**Motion.** Smooth and precise, with weight. Energy travels along seams before a machine acts; magic gathers in, holds a beat, then releases. Trails are thin and fade fast. Cloaks, cables and dust answer every burst. The camera glides, with slow parallax through the layers.

**Finish.** Fine grain in the darks to stop banding, restrained glow, a very light vignette.

Make every frame feel like key art for a world the player wants to enter.

## Colour behaviour
- One dark hue family for the world, two glow hues at most, a pale neutral for highlights.
- Glows together cover less than 8% of the frame. When everything glows, nothing does.
- Give important things the brightest and thinnest light. Friend, foe and goal have fixed colours, backed by shape for colour-blind players.
- Reflections are darker and less saturated than their source.

## Recipe
- **Blender:** flat-shaded planes with `look.toon` (three tones) or a matte principled material, emissive strips from `look.flat(strength=4 to 12)`, a ray-traced floor of roughness 0.15 to 0.3, `finish(halation=.35, grain=.03)` with a neutral or matching `tint`.
- **Game:** HDR emissive feeding a threshold bloom of small radius; small real or baked lights beside the main glows so they light their surroundings; reflections from a mirrored low-detail pass or screen space, broken by a noise normal.
- **Performance:** windows and motes are one instanced batch or a shader, never separate objects.
- **2D:** silhouette layers with emissive sprites on their own additive layer.
- **Interface:** thin luminous line work, one accent colour, geometric type with wide spacing; panels are dark glass with a single lit edge.

## Avoid
1. Glow on everything, bloom that washes out hands, faces or edges.
2. Purple and teal fog filling the whole scene.
3. Glows with no source, or that light nothing around them.
4. Rainbow neon, or a new glow colour in every room.
5. Crushed black areas where the player cannot see the way.
6. Generic space corridors, hexagon panels and random greebles.
7. Generic fantasy props with a neon strip attached.
8. Lens flares, chromatic aberration and glitch effects as decoration.
9. Mirror-clean floors that double the clutter.
10. See-through crystals that turn to grey mush.
11. Natural daylight skin tones pasted into a neon scene.
12. Thick outlines, sketchy lines, cartoon proportions.
13. Unreadable holographic text and spinning interface rings.
14. Smooth plastic surfaces with soft highlights everywhere.
15. Trails and particles that hide enemies or the path.
16. Banding in dark gradients.

## Critic checks
- Turn the picture to grey: do the layers and the hero still separate?
- Point at each glow and name its source and what it lights.
- `imgtool palette`: a dark median, at most two vivid hues.
- Fingers and tool stay distinct at the brightest moment.
- The way forward is readable in the darkest area on a phone in daylight.
- Each region is recognisable from a small thumbnail.
