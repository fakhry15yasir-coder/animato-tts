# Daily reel playbook (@designwithfakhry, Instagram + TikTok)

Goal: short comedy where the real demo site is the *stage*, never an ad about a website.

## Hard rules
- One reel a day. Never the same format two days running. Never reuse a joke, riff or end line.
- Sound: the owner's own recorded voice. No synthesized music or sound effects, no AI voice.
- Score hook, joke, twist, clean picture and voice honestly before showing anything. Anything you would mark down gets fixed first, not reported as a weakness afterwards.
- No recorded voice for an episode = it is not finished: do not post it, ask for the lines.
- Banned (already overused): phone in a hand, blurred end card, "اكتب X في الخاص" on screen, price list, "which one would you buy from", showcase montages.
- Site shown exactly as it is, from the live demo library: https://fakhrystudio.vercel.app/studio/demos
- Real joke first, Emirati Arabic, 10-16 s, motion and text on frame 0, a twist in the last 4 s, one light line about the shop owner's own site.
- Fetch a site once per episode (`fetch.js`). If it answers "BLOCKED", stop and use another day/site; do not work around it.
- Look at sheet.jpg and stills at full size before posting: text readable, nothing covered, joke lands. Fix or skip; never post a weak one.
- Caption: one funny line + a question people want to answer + "متجر تجريبي من تصميمي" + 3-4 hashtags. No invented clients, numbers or reviews.

## Formats (rotate)
1. **التنبيهات** something in the customer's life texts him while he browses (wallet, diet, sleep, old shoes).
2. **وقّف الفيديو** pause game: products spin fast, "the one you stop on is yours". Drives comments and rewatches.
3. **قروب المنتجات** the products gossip about the customer in a group chat ("رجع! رجع! سكتوا").
4. **التعليق الرياضي** live match commentary on a finger approaching the buy button.
5. **وثائقي** nature documentary: the "بس بشوف" customer in his natural habitat.
6. **محادثة الساعة ٣ الفجر** the shop owner sleeps, the site handles the weirdest customer.

## Next ideas
| # | Format | Site | Premise |
|---|---|---|---|
| 001 | 1 | دار العود | wallet begs him to leave, then falls for it: "خذ ثنتين" (picture done, waiting for voice) |
| 002 | 2 | قهوة هاوس | pause = your drink today, one of the options is "ماي" |
| 003 | 3 | خطوة | shoes argue over who he will wear, the old pair joins the chat |
| 004 | 4 | داكن | commentary on a dieter approaching chocolate |
| 005 | 6 | بتلة | 3 AM: he forgot the anniversary |
| 006 | 5 | شهدة | documentary: man reads honey page for 40 minutes |
| 007 | 1 | بيت المجلس | the diet texts him through the menu |

After 7 posts read the numbers (views, skip rate, shares) and make more of the best format, drop the worst.

## Build
`./build.sh episodes/NNN-name.js <workdir>` gives reel.mp4 and sheet.jpg. Put the recording, cut to the episode timing, at `<workdir>/vo.wav`; without it the result is a silent guide. Episode fields: see `episodes/001-mahfazti.js`; test frames with `node render.js <ep> <har> <out> 0,2.5,6`.

## Log
| Date | Episode | Instagram | TikTok | 24h views IG / TT | Skip % |
|---|---|---|---|---|---|
