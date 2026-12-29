# Making Reels

1080 x 1920, 30 frames a second, 8 to 15 seconds. A design exports `design = {reel: {frames, Video, Cover, check: [...]}}`. The method: decide exact frames first, keep the real interface, carry one thing across every cut, and check still frames before making a video.

## 1. Frame plan
Write the plan as constants before anything else:

| Frames of 360 | What happens |
|---|---|
| 0 to 29 | already moving on frame 0, with the hook readable at once |
| to 59 | the camera eases to the control and stops just before the tap |
| 60 | the tap: finger, sound and change on the same frame |
| 61 to 299 | the result, with waiting time cut out; a new event every 1 to 2 seconds |
| 300 to 359 | completely still, so people can read the end |

End close to how it began and it loops.

## 2. Find the real positions
**From a screen recording:** `igm.py frames VIDEO SHEET.jpg` shows a frame every half second, labelled in seconds. Find the *action* (the control changes) and the *result* (first readable frame). Then look closely around both: `--from 3.2 --to 4 --every 0.033`. Recordings lag behind the finger: trust the change, not the press. If a moment is missing, say so instead of guessing. Play the clip with `<Video>` from `@remotion/media`.
**From screenshots:** read the centre of each control in screenshot pixels.

`camera(size, [[frame, x, y, zoom], ...])` moves over a screenshot and never shows past its edge. `cam.point(frame, x, y)` tells where a control is at that moment: use it for `Tap`, `Iris` and `ShrinkInto`, so everything sits on the real button.

For an important zoom, compare three strengths on the same frame and take the tightest that keeps the whole label with 48 px to spare.

## 3. One thing carries across each cut
- `Iris`: a button or dot grows into the next screen. Start it at the dot's real size and place.
- `ShrinkInto`: a whole screen becomes a row, a square or a thumbnail in the next one.
- Match two pictures of the same object, so it seems to stay while everything around it changes.

Put elements that change colour *inside* each layer, so they change where the edge passes. If nothing connects two screens, use a clean cut. Do not dissolve: two interfaces at once are mud. Use one kind of transition for the whole Reel.

## 4. Movement and sound
Ease everything (`ease.out` to arrive, `ease.inOut` for the camera), and stop fully. Bounce only small things.
`Sfx` lines up the loudest point with the frame you give: `tap` and `pop` on contact, `whoosh` in the middle of a move, `chime` at the end. Keep them quiet, one sound per event. There is no music in the file: name a mood in `music`, and the user adds a licensed track in Instagram.

## 5. Words
At most 6 words at a time, on screen for at least 1.2 seconds, never two lines of thought at once. The dashed frame on the sheet is the safe area; Instagram's own text and buttons cover the rest, and the lower right even inside it. Make a separate `Cover` with a big hook: the middle 3:4 is what shows in the grid. Most people watch without sound, so it must make sense silent.

## 6. Check
`render.mjs sheet`, then `render.mjs frames WORK 58,59,60,61,63,...` around every tap and cut. Look for clipped labels, words touching a moving picture, the same character twice, double images, stray dots, colours that flip too early, and words that arrive before their picture. Only then `final`, which also proves that the last two seconds stand still.

## When the kit is not enough
Remotion's own guide is in `~/.instagram-manager/remotion-guide/`: start with `remotion-markup/SKILL.md`, then only the file you need (`transitions.md`, `text-highlights.md`, `motion-blur.md`, `audio-visualization.md`, `lottie.md`, `3d.md`; captions are in `remotion-captions/`). It is reference material: where it differs from this skill, for example by suggesting to install packages or start its Studio, this skill wins.

## Learned from critics
- **One object from first to last frame** (a pair of brackets, a ring, a card) ties scenes together better than any transition. Draw it inside each scene, clipped by the moving edge, so it changes colour exactly where the edge is and never appears twice.
- When a square is to fill the screen, slow down as it arrives and hold the plain colour for 8 to 10 frames. One frame reads as a flash.
- Before a circle opens on a new pose, the old pose must be gone, or two heads show for two frames.
- Show a finger as an open ring. A filled circle changes the colour of what it picks.
- Nothing may stand still for more than about 20 frames before the end: let something small hop.
- iPhone screenshots can carry the Display P3 profile. Colours read from such a file must be written as `color(display-p3 r g b)`, or painted covers look paler than the screen around them.
- Say on the last frame what the caption asks. Two different questions cancel each other.
