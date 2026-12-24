# Daily reel playbook (@designwithfakhry, Instagram + TikTok)

Goal: proven real-life formats with the demo site as the thing people stare at.

## Hard rules
- One reel a day. Never the same format two days running. Never reuse a joke, riff or end line.
- Sound: a real trending song added inside the app, or the owner's own recorded voice. No synthesized music or sound effects, no AI voice.
- Score hook, pacing, picture and sound honestly before showing anything. Anything you would mark down gets fixed first, not reported as a weakness afterwards.
- An episode written for voice is not finished without the recording: do not post it, ask for the lines.
- Banned (already overused): phone in a hand, blurred end card, "اكتب X في الخاص" on screen, price list, "which one would you buy from", showcase montages.
- Site shown exactly as it is, from the live demo library: https://fakhrystudio.vercel.app/studio/demos
- No written skits, talking objects, fake notifications or acted voices: the owner finds them cringe (2026-12-23).
- Start from a reel that is winning now (numbers + watched frame by frame), not from an invented joke.
- Fetch a site once per episode (`fetch.js`). If it answers "BLOCKED", stop and use another day/site; do not work around it.
- Look at sheet.jpg and stills at full size before posting: text readable, nothing covered, no glitch frames. Fix or skip; never post a weak one.
- Caption: one short line + a question people want to answer + "متجر تجريبي من تصميمي" + 3-4 hashtags. No invented clients, numbers or reviews.

## What wins in this niche (read 2026-12-23 from scraped Instagram data)
| Reel | Views | What it is |
|---|---|---|
| itsbrandonwebdev DgpQhujzhaX | 8.8M | 13 s, one take: phone films a laptop in a dark room, hand on trackpad, text "Websites in 2027" throughout, song Montagem Alquimia (slowed) |
| lynam_up DfGOIz3z7uZ | 1.9M | same setup, text "Client Paid $3,350" |
| ascenta.studio DfRoI_NRFzp | 0.9M | same setup on a desktop monitor, perfume site, text "2500$ website" |
| marcelodesignxh DfBtanIxX1I | 4.0M | chat message "Are you in love? / No. I'm in web design.", then one site per second on the beat from 6.4 s |

Pattern: real screen, real hand, dark room, one short line, one continuous scroll where something transforms. Never claim a client or a price that is not true.

## Own reels so far (views / skip %, read 2026-12-23)
| Format | Result |
|---|---|
| Perfume reel Dg-W1fXhA56 | 1,737 / 58.7 (best) |
| Curved monitor desk, café DhIswsHMjeH | 706 / 62.3 |
| "Are you in love? / web design" DhHoDM1vJim | 229 / 41.4 (best retention) |
| Laptop in a dark room, 3 reels | 79 to 163 / 70 to 78 (already used, weak) |

## Next
Made without filming: the desk template in `desk/` (real desk photo, live demo site on the screen).
1. دار العود: built, waiting for approval. Song: Montagem Alquimia (slowed), drop on the moment the site fills the screen (5.13 s).
2. Next site gets its own song, pacing and text. Do not reuse this edit.

Phone in the desk shot (`IPHONE=1`): iPhone 15 Pro, right side, below the monitor. It must never cover the desktop screen, and the desk photo itself stays unchanged. Text goes on the left between monitor and keyboard.

Trending songs can only be added inside the Instagram/TikTok app, so the file is silent and cut to the song's beats.
`episodes/001-mahfazti.js` is dropped: kept only as an example of the render engine.

After 7 posts read the numbers (views, skip rate, shares) and make more of the best format, drop the worst.

## Build
Desk template: `desk/build.sh <workdir>` gives reel.mp4 and sheet.png; `desk/build.sh <workdir> 0,1.5,6` gives test frames only. `film.js` holds the timeline (beats, cursor, scroll, what gets designed), `rec.js` records it frame by frame, `comp.py` puts it on the monitor and lights the desk with the screen colour. Sites come from branch `claude/dakin-ad-handoff`.

Phone/voice episodes: `./build.sh episodes/NNN-name.js <workdir>` gives reel.mp4 and sheet.jpg. Put the recording, cut to the episode timing, at `<workdir>/vo.wav`; without it the result is a silent guide. Episode fields: see `episodes/001-mahfazti.js`; test frames with `node render.js <ep> <har> <out> 0,2.5,6`.

## Log
| Date | Episode | Instagram | TikTok | 24h views IG / TT | Skip % |
|---|---|---|---|---|---|
