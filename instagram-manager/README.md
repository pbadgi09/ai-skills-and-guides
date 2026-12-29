# Instagram Manager

A Claude Code skill that plans, designs and writes Instagram posts for apps, games and other things you make.

Give it a handle and some screenshots. It gives you finished carousels and Reels to upload yourself.

## What it does

- Makes carousels and short motion-design Reels from your real screenshots
- Writes captions, hashtags and picture descriptions
- Sets up a new account: name, bio, profile picture and first posts
- Makes progress posts for apps you are still building
- Has a separate critic agent score each post until every category reaches 9/10
- Remembers past posts, your corrections and your results

**It never logs in, posts, follows, likes or sends messages**, and it never asks for your password.

## What you need

- A Mac with [Claude Code](https://claude.com/claude-code) and Python 3.9 or later
- About 850 MB of disk space for the picture and video tools

The skill lists these tools and asks before downloading them. They go in `~/.instagram-manager`. They include [Remotion](https://www.remotion.dev), which is free for individuals and small teams; larger companies need [a licence](https://www.remotion.dev/license).

## Install

```bash
git clone https://github.com/pbadgi09/ai-skills-and-guides.git
mkdir -p ~/.claude/skills
cp -R ai-skills-and-guides/instagram-manager ~/.claude/skills/
```

Start a new Claude Code session afterwards.

## Use

```text
/instagram-manager post @yourhandle for the app in this folder
/instagram-manager reel @yourhandle https://github.com/you/your-app
```

Finished posts are saved in `~/Desktop/Instagram/<brand>/`, with a file that says what to post next.

## Remove the tools

```bash
python3 ~/.claude/skills/instagram-manager/scripts/igm.py uninstall --yes
```

## Good to know

- Check every post before you upload it, especially facts and private details in screenshots.
- A high critic score is an opinion about quality, not a forecast of reach.
- Reels have sound effects but no music. Add a track in Instagram.

You may use and share this skill, but please don't publish modified versions. See [LICENSE](../LICENSE).
