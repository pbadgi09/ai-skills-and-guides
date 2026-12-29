# Comic anime

Ink and motion. A printed action page that never sits still. The reference drives everything along one diagonal: a jutting chin, a dropped shoulder, a rear leg pulled into a long taper, a sleeve torn into triangles, bright wedges streaming off the back, dark rays bursting behind. Ink weight tells you where the force is.

## Master prompt
Create a dynamic {camera} game about {game}, set in {setting}, with the feeling of {mood}, as a living action comic in the tradition of high-energy manga and anime key drawings.

**Diagonal.** Compose every pose and view around one strong slanted line of force. Tilt horizons in action, keep them level in calm. Lead the eye along limbs, weapons, speed lines and cast shadows to the point of impact or the goal.

**Ink.** Draw with a loaded brush pen: 7 to 9 px under the jaw, beneath the leading arm and on the shadow side, whipping down to under 1 px around the eye, on cheek marks and at the tips of cloth. Let lines break where light hits. Fill the deepest shadows as solid black shapes with sharp, designed edges. Add short parallel strokes for cheekbones, knuckles, bruises and strain.

**Hatching.** Model shadow with parallel hatching that follows the form, crossed only in the darkest third. Spacing is even and deliberate, 5 to 8 px apart, with tapered ends. One small patch of halftone dots may sit on a sleeve, a wall or the sky as printed texture.

**Colour.** Flat, graphic and unrealistic. Pick a dark ink hue, a saturated shadow hue, a hot light hue and one electric accent. Skin, sky and ground may all take the scene's colours. Switch to a near two-colour frame at the moment of impact.

**Shape.** Angular and tapering: wedge jaws, sharp elbows, hair like blades, cloth in crisp triangular folds. Thin ankles and big hands. Hold a clear contrast between curved tension and straight thrust.

**Characters.** 6.5 to 8 heads tall, with expressive, narrow eyes, teeth, sweat and scars. Each has a signature silhouette and a signature trail shape or colour.

**Environment.** Simplify to bold planes that support the action: jagged framing at the edges, perspective lines that aim at the focus, debris in clean chunks. Detail sits at the edges of the play space and drops away behind fighters or runners.

**Motion.** Snap between strong key poses. Two to four frames of anticipation, one smear or stretched frame, then a held impact of 60 to 120 ms with a flash, inverted colours or a burst of radial lines. Speed lines appear only at real speed and stream opposite to the movement. Follow with drag on hair and cloth, dust and a slow recover. The camera kicks once, along the blow, then settles.

**Page.** Use the language of comics for big moments: a slanted inset panel for a reaction, a wipe shaped like a brush stroke, a frozen title drawing for a boss or new place. Always return control quickly.

Make every frame look like the best panel on the page.

## Colour behaviour
- Four main colours in a scene: ink, shadow, light, accent. Tints of these fill the rest.
- The accent marks speed, power and things to touch.
- Shadows are a saturated colour or solid ink, never a grey version of the light.
- Calm areas have fewer lines and larger flat fields, so action has room to be loud.

## Recipe
- **Blender:** `look.toon` with `deep` set to near-ink, strong `look.outline(vary=.9)` with heavier vertex weights under the jaw and on the shadow side, hatching from a tiling stroke texture mapped to the object and shown only below the split.
- **Game:** tone-dependent hatch texture with fixed on-screen spacing, chosen in steps so it does not swim; ink contour with per-vertex width; speed wedges as stretched meshes from the trailing side; radial lines as a masked screen pass; hit stop in the time scale, not in dropped frames.
- **2D:** drawn key poses with smear frames; wedges and rays as separate animated shapes.
- **Comfort:** flashes stay under three per second; offer reduced flashes and shake.
- **Interface:** slanted panels, brush lettering for titles, a very legible heavy italic for everything else. Sound words only if the user wants lettering in the art.

## Avoid
1. Even line weight, or outlines from an edge filter with noise in them.
2. Soft shading, airbrushed skin, gradients on figures.
3. Hatching that slides over surfaces or covers everything equally.
4. Halftone dots across the entire screen as a filter.
5. Speed lines in calm moments, or all the time.
6. Stiff upright poses with parallel limbs.
7. Long cutscenes or panels that take control away in a fight.
8. Western superhero muscles and capes by default.
9. Cute rounded forms and tiny hands.
10. Realistic light, material or cloth simulation wobble.
11. Rainbow palettes and evenly coloured scenes.
12. Smooth interpolated motion with no held poses.
13. Screen shake in random directions, constant shake, strobing.
14. Thick black lines on far scenery that compete with the hero.
15. Muddled overlap: arms, weapon and body merging into one dark mass.
16. Broken anatomy excused as style.

## Critic checks
- Trace the line of force in five random shots; it should be obvious in one second.
- Heaviest ink sits under the jaw and on the load-bearing side, lightest near the eye.
- Step through one attack or dash: anticipation, smear, hold, drag, settle.
- Hatching stays fixed to forms during a slow camera orbit.
- In the busiest fight, hero, enemy and danger separate at thumbnail size.
- A calm scene really looks calm next to an action scene.
