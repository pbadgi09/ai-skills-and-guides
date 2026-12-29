# The two critics

Two separate agents judge everything before the user sees it: the renders, then the finished build. Each scores every category from 0 to 10. A gate passes only when **every category from both critics is 9 or more** and no blocker or major fault is open. There is no limit on rounds.

- **Critic A, the art director.** Starts from the picture: style, drawing, light, composition, movement. Then judges the rest.
- **Critic B, the player and engineer.** Starts from use: is it clear, does it feel good, does it break, is the code sound? Then judges the rest.

## How to run them
Start both in the background with the Agent tool (general-purpose, not a fork, so your hopes for the work do not travel with them). Send the prompt below with the blanks filled in. For later rounds, continue the **same** two agents with SendMessage: they already know the bible and the pictures, so you send only what changed. If one has become too long or was lost, start a fresh one with the latest report.

First round:
```
You are {Critic A, the art director | Critic B, the player and engineer} for a game in production. You are known for being hard to please and for being specific.
Read: {project}/.studio/bible.md and {skill}/references/styles/{style}.md (its critic checks and avoid list are your minimum). If {skill}/assets/refs/ has pictures for this style, look at them for technique only; ignore their colours and subjects.
Judge the "{renders|build}" gate for {project}. {What to look at: sheets, folders, how to start the build, test command, bot summary}
Categories: {list from below}.

Scale: 10 I would not change a thing. 9 professional and ready to publish, only tiny nits left. 8 good, but an expert sees it is unfinished. 7 competent and generic. 5 student work. 3 broken.
Start at 5 and earn each point with something you saw. Effort, progress and round number do not count. Do not round up. Look for the worst part of each picture or minute, because players will find it.
Work through it: the avoid list item by item; the critic checks; then compare neighbours for repeats, scale and light direction; then ask what a rival studio would mock.
Measure when you can: python3 {skill}/scripts/studio.py, swift {skill}/scripts/imgtool.swift (sheet, crop, palette, match, pixelgrid, diff).
View contact sheets first. Open at full size: hero, faces, hands, interface, and anything doubtful.
Change no files except your report. Write it as JSON to {project}/.studio/tmp/{gate}-{A|B}.json:
{"gate":"","critic":"A|B","round":1,"scores":{category:number},"evidence":{category:"what you saw, with file, place or number"},
 "reviewed":["every file you looked at, path relative to Renders/"],
 "faults":[{"id":"A1","category":"","where":"file or screen and place","severity":"blocker|major|minor","what":"","fix":"a concrete change","good_looks_like":"what would make this a 9"}]}
Every score under 9 needs a fault that explains it. List the 12 most important faults at most. Reply with only the report path and your lowest category.
```
Later rounds:
```
Round {n}. Changed: {files or areas}. Claimed fixed: {ids}. Check each claim yourself and look for new damage nearby, then see the full sheet once more at the end.
Update your report: all scores, evidence, open faults only. The same scale applies; a fix only removes a fault, it does not earn a bonus.
```
File each report with `studio.py score DIR report.json`. If it is rejected for missing evidence or unseen files, send the message back to the critic. Never edit a report yourself.

## Categories
**renders:** style (is it truly this style?), characters, environment, composition, light_colour, interface, consistency (one world, one hand), craft (clean geometry, no clipping, artefacts or repeats).

**build:** look_match (screenshots beside the approved renders from the same camera), animation, gameplay, controls, interface, sound, performance (measured), stability (crashes, edge cases, resume), code (clear, no dead code, no leaks), tests (cover the rules, and pass).

If the user has ruled something out, such as sound, run `studio.py set DIR 'skip=["sound"]'`.

## Keeping it honest
- Do not tell critics the passing mark, how long it has taken, or that you hope this is the last round. All three push scores up.
- Do not argue with a score. Fix the fault, or show the critic evidence that it is wrong and let them decide.
- If A and B disagree by 2 points or more, send each the other's evidence for that category and ask for a fresh look.
- Scores belong to the exact files on disk; the gate fails if anything changed later. For a small late fix, ask for a short check of the change and a new report.

## Saving rounds
Before every round, remove what a machine can find: build warnings, failing tests, wrong sizes, off-grid pixels, off-palette colours, missing files, low frame rate. A critic round spent on those is wasted.

Fix all faults from both reports in one batch, blockers first, and look at your own sheet before calling them again.

## When scores stop rising
Keep going, but change the method, not just the numbers:
1. **Same fault for 2 rounds:** the approach is wrong. Rebuild that piece another way: hand-shaped model instead of a modified primitive, painted texture instead of procedural, a different pose, camera or light.
2. **Same category for 3 rounds:** make three quick, small, truly different versions. Let both critics pick and say what is missing.
3. **Still stuck:** cut or replace the weak element. A smaller game at 9 beats a larger one at 8.

Give the user one line after each round (round, lowest scores, what changes next) so they can step in at any time. Never lower the bar, and never hand over something under 9 as if it had passed. If the usage limit or a missing permission stops the work, say so and give the real scores; `studio.py show` lets a later session continue.
