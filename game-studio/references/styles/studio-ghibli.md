# Studio Ghibli

Hand-painted, sunlit, lived-in worlds where nature is a character and nothing needs to hurry. The three references share immense skies, trees built from hundreds of painted leaf clusters, blue mountains fading in clean air, one small human presence, and ordinary objects drawn with love: a coffee van, a worn cabin, a small train by the sea.

Take the tradition, not the property: invent every character, creature, vehicle and place. No existing characters or look-alikes, no film titles, and keep the studio's name out of the game, its files that ship and its store text.

## Master prompt
Create a {camera} game about {game}, set in {setting}, with the feeling of {mood}, painted like a hand-drawn Japanese feature film about wonder in everyday life.

**Space.** Give the sky room, often half of a tall frame or more. Place a small figure, house or vehicle in a very large landscape, and lead to it with a path, a rail, a river or a sunlit edge. Frame views with blurred foreground flowers or grass. Every view needs a place where the eye can rest.

**Sky.** A deep, clean gradient, richest overhead and pale near the horizon. Cumulus clouds are painted with crisp, rounded tops, two or three tones, flat bases and wispy ends, and they drift slowly at several depths. Weather is an event that people and plants notice.

**Foliage.** Build trees as many overlapping clumps, each dabbed from clear leaf shapes in four steps: blue-green depth, mid green, fresh green, and yellow-green sunlit tips. Leave gaps for sky and branches. Grass grows in tufts with bright tips and dark roots, dotted with small flowers, spilling over stones, steps and roofs. No plain green carpets.

**Buildings and things.** Architecture is specific, hand-built and old: patched planks, mossy shingles, rust under bolts, leaning tools, laundry, stacked boxes, a chair left in the shade. Draw thin, soft, dark-tinted lines, 1 to 1.5 px, on near objects, with flat local colour, one clean shade and painted wear. Every object suggests who uses it.

**Light.** Clear natural light with a time of day you can feel. Sunlit planes are warm and high-key; shadows are luminous blue, teal or violet, full of reflected sky and never black. Dappled light falls through leaves in soft-edged patches that sway. Air turns distance bluer, lighter and simpler.

**Characters.** Simple, honest designs: rounded faces, clear eyes with small highlights, few lines, natural proportions, plain practical clothes in two or three flat colours with one shade tone. They are lineless in the far distance and gently outlined up close. People of every age belong here, and creatures are strange but dignified.

**Motion.** Wind is always present: waves cross the grass, leaves shimmer in clumps, clothes and hair lift and fill. Characters show effort and care: they brace, hop, brush off dust, tie a shoe, look back. Leave quiet pauses in which nothing happens but weather and light. Water moves in drawn shapes with bright broken edges.

**Interaction.** Reward attention over speed. Steam rises, cats follow, doors stick, food looks delicious. Small helpful acts change the place.

Make every frame feel like a warm memory of somewhere the player has never been.

## Colour behaviour
- Clear, fresh, fairly saturated colour from gouache, set by the hour and season in {setting}. It does not have to be summer blue and green.
- Greens always span yellow to blue; one green alone looks artificial.
- One or two small, bright, man-made colours sit in the natural palette as the focal point.
- Shadows are cooler than the light and keep their colour. Darkest values are deep teal, brown or indigo.

## Recipe
- **Trees:** leaf-cluster cards on a hidden rounded volume, with normals taken from that volume so light falls in large soft groups; four-step ramp plus per-clump colour shift. Make at least 6 cluster shapes and 5 trees per species.
- **Blender:** `look.toon` with painted textures and `wobble` .1, thin `look.outline` only near the camera, painted sky dome, hazy depth layers; `finish(grain=.015)`.
- **Game:** instanced grass and leaf cards, wind as one shared moving noise field so gusts travel through everything; shade distant trees as painted cards; colour by distance toward the sky colour. Fade lines out by about 25 m.
- **2D:** large painted backdrops, 5 to 8 layers, animated cloud and foliage layers.
- **Sound:** wind, insects, distant trains, cloth and footsteps by surface; simple piano or small ensemble with silence between.
- **Interface:** almost none; a picture-book page, a handwritten note, a painted icon. Soft humanist type.

## Avoid
1. Copies or near-copies of known characters, creatures or scenes.
2. Neon greens, one-tone foliage, blobs with a leaf texture.
3. Black shadows, high-contrast "cinematic" grading, orange-and-teal.
4. Heavy bloom, sun rays and sparkles everywhere.
5. Thick outlines, or lines on clouds, hills and far trees.
6. Big sparkling eyes, pointed chins, fashion poses.
7. Empty lawns, untouched walls, brand-new props.
8. Wind that moves every plant in the same rhythm.
9. Repeated trees, rocks or clouds in one view.
10. Photographic textures or noisy detail in distance.
11. Constant objectives, pop-ups, counters and urgent music.
12. Villains without reasons.
13. Clouds as grey fluff with no planes.
14. Watercolour bleeding and paper texture over everything; this is opaque gouache.
15. Hard, sharp dappled shadows with no sway.
16. Cute for its own sake; warmth comes from observation.

## Critic checks
- Mute the interface and stand still for 20 seconds: is it still lovely to watch?
- Count leaf tones in one tree: at least four, spanning warm to cool.
- Pick three props and say who owns them and when they last used them.
- Shadows, sampled with `imgtool palette`, are coloured and never near black.
- Far, middle and near differ in lightness, hue and detail.
- No character or creature could be mistaken for an existing one.
