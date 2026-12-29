<img src="images/banner.jpg" alt="AI on your own Mac: a coding model in your terminal. Free, private, works offline." width="100%">

# Local AI coding on a Mac

Run a coding model on a **16 GB Mac** with [oMLX](https://github.com/jundot/omlx) and use it from the terminal.

| Start here | Then |
|---|---|
| 🛠️ **[Setup guide](oMLX-Local-Coding-Guide.md)** | 💻 **[Usage guide](Local-AI-Usage-Guide.md)** |
| Install it, download the model, copy the settings | First change, shortcuts, prompts, Claude skills |

## What fits

<img src="images/fits.jpg" alt="Drawn to scale: Qwen4 35B at 32 GB and Qwen3-Coder 30B at 17 GB are larger than the 16 GB of memory. Qwen3.5 9B at 6 GB fits." width="100%">

## How it works

```mermaid
flowchart LR
    A("⌨️ Terminal:<br/>OpenCode or Claude Code") <--> B("⚙️ oMLX") <--> C("🧠 Qwen3.5 9B")
    subgraph Your Mac
    A
    B
    C
    end
```

## What it's good at

| ✅ Small jobs | ❌ Big jobs |
|---|---|
| Fix one function | Build a whole app |
| Explain an error | Change dozens of files |
| Write a short script | Replace a large cloud model |

## What you need

- A Mac with Apple silicon, 16 GB of memory and macOS 15 or later
- About 50 GB free, on the Mac or an external drive
- Internet for the setup; the model runs offline afterwards

> [!NOTE]
> The commands and settings were checked against official docs and source code in December 2026, but the full setup has not been tested from start to finish. Each step has its own check.

<details>
<summary><b>No external drive?</b></summary>

The guides are written for a 16 GB M5 MacBook Air with the models on an external drive. Without one, keep oMLX's default folders and skip section 4 of the setup guide and the drive checks.

</details>

<sub>Free to use and share. Please don't publish modified versions: [LICENSE](../LICENSE).</sub>
