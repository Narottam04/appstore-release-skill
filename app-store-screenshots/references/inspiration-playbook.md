# Inspiration playbook: start from the library, never from a blank page

Rules for turning the inspiration library (708 finished sets, 18 folders) into a reference board for a new
app. They come from studying the contact sheets, mainly the 63 `before-after` shots, which show what real
redesigns changed and why those changes worked.

Entry point: `inspiration/contact-sheets/INDEX.md`. Sheet pages are `inspiration/contact-sheets/<folder>-<n>.jpg`.
Full-size files are `inspiration/library/by-audience/<folder>/<filename>`.

## 1. Pick folders from the category and the user's taste

| The app is... | Primary folder | Also look at |
| --- | --- | --- |
| planner, notes, tasks, calendar, AI note-taker | `productivity` | `utilities`, `ai-companion` |
| workouts, running, diet, habits, body | `health-fitness` | `food-nutrition`, `mental-wellness` |
| meditation, sleep, journaling, quitting, therapy | `mental-wellness` | `health-fitness` |
| banking, budgeting, investing, crypto, taxes | `finance` | `utilities` |
| friends, groups, events, location sharing, couples | `social-community` | `dating` |
| dating, matchmaking | `dating` | `social-community` |
| AI chat, characters, assistants | `ai-companion` | `creative-ai-tools`, `social-community` |
| AI photo, video, avatar, design tools | `creative-ai-tools` | `entertainment-media` |
| languages, exams, courses, kids' learning | `education-learning` | `kids-family`, `games` |
| games, puzzles, party games | `games` | `kids-family`, `entertainment-media` |
| music, video, books, podcasts, streaming | `entertainment-media` | `creative-ai-tools` |
| recipes, calorie tracking, grocery | `food-nutrition` | `health-fitness` |
| shopping, fashion, beauty, skincare | `shopping-fashion-beauty` | `lifestyle-home` |
| travel, maps, local discovery | `travel-local` | `social-community` |
| home, pets, plants, cars, hobbies | `lifestyle-home` | `utilities` |
| scanners, blockers, alarms, remotes, tools | `utilities` | `productivity` |
| kids and parents | `kids-family` | `education-learning` |

Then let the **user's taste** override the folder's habits. Taste words map to looks found in every folder:

| User says | Look for in the sheets |
| --- | --- |
| calm, premium, minimal | off-white or soft tint backgrounds, serif or thin sans captions, lots of air, one accent color |
| bold, loud, Gen Z, fun | saturated full-bleed color, condensed heavy type, stickers, faces, objects breaking the frame |
| playful, friendly | a mascot or character in every slide, rounded type, pastel or candy colors |
| dark, techy, pro | near-black backgrounds, neon or single bright accent, glowing UI |
| editorial, artsy | photography or ink illustration, serif captions, grayscale with one color |
| trustworthy, serious | white or brand-blue backgrounds, real numbers, ratings, partner logos |

When the user names an app they admire, find it in `INDEX.md` (search the app name) and start from it.

## 2. Build the reference board (the required step)

1. Read `INDEX.md`, view **every page** of the primary folder and page 1 of one adjacent folder.
2. Pick **4 to 6 shots**, each for a different reason. Don't pick 5 versions of the same look.
   - 1 or 2 **anchor** shots: closest to the target tone overall. These set the set's style.
   - 1 **hook** shot: the best first slide you saw for this kind of app.
   - 1 **proof** shot: a strong way to show ratings, users, press or reviews.
   - 1 **wildcard**: from another folder, for a technique this category rarely uses (that's where standing out comes from).
3. Open only those shots at full size. For each, note exactly what to borrow.
4. View `before-after` pages 2 to 4 once per project and check your plan against the lessons in section 3.
5. Write the board into `screenshots/<app>/brief.md` under `## Reference board`:

```
## Reference board
| Ref | File | Borrow | Use on |
| --- | --- | --- | --- |
| A anchor | productivity/2024-11-01_1852274462965846273_4.jpg | pastel single-color system, serif caption, laurels row | whole set |
| B hook | health-fitness/2024-12-05_1864595609266868666_4.jpg | athlete photo breaking out of the device | slide 1 |
| C proof | dating/2025-07-09_1942870602844692591_1.jpg | "100% verified" badge on a real profile | slide 4 |
| D wildcard | games/2025-09-15_1967512767201767931_1.png | press quotes as a full slide | slide 5 |
```

6. In the storyboard, every slide names its reference letter (or "own"). A set with no references isn't ready to render.

**Copy the structure, ship an original.**
- **The study may copy closely:** composition, layout, type scale, caption rhythm, device size and angle,
  how proof is shown, how components pop out. It's a private draft, built with the app's own UI and brand
  (SKILL.md step 8).
- **Never copied, even in the study:** another app's art, photos, mascot, wording, brand colors or logos.
- **What ships:** the anchor plus a second reference plus the app's own world and components, pushed until
  it looks like nothing in the library.

## 3. What the before→after redesigns teach (apply these by default)

Seen again and again on the `before-after` pages:

1. **The caption becomes a headline.** 2 to 5 words, huge, filling the top third ("Fish ID App", "Your Tanning
   Buddy", "Start to Speak"). Small grey sentences above tiny phones are the most common "before".
2. **Add a character or a face.** Mascots (a fox, a bee, a robot), an illustrated hero, a tutor or founder
   portrait, or a real person using the app. Sets with only UI looked generic before; a face gives the
   viewer someone to feel with.
3. **Break the frame.** Objects, people and stickers overlap the device and the slide edges. A 3D house next
   to an annotated photo, a fish leaping out of a camera view, a hand holding the phone.
4. **One world across the set.** A panoramic background running across all slides (a football pitch, a
   jungle, a landscape, a pastel field), so the row reads as one poster in search results.
5. **Theme the world to the emotional frame.** Gamified fitness became an anime "level up" world, a study app
   became a jungle adventure, a sun app went warm orange. Pick a world that matches the feeling, not the
   feature list.
6. **Strong, saturated brand color** instead of generic dark or white screens. One dominant color plus one
   accent beats many.
7. **Proof up front.** Ratings, user counts, "Editors' Choice" laurels, press logos, pass rates sit on slide 1
   or 2, not last. Only real numbers (see compliance).
8. **Zoom what matters.** A callout lifting one UI element (a result card, a chat bubble, a score) out of the
   screen, bigger than life, so the benefit reads at thumbnail size.
9. **Show the outcome, not the menu.** "Plan your day easily" with a finished day beats "Timeline view".
10. **Fewer, louder words per slide.** One idea per slide; the screen proves the caption.

Counter-lesson: some redesigns went *calmer* (Ellie, uxcel): more air, a single illustration, editorial
type. Loud isn't the goal; **clear and distinctive at thumbnail size** is.

## 4. Category conventions (from the sheets)

Use these to know what the category expects, then break one convention on purpose to stand out.

- **productivity:** one soft brand color (pink, lilac, sky) or bold blue; real UI large and readable; AI features
  shown as before/after text (recording → summary); cross-device slides (Mac, Watch, iPad); press logos
  and "App of the Day" laurels. Standouts add a hand-drawn character (Maple, the ADHD inventory app).
- **health-fitness:** real athletes and bodies, often cut out and overlapping the phone; watch screens and
  partner logos (Garmin, Strava) as proof; coach faces; dark plus neon for intense training, light and airy
  for wellness; transformation numbers.
- **mental-wellness:** two families: calm (night blues and purples for sleep, beige editorial for journaling,
  ink illustrations, nature photos) and bold-playful (quit-smoking apps with pink, stickers, chunky type).
  Gentle verbs: ease, calm, reset.
- **finance:** big real numbers on screen (balances, savings), charts trending up, 3D coins and objects,
  confident saturated color (purple, lime, orange), trust markers. Footnote any performance figure.
- **social-community:** people's faces everywhere, chat bubbles and stickers floating out of the UI, maps
  with avatars, condensed Gen Z type, panoramic collage backgrounds.
- **dating:** attractive real-looking people, verification badges, warm pinks and reds or editorial photo
  looks, script accents ("perfect match"), a cheeky character works (a devil, a heart).
- **education-learning:** progress and outcome numbers (pass rate, "x10 speed", day streaks), a mascot or a
  tutor face, quiz cards zoomed out of the screen, bright confident color.
- **games:** the actual gameplay large, chunky loud type, characters and mascots, prizes and stakes; minimal
  puzzle games go the other way: cream backgrounds, serif type, review quotes as slides.
- **utilities:** one problem → instant result per slide; big numbers (40+, 3x, 60%); laurels and awards;
  premium dark or high-contrast yellow or blue; a funny character for consumer tools (the alarm pillow).
- **ai-companion, creative-ai-tools, entertainment-media, food-nutrition, kids-family, lifestyle-home,
  shopping-fashion-beauty, travel-local:** view their sheets; same method. Before→after examples for AI
  companions (Peer, Daimon) show a mascot and saturated color beating dark generic UI.

## 5. Push the creativity (after the board, before the storyboard)

Write 3 one-line **concepts** in `brief.md`, each combining the big idea, a world and a character:

- "A calm sunrise field across all slides, a sleepy fox mascot waking up as the day gets planned."
- "Bold lime panorama, giant numbers, coins and receipts bursting out of the phone."
- "Editorial ink illustrations, cream paper, serif headlines, one red accent."

Render the hero slide for each concept (plus 2 more variations of the strongest), show them side by side,
and let the user choose before building the full set. Then commit to one system for the whole set.

## 6. Library shots that are good starting points

Verified from the sheets (folder/filename):

| Folder | File | Why |
| --- | --- | --- |
| productivity | `2024-11-01_1852274462965846273_4.jpg` | pastel one-color system, press proof, real UI large |
| productivity | `2025-05-19_1924579063156330945_1.jpg` | hand-drawn character + editorial type, calm and distinctive |
| productivity | `2024-11-01_1852274462965846273_1.jpg` | AI voice notes: recording → summary story, feature list slide |
| health-fitness | `2024-12-05_1864595609266868666_4.jpg` | athlete breaking the frame, watch, partner logos |
| health-fitness | `152ad534c101b2447868ce38a13dbda6.webp` | mascot companion talking through chat bubbles |
| finance | `2025-08-12_1955193552604205330_1.jpg` | subscriptions in space: one world, big savings number |
| finance | `2025-10-06_1975124899665731839_2.jpg` | lifestyle photo + giant headline for a split-bill app |
| mental-wellness | `2025-01-10_1877641582868152803_1.jpg` | ink illustration metaphor, editorial serif, laurels |
| mental-wellness | `2025-05-16_1923457122315956365_5.jpg` | nature photography world, green brand, calm |
| mental-wellness | `2024-12-24_1871480955187437688_1.jpg` | bold playful quit-habit look, stickers, chunky type |
| social-community | `0005ac0b4888ebcf95f53b594a88824c.webp` | map + faces + huge italic headline |
| social-community | `2024-11-14_1856985492417585393_1.jpg` | grayscale editorial collage |
| dating | `2025-07-28_1949757495507038499_2.jpg` | character mascot + verification as proof |
| dating | `2025-09-04_1963528488914436302_2.jpg` | photographic editorial, huge script headline |
| education-learning | `2025-08-13_1955553926364962887_1.jpg` | jungle world, x10 speed proof, quiz cards |
| education-learning | `0ef5f32d854e9b4ac67a64556fe60c18.webp` | illustrated tutor portrait, giant "60 days" |
| games | `2025-09-15_1967512767201767931_1.png` | review quotes as slides, minimal puzzle look |
| games | `2025-07-30_1950481553529958808_2.jpg` | loud color blocks, mascot with speech line |
| utilities | `2024-11-15_1857347907533566378_1.jpg` | dark premium, camera → instant answer |
| utilities | `2026-04-03_2039991069799334052_2.jpg` | yellow/black, funny character, big alarm time |
| before-after | `2026-02-16_2023336842704412862_1.jpg` | plain green → jungle world, mascot, x10 proof |
| before-after | `2026-05-18_2056299051096895666_1.jpg` | dark UI → warm orange, people, huge type |

These are starting points, not a shortlist: always look at the full folder sheets too.
