# Game Studio

A Claude Code skill that takes a game from a short idea to a reviewed build for iPhone, iPad, Mac or the web.

You describe the game, then pick a platform and an art style. Claude does the rest, and you look twice: at the pictures before any game code is written, and at the finished game.

## How it works

1. **Ask:** two short rounds of questions at most.
2. **Bible:** one page that defines the game, its look and its rules.
3. **Renders:** characters, places and screens. Two critic agents must score every category 9/10 or higher, then you approve them.
4. **Build:** the game itself, starting with tested rules.
5. **Play and review:** bots and a play agent must reach 9.5/10, and both critics 9/10.
6. **Hand over:** the finished game, honest scores and a cleanup.

## Styles

90s Japanese anime, pixel art, sci-fi fantasy, cel animation, retro sci-fi, comic anime, digital painting, claymation, Studio Ghibli-inspired, low poly and ASCII art.

## What you need

- A Mac with [Claude Code](https://claude.com/claude-code)
- Xcode, for Apple games and the included Swift tools
- [Blender](https://www.blender.org), for 3D models and renders

## Install

```bash
git clone https://github.com/pbadgi09/ai-skills-and-guides.git
mkdir -p ~/.claude/skills
cp -R ai-skills-and-guides/game-studio ~/.claude/skills/
```

Start a new Claude Code session afterwards.

## Use

```text
/game-studio a cosy surfing game with a cat, iPhone, pixel art
```

To continue later, open Claude Code in the game's folder and ask it to continue. Progress is saved in `.studio`.

## Good to know

- Full runs use several agents and many review rounds, so they can use a lot of your Claude limit.
- The scores are the critics' opinions, not a promise of sales or ratings.
- Claude asks before it installs or downloads anything.
- This version has no reference pictures, because the originals belong to other artists. The styles are described in words. You can add pictures you have the right to use in `assets/refs/`, named after the style, such as `pixel-art.jpg`.

You may use and share this skill, but please don't publish modified versions. See [LICENSE](../LICENSE).
