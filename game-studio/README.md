<img src="images/banner.jpg" alt="Game Studio: from one sentence to a finished game" width="100%">

# Game Studio

A Claude Code skill that makes games for **iPhone, iPad, Mac and the web**.

```text
/game-studio a cosy surfing game with a cat, iPhone, pixel art
```

## How it works

```mermaid
flowchart LR
    A("💬 Your idea") --> B("🎨 Pictures") --> C{"You: yes?"}
    C -- "not yet" --> B
    C -- yes --> D("🛠️ Game") --> E("🤖 Bots play it") --> F("🎮 You play it")
```

No game code is written until you approve the pictures. Before you see anything, two critics have to give it at least 9 out of 10.

## Pick a look

<img src="images/styles.jpg" alt="One sailboat scene drawn as cel animation, pixel art, ASCII art, low poly, comic anime, retro sci-fi and digital painting. Four more styles: 90s Japanese anime, sci-fi fantasy, claymation and Ghibli-inspired." width="100%">

<sub>The boat was drawn for this page to show the styles. It is not a game made with the skill.</sub>

## Install

You need a Mac with [Claude Code](https://claude.com/claude-code). Add Xcode for Apple games and [Blender](https://www.blender.org) for 3D.

```bash
git clone https://github.com/pbadgi09/ai-skills-and-guides.git
mkdir -p ~/.claude/skills
cp -R ai-skills-and-guides/game-studio ~/.claude/skills/
```

Then start a new Claude Code session.

<details>
<summary><b>Good to know before you start</b></summary>

- A full run uses several agents and many review rounds, so it can use a lot of your Claude limit.
- To continue later, open Claude Code in the game's folder and ask it to continue. Progress is saved in `.studio`.
- The scores are the critics' opinions, not a promise of sales or ratings.
- Claude asks before it installs or downloads anything.
- There are no reference pictures in this version, because the originals belong to other artists. You can add pictures you have the right to use in `assets/refs/`, named after the style, such as `pixel-art.jpg`.

</details>

<sub>Free to use and share. Please don't publish modified versions: [LICENSE](../LICENSE).</sub>
