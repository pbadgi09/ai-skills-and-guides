# Captions, tags and post.json

## Caption
A caption is something said to a person, not a label under a picture. People can already see the post, so a caption that explains the post, lists features or tells what the app does gives them no reason to read on.

**Say something they want to answer.** Pick one:
- a small truth they recognise in themselves ("You typed “haha” with a completely straight face today.")
- an opinion somebody could disagree with
- a joke that runs through the whole caption
- a dilemma or a game with an easy answer
- something that really happened while making it, only if a source or the user says so

**How it runs**
1. First line, under 125 characters: works alone, before "more". It is about the reader or about something odd, never about the app, and not a copy of slide 1.
2. Then follow that thought: 40 to 90 words, short lines, one idea. Rhythm matters more than completeness.
3. The app gets **one short line at most**, near the end, as the natural next step ("Skyjar is on the App Store when you want it.").
4. End on one question a stranger can answer in three words, or one thing to do. Not both.

**Test before the critic sees it:** delete the line with the app in it. If nothing worth reading is left, it was a description: start again. Then read it aloud. If you would not say it to a friend, rewrite it.

Leave out: "I built an app that", "this post", "this Reel", "swipe to see", lists of features, "excited to announce", "game-changer", "say goodbye to", "elevate", stacked emoji, rows of rhetorical questions, "it's not X, it's Y". No links, they cannot be tapped. No claims about health, money or success. No made-up memories: the voice may be playful, the facts must be true.

## Hashtags
At most 5: Instagram announced that limit in December 2025. Two for the subject, two for the people who would love it, one for the maker or the format. Change them from post to post. They help Instagram place a post; they do not carry it.

## Picture descriptions
One per slide, or one for the whole Reel. Say what is shown, include the words on the slide, and skip "image of".

## post.json
```json
{"app": "slug", "format": "carousel or reel", "kind": "see strategy.md", "idea": "the idea in a sentence", "hook": "words on slide 1", "layout": "how it is built",
 "caption": "...\n\n...", "hashtags": ["#one"], "alt": ["one per slide"],
 "when": "2027-01-05 18:00", "music": "optional", "first_comment": "optional, a light question",
 "claims": [{"says": "every fact in the post", "seen": "screenshot, website, README, or the user on a date"}],
 "needs_ok": "only if it reveals something: say exactly what"}
```

## Plain beats clever
The first owner of this skill hated captions full of jokes, similes and made-up little scenes. Default to short and plain: one real question first, one or two honest sentences, where to find the app, one easy question to end. No comedy unless the user asks for it. The same goes for words on slides: use the product's own claims.
