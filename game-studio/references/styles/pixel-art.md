# Pixel art

Every pixel placed on purpose. The reference is a late-80s, early-90s adventure game: rich earth ramps, dithered rock, a characterful profile, a treasure that sparkles in crosses. The look comes from a small canvas, a small palette and disciplined clusters. A blur or mosaic filter over a normal picture is not pixel art.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, drawn as authentic pixel art by a master of the VGA adventure era.

**Canvas.** Draw everything on one low-resolution canvas between 180 and 270 pixels high and enlarge it by a whole number with nearest-neighbour. One pixel size rules the entire screen: hero, scenery, particles, text and interface. On wider screens show more world; do not stretch.

**Palette.** Use one master palette of 24 to 48 colours, made for {setting}. Arrange it in ramps of 4 to 6 steps whose hue shifts as they darken (lights lean warm, shadows lean cool, or the reverse at night). Neighbouring materials share colours so the picture holds together. Reserve two or three vivid colours for things the player must notice.

**Clusters.** Build form from connected clusters of same-coloured pixels, with no stray single pixels unless they are a glint. Curves step in even runs (3-2-1-1-2-3). Add hand anti-aliasing only on curves that need it and only with colours from the ramp. Contours are selective: dark where a figure meets a similar value, coloured or missing on the lit side.

**Texture.** Give each material its own pixel language: rock in broken diagonal stitches, wood in long uneven streaks, cloth in broad flat folds, foliage in overlapping leaf clusters, metal in hard light-dark bands. Dither with intent, in ordered or diagonal patterns, only where two large tones meet on rough surfaces, skies or fog.

**Characters.** 28 to 56 pixels tall with a silhouette you can name at a glance. Exaggerate what tells the story: nose, hat, hunched back, big hands. The face gets the most contrast on the sprite, with an eye of 2 to 4 pixels that can blink, dart and widen.

**Environment.** Compose scenes like stage sets: dark framing shapes at the edges, a lit clearing for the action, a clear path for the eye. Paint each screen or region by hand with landmarks; build from tiles only with enough variants, edge pieces and overlaid props that no grid shows.

**Light.** Light by swapping ramps, never by laying transparent gradients on top. Torches and windows create stepped rings two or three tones deep that flicker by whole steps. Glints are small four-pointed crosses that bloom for 3 or 4 frames.

**Motion.** Hand-timed frames: idle 4 to 6, walk 8, run 8, attack or jump with anticipation, a smear frame and a settle. Use sub-pixel animation (shifting colour inside the shape) for breathing and small sways. Movement and camera land on whole canvas pixels. Water, smoke, leaves and banners loop with offset timing.

**Interface.** A bitmap font on the same grid, framed panels drawn from the master palette, icons at 16 or 24 pixels.

Make it feel like a lost classic that hardware of the day could almost have run.

## Colour behaviour
- Everything on screen, effects included, comes from the master palette.
- The background uses the middle and dark parts of the ramps; the hero owns the widest value range.
- Large areas are quiet. Detail and contrast gather around the hero and the goal.

## Recipe
- **Canvas size:** take the screen's height in pixels, divide by whole numbers until the result is 180 to 270, and use that. An iPhone screen 1206 high at 6x gives 201.
- **Drawn sprites:** write them as indexed grids in code or draw small canvases, export at 1x, keep the source at 1x. Build an atlas with 1 px padding.
- **3D into pixels:** render at canvas size without anti-aliasing, snap the camera to the pixel grid, quantise light to ramp steps in the material, snap colours to the palette, add a 1-pixel contour from depth. `look.finish(pixel=N, colors=...)` previews this. Pixel over the result by hand for the hero.
- **Apple:** SpriteKit with `filteringMode = .nearest`, or a small Metal target scaled up. **Web:** canvas or WebGL at canvas size with `image-rendering: pixelated`.
- **Scrolling:** move the scaled canvas by the leftover fraction of a pixel, so the camera is smooth while the art stays on its grid.
- **Check:** `imgtool pixelgrid shot.png --size N` must report 100% flat blocks and no more colours than the palette.

## Avoid
1. Mixed pixel sizes: big-pixel hero on fine-pixel scenery, or smooth text on top.
2. A downscaled photo, render or painting passed off as pixel art.
3. Rotated, skewed or fractionally scaled sprites; redraw the frames instead.
4. Smooth gradients, transparent glows, soft shadows, bloom, blur.
5. Hundreds of almost identical colours.
6. Pillow shading: dark edges all round with a light middle.
7. Straight ramps that only change brightness, or shadows made with grey and black.
8. Orphan pixels, jagged runs, doubled corners, banding that hugs the outline.
9. Dithering on faces, small props or moving things, where it crawls.
10. Black outlines round everything, scenery included.
11. An obvious tile grid: repeated bricks, cloned bushes, mirrored rocks.
12. Shimmering or crawling when the camera moves.
13. Two-frame walks, sliding feet, movement that ignores the frame timing.
14. Every surface at the same detail level, so the hero sinks in.
15. Fake CRT curvature or heavy scanlines as decoration, unless the player turns them on.
16. Vector icons or system fonts in menus.

## Critic checks
- Grid and colour count pass by measurement in every shot.
- Zoom to one figure: do the clusters describe form, or just noise?
- Cover the hero's face: is the character still recognisable from the silhouette?
- Watch 10 seconds of scrolling: nothing crawls or jitters.
- No tile seam or repeat is visible in any region.
- Text is readable at arm's length on the smallest device.
