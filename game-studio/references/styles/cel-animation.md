# Cel animation

The golden age of theatrical cartoons: ink on clear sheets, bright opaque paint, and atmospheric painted sets behind. The reference has a pear-shaped figure with a nose that leads the way, warm brown contours, a cream shirt in two tones, one hard shadow under the chin, and a tunnel painted as soft concentric rings. It differs from 90s anime by its round appealing shapes, broad acting and comic timing.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, in the style of classic hand-inked, hand-painted theatrical cel animation.

**Shape first.** Build each character from two or three bold shapes: pear, bean, brick, egg, broom. Push contrast between them, such as a huge belly over tiny feet or a long neck on square shoulders, so that everyone can be recognised as a black silhouette. Every pose has one clear line of action. Bodies show attitude: a heavy tool makes shoulders droop, elbows sag and the belly push forward.

**Ink.** Draw a smooth, elastic contour that swells on the outside of curves and thins at the ends. Use 4 to 5 px around the figure, 2 to 3 px for inner features, 1 to 1.5 px on background objects. Colour the ink: a dark brown round skin, deep navy round blue cloth, dark green round leaves. The outline of the face is always the strongest line on screen.

**Paint.** Lay flat, opaque, slightly warm colour inside the line. Add one shade tone with a clean curved edge on the larger forms, one hard cast shadow under chin, hat or arms, and a soft-edged cheek tint if the character is friendly. Keep the pattern simple: a collar, two buttons, one patch.

**Faces.** Large white eyes with solid pupils that can touch, brows that float free and carry the emotion, a mouth with real shapes for each sound, a nose with volume. Expression is the first thing you see, readable from across the room.

**Backgrounds.** Paint them in gouache with a softer brush, thinner or absent lines and lower contrast than the figures: graded washes, dry-brushed bark and plank, rounded rocks, simplified distance. Compose them as stages, framed by dark shapes such as beams, branches or curtains, with a pool of light where the action happens and shapes that point to it.

**Light.** Broad theatrical pools with a clear edge. Mood shifts by repainting the background's colour key for each area or beat. Precious things sparkle with hand-drawn four-point stars.

**Motion.** Full animation: squash and stretch that keeps its volume, big anticipation, overshoot and settle, overlapping bellies, ears, coat tails and hats. Ones for fast action, twos for acting. Use drawn smear shapes and multiple limbs for a frame or two on the quickest moves. Walks have personality; no two characters share one. Idle characters scratch, yawn, glance at the player and get bored.

**Film.** A faint shadow, 1 to 2 px, where the figure's sheet sits above the background, very light grain, gentle warmth.

Make it feel like a restored print of a beloved cartoon where every drawing had an animator behind it.

## Colour behaviour
- Figures are lighter, warmer or more saturated than their set, so they always pop.
- Each location has a colour key of three to five related colours; each character has a fixed set of flat colours.
- Shade tones are the same paint mixed darker and slightly cooler, never grey.
- Pure white is saved for eyes, teeth, gloves and sparkles.

## Recipe
- **Blender:** round, subdivided forms, `look.toon` with a high split and no wobble on figures, `look.outline(vary=.7)` with a different ink colour per material, shape keys for squash and mouth shapes; `finish(grain=.02)`.
- **Game:** inverted-hull contour whose width comes from painted vertex weights; shape-key or bone squash driven by velocity and landing force; painted backdrops as large soft textures or curved cards.
- **2D:** vector or high-resolution frames with separate parts for eyes, brows and mouth; hold and smear frames by hand.
- **Sound:** match actions tightly to musical, physical effects: slides, boings, taps.
- **Interface:** title-card lettering, painted wooden or paper signs, buttons that squash when pressed.

## Avoid
1. Thin, even, mechanical outlines, or black ink on every colour.
2. Anime faces, tiny noses, glittering eyes.
3. Generic mobile-game mascots: identical proportions, blank smile, thumbs up.
4. Background lines as strong as the character's.
5. Gradients, rim lights and shiny highlights on figures.
6. More than two tones on small forms.
7. Realistic textures, photographic wood, normal-map bumps.
8. Stiff, evenly timed movement with no anticipation or settle.
9. Squash that changes the volume, or stretches for no reason.
10. Symmetrical "twinned" poses with both arms doing the same thing.
11. Characters who only move when the player presses something.
12. Reused walk cycles across the cast.
13. Heavy dust, scratches and flicker as a fake vintage filter.
14. Cluttered sets where the eye does not know where to go.
15. Flat vector shapes with no brush in the backgrounds.
16. Dated stereotypes from old cartoons in faces, voices or roles.

## Critic checks
- Fill every character black: each is still identifiable, as is what they are doing.
- The face reads before anything else in every close or medium shot.
- Background contrast is lower than the figure's, measured on crops.
- Step through a jump: anticipation, stretch, apex, squash, settle are all there.
- Name the personality of each walk without seeing the face.
- Five backgrounds side by side have five distinct colour keys.
