# Bible, renders and approval

## The bible (`.studio/bible.md`, 120 lines at most)
Every agent reads this instead of the conversation, so it saves a lot of tokens. Contents:
1. **Game:** one-sentence promise, the loop (what the player does every 10 seconds, every minute, every session), goal, fail state or none, controls per platform.
2. **Perspective** and what each view is for.
3. **The style prompt, filled in.** Copy the master prompt and replace {game}, {setting}, {mood} and {camera}. Rewrite every sentence that does not fit this game, and add 5 to 10 concrete lines of its own: what the houses are made of, what people carry, what moves in the wind.
4. **Palette.** Make it for *this* game: 8 to 16 named hex colours with their jobs (ground, shadow, hero, danger, goal, light), following the style's colour behaviour. Never lift colours or subjects from the reference pictures; they only show technique.
5. **Cast and places:** a line or two each, with a signature shape for every character and a landmark for every place.
6. **Numbers:** line widths, hero height on screen, canvas or cell size, frame-hold rate, budgets.
7. **Must not:** the style's avoid list, plus this game's own.

## What to render (`Renders/`)
Render with the same shapes, shading steps, palette and finishing that the game will use. A picture the game cannot reproduce is a false promise.

| Folder | Pictures |
|---|---|
| `01-characters/` | Hero: front, side, back and three-quarter in one sheet; expressions; 4 to 6 key poses. Every other main character: three-quarter view plus one expression or pose. A line-up of the whole cast at the same scale. |
| `02-environments/` | Each main place as a wide view, one at a second time of day or weather, and one close view of props and materials. |
| `03-gameplay/` | At least 3 frames from the real game camera at the real screen shape of each platform, with the hero doing the main actions. For changing perspectives, both views and two in-between frames. |
| `04-interface/` | Title, in-game display, pause, main menu screens, result screen, app icon, on each screen shape. |
| `05-motion/` | Walk or main move as a strip of 8 frames, or a short clip. |
| `00-overview.jpg` | One labelled sheet of everything. |

Usually 18 to 35 pictures. Name files for what they show (`market-dusk.png`, not `render_final3.png`), because the names become labels.

## Working cheaply
1. Block out at a quarter of the size with few samples. Fix silhouette, composition and values first.
2. One sheet per folder with `imgtool sheet`, look once, fix in batches.
3. Only render full size (long side 2,048 to 2,560 px) when the small version has no open faults.
4. Share one kit file of models, materials and lights between scenes. When the hero changes, re-render only pictures that show the hero.
5. Keep earlier rounds as one small sheet in `Renders/_rounds/<n>/`, not as full pictures.

## Approval
When both critics pass (`studio.py gate DIR renders`), clean up, then `open DIR/Renders` and `open DIR/Renders/00-overview.jpg`. Tell the user in a few lines what is there, both critics' lowest scores, and anything you are unsure about. Ask: approve, or what should change?

- **Changes wanted:** update the bible first, then the pictures, then both critics again, then open the folder again.
- **Approved:** `studio.py approve DIR "their words"`. A maybe, or praise with a change request, is not an approval.

Until `studio.py ready DIR` says YES, `Game/` stays empty. Render scripts and shader tests belong in `Art/`.
