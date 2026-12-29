# Low poly

Faceted geometry as a deliberate design language, like folded paper or cut stone. The reference is elegant: long tapered legs, an angular muzzle, a mane of sharp wedges, flat faces that catch the light one after another as the neck turns, a flat red sun, and grey mountains stacked in haze. Few triangles, each one chosen.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, in refined low-poly style where every facet is intentional.

**Silhouette.** Spend triangles on the outline first. Use long tapers, clear angles and exaggerated contrast between thick and thin. Characters and animals have lean, elegant profiles with a rhythm of long and short planes. If the outline is dull, more triangles inside will not save it.

**Facets.** Shade every face flat, with hard edges and no smoothing. Follow the anatomy and the grain: planes turn at the cheekbone, shoulder, knee and roof ridge. Keep facet size consistent across the screen; the hero may be about twice as fine as the scenery. Mix triangles with larger flat polygons, so it looks cut, not crumpled. Repeated features such as manes, leaves, tiles and feathers are rows of wedges that vary in size and angle.

**Colour.** Use solid colour per face or part. Crisp graphic patterns such as stripes, bands and panels are allowed as clean shapes with sharp borders. Add slight per-facet variation, within 3 to 5% in lightness, to keep large areas alive. No photographic or noisy textures.

**Light.** One strong directional light at 25 to 45 degrees, so neighbouring facets separate by a clear step, a soft coloured sky fill, long shadows with a slightly soft edge, and gentle occlusion where objects meet the ground. As things turn, light should flick from plane to plane.

**World.** Compose with a few large graphic shapes: a big flat sun or moon, one landmark, layers of angular mountains fading into coloured haze. Ground has broad, gently folded planes, accented with clusters of sharp grass, reeds, rocks or crystals that lean with the wind. Leave clear, open ground around the play path.

**Characters.** Readable from behind at small size. Heads are wedges and gems, not balls. Eyes are simple: a dark facet with one bright facet. Hands are mitts or blades with a clear thumb. Joints overlap or fold cleanly when they bend.

**Motion.** Fluid, 60 fps, with strong poses. Limbs swing in arcs, tails and ears drag, weight drops into each step. Facets stay rigid: motion comes from joints and small rotations, never from rubbery stretching. Petals, sparks and dust are single folded triangles or small shards that tumble and catch the light.

**Finish.** Clean anti-aliased edges, subtle colour grading, distance haze. Nothing else.

Make every frame look like a poster made of cut paper and light.

## Colour behaviour
- Four main colours: one hot accent, one pale ground, one neutral, one near-black. Shades come from light, not from more colours.
- The accent sits behind or beside the hero and on goals, and is rare elsewhere.
- Haze carries the mood: far shapes move toward the sky colour in even steps.
- Shadows are tinted with the ground colour, neither grey nor black.

## Recipe
- **Budgets (triangles):** hero 1,500 to 4,000, other characters 600 to 1,500, trees 80 to 300, rocks 20 to 80, buildings 200 to 900, mountains 100 to 400.
- **Blender:** model by hand from few-sided forms or decimate a designed form and then clean it; triangulate on purpose, choosing the diagonal; keep shading flat; store colour in vertex colours or a tiny palette texture. Light with `setup(ambient=.5)` and `look.sun(soft=1 to 3)`.
- **Game:** flat normals from split vertices or screen derivatives; one material and one palette texture for almost everything; instancing for grass, petals and rocks. Spend the saved time on shadows, animation and density.
- **2D view:** the same models with an orthographic camera, or layered polygon art with per-facet colours.
- **Interface:** angular cut-corner shapes, solid colours, one characterful serif or geometric face with sharp terminals.

## Avoid
1. Default spheres, cones, cubes and cylinders as finished objects.
2. Random triangle noise from automatic decimation.
3. Smooth shading, or a mix of smooth and flat on one object.
4. Tiny facets next to huge ones without a reason.
5. Generic "low-poly island" with lollipop trees and pastel gradients.
6. Noise, grunge, normal maps or photographic textures.
7. Flat, frontal light in which neighbouring facets look the same.
8. Outlines, unless the user asks for them.
9. Heavy bloom, depth-of-field blur, film grain.
10. Shiny plastic reflections.
11. Blocky, short-legged, characterless figures.
12. Gaps, overlaps or flicker at bending joints.
13. Identical trees and rocks at the same rotation and size.
14. Every colour of the rainbow in one scene.
15. Empty flat ground planes that end in a visible edge.
16. Low effort hidden behind the name: thin animation, bare interiors, no props.

## Critic checks
- Fill the hero solid black: still elegant and recognisable from the front, side and above.
- Rotate the hero in front of the light: facets change one by one, with no dead zones.
- Point at any triangle on the hero and say why it is there.
- Four or five hue groups at most, by `imgtool palette`.
- No primitive is recognisable in any view.
- Distance layers separate in even steps of haze.
