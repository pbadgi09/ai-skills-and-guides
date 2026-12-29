# Retro sci-fi

The space age as printed on old paperbacks, travel posters and magazine covers from the 1950s to the 1970s. The reference sets a squared-off worker against a huge pale disc, slightly off-centre so a rim shows behind the cheek, with stacked towers and pinprick lights below, a red lens, a worn round earpiece and faded print grain. The future is optimistic, mechanical and made of ink on paper.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, as if it were a series of space-age pulp covers and mission posters come to life.

**Composition.** Build each view on one giant simple shape: a sun, a moon, a planet's edge, a dome, a launch arc. Offset the hero slightly from it so a rim of light separates them. Use low horizons, long perspective lines, strong diagonals from cables and beams, and generous empty space. Every key view should work as a cover with the title removed.

**Shape.** Bold, geometric, slightly squared: broad shoulders, cylindrical limbs, blunt boots, clean planes on the face. Machines are domes, fins, spheres, tubes, ribbed hoses, portholes and tripods. Towers are stacked slabs with rows of tiny lit windows shrinking into the distance.

**Printing.** Limit each scene to four or five inks plus the paper. Shade with stipple, coarse airbrush spray, dry-brush and halftone instead of smooth gradients. Let the grain be strongest in the shadows and at the edges of large shapes. Shift one ink plate by a pixel or two so a sliver of paper or overlap shows along some edges. Large solids are slightly uneven, as if the ink dried on uncoated stock.

**Material.** Brushed steel as two or three hard streaks. Enamel paint, worn at corners. Canvas and rubber with fine stitched seams, tool loops and patches. Glass with one curved highlight. Everything has been repaired by someone: screws, tape, stencilled marks, dented panels.

**Characters.** Working people of the future: miners, pilots, radio operators, cooks. Lined faces, strong profiles, period hair. One piece of technology worn on the body, such as a red monocle, a round earpiece or a chest dial, and practical clothes in cream, rust or slate.

**Environment.** Mix the grand and the everyday: a colossal reactor with a thermos on the railing. Knobs, toggles, dials, reels, punched cards, neon tubes, paper charts. Alien ground in simple layered shapes with scattered stones that catch the light and drop deep, coloured shadows between them.

**Light.** One low, hard sun or spotlight. Long shadows in the darkest ink. Pinprick lights in the distance, a warm rim on the hero, and no glow spreading beyond the print except a stippled ring.

**Motion.** Mechanical and deliberate: needles tremble, reels turn, hatches grind and lock, dust falls slowly in low gravity. Characters move with weight and economy. Scene changes slide like printed cards or iris open.

Make every frame feel like a cover you would buy for the picture alone.

## Colour behaviour
- Dark cool base, one warm paper light, one hot signal colour used sparingly, two supporting tones.
- Nothing is brighter than the paper; whites are cream, blacks are a deep ink hue.
- Colours look slightly faded. Change the ink set per region, not the number of inks.
- The signal colour always means something: danger, power or the objective.

## Recipe
- **Blender:** `look.toon` with three tones, large emissive disc on its own layer, thin seams as geometry or texture, `finish(misprint=1.5, paper_grain=.06, grain=.03)`.
- **Game:** ramp shading where a stipple or blue-noise texture, fixed to the surface at a constant size on screen, breaks up the tone edges; one final pass for paper, plate shift and ink limit. Keep the paper still while the camera moves, and keep the stipple on the object, or it swims.
- **2D:** big layered shapes, spray textures as masks, parallax between planes.
- **Interface:** instrument panels, engraved labels, mid-century sans-serif capitals, dials that really turn, mission-patch icons.

## Avoid
1. Neon cyberpunk, holograms, synthwave grids and chrome sunsets.
2. Modern sleek white spaceships and glass touchscreens.
3. Smooth digital gradients and soft blurred shadows.
4. Bloom, lens flares, volumetric god rays.
5. More than five inks, or full-spectrum colour.
6. Pure white or pure black anywhere.
7. Plate shift so strong that faces and text double.
8. Grain that flickers every frame or sits like dirt on the screen.
9. Steampunk brass gears and goggles.
10. Clean, untouched machinery with no maker, label or wear.
11. A sun centred exactly behind the head like a halo.
12. Realistic skin, photographic metal.
13. Busy skies: too many stars, planets or nebulae.
14. Thick cartoon outlines round everything.
15. Sexist or colonial pulp clichés.
16. Random letters and numbers as decoration; labels should make sense.

## Critic checks
- Print test: count the inks in a scene with `imgtool palette`; five hue groups at most.
- Each key view has one dominant shape, visible at thumbnail size.
- The rim around the hero is visible, off-centre and unbroken at the cheek.
- Stipple stays attached to objects when the camera moves.
- Every dial, label and lamp has a reason that a crew member could explain.
- Put it beside a modern sci-fi game: is the period unmistakable?
