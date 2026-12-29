# Digital painting

Angular brushwork. A concept painter's picture where you can see decisions: three big masses first, then planes, then a few sharp accents. In the reference the cream shirt folds into triangles, the red planes behind repeat the slope of the shoulders, one sleeve dissolves into green shadow, dry strokes drag across everything at a slant, and only the face, the fingers and a few crystal edges are sharp.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, painted in bold, angular digital brushwork like a master concept artist's finished key painting.

**Masses.** Design each view from three broad value masses, dark, middle and light, before adding anything. They must read at thumbnail size. Let one of them dominate at around 60%. Repeat the hero's main slope in the background planes so figure and world belong together.

**Planes.** Break form into flat, angular facets of paint: a wedge for the temple, a slab for the cheek, triangles for folds. Change colour temperature where the plane turns, warm to the light and cool away from it, instead of blending. No outlines at all; edges exist only where two colours meet.

**Brush.** Leave visible strokes. Drag short, dry, bristly marks across the planes in one shared direction, about 50 to 70 degrees, and let a few cross the edges of shapes. Vary scale: huge strokes in sky and ground, medium on bodies, tiny only on face and hands. Show under-painting through gaps. Paint thicker in the light, thinner and flatter in shadow.

**Edges.** Control them like focus. Razor-sharp around eyes, fingers, tool tips and the goal. Broken on cloth and rock. Lost completely where a dark sleeve meets a dark wall. Every view needs at least one lost edge and one sharp accent.

**Light.** One decisive light, coloured strongly. Shadow families stay dark and unified, with little detail inside. Catch highlights on only a few edges and make them count. Let the far side of the space fall into shadow.

**Characters.** Small, angular heads on expressive bodies, gesture before detail. Faces are carved from five to nine planes with a clear expression. Costumes are big simple shapes with one rich accent.

**Environment.** Suggest more than you describe. A forest is a mass with three painted trunks; a city is a silhouette with a handful of lit planes. Reward closeness: where the player walks, strokes become specific leaves, tools and stones.

**Motion.** Hold strokes to the object so paint travels with it, and refresh the pattern in small steps, 8 to 12 times a second, only on moving things, as if repainted. Body motion is weighty and simplified. Dust, sparks and leaves are single brush dabs.

Make every frame look like a painting someone chose to stop at, never a photo with a filter.

## Colour behaviour
- Two dominant hues in opposition of warm and cool, one of them far larger. A third hue appears only in accents.
- Light and shadow never share a value: the brightest shadow is darker than the darkest light.
- Colour varies inside a plane by small shifts in hue, so no large area is one flat value.
- Highest saturation sits at the border between light and shadow.

## Recipe
- **Textures:** paint them by code with thousands of angled strokes sampled from a colour plan, with stroke size taken from an importance map. Bake light and colour temperature into vertex colour or texture.
- **Blender:** faceted or bevelled forms, `look.toon` with `deep` and `wobble` .2 to .35 for broken edges, painted texture multiplied on top; an optional light Kuwahara filter in the compositor to join noise into dabs; `finish(paper_grain=.03)`.
- **Game:** disturb the light-shadow edge and silhouettes with a stroke texture fixed to the object; vary stroke size by distance in steps with cross-fades; use loose stroke cards at the borders of trees, smoke and ground. Avoid a heavy full-screen paint filter: it is costly and it smears faces.
- **2D:** painted layers with rough stroke edges, separate light overlays, parallax.
- **Interface:** bare type over quiet painted areas, brush-cut shapes for buttons, canvas or paper margins.

## Avoid
1. A photo or 3D render with an oil-paint filter.
2. Outlines or ink lines.
3. Soft airbrushed blending, smooth gradients and glow.
4. Equal detail and equal sharpness everywhere.
5. Strokes in random directions with no shared rhythm.
6. Strokes that swim, slide or boil across still objects.
7. Muddy middle values with no clear light and shadow.
8. Black or grey shadows.
9. Highlights on every edge.
10. Realistic textures under paint, visible tiling.
11. Tiny detail in the shadows.
12. Glossy fantasy-portrait skin.
13. Round, inflated, toy-like shapes.
14. Every colour at full saturation.
15. Fake canvas texture strong enough to distract.
16. Hard polygon edges with clean flat shading, which reads as low poly.

## Critic checks
- Shrink to 80 px wide: three masses are clear and the hero is found at once.
- Point at the sharpest edge; it is on the face, hands or goal.
- Find the lost edge in each key view.
- At full size, strokes are visible on every large surface and share a direction.
- Orbit slowly: paint stays on the objects.
- Compare with low poly: brush, broken edges and colour shifts make it clearly paint.
