# 90s Japanese anime

Hand-inked, hand-painted cels over gouache backgrounds, shot on film. Recognisable by thin dark lines, light cut into two hard tones, painted shadow shapes on the ground, and small warm lights in a large cool world. The reference shows a winter night only because that was its scene; the style works just as well at a beach at noon.

## Master prompt
Create a cinematic {camera} game about {game}, set in {setting}, with the feeling of {mood}. It must look like a feature-quality Japanese animated film from the 1990s that the player happens to be steering.

**Line.** Ink every character and near object with a thin, confident contour in a very dark tint of the scene's own shadow hue, never pure black: 2 to 2.5 px on characters, 1.5 px on props, 1 px or none on far buildings. Taper lines at the ends of folds and hair locks. Inside a figure draw only what an animator would: eyelids, seams, quilting, laces, a few cloth folds at the joints. Add short, sparse ink strokes to describe ground: creases in snow, cracks in asphalt, ripples in sand.

**Paint.** Fill figures with flat cel paint in exactly two tones, lit and shade, plus a third accent only for hair shine, wet eyes or metal. The edge between tones is hard and designed, a drawn shape that explains the form, with no soft falloff. Choose each shade colour by hand: shift its hue toward the ambient light and keep it rich. Skin gets a small flat blush on cheeks, nose and knuckles.

**Backgrounds.** Paint them in opaque poster colour, softer and lineless with distance: dry-brush foliage, streaked timber, mountains built from three or four knife-edged tones, skies with brushed cloud banks. Characters stay crisper than anything behind them. Stack at least five depth planes (foreground object, play space, near buildings, far landscape, sky) and let them slide against each other as the camera moves.

**Light.** Pick one dominant key and one opposing accent: moon against lamplight, late sun against blue shade. Cast shadows are large, clean, coloured shapes that travel across ground and walls. Windows, signs and lamps glow with a tight core and a small warm halo that spills on nearby surfaces. Fine cross-hatching appears only in the deepest corners.

**Characters.** Natural proportions, 5.5 to 7 heads tall for adults, 3.5 to 4.5 for children. Medium-large eyes with one or two shaped highlights, a small nose, a simple mouth, hair in thick readable locks with one highlight band. Clothing is specific, worn and practical for {setting}: patches, straps, rolled cuffs, scuffed boots.

**Motion.** Animate figures on twos (12 drawings a second) with held poses, clear anticipation and overlapping hair and cloth, while camera and world move at 60 fps. Real weight in the walk, feet planted with foot IK, heads that look at things of interest, blinks, a breath before moving. The camera behaves like a 35 mm follow shot with gentle inertia.

**Atmosphere.** Weather and air suited to {setting}, drawn in layers: big soft foreground particles, small sharp mid ones, haze between planes. Surfaces react: footprints, puddle rings, bent grass, dust, visible breath if it is cold.

**Film.** Subtle grain, warm halation around bright lights, slightly lifted blacks, a trace of softness as if projected, light vignette. No digital sharpness.

Make every frame feel like a hand-drawn film brought to life in real time.

## Colour behaviour
- One hue family owns about 70% of the frame; one opposing accent stays under 10%.
- Mid-value world: few pure whites or blacks. Lines are the darkest thing on screen.
- Lit and shade tones differ in hue by 15 to 40 degrees as well as in brightness.
- Moderate saturation, as if mixed from real cel paint; only light sources are vivid.

## Recipe
- **Blender:** `look.toon` with `wobble` 0.05 to 0.12 on natural surfaces and 0 on figures, `look.outline` with `vary` 0.5, painted texture multiplied over the steps, `finish(halation=.3, grain=.04, vignette=.12)`. Edit face normals (or use a painted face-shadow map) so the shadow on a face is always a clean shape.
- **Game:** ramp shading from light and shadow map, inverted-hull lines on figures, depth-and-normal lines on scenery that fade out with distance. Hold the pose for figures at 12 per second but keep their position smooth, or they will stutter. Grain and halation are one full-screen pass.
- **2D:** layered painted backdrops with parallax; character frames drawn on twos.
- **In-game interface:** hand-lettered title, thin-ruled panels like a film's title card or a printed ticket from {setting}; small, few, and out of the way.

## Avoid
1. Smooth gradients or soft terminators on figures.
2. Pure black outlines, or one uniform width everywhere.
3. Lines on distant mountains, clouds and far buildings.
4. Shadows made by darkening the same colour with grey.
5. Glossy modern anime: bloom over everything, rainbow rim light, gradient hair, sparkling oversized eyes.
6. Visible polygon edges on round forms, primitive boxes standing in for houses.
7. Plastic or clay-like highlights on skin and cloth.
8. Copies of the same window, tree, crate or house in one view.
9. Noisy photographic textures, or perfectly clean surfaces with no wear.
10. Dirty, triangulated shadow shapes on faces.
11. Motion blur smears on figures, floaty or sliding feet, stiff arms, frozen faces.
12. Evenly lit scenes with no dominant light.
13. Heavy grain, scratches or fake tape effects that read as a filter.
14. Particles that all share one size, speed and direction.
15. Snow, power lines or Eastern European towns that {setting} did not ask for.
16. Hatching used as an overall texture.

## Critic checks
- Freeze any frame: could it pass as a still from a 1990s film? Name what gives it away.
- Count tones on the hero: two, plus at most one accent.
- At 25% size the hero's silhouette and action still read.
- The character is crisper than the background in every shot.
- No repeated asset is recognisable inside one view.
- Feet do not slide; hair and cloth follow through and settle.
