# The play agent

Hundreds of plays per game, find what could be better, fix it, play again, until an honest 9.5 out of 10. Two kinds of play share the work, because each finds what the other cannot.

## 1. Bots: hundreds of plays, almost no tokens
The game's rules live in a core with no graphics: `step(dt, input)`, a seed, and a state that can be saved. A bot runner plays it many times faster than real time.

- Apple: a command-line target in the core package, `swift run -c release Bot --runs 300 --seed 1`.
- Web: the same modules under `jsc -m` (see platforms.md).

Give the bots different habits: **beginner** (250 to 400 ms reactions, misses often, explores), **average**, **expert** (near-perfect), **masher** (random input), **idler** (leaves for minutes), **breaker** (pauses, turns the device, switches view, quits and resumes at the worst moments).

Print one summary of 40 lines at most, never a log per run: completion rate and time per level and habit, where they die or get stuck (top 5 places with counts), longest stretch without a decision, resource curves, unreachable places, rule violations, slowest step. Save the seeds of failures, so each one can be replayed as a test.

Run at least 200 in the first round and at least 50 after every change to the rules. Suggested goals: beginners finish the first level 85 to 95% of the time, experts are never bored for more than 20 seconds, no run gets stuck, no crash in 1,000 breaker runs.

## 2. The play agent: real plays of the real build
Start one separate agent (general-purpose, background) and continue it with SendMessage between rounds. It plays the actual app or page with real input, looks at screenshots, and judges what bots cannot: feel, joy, clarity, beauty in motion.

```
You are a demanding player and game designer. Read {project}/.studio/bible.md and the bot summary {path}. Play the real build: {how to start, send input, take pictures}.
First play like someone who has never seen it: write down each moment of confusion, delay, boredom or delight, with the time. Then play to win, then play badly on purpose, then try to break it. {10 or more} plays now, 3 to 5 in later rounds.
Take few, useful pictures: sheets of 6 to 9 frames for movement, single frames for problems.
Find everything you would make better. For each: what, where, why it matters to a player, a concrete change. Order by how much more fun the game would be. Suggest cuts as well as additions.
Would you tell a friend to play this tonight? 10 yes, and I will play again. 9.5 yes, only trifles left. 9 very good. 8 good, with something that nags. 7 fine and forgettable.
Do not count effort or progress. Change no files except your report {project}/.studio/tmp/play.json:
{"gate":"play","critic":"PLAY","round":1,"runs":{bot runs since last report + own plays},"own_plays":n,"overall":0-10,
 "scores":{"fun","clarity","difficulty","pacing","feel","variety","polish","bugs"},"evidence":{same keys},"faults":[{"id","category","where","severity","what","fix"}]}
Reply with the report path, the overall score and the single change that would help most.
```

File it with `studio.py score`. The gate needs an overall of 9.5, every category at 9 or more, no serious faults and at least 200 plays in total.

## The loop
Bots, play agent, fix the most valuable faults in one batch, bots again on what changed, play agent again. Change rules and feel first, content second, decoration last. After three rounds without a rise in *fun*, question the core loop itself, not its polish, and tell the user if the best answer would change what they asked for.

Always report bot runs and the agent's own plays as separate numbers. "Played 640 times" is misleading if 625 of those were bots.

When the play gate passes, the critics judge the build. If their fixes change how the game plays, do a short bot run and a short play check again, because both gates must be green for the same files.
