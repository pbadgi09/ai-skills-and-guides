# ASCII art

A live 3D world drawn entirely in characters on a glowing terminal. The reference maps brightness to a grid of bold monospace glyphs: the subject burns in dense, near-white `@`, the sky is dim `-` and `=`, a text sun hangs above, and a wireframe grid runs to the horizon, with scanlines and a dark vignette. The game must be readable and playable in glyphs, beyond looking clever in a still.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, rendered live as ASCII art on a phosphor CRT terminal.

**Grid.** Divide the whole screen into equal character cells, about 0.6 as wide as they are high, and draw exactly one glyph per cell. Use 100 to 160 columns in landscape and 56 to 80 in portrait, so that figures have detail and characters remain visible as characters. Nothing on screen breaks the grid: world, effects, menus and text all live in it.

**Glyph ramp.** Choose 10 to 14 characters from a bold monospace font and order them by the ink each one really covers, measured, not guessed. Empty space is a tone too. Give materials their own families of equal density: `= -` for ground and water, `# %` for walls, `@ &` for living things, `. : '` for air, `/ \ | _` for structure.

**Edges.** Detect strong depth and shape edges and replace the glyph with the stroke that follows the direction: `|`, `/`, `-`, `\`, `_`. Edges make a figure legible where brightness alone would be a blur.

**Brightness as staging.** Light the hidden 3D scene for the terminal: dark world, quiet mid-tone ground, and the brightest, densest glyphs only on the hero and on things that matter. Use three brightness levels of a single phosphor colour plus a hot near-white for the top tenth. Keep a halo of empty cells round the hero to separate it from the background.

**World.** Bold, simple shapes with strong patterns, since fine detail disappears: stripes, big windows, thick limbs, clear gaps between legs. Use a wireframe horizon grid for depth, a large sun, moon or tower as a landmark, and drifting glyph rain, stars or dust for air.

**Terminal.** Fine scanlines, a tight glow around bright glyphs, a slight dark vignette, a brief phosphor trail behind moving things. Optional: slight curvature. Start-up, loading and scene changes happen as text: lines typing out, cells scrambling and resolving.

**Motion.** Characters move smoothly in the hidden scene while glyphs change in clean steps. A cell keeps its glyph until its brightness clearly changes, so still areas are perfectly still. Large, simple, exaggerated poses. Impacts ripple outward through the cells as a wave of swapped characters.

**Interface.** Real terminal text: box-drawing frames, a blinking cursor, meters like `[#####-----]`, menus chosen with `>`. Text rows are at least twice the size of the world's cells on phones.

Make it feel as if a machine from 1983 were dreaming in three dimensions.

## Colour behaviour
- One phosphor hue for the whole game, picked for {mood}: green, amber, ice, red or violet. A second hue is allowed only for danger or the goal.
- Paper is almost black with a hint of the phosphor hue.
- 60 to 80% of cells are dim or empty. The hero holds the top brightness.
- Information never depends on colour alone: enemies, items and exits have their own glyphs.

## Recipe
- **Pass 1:** render the 3D scene small, about 8 x 16 samples per cell at most, with simple materials, brightness only, plus depth, normals and an object number for glyph families and edges.
- **Pass 2:** average each cell, apply contrast, pick the glyph with a small margin of hysteresis (about 4% of the range) against last frame's choice, override with an edge glyph where needed, and draw from a glyph atlas made at the exact cell size in screen pixels.
- **Pass 3:** glow, scanlines, trail, vignette.
- **Preview:** light the scene dark, then `look.finish(ascii=16, ink=..., paper=...)`.
- **Web:** do it in a shader. Thousands of HTML text elements are far too slow.
- **Aspect:** choose the cell height so that whole cells fill the screen; hide leftovers in the bezel.
- **Accessibility:** a larger-cell mode, a "clear view" toggle that shows a plain shaded picture underneath, calm mode without flicker or curvature. Interface text must also be available to VoiceOver as real text.

## Avoid
1. A flat ASCII texture laid over a normal 3D picture.
2. Glyphs of several sizes, rotated glyphs, or characters off the grid.
3. A bright sky or floor that drowns the hero in dense glyphs.
4. A ramp in the wrong order, so brighter areas look darker.
5. Flicker and crawling in still areas.
6. A proportional or thin font, or blurry, resampled glyphs.
7. Cells so small that they read as noise, or so big that figures are lost.
8. Rainbow colours, or full colour from the scene.
9. Smooth icons, photos, rounded buttons or normal fonts in the interface.
10. Heavy curvature, roll and static that hurt reading.
11. Falling green code as the only idea.
12. Emoji or wide characters that break the cell width.
13. Low-contrast scenes where ten glyphs become two.
14. Glow so wide that neighbouring cells merge.
15. Small, thin or fussy models that vanish in the grid.
16. Hidden dangers that look the same as scenery.

## Critic checks
- From a single still, a stranger can name the subject and the way forward.
- Stand still: `imgtool diff` between two frames shows change only where something moves.
- Zoom in: each cell holds one complete, sharp glyph.
- The hero is found within half a second in five random shots.
- Play one minute on the smallest device without the clear view.
- Cover the colours: enemies, items and exits still differ by glyph.
