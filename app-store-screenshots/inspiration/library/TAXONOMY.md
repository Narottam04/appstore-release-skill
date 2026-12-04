# Inspiration library: audience taxonomy

Each image is one Dribbble-style shot showing 3 to 5 store slides of one app.
Images are sorted by the app's **core audience**: who the app is for and what job it does for them, not by visual style. Style and vibe tags come later, in a separate index.

## Layout

- `_inbox/`: drop new images here, then follow the runbook in `references/inspiration-library-plan.md`.
- `_source/`: every original download. Never edit or delete.
- `_unique/`: one copy of each distinct shot, at the largest resolution. This is the set that gets sorted.
- `_rejected/`: shots dropped on review. Ingest skips their re-downloads.
- `by-audience/<category>/`: copies from `_unique/`. A shot that fits two or more audiences is copied into each folder.
- `manifest.csv`: one row per shot: `file,primary,also,app,summary`.
- `agy-brief-template.md`: the brief each sorting agent gets.

The scripts read the folder list from the table below (rows formatted `` | `folder` | ``). To add a category, add a row here and create the folder.

## Categories

| Folder | Core audience / job | Examples seen in the library |
| --- | --- | --- |
| `productivity` | Get work and life organized: tasks, planners, calendars, notes, AI note-takers, focus | Structured-style day planner, AI note-taking, voice notes, to-do |
| `education-learning` | Adults learning a skill or subject: languages, exams, courses, micro-learning, instruments, speaking | Language apps, DMV exam prep, guitar lessons, speech coach, micro-learning |
| `kids-family` | Parents and children: kids learning, reading, parenting guidance, family | Teach your child to read, parenting IQ, kids language games |
| `health-fitness` | Body: workouts, gym logs, sports, posture, AI coach, running | Workout tracker, padel scores, posture fix, AI fitness coach |
| `mental-wellness` | Mind: meditation, sleep, sober/quit trackers, journaling, habits, mood | Quit vaping, sobriety tracker, sleep stories, reflection journal |
| `food-nutrition` | Eating: calorie and macro tracking, meal scan, recipes, diets | AI calorie tracker, snap your meal, macro tracker |
| `dating` | Finding a romantic partner, dating help, AI wingman, rizz/reply help | Dating apps, AI wingman, reply generators for dating chats |
| `ai-companion` | Talking to AI characters: AI friend/girlfriend/boyfriend, roleplay, character chat | AI boyfriend, create your AI companion, AI character worlds |
| `social-community` | Connecting with friends and people: social maps, feeds, communities, fan apps | Friend location map, book community, post your fandom |
| `entertainment-media` | Consuming content: books, audiobooks, comics, stories, music, video, streaming | Audiobooks, interactive stories, music players |
| `games` | Playing: party games, mobile games, AI games, quizzes | Party impostor games, AI art game, guess-the-photo |
| `finance` | Money: investing, crypto, budgeting, banking, web3 | Invest with a friend, crypto analyst, web3 dApps |
| `shopping-fashion-beauty` | Buying and looking good: deals, wishlists, fashion, style, skincare, tanning | Deals up to 90% off, wishlist, style shops, tanning buddy |
| `creative-ai-tools` | Making things: AI art, photo/video editing, design, website builders, generators | AI art, design anything with AI, website builder |
| `travel-local` | Going places: trips, travel logs, local experiences, booking spots | Trip planner, travel passport, book experiences |
| `lifestyle-home` | Everyday life and hobbies at home: plants, pets, home, personal care routines | Plant identifier and care |
| `utilities` | Device and tool apps: alarms, screen mirroring, backup, scanners, VPN, cleaners | Loud alarm, screen mirror to TV, phone backup |
| `before-after` | Not an audience: a before → after comparison of one app's store screenshots, in one image. Learn what changed and why it's better | "Before / After" redesigns |
| `_needs-review` | Not a finished screenshot set: captures of an app's current store listing being critiqued, announcements, charts, logos, collages, or impossible to tell | Logos, election charts, "3000 followers" posts |

## Rules for sorting

0. **First decide what kind of image it is:**
   - **Finished screenshot set** (a designed set of store slides for one app): sort it by audience with the rules below.
   - **Before → after comparison** (the old and new set of the same app in one image, often labeled "Before" / "After"): primary `before-after`, no also folders. Put the app's audience in the summary, e.g. `"audience: finance. ..."`.
   - **Anything else** (a screenshot of an app's current App Store listing shown for critique, often with a "Screenshots iPhone iPad" header; announcements; charts; logos; memes; collages of many apps): primary `_needs-review`, no also folders. Start the summary with what it is.
1. Look at the image itself. Decide what the app is and who it is for.
2. Pick one **primary** folder: the audience a store browser would file this app under.
3. Add **also** folders only when a second audience is a real, strong fit (an AI language tutor with a character = `education-learning` + `ai-companion`; a party game for friends = `games` + `social-community`). Most shots have 0 or 1 also. Never more than 2.
4. Ignore visual style when choosing. A playful-looking finance app is still `finance`.
