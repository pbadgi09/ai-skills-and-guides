# Local AI coding on a 16 GB MacBook Air with oMLX

Written 29 December 2026 for an M5 MacBook Air with 16 GB of memory and macOS 27. Other Apple silicon Macs with 16 GB should work the same way, at different speeds.

**What you'll end up with:** Qwen3.5 9B running on your Mac through oMLX, stored on your external drive, and used from the terminal with OpenCode. After setup it needs no internet connection or subscription.

**What has been checked:** Commands, setting names and file sizes come from the oMLX v0.8.9 source, Homebrew, Hugging Face and the OpenCode docs. The full setup has not been tested from start to finish yet, so each step ends with a check. Fix a failed check before moving on.

**After setup:** use [Local-AI-Usage-Guide.md](Local-AI-Usage-Guide.md) for everyday steps, prompts and shortcuts.

## Contents

1. Quick start
2. What fits on this Mac
3. Install Homebrew and Node
4. Connect and prepare the external drive
5. Install and start oMLX
6. Download the model
7. Exact settings to change
8. Test the model
9. Code in the terminal with OpenCode
10. Use Claude Code with the local model
11. Swift and game development
12. Daily use, offline use and updates
13. Troubleshooting
14. Uninstall
15. Sources

---

## 1. Quick start

This is the whole process. Each line is explained in its own section.

1. Install Homebrew and Node (section 3).
2. Connect the drive, check it, and create two folders (section 4).
3. Run `brew install --cask omlx`, open the app, and pick the drive's `models` folder (section 5).
4. Download `mlx-community/Qwen3.5-9B-MLX-4bit` (section 6).
5. Change the settings in section 7. **Don't skip this one on a 16 GB Mac.**
6. Install OpenCode and run `omlx launch opencode` (section 9).

Paste commands into the Terminal app one block at a time.

---

## 2. What fits on this Mac

The model has to fit in memory while it runs, together with your conversation, macOS and your other apps. On 16 GB, aim for a model download of about 7 GB or less. The external drive saves disk space, but it does not add memory.

| Model | Download | Use it for |
|---|---:|---|
| `mlx-community/Qwen3.5-9B-MLX-4bit` | 6.0 GB | **Main model. Start here.** |
| `mlx-community/Qwen3.5-4B-MLX-4bit` | 3.1 GB | When Xcode, a simulator or a game engine is open |
| `mlx-community/gemma-4-12B-it-4bit` | 6.8 GB | Optional second opinion; tighter fit |

**Skip these on 16 GB:**

- **DeepSeek:** the current V4 models are far too large. The older DeepSeek Coder V2 Lite (8.8 GB) is a tight fit and dates from 2024.
- **Larger Qwen models:** Qwen3.8 27B is 16 GB, Qwen3-Coder 30B is 17 GB, and Qwen4 35B is 32 GB.

**Speed:** community tests of Qwen3.5 9B in oMLX on a 16 GB M5 with 10 GPU cores show about 25 tokens per second, and roughly 600 tokens per second when reading a prompt. Those were short tests. Your Air has no fan, so expect it to slow down in long sessions.

**Quality:** a 9B model is useful for small, focused work: one function, one file, explaining an error, writing tests. It is well short of cloud Claude on large features, multi-file refactors and the newest Apple APIs.

---

## 3. Install Homebrew and Node

Homebrew installs and updates developer tools. Node runs JavaScript tools. You need an administrator account.

**Step 1. Install Homebrew.** It asks for your Mac password. Nothing appears while you type it, which is normal.

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**Step 2. Make the `brew` command available:**

```bash
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

**Step 3. Install Node, which includes `npm`:**

```bash
brew install node
```

**Check:** all three commands print a version number.

```bash
brew --version
node --version
npm --version
```

---

## 4. Connect and prepare the external drive

Connect the drive now, directly to the Mac if you can.

### 4.1 Tell Terminal the drive's name

List the connected drives:

```bash
ls /Volumes
```

Replace `MyDrive` below with your drive's exact name, keeping the quotes. This saves it for every later command:

```bash
echo 'export OMLX_DRIVE="/Volumes/MyDrive"' >> ~/.zshrc
source ~/.zshrc
```

**Check:** this must print `Drive is ready`. If it doesn't, stop here and correct the name in `~/.zshrc`.

```bash
mount | grep -qF " on $OMLX_DRIVE (" && echo "Drive is ready" || echo "STOP: drive not found"
```

### 4.2 Check the format and free space

```bash
diskutil info "$OMLX_DRIVE" | grep -E "File System Personality|Solid State|Protocol|Read-Only|Free Space"
df -h "$OMLX_DRIVE"
```

- **Format:** APFS is best. Mac OS Extended (HFS+) is also fine, so there is no need to reformat it.
- **ExFAT:** may work, but APFS is safer for this.
- **NTFS:** macOS can't write to it, so it won't work as it is.
- **Solid State:** `Yes` means SSD and `No` means a spinning HDD. Some USB cases don't report it.
- **Free space:** have at least 50 GB free.

> **Reformatting erases everything on the drive.** If you need to, copy your files elsewhere first. Then use Disk Utility > View > Show All Devices, select the drive, choose Erase, and pick APFS with GUID Partition Map.

Don't use a Time Machine backup drive for this.

### 4.3 Create the folders

```bash
mkdir -p "$OMLX_DRIVE/oMLX/models" "$OMLX_DRIVE/oMLX/cache"
ls "$OMLX_DRIVE/oMLX"
```

**Check:** you see `cache` and `models`.

### 4.4 Test the speed

This writes a temporary 4 GB file, reads it back, then deletes it. `sudo purge` clears the Mac's file cache so the read result is honest, and asks for your password.

```bash
dd if=/dev/zero of="$OMLX_DRIVE/oMLX/speedtest" bs=1m count=4096
sudo purge
dd if="$OMLX_DRIVE/oMLX/speedtest" of=/dev/null bs=1m
rm "$OMLX_DRIVE/oMLX/speedtest"
```

Each `dd` prints bytes per second. Divide by 1,000,000 to get MB/s.

- **About 100 to 200 MB/s** is typical of a spinning HDD. Loading the 6 GB model takes roughly 30 to 60 seconds. Once loaded, it answers at normal speed.
- **400 MB/s or more** suggests an SSD, and loading takes about 15 seconds or less.

**The cache matters more than the model here.** oMLX saves the conversation it has already processed so it doesn't have to read it again. It uses that cache while you work, so an HDD may cause pauses. Start with everything on the drive. If follow-up replies are slow to start, use the switch in section 7.4.

---

## 5. Install and start oMLX

**Step 1. Install the app:**

```bash
brew install --cask omlx
```

This gets the current stable release (0.8.9 when this was written) and adds the `omlx` terminal command.

*Without Homebrew:* download `oMLX-0.8.9-macos26-27.dmg` from the [releases page](https://github.com/jundot/omlx/releases/tag/v0.8.9) and drag oMLX to Applications. Avoid versions with `dev` or `rc` in the name. If the app offers to enable `omlx` in Terminal, choose **Update Shell File**.

**Step 2. Open it:**

```bash
open -a oMLX
```

**Step 3. Fill in the welcome screen:**

- **Port:** `8000`
- **Model Directory:** click **Browse...** and choose `oMLX/models` on your drive
- **API Key:** generate a random key and save it in your password manager. It is also your dashboard password.

Click **Start Server**. If macOS asks to let oMLX use files on a removable volume, allow it.

**Check:** open a new Terminal window and run:

```bash
omlx --version
curl http://127.0.0.1:8000/health
```

You should see a version number, then a short response from the server.

---

## 6. Download the model

1. In the oMLX app, open **Downloads**.
2. Under **Add Model from Hugging Face**, enter:

   ```text
   mlx-community/Qwen3.5-9B-MLX-4bit
   ```

3. Click **Download** and wait for **Completed**. It is about 6 GB.

**Check:** the model is on the drive, not the Mac.

```bash
du -sh "$OMLX_DRIVE"/oMLX/models/*/*
```

You should see `Qwen3.5-9B-MLX-4bit` at about 6 GB. Add the 4B model later the same way.

---

## 7. Exact settings to change

These are starting values for your 16 GB M5 and Qwen3.5 9B. Click **Apply** on each screen that has it.

### 7.1 Server screen

| Setting | Set it to | Why |
|---|---|---|
| Listen Address | `127.0.0.1 (Local only)` | Only this Mac can connect |
| Port | `8000` | Default |
| Model Directories, first entry | `/Volumes/<your drive>/oMLX/models` | New downloads go to the first folder |
| Automatically start server on launch | Off | Lets you connect the drive first |
| Base Path | Leave alone | Keeps small settings files on the Mac |

### 7.2 Performance screen

| Setting | Set it to | Why |
|---|---|---|
| Max Concurrent Requests | `1` | The default of 8 can use too much memory |
| Long Prompt Handling | `Max Context` | Accepts longer prompts when memory is tight |
| Prefill Memory Guard | On | Helps prevent running out of memory |
| Memory Guard Tier | `Balanced` | Keeps about 3 GB free for other apps |
| Idle Timeout | `900` | Frees memory after 15 idle minutes |
| Keep One Model Loaded | On | Two models won't fit comfortably |
| Cache Enabled | On | Makes follow-up replies start sooner |
| Hot Cache Only | Off | Lets the cache use the drive |
| Hot Cache Size | `0` | Saves memory |
| SSD Cache Directory | `/Volumes/<your drive>/oMLX/cache` | Puts the cache on your drive |
| SSD Cache Size | `20GB` | `auto` can use half the free space |

With Xcode open, try the `Safe` tier, which keeps about 6 GB free. If the 9B model then won't load, use the 4B model.

### 7.3 Model settings

Open **Models**, then the settings for `Qwen3.5-9B-MLX-4bit`.

| Setting | Set it to | Why |
|---|---|---|
| Context Window | `32768` | **The most important setting.** See below |
| Max Tokens | `8192` | Leaves room for your code in the context |
| Temperature | `0.7` | Qwen's advice with thinking off |
| Top P | `0.8` | Same |
| Top K | `20` | Same |
| Enable Thinking | Off | Faster for everyday edits |
| Skip Vision Encoder | On | Saves memory; turns off image input. Turn it off for `game-studio` and `instagram-manager` |

**Why the context window matters:** the model says it supports 262,144 tokens, and tools will try to use them. That is far more than 16 GB can handle. The Context Window on the Server screen is only a fallback, so set it here, on the model.

**For hard bugs:** turn Enable Thinking on, with Temperature `0.6` and Top P `0.95`. Replies take longer.

**For the 4B model:** use the same values.

Restart to apply everything:

```bash
omlx restart
```

**Check:** in the app, reopen each screen and confirm the values were saved.

### 7.4 If the drive makes the cache slow

Change one setting: clear **SSD Cache Directory** on the Performance screen, click **Apply**, and run `omlx restart`. The cache moves to `~/.omlx/cache` on the Mac, limited to 20 GB. Models stay on the drive.

---

## 8. Test the model

**In the browser:** open <http://127.0.0.1:8000/admin/chat>, sign in with your API key, choose the model and ask for a small Swift function. The first reply is slow because the model has to load.

**In Terminal:** paste your key when asked. It stays hidden and is forgotten when you close the window.

```bash
read -s "OMLX_API_KEY?Paste your oMLX API key: "; echo
curl http://127.0.0.1:8000/v1/models -H "Authorization: Bearer $OMLX_API_KEY"
```

**Check:** the list includes `Qwen3.5-9B-MLX-4bit`. Then ask it something:

```bash
curl http://127.0.0.1:8000/v1/chat/completions \
  -H "Authorization: Bearer $OMLX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"Qwen3.5-9B-MLX-4bit","max_tokens":400,"messages":[{"role":"user","content":"Write a Swift function that clamps a Double between two values."}]}'
```

**Check memory:** open Activity Monitor > Memory while it answers. Green or yellow memory pressure is fine. If it stays red, see section 13.

---

## 9. Code in the terminal with OpenCode

OpenCode is a terminal coding agent. It can read your project, edit files and run commands.

**Step 1. Install it, then open a new Terminal window:**

```bash
curl -fsSL https://opencode.ai/install | bash
```

**Step 2. Limit it to your local model and make it ask first.** Run this only if `~/.config/opencode/opencode.json` doesn't exist yet, because it would replace the file.

```bash
mkdir -p ~/.config/opencode
cat > ~/.config/opencode/opencode.json <<'EOF'
{
  "$schema": "https://opencode.ai/config.json",
  "enabled_providers": ["omlx"],
  "share": "disabled",
  "permission": {
    "edit": "ask",
    "bash": "ask",
    "skill": {
      "*": "deny",
      "swiftui-pro": "allow",
      "swiftdata-pro": "allow",
      "swift-testing-pro": "allow",
      "swift-concurrency-pro": "allow",
      "swift-architecture-skill": "allow",
      "ios-accessibility": "allow",
      "widgets": "allow",
      "game-studio": "allow",
      "instagram-manager": "allow"
    }
  }
}
EOF
```

The `skill` list is an example of allowing only some of your Claude skills. Replace the names with skills you have installed. `game-studio` and `instagram-manager` are in this repository. They need different model settings first, as explained in section 7 of the usage guide.

**Step 3. Make a practice project:**

```bash
mkdir -p ~/Developer/local-ai-test
cd ~/Developer/local-ai-test
git init
swift package init --type executable
```

**Step 4. Start OpenCode through oMLX:**

```bash
omlx launch opencode --model Qwen3.5-9B-MLX-4bit
```

This adds the oMLX connection to the OpenCode settings file and opens OpenCode.

**Step 5. Try a small task:**

```text
Read the Swift files here. Add a function that returns the average of an
array of Doubles, and nil for an empty array. Print one example.
Then run swift build and fix any errors.
```

**Check:** it asks before editing, the build passes, and `git diff` or `git status` shows the changes. The model shown in OpenCode should be your oMLX one.

> **Version note:** the installer now gives you OpenCode 2, while oMLX 0.8.9 writes the older settings format. OpenCode says it still supports that format. I haven't tested this exact pair, so if the model doesn't appear, see section 13.

**Good habits with a small model:**

- Commit to Git before each task so you can undo it.
- Start a new session for each task, so the context stays small.
- Name the exact files, and ask for one change at a time.

---

## 10. Use Claude Code with the local model

If you have Claude Code installed, oMLX can start it with your local model instead of Anthropic's.

1. In the model's settings, raise **Context Window** to `49152`. oMLX requires at least 48K for Claude Code.
2. Close Xcode and other large apps, because this uses more memory.
3. From your project folder, run:

```bash
omlx launch claude --model Qwen3.5-9B-MLX-4bit
```

**To return to normal Claude:** exit, then run `claude` as usual. The local setup applies only to the session started by `omlx launch`.

Claude Code sends long instructions with each session, so the first reply can be slow. OpenCode is the better everyday choice on this Mac. Set Context Window back to `32768` when you finish.

---

## 11. Swift and game development

### The routine that works best

1. Ask for one small change in named files.
2. Have it build the project.
3. Give it the exact error if the build fails.
4. Test it yourself, then commit.

The build check matters because small models sometimes invent Apple APIs.

**Build commands:** replace `MyApp` with your scheme name.

```bash
# Swift package
swift build && swift test

# Xcode project: list schemes, then build
xcodebuild -list
xcodebuild -scheme MyApp -destination 'generic/platform=iOS Simulator' -quiet build
```

### Give it project rules

Save this as `AGENTS.md` in your project folder, and edit it to match:

```markdown
# Project rules
- Swift and SwiftUI app. Game scenes use SpriteKit.
- Use only Apple frameworks unless I ask for a package.
- Change only the files I name. Keep edits small.
- After editing, run: xcodebuild -scheme MyApp -destination 'generic/platform=iOS Simulator' -quiet build
- If you are unsure an API exists, say so. Do not guess.
```

### Starter prompts

**SwiftUI**

```text
In SettingsView.swift, add a toggle for sound effects saved with @AppStorage.
Don't change other files. Build and fix any errors.
```

**SpriteKit**

```text
In GameScene.swift, add a player SKSpriteNode that moves left and right by
dragging and stays inside the screen. Use delta time in update(_:). Build it.
```

**Bug fixing**

```text
This build error is in EnemySpawner.swift: <paste the error>.
Explain the cause in two sentences, then make the smallest fix.
```

**Godot:** say your exact version and "GDScript", since the model may mix up Godot 3 and 4 code. Keep the editor closed or use the 4B model if memory gets tight.

### When to use cloud Claude instead

Use it for planning a whole game, changes across many files, difficult Swift concurrency bugs, and very new Apple APIs. Local works well for the small steps in between.

---

## 12. Daily use, offline use and updates

**Start:** connect the drive first.

```bash
mount | grep -qF " on $OMLX_DRIVE (" && omlx start || echo "Connect the drive first"
cd ~/Developer/your-project
omlx launch opencode --model Qwen3.5-9B-MLX-4bit
```

**Stop:** always stop oMLX before you eject the drive.

```bash
omlx stop
osascript -e 'quit app "oMLX"'
diskutil eject "$OMLX_DRIVE"
```

**Useful commands**

| Command | What it does |
|---|---|
| `omlx start`, `omlx stop`, `omlx restart` | Control the server |
| `omlx launch list` | Show the coding tools oMLX can start |
| `du -sh "$OMLX_DRIVE"/oMLX/*` | Show space used by models and cache |
| `tail -n 50 ~/.omlx/logs/server.log` | Show recent server messages |

**Offline:** once the apps and model are installed, the model runs without internet. Turn Wi-Fi off and repeat a small task to confirm that OpenCode works offline too. Web searches and package downloads still need a connection.

**Privacy:** with a local model, your code goes to the oMLX server on your Mac. An agent can still run commands that use the internet, which is why section 9 makes it ask first.

**Updates:** update when you aren't in the middle of a project. oMLX can also update itself from the app.

```bash
brew update
brew upgrade
curl -fsSL https://opencode.ai/install | bash
```

The last line updates OpenCode by running its installer again.

---

## 13. Troubleshooting

**The model is missing from the list.** The drive was probably connected after the server started. Check for `Drive is ready` using section 4.1, then run `omlx restart`.

**The drive shows up as "MyDrive 1".** macOS thinks the old name is still in use. Stop oMLX, eject the drive, restart the Mac, and reconnect it.

**The cache is off.** oMLX turns it off if the drive was missing at startup. Connect the drive and run `omlx restart`.

**The Mac slows down, or memory pressure stays red.** Try these in order:

1. Close Xcode, simulators and browser tabs.
2. Lower the model's Context Window to `16384`.
3. Switch to the 4B model.

**oMLX says a prompt is too long or there isn't enough memory.** Start a new session and name fewer files. If it continues, use the steps above.

**Every follow-up reply is slow to start.** Move the cache to the Mac with section 7.4.

**The first reply is slow.** This is normal after a start or 15 idle minutes, because the model is loading from the drive.

**`omlx: command not found`.** Open a new Terminal window. If it still fails, run `~/.omlx/bin/omlx --version`.

**`401` or authentication error.** The API key is wrong. Copy it again from the app's **Security** screen.

**Port 8000 is in use.** See what is using it with `lsof -nP -iTCP:8000 -sTCP:LISTEN`, or change the port on the Server screen.

**OpenCode doesn't show the oMLX model.** Exit it, confirm the server is running, and run the `omlx launch opencode` command again. Then check that `~/.config/opencode/opencode.json` contains an `omlx` section. If it does and the model is still missing, use section 10 while you look for an oMLX update.

**The agent repeats itself or breaks code.** Undo with Git, start a new session, and ask for a smaller change. For harder problems, turn thinking on.

---

## 14. Uninstall

**Remove oMLX and its settings on the Mac:**

```bash
omlx stop
brew uninstall --cask --zap omlx
```

**Remove models and cache from the drive.** This permanently deletes only the `oMLX` folder. Check that the first command shows the right folder before running the second.

```bash
ls "${OMLX_DRIVE:?drive name is not set}/oMLX"
rm -rf "${OMLX_DRIVE:?drive name is not set}/oMLX"
```

**Remove OpenCode:**

```bash
opencode uninstall
rm -rf ~/.opencode ~/.config/opencode
```

Then delete the `OMLX_DRIVE` and OpenCode lines from `~/.zshrc`.

---

## 15. Sources

- [oMLX README and install instructions](https://github.com/jundot/omlx)
- [oMLX v0.8.9 release](https://github.com/jundot/omlx/releases/tag/v0.8.9)
- [oMLX on Homebrew](https://formulae.brew.sh/cask/omlx)
- [oMLX community benchmarks](https://omlx.ai/benchmarks)
- [Qwen3.5 9B, 4-bit MLX version](https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit)
- [Qwen3.5 9B recommended settings](https://huggingface.co/Qwen/Qwen3.5-9B)
- [ModelFit: coding models for MacBook Air](https://modelfit.io/use-cases/coding/macbook-air/)
- [OpenCode docs](https://opencode.ai/docs)
- [OpenCode: moving from version 1](https://opencode.ai/docs/migrate-v1)
- [OpenCode: skills](https://opencode.ai/docs/skills)
- [Homebrew](https://brew.sh)
