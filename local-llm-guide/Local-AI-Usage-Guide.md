# Using your local AI models, step by step

Use this guide after you finish [oMLX-Local-Coding-Guide.md](oMLX-Local-Coding-Guide.md), which covers installation, settings and fixes. This one covers what to do each time you sit down to code.

The OpenCode keys and commands come from its documentation in December 2026. The local setup has not been tested from start to finish yet.

## The parts

- **The model** (Qwen3.5 9B) writes the code. It is stored on your external drive.
- **oMLX** loads the model into memory and runs it.
- **OpenCode** is the terminal app you type into. It reads files, makes edits and runs commands.

Connect them in this order: **drive, oMLX, project folder, OpenCode.**

---

## 1. Start a session

**Step 1. Connect the external drive** and wait for it to appear in Finder.

**Step 2. Start oMLX:**

```bash
mount | grep -qF " on $OMLX_DRIVE (" && omlx start || echo "Connect the drive first"
```

You should see that the server is running on port 8000.

**Step 3. Go to your project.** The agent works in the folder you start from, so don't start it in your home folder.

```bash
cd ~/Developer/my-project
```

**Step 4. Save your current work in Git,** so any AI change is easy to undo:

```bash
git status
git add -A
git commit -m "Before AI changes"
```

If this is a new project, run `git init` first. Read the `git status` list before you add everything, and leave out passwords or key files.

**Step 5. Open OpenCode with your model:**

```bash
omlx launch opencode --model Qwen3.5-9B-MLX-4bit
```

**Step 6. Send a small first message:**

```text
List the main files in this project and say what each one does. Don't change anything.
```

The first reply is slow while the model loads from the drive. Later ones should start sooner.

---

## 2. Your first real change

**Step 1. Ask for a plan.** Press **Shift+Tab** until the agent shows **Plan**, then type:

```text
I want to add a high score to the game. Look at @GameScene.swift.
Give me a plan of 5 steps or fewer. Don't edit anything.
```

Typing `@` searches for a file and attaches it. This is better than making a small model hunt for it.

**Step 2. Read the plan.** Correct anything wrong now, because it is easier than fixing code later.

**Step 3. Switch to building.** Press **Shift+Tab** until it shows **Build**, then type:

```text
Do step 1 only. Then build the project and fix any errors.
```

**Step 4. Review each request.** With the settings from the setup guide, OpenCode asks before it edits a file or runs a command. Reject anything you don't understand, especially commands that delete files, use `sudo`, or download something.

**Step 5. Look at the change:**

```text
!git diff
```

Starting an empty prompt with `!` runs a normal terminal command.

**Step 6. Test it yourself,** in Xcode or the simulator.

**Step 7. Keep it or undo it.**

- **Keep:** `!git add -A`, then `!git commit -m "Add high score"`
- **Undo:** type `/undo`

**Step 8. Continue with step 2 of the plan.** For an unrelated task, type `/new` first.

---

## 3. OpenCode controls

For two-part shortcuts, press Ctrl+X, let go, then press the letter.

| To do this | Use |
|---|---|
| Attach a file | `@filename` |
| Use a skill | `@swiftui-pro` |
| Attach certain lines | `@GameScene.swift#20-45` |
| Run a terminal command | `!command` |
| Switch between Plan and Build | Shift+Tab |
| Start a new conversation | `/new` or Ctrl+X, N |
| Return to an old conversation | `/sessions` or Ctrl+X, L |
| Choose a model | `/models` or Ctrl+X, M |
| Undo the last message and its changes | `/undo` or Ctrl+X, U |
| Bring undone work back | `/redo` or Ctrl+X, R |
| Add a new line without sending | Shift+Enter or Ctrl+J |
| Stop the current reply | Esc |
| See every command | `/` or Ctrl+P |
| Quit | Ctrl+C or Ctrl+D |

---

## 4. Write prompts a small model can follow

Include four things: **the file, the change, the limits, and how to check it.**

**Too vague:**

```text
Make my game better.
```

**Good:**

```text
In @EnemySpawner.swift, make enemies spawn every 2 seconds instead of 3.
Drop the delay by 0.1 seconds every 10 points, with a minimum of 0.5.
Don't change other files. Build when finished.
```

### Prompts to copy

**Explain code**

```text
Explain @PlayerController.swift in plain English. List the main functions
and anything that looks like a bug. Don't change anything.
```

**Fix a build error**

```text
Building gives this error: <paste the exact error>
The code is in @ScoreManager.swift. Explain the cause in two sentences,
then make the smallest fix and build again.
```

**Fix a bug**

```text
In @GameScene.swift, the player can leave the right side of the screen.
Expected: they stop at the edge. Find the cause first, tell me, then fix it.
```

**Create a SwiftUI screen**

```text
Create GameOverView.swift: a title, the final score, and a Play Again button.
It takes score: Int and onPlayAgain: () -> Void. Include a #Preview.
```

**Write tests**

```text
Write Swift Testing tests for @ScoreManager.swift. Cover adding points,
resetting, and a negative value. Run them and show me any failures.
```

**Clean up code**

```text
Split the longest function in @LevelLoader.swift into smaller private ones.
Don't change what it does. Build when finished.
```

---

## 5. Choose the right model

| Situation | Use |
|---|---|
| Everyday coding | Qwen3.5 9B, thinking off |
| A hard bug | Qwen3.5 9B, thinking on |
| Xcode, simulator or game engine open | Qwen3.5 4B |
| Whole features, many files, newest Apple APIs | Cloud Claude |

**To use the 4B model:** download and set it up with sections 6 and 7 of the setup guide. Then quit OpenCode and run:

```bash
omlx launch opencode --model Qwen3.5-4B-MLX-4bit
```

**To turn thinking on or off:** in the oMLX app, open Models, then the model's settings, and change Enable Thinking.

---

## 6. Other ways to use the model

**Chat in the browser.** This is good for quick questions that don't need your files. Open <http://127.0.0.1:8000/admin/chat> and sign in with your oMLX API key.

**Ask one question from the terminal.** First run `omlx launch opencode` once, so the connection is saved. Then:

```bash
opencode run "Explain what this project does in five sentences"
```

**Use the Claude Code interface with your local model.** Set the model's Context Window to `49152` first, then run:

```bash
omlx launch claude --model Qwen3.5-9B-MLX-4bit
```

Running plain `claude` still uses your normal Claude account and its limits.

---

## 7. Use your Claude skills with the local model

Your skills are instruction files in `~/.claude/skills`. OpenCode reads that folder automatically, so there is nothing to copy. The model still has to follow the instructions itself, so expect weaker results than with cloud Claude.

### In OpenCode

**Step 1. Name the skill with `@` in your prompt:**

```text
@swiftui-pro Review @SettingsView.swift for outdated APIs only.
List up to 5 problems. Don't change anything.
```

**Step 2. Pick what to fix,** and ask for one fix at a time:

```text
Fix problem 1 only. Then build.
```

**Step 3. Type `/new` before using a different skill,** because each one takes up context.

### In Claude Code with the local model

Start it with `omlx launch claude` as shown in section 6, then use the skill the way you do now:

```text
/swiftui-pro Review SettingsView.swift for outdated APIs only.
```

### Which skills to use

These are examples. Only skills you have installed will work. `game-studio` and `instagram-manager` are in this repository; the others come from elsewhere.

**Good fits.** Give them one file and one topic:

| Skill | Use it for |
|---|---|
| `swiftui-pro` | Reviewing SwiftUI views |
| `swiftdata-pro` | SwiftData models and queries |
| `swift-testing-pro` | Writing and reviewing tests |
| `swift-concurrency-pro` | async/await mistakes |

**Use with care.** These have much longer reference files, so ask one narrow question and tell it to read only one reference file: `ios-accessibility`, `swift-architecture-skill` and `widgets`. The main `widgets` file alone is about 27 KB, which could take around a fifth of the 32K context.

**Big jobs:** `game-studio` and `instagram-manager` are allowed too, but they need different settings. Follow the next part before using them.

**Claude-only skills:** built-in ones such as `/code-review`, and those that need Claude's connectors, browser or artifacts, won't carry over to OpenCode.

### Use game-studio and instagram-manager

Both skills look at pictures, run scripts and use separate critic agents. That is a lot for a 9B model, so do one stage at a time.

**Step 1. Change two settings.** In the oMLX app, open Models, then the settings for `Qwen3.5-9B-MLX-4bit`:

| Setting | Change it to | Why |
|---|---|---|
| Skip Vision Encoder | Off | The model must see renders and screenshots |
| Context Window | `49152` | These skills load long instructions |

**Step 2. Make room.** Close Xcode, Blender and other large apps, then run `omlx restart`.

**Step 3. Quit OpenCode and launch it again,** so it picks up the new settings:

```bash
omlx launch opencode --model Qwen3.5-9B-MLX-4bit
```

**Step 4. Test that it can see.** Attach any screenshot from your project folder:

```text
Describe @screenshot.png in three sentences.
```

If the description is wrong or it says it can't see the image, stop here and use cloud Claude for these two skills.

**Step 5. Ask for one stage only.**

Game Studio:

```text
@game-studio I want a 2D iPhone game about a surfing cat, in pixel art.
Do stages 1 and 2 only: ask your questions, then write the bible. Then stop.
```

Instagram Manager:

```text
@instagram-manager Make one post, not a Reel, for the app in this folder.
Choose the idea and write the caption only. Then stop and show me.
```

**Step 6. Start each stage fresh.** Type `/new`, mention the skill again and name the next stage. Game Studio saves its progress in the game's `.studio` folder, and Instagram Manager in `~/Desktop/Instagram`:

```text
@game-studio Continue the game in ./SurfCat from its saved stage.
Do only the next step, then stop.
```

**What to expect**

- **Scores mean less.** The critics would be the same small model judging its own work. A 9/10 here is not equal to a 9/10 from cloud Claude, so look at the results yourself.
- **It will be slow.** The critics take turns, because oMLX handles one request at a time.
- **Memory is tight during renders.** Blender and the model may not both fit comfortably. If the Mac slows down, stop and do the renders with cloud Claude.
- **A good split:** use cloud Claude for the art, critics and Reels. Use the local model for ideas, captions, game rules and small code steps.

**Step 7. Change the settings back** when you finish: Skip Vision Encoder on, Context Window `32768`, then `omlx restart`.

### Limit which skills OpenCode loads

OpenCode shows the model a description of every skill it finds. The settings file in section 9 of the setup guide allows only the skills named in this section, which saves context.

To allow another, add a line to the `skill` list in `~/.config/opencode/opencode.json`, then restart OpenCode:

```json
"my-skill-name": "allow"
```

**If a skill isn't found:** check that its folder name matches what you typed, that the folder contains `SKILL.md`, and that it is on the allowed list.

---

## 8. Finish a session

1. Commit the work you want to keep.
2. Quit OpenCode with Ctrl+C.
3. Stop oMLX, then eject the drive:

```bash
omlx stop
osascript -e 'quit app "oMLX"'
diskutil eject "$OMLX_DRIVE"
```

Don't unplug the drive while oMLX is running.

---

## 9. Optional: start everything with one command

Paste this once. It adds a `localai` command to your terminal.

```bash
cat >> ~/.zshrc <<'EOF'

# Start the local coding model in the current folder
localai() {
  if ! mount | grep -qF " on $OMLX_DRIVE ("; then
    echo "Connect the external drive first."
    return 1
  fi
  omlx start && omlx launch opencode --model "${1:-Qwen3.5-9B-MLX-4bit}"
}
EOF
source ~/.zshrc
```

From then on:

```bash
cd ~/Developer/my-project
localai                         # main model
localai Qwen3.5-4B-MLX-4bit     # lighter model
```

---

## 10. When something goes wrong

| What you see | What to do |
|---|---|
| It forgets earlier instructions | Type `/new` and restate the task briefly |
| It repeats itself | Press Esc, then `/new`, and ask for less |
| It broke the project | Type `/undo`, or restore files from your last commit |
| It uses an Apple API that doesn't exist | Paste the build error and name the API you want |
| It edits the wrong files | Attach the right one with `@` and say "only change this file" |
| The Mac becomes slow | Close Xcode or switch to the 4B model |
| It can't connect | Run `omlx start`, then launch again |
| The model isn't listed | Connect the drive, then run `omlx restart` |

Section 13 of the setup guide has more fixes.

---

## 11. A first week

1. **Day 1:** ask it to explain a project you know well. You'll quickly see how accurate it is.
2. **Day 2:** make one small change in a test project, using section 2.
3. **Day 3:** give it a real build error.
4. **Day 4:** have it write tests for one file.
5. **Day 5:** build a small SpriteKit feature, one plan step at a time.

By then you'll know which jobs it handles well and which to save for cloud Claude.
