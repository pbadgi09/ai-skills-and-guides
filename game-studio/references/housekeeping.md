# Saving tokens and storage

## Tokens
The bar is fixed and rounds are unlimited, so economy must come from how the work is done.
- **Read once.** Load only the chosen style file. Let agents read the bible, not the conversation.
- **Look at sheets.** One sheet of nine pictures costs far less than nine pictures. Crop to check a detail.
- **Let machines check** what can be measured, before any agent looks.
- **Send differences.** Later rounds get only what changed and which faults are claimed fixed.
- **Keep the same agents** within a gate instead of explaining the game to new ones.
- **Quiet commands.** `-quiet`, summaries, `tail`, `grep -c`. Send long logs to `.studio/tmp/` and read the part you need.
- **Batch fixes.** One render pass or build for ten fixes, not ten for one each.
- **Small first.** Quarter-size renders and grey-box levels until the idea is right.
- **Reuse.** `look.py`, `imgtool`, `webrun`, `studio.py`, and one shared kit per game.
- **Three agents at most** at a time: two critics and the play agent. Do building and fixing yourself, since you hold the context.
- **Save state** with `studio.py set DIR stage=...` after each step, so an interrupted session restarts from `studio.py show` and not from the beginning.

Do not save by skipping a gate, sampling pictures instead of reviewing them, or accepting a score without evidence.

## Storage: after every render, critique or code cycle
1. `studio.py clean DIR --apply` removes rebuildable files of this project only: build folders, caches, Blender backups, logs, old test pictures, all but the last round sheet, and the Xcode data for this project. It never follows links out of the project.
2. `studio.py unused DIR` lists assets that no source mentions. Check that the name is not built in code, then delete.
3. Remove dead code: unused functions, files, shaders, settings, commented-out blocks, rejected experiments, debug prints, finished TODOs. Build and run the tests afterwards.
4. Delete render scenes and textures that no approved picture and no game asset uses.
5. Stop servers and simulators that you started, by the process or device id you saved.

Commit to a local git repository before deleting code or art, so that a mistake can be undone. Do not push or create an online repository unless the user asks.

At the end run `studio.py clean DIR --apply --final`, which also removes test pictures, round sheets and this project's own simulators. Keep `Renders/`, the sources in `Art/`, `Game/`, the bible and the reports. Tell the user how much was freed.

Leave alone anything this project did not create: other projects, shared Xcode device support, other simulators, package caches used by others. If something large there seems useless, mention it and let the user decide.
