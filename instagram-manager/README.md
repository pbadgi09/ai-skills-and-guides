<img src="images/banner.jpg" alt="Instagram Manager: makes the post, then a critic takes it apart" width="100%">

# Instagram Manager

A Claude Code skill that turns your screenshots into **finished carousels and Reels**. You only upload them.

```text
/instagram-manager post @yourhandle for the app in this folder
/instagram-manager reel @yourhandle https://github.com/you/your-app
```

## How it works

```mermaid
flowchart LR
    A("📱 Screenshots") --> B("💡 Idea") --> C("🎨 Post or Reel") --> D{"🖍️ Critic: 9/10?"}
    D -- no --> C
    D -- yes --> E("📁 Ready to upload")
```

<img src="images/rounds.jpg" alt="Under 9, it goes back. An example with four rounds scoring 6, 7, 8 and 9." width="100%">

## What you get

| | |
|---|---|
| 🖼️ **Carousels** | from your real screenshots |
| 🎬 **Reels** | short motion design with sound effects |
| ✍️ **Words** | caption, hashtags, picture descriptions |
| 👋 **New accounts** | name, bio, profile picture, first posts |
| 🧠 **Memory** | past posts, your corrections, your results |

> [!IMPORTANT]
> It never logs in, posts, follows, likes or sends messages, and it never asks for your password.

## Install

You need a Mac with [Claude Code](https://claude.com/claude-code), Python 3.9 or later and about 1 GB of space.

```bash
git clone https://github.com/pbadgi09/ai-skills-and-guides.git
mkdir -p ~/.claude/skills
cp -R ai-skills-and-guides/instagram-manager ~/.claude/skills/
```

Then start a new Claude Code session. Finished posts land in `~/Desktop/Instagram/<brand>/`.

<details>
<summary><b>Good to know before you start</b></summary>

- The skill lists its picture and video tools and asks before downloading them to `~/.instagram-manager`. They include [Remotion](https://www.remotion.dev), which is free for individuals and small teams; larger companies need [a licence](https://www.remotion.dev/license).
- It cleans up its own temporary files. Unfinished drafts are kept until you agree to delete them.
- Check every post before you upload it, especially facts and private details in screenshots.
- A high critic score is an opinion about quality, not a forecast of reach.
- Reels have no music. Add a track in Instagram.

</details>

<details>
<summary><b>Remove the tools</b></summary>

```bash
python3 ~/.claude/skills/instagram-manager/scripts/igm.py uninstall --yes
```

</details>

<sub>Free to use and share. Please don't publish modified versions: [LICENSE](../LICENSE).</sub>
