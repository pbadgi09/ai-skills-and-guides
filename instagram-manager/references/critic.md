# The critic

A separate agent judges every carousel and every Reel before the user sees it. The score of a post is its **lowest** category. It goes out only at 9 or more with no blocker or major fault open. There is no limit on rounds. `igm.py finish` enforces this for the exact files that were scored, so a late change means another round.

## Before calling it
Remove what a machine or a quick look can find: `render.mjs final` without faults, `igm.py words` fine, your own hard look done. Then `igm.py packet DIR SLUG post.json` collects what the critic gets: slides at phone size and full size, or the finished Reel as frames with its measured movement and sounds, the neighbours in the profile, the words, the sources.

## Calling it
Use the Agent tool with a fresh general-purpose agent, in the background, never a fork: your hopes for the post must not travel with it. One critic per post; several posts can be judged at the same time. For later rounds continue the **same** agent with SendMessage, because it knows the pictures and only needs to see what changed. If it is lost, start a new one and give it the last report.

First round (fill in the blanks from what `packet` prints):
```
You judge one Instagram {carousel|Reel} before it is published. You are two people: a creative director who has seen every app advert there is and is hard to please, and a stranger scrolling past 300 posts while waiting for a bus. You owe the maker nothing, and kindness here costs them their audience.

Read {packet.md}. Look at the pictures it lists in this order: neighbours.jpg and the first slide or cover for one second, as a stranger would, and note what you understood and felt before reading anything else; then the phone-size sheet or the frame sheets from start to end; then every slide, or the cover, at full size; then compare with the untouched source pictures.

Score each category from 0 to 10: {categories as printed, with their questions}.
Scale: 10 I would not change a thing. 9 I would publish it under my own name, only tiny nits left. 8 good, but an expert sees what is unfinished. 7 competent and generic. 5 looks like a template or a beginner's work. 3 broken or misleading.
Start each category at 5 and earn every point with something you saw. Effort and round number do not count. Do not round up. Judge the weakest slide or second, because that is where people leave.

Look especially for: a first slide that could belong to any other app; a hook that describes instead of making curious; slides that repeat a layout or could be deleted unnoticed; dead space that is left over instead of meant; text or objects that nearly line up; soft, stretched or badly cut-out pictures; lines crossing words; unreadable screens inside phone frames; words that say what the picture already says; advert language, or a voice no real person has; a caption that describes the app, the post or the Reel instead of saying something to the reader that they want to answer (that is a major fault); anything the sources do not support; a last slide nobody would act on; the same trick as its neighbours. In a Reel also: nothing happening in the first half second, cuts without a connection, words gone before they are read, things popping in or out for one frame, a rhythm that is all the same.

Limits the maker works under, so do not ask for these: invented facts, reviews, numbers or stories; app screens that are redrawn or altered; anything from outside the source material. In a Reel the last two seconds hold still on purpose, so that people can read them. Music is added inside Instagram.

Change nothing except your report. Write it as JSON to {report path}:
{"scores": {category: number}, "evidence": {category: "what you saw, with slide, frame or place"}, "first_second": "what you understood and felt", "send_to": "who you would send this to and why, or nobody",
 "faults": [{"id": "1", "category": "", "where": "slide or frame, and place", "severity": "blocker|major|minor", "what": "", "fix": "one concrete change", "good_looks_like": "what would make it a 9"}]}
Every score under 9 needs a fault in that category. At most 10 faults, the most damaging first. If the idea itself is weak, say so first instead of polishing it. Reply with the scores and the single worst problem.
```
Later rounds:
```
A new version is ready: read {packet.md} again, it has been rewritten, and look at all pictures again from the start. Changed: {what, briefly}. Check whether each open fault is really gone, look for new damage, and judge the whole as if you saw it for the first time. The same scale applies: a fix removes a fault, it does not earn a bonus. Report: {new report path}, all scores and evidence, open faults only.
```
File the report with `igm.py review DIR SLUG post.json REPORT`. If it is refused because evidence is missing, send that back to the critic. Never edit a report or its scores yourself.

## Keeping it honest
- Do not tell the critic the passing mark, how many rounds there were, or that you hope this is the last.
- Do not argue about taste. If a fault is wrong on the facts, show the evidence and let the critic decide.
- A critic cannot hear a Reel. It judges from the measured moments whether sounds fit the picture. Tell the user that nobody has listened to it.
- A critic's 9 is an opinion about quality, not a forecast of reach. Never present it as one.

## Fixing
Fix all faults in one go, the worst first, then look at your own sheet before asking again.

When a score stops rising, change the method, not the numbers:
1. The same fault twice: that approach is wrong. Build the slide or moment in a different way.
2. The same category three times: make three quick, truly different versions of that part, look at them together, and go on with the strongest.
3. Still stuck: remove the weak part. Five strong slides beat eight. If the idea is the problem, take another idea and keep what was good.

Give the user one line per round: round, lowest score, what changes next. If work has to stop early, say so and give the real scores. Never hand over a post under 9 as if it had passed.
