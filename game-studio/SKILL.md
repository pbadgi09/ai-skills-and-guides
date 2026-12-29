---
name: game-studio
description: Makes a complete, polished game for iPhone, iPad, Mac or the web from a short idea. The user describes the game, picks a platform and picks one of 11 art styles (90s Japanese anime, pixel art, sci-fi fantasy, cel animation, retro sci-fi, comic anime, digital painting, claymation, Studio Ghibli, low poly, ASCII art); the skill then renders characters, places and screens for approval, builds the game, has two harsh critics and a play agent push it to 9/10 and 9.5/10, and cleans up. Use it whenever the user wants to make, design, prototype, restyle or continue a video game, asks for game concept art or a game's art direction, or names one of these styles for something playable, even if they do not mention the skill.
argument-hint: "[what the game does] [platform] [style]"
---

# Game Studio

The user gives three things: **what the game does, the platform, the style.** You do everything else and bring back only work that has passed review. They look twice: at the renders, and at the finished game.

`SKILL` below means this skill's folder. Scripts need only what a Mac with Xcode and Blender already has.

## The order, and why it is fixed
1. **Ask**, in two short rounds at most
2. **Bible:** one page that every agent reads
3. **Renders:** both critics at 9 or more, then the user approves
4. **Build:** no game code before that approval, because changing a picture is cheap and changing a game is not
5. **Play and review:** play agent at 9.5, both critics at 9 or more
6. **Hand over** and clean up

If the folder already has `.studio/state.json`, run `python3 SKILL/scripts/studio.py show DIR`, read the bible, and continue from the saved stage.

## 1. Ask
Never ask for something already said, in the arguments or in the chat.

**Round one** (skip what you know). If `SKILL/assets/style-board.jpg` exists, open it so the user can see the styles. Then ask in one message:

> What should the player do in the game? Which platforms: iPhone, iPad, Mac, web? And which style?
> 1 90s Japanese anime · 2 Pixel art · 3 Sci-fi fantasy · 4 Cel animation · 5 Retro sci-fi · 6 Comic anime · 7 Digital painting · 8 Claymation · 9 Studio Ghibli · 10 Low poly · 11 ASCII art

If you opened a board, mention that it shows technique only: setting, subject and colours will come from their game.

**Round two.** Read `references/platforms.md` and check what is installed, then use one AskUserQuestion with only what is still open:
- **Perspective**, unless they described it. Exactly these four: *2D* · *3D* · *3D game that keeps changing between 3D and 2D views* · *2D game that keeps changing between 2D and 3D views*. Say in each description what it would mean for their game.
- **Minimum version** for each chosen platform, recommended first.
- **Tools**, recommended first with the reason in a few words, then the real alternatives (Blender, Unreal Engine, Three.js, native Apple). Leave out what cannot work, such as Unreal for the web.
- One more question only if the answer would change the whole game.

Decide everything else yourself (name, controls, length, sound, difficulty) and list it in a few lines, so the user can object.

**Always ask before installing or downloading anything, anywhere,** including small libraries, fonts and simulator runtimes. One combined question: what, size, where, and what happens without it. If the answer is no, use what is there.

If the user names a style that is not listed, write a new file in the same format as the others in the project's `.studio/`, and use it the same way.

## 2. Bible
Create the project in a new folder named after the game, inside the current folder:
```bash
python3 SKILL/scripts/studio.py init DIR --name "..." --style 90s-anime --perspective 3d --platforms iphone,web --min "iOS 26; Safari 26" --tools "..." --idea "..."
```
Read **only the chosen** `references/styles/<style>.md`, plus `references/perspectives.md` if the view changes, and `references/renders.md`. Write `.studio/bible.md`. The master prompt is a starting point: fill its blanks and rewrite it until it could describe only this game.

- **Style sets how things are drawn; the game sets what is drawn.** A 90s anime game about surfing has no snow in it.
- **The palette is made for this game.** Colours in the reference pictures are examples.
- Line widths in style files are for a 1080-pixel-high picture; scale them with height.

Styles: `90s-anime`, `pixel-art`, `sci-fi-fantasy`, `cel-animation`, `retro-sci-fi`, `comic-anime`, `digital-painting`, `claymation`, `studio-ghibli`, `low-poly`, `ascii-art`. Reference pictures are not included in this public version; each style file describes its style in words. If the user adds their own to `assets/refs/`, name them after the style. Treat them as other artists' work, kept for private comparison: do not copy them into a game, a repository or anything shared.

## 3. Renders
Follow `references/renders.md` for the list, folders and cheap way of working. `scripts/look.py` holds tested Blender materials, ink lines, light and finishing (toon steps, clay, grain, print, pixel, ASCII). It is plumbing: a scene made of its materials on primitive shapes will and should fail review.

Then the loop, from `references/critics.md`:
1. Machine checks, then your own hard look at a contact sheet.
2. Both critics, in parallel, in the background.
3. Fix everything they found in one batch. Clean up. Repeat until `studio.py gate DIR renders` says PASS.

There is no maximum number of rounds. When a score stops rising, change the method (see critics.md).

Now open the `Renders` folder and the overview for the user and **stop for their answer.** Changes go through the critics again. Record approval with `studio.py approve DIR "their words"`.

## 4. Build
Start only when `studio.py ready DIR` says YES. Commit locally at each step.
1. **Core rules** without graphics, with tests and bots. Find the fun in grey boxes first: it is the cheapest place to be wrong.
2. **One slice at final quality:** one place, the hero, the main action, sound, interface. Take screenshots from the same cameras as the approved renders and put them side by side. Do not go on until they match.
3. **All content** at the slice's quality.
4. **Whole product:** title, menus, settings, saves, pause and resume, sound and music, haptics, controller, accessibility (Reduce Motion, readable text, nothing told by colour alone), icon, first-minute teaching without walls of text.
5. **Speed** on the oldest supported device class, as in platforms.md.

If the game cannot reach an approved picture, say so and show the difference. Do not quietly change the target.

## 5. Play and review
1. `references/playtest.md`: bots by the hundred, then the play agent on the real build. Fix, play again, until `gate DIR play` passes at an honest 9.5.
2. `references/critics.md` with the `build` categories: both critics judge look, code, tests, feel, everything, until `gate DIR build` passes.
3. Both gates must be green for the same files. After late fixes, a short check of the change is enough.

The user sees no build before this. Give one line of progress per round: round, lowest scores, what comes next.

## 6. Hand over
Run the final cleanup, open the game, and tell the user briefly: how to play and where it is, both critics' lowest scores and the play score, bot runs and real plays as separate numbers, what was not tested (real phone speed, for example), and how much storage was freed. Publishing, pushing code or installing on their own devices happens only when they ask.

## After every cycle
`references/housekeeping.md`: clean caches, temporary files, unused assets and dead code of **this project**, save the stage, and keep token use low. Quality is not negotiable here, so savings come from sheets, measurements, small drafts and sending only differences.

## Commands
```bash
python3 SKILL/scripts/studio.py show|set|score|gate|approve|ready|unused|clean DIR ...
swift SKILL/scripts/imgtool.swift sheet|crop|palette|match|pixelgrid|diff ...
swift SKILL/scripts/webrun.swift URL --size 1280x720 --ready "..." --js "..." --shot out.png
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P scene.py
```
