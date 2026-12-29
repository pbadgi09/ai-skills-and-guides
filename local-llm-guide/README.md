# Local AI coding on a Mac

Two guides for running a coding model on your own Mac with [oMLX](https://github.com/jundot/omlx) and using it from the terminal. They are written for a 16 GB M5 MacBook Air, with the models stored on an external drive.

1. **[Setup guide](oMLX-Local-Coding-Guide.md):** what fits in 16 GB, installing oMLX, preparing the drive, downloading Qwen3.5 9B, the exact settings, OpenCode, Claude Code, fixes and uninstalling.
2. **[Usage guide](Local-AI-Usage-Guide.md):** starting a session, making a first change, shortcuts, prompts to copy, and using Claude skills with a local model.

## What you need

- A Mac with Apple silicon, 16 GB of memory and macOS 15 or later
- About 50 GB free, on the Mac or an external drive
- An internet connection for the setup; the model runs offline afterwards

Without an external drive, keep oMLX's default folders and skip section 4 of the setup guide and the drive checks.

## Before you start

- The commands and settings were checked against official docs and source code in December 2026, but the full setup has not been tested from start to finish. Each step has its own check.
- These tools change quickly. If a screen looks different, check the tool's own documentation.
- A 9B model is good for small, focused edits. It does not replace a large cloud model.

You may use and share these guides, but please don't publish modified versions. See [LICENSE](../LICENSE).
