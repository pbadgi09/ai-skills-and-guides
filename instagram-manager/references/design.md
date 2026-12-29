# Designing carousels

Import everything from `'../../kit'` (read `scripts/engine/kit.tsx` once: about 150 lines, with comments). A design exports `design = {carousel: {slides: [S1, S2, ...], Behind, Over}}`. `Behind` and `Over` are one canvas as wide as all slides together, so skies, lines and characters can run across the edges.

For finished examples, see the account's own `designs/` folder.

## Look
Each app gets one, saved in its entry: an idea in one sentence, 3 to 5 colours taken from its own screens, 1 or 2 fonts, and a list of nevers. Start from what the product *is*: a bakery game gets order tickets, a mood journal gets weather. If the look would suit any app, it is not finished. Avoid the usual filler: purple-blue gradients, floating blobs, glass cards, emoji as bullets, a row of three icons, a badge above every headline.

Keep one small mark of the account on the first slide, so the grid belongs together.

## Slides
- 1080 x 1350, usually 5 to 8. The limit is 20, but attention is not.
- **Slide 1 does one job: make people swipe.** At most about 8 words, as large as fits (`Fit`), with one strong picture. It must work at the "in the grid" size on the sheet.
- One thought per slide, under 25 words, first person, concrete.
- Each slide needs a reason to go on: an unfinished sentence, a picture that continues, a change of colour.
- Vary the composition: full picture, big words, one object, a detail enlarged. Two similar slides in a row are fine only as a deliberate pair.
- The last slide carries the one ask, with icon and exact store name if there is a store.

## Sizes that work on a phone
Body text 44 px or more, never under 34; small marks 28 or more, with `data-small`. Words stay 64 px from the edges, which also survives the grid's 3:4 crop. Large words need contrast of 3, others 4.5. Mark words that are meant to run off the edge with `data-bleed`.

## Pictures
- `Crop` shows part of a screenshot, `Phone` puts it in a plain phone, `Cutout` lifts a sprite, mascot or icon off a smooth background (`holes` for gaps between legs or arms, `trim` for a coloured fringe; small sources need `trim: 1`).
- Read positions off the full-size screenshot, not off a sheet.
- Do not enlarge a picture more than about 1.5 times. Pixel art may go further with `pixelated`.
- Mark concept art as concept art. Never show two states that the app cannot show together.
- Use real apostrophes (’) and quotes in big lettering.

## Faults seen before
Blue fading to orange turns grey: put a dusk colour between. White on bright orange is too faint. Random dots behind headlines look like dirt. A screenshot with its own background needs the slide's colour to match at the seam. A decorative line must not cross words.

Letters that belong to a drawing, such as a postmark or a sign, go inside an element with `data-decor`; they are then not measured as text to read. Never hide real text that way.

## Learned from critics
- **Change what a slide is, not only its words.** "Headline, strip in the middle, line below" three times is one slide shown three times. Make one thing giant, cut the interface apart, let a character sit on a button.
- **The mascot carries the story.** If it disappears for the key moment, that slide could belong to any app.
- **Before and after needs the same place twice.** Same building, same landmarks, one difference. If people cannot match the pictures in a second, there is no before and after.
- **Two posts in one week must not share text, order and ending.** Give each its own question.
- **An app name that is an ordinary word** needs its icon next to it, or it reads as part of the sentence.
- **Claim only what the person or the app really does.** If the user picks the frame, the app does not "find" it.
- Cut interface parts along their own outline, never in a band with their background.
