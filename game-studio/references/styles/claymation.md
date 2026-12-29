# Claymation

A tiny handmade set filmed one frame at a time. The reference has a big head on a short barrel body, glossy oversized eyes on matte clay, a mane rolled from coils, stripes pressed into the body, feet that sink into the grass, and clouds and treetops made from the same lumps. The joy is in believing you could pick everything up.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, as a stop-motion miniature built by hand from plasticine, wire, card, felt and wood on a tabletop stage.

**Proportion.** Chunky and tender: a big head (a third to nearly half of the height), a short barrel body, stubby limbs, thick ankles, round feet, mitten hands with three fingers. Ears, noses and tails are single confident lumps. Nothing thinner than a pencil unless it is visibly wire.

**Build.** Show how each thing was made. Limbs are pushed on with a slight seam and thumb smear. Hair and manes are rolled coils laid side by side. Spots and stripes are flat pieces pressed into the surface with a soft raised edge. Clouds, bushes and treetops are clusters of squashed balls. Flowers are petals pinched round a bead. Buildings combine cardboard, craft sticks and clay with wobbly edges.

**Surface.** Matte to satin clay with broad thumb dents, partial fingerprints, small nicks, tool marks and a few specks of another colour or lint. The larger the form, the subtler the marks. Eyes are glossy beads with one crisp highlight, the shiniest thing on the set, sitting in slightly raised lids. No two copies of a prop are identical.

**Scale.** Everything says "small". Use shallow depth of field with a wide, gentle blur, a camera close to the table, soft contact shadows, grass as cut felt or clay tufts, water as gel, resin or cling film, smoke as cotton wool. Behind the set hang a painted sky and layered card hills.

**Light.** One broad, warm studio light with soft-edged shadows, a cool fill from the backdrop side, a hint of colour bouncing from ground to belly, and light glowing slightly through thin ears and petals. Night scenes use tiny practical bulbs.

**Faces.** Emotion comes from big shapes: brows as clay sausages, swapped mouth pieces with clear outlines, eyelids that cover half the bead, pupils that dart. Faces change by replacement, in steps, not by smooth morphing.

**Motion.** Pose characters at 12 frames a second, holding each pose for two frames of 24, with no motion blur. Let the fingerprints and tiny dents shift slightly with every new pose, so the surface feels touched. Moves are a little uneven, with small overshoots and settles; squash is real clay squash that leaves the volume intact. Player position and camera stay smooth at 60 fps, so control feels instant.

**Effects.** Handmade only: clay droplets, wool smoke, paper sparks, cellophane fire, glitter stars on wire.

Make every frame look like a photograph of a set that took a month to build.

## Colour behaviour
- Saturated but slightly chalky pigments, as from a modelling-clay box: three or four strong colours plus a cream and a dark.
- Darks are coloured (fig, bottle green, chocolate), never black. Whites are cream.
- Colour is solid through the material; variety comes from marbling and smudges, not gradients.
- The hero contrasts with the ground in both value and hue.

## Recipe
- **Blender:** metaballs, remesh or sculpted lumps, never raw primitives; displace low-frequency lumps in geometry and use `look.clay` for prints; `coat=1` only on eyes; `look.area` as a large key light, `setup(ambient=.6, raytrace=True)`, f/2 to f/4 depth of field; `finish(grain=.015)`.
- **Boil:** prepare 3 or 4 versions of the bump map or offset the noise, and switch when the pose changes. Never while standing still for long: a held pose is really held.
- **Game:** physically based material with baked occlusion, a soft shadow map, a cheap wrap or light-through term, normal and roughness maps from Blender. Sample animation at 12 per second while the root moves every frame.
- **Low power:** blur only the far set and the nearest foreground.
- **2D:** render sprites from the clay models on twos with soft shadows on separate layers.
- **Interface:** pressed clay letters, card tags, buttons that dent when touched; a clean rounded font for small text.

## Avoid
1. Perfect spheres, straight edges, exact symmetry.
2. Shiny plastic or vinyl-toy skin.
3. Smooth 60 fps character interpolation, or motion blur.
4. Fingerprints stamped evenly over everything, or far too large.
5. Sharp, hard shadows from a distant sun.
6. Deep focus that makes the set look life-size.
7. Real-world textures: photographic grass, bark, brick.
8. Thin legs, fine fingers, individual strands of hair.
9. Soft morphing faces.
10. Boiling so strong that surfaces crawl.
11. Digital particles, additive glow and light beams.
12. Neon or fluorescent colours, pure black, pure white.
13. Identical copies of flowers, fence posts or trees.
14. Outlines of any kind.
15. Input lag caused by the 12-frame look.
16. Feet resting on top of the ground instead of pressing in.

## Critic checks
- Say how each prop was made by hand and from what. If you cannot, it fails.
- Squint: does it look 20 cm tall or life-size?
- Eyes have one clear highlight; bodies have no plastic shine.
- Step through a walk: poses hold, prints shift, no blur.
- Press a button on the controls: response within one screen frame.
- Compare any two similar props; differences are visible.
