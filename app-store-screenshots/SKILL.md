---
name: app-store-screenshots
description: Plan, design and render production-ready App Store and Google Play screenshot sets for the user's app - short intake, study of the app's codebase, a reference board built from a 700-set inspiration library, generated characters and illustrations (agy / Nano Banana), real captured UI, code-rendered slides at exact store sizes, five variations, compliance review, iterate, export. Use when the user asks to create, redesign, critique or export app store screenshots, ASO visuals, or device mockups.
---

# App Store screenshots

Screenshots are the biggest conversion lever on a store page. People skim images, they don't read
descriptions. Treat each set as an **ad for the feeling of using the app**, not UI documentation.

Three rules shape everything below:

1. **Know the app before designing.** A short intake, then read the codebase for screens, brand and copy.
2. **Never start from scratch.** Every set starts from a reference board picked from the inspiration library
   (`inspiration/contact-sheets/INDEX.md`), then pushes past it to something the library doesn't contain.
3. **agy draws assets, code builds slides.** Characters, illustrations, props and backgrounds come from agy
   (image model Nano Banana) through a subagent. Layout, type, devices, real UI, effects and export are
   code (`scripts/render.py`, ImageMagick). Never generate a finished slide, text, a device or app UI.

All work for one app lives in the user's project under `screenshots/<app>/`:
`brief.md`, `preferences.md`, `history.md`, `captures/`, `assets/` (+ `assets/raw/`, `ASSETS.md`),
`spec.json`, `v001/`, `v002/`...

## Workflow

### 1. Recall

Read `screenshots/<app>/brief.md`, `preferences.md` and `history.md` if they exist. Apply saved preferences
("no device frames", "likes painted backgrounds") without being asked again. If a brief exists, skip to
what's still missing.

### 2. Intake (ask once, keep it short)

Ask the user in one message, with sensible defaults offered so they can answer fast:

- App name, and the one sentence a happy user would say about it
- Who it's for (and their age range), and the store category
- Platforms: iPhone, iPad, Android phone, Android tablet
- Tone and taste: pick words (calm, premium, bold, playful, techy, editorial...) and any apps whose
  screenshots they love
- Proof they really have: rating, reviews, user count, awards, press, testimonials (with sources)
- Must-show features, and anything to avoid
- Character: an existing mascot, a new one to generate, real people, or none
- Languages to localize into

Don't ask what the codebase can answer (features, screens, colors, fonts, copy).

### 3. Study the codebase (write `screenshots/<app>/brief.md`)

Read the project yourself (or with an Explore subagent for big repos). Find and note:

- **Screens and navigation:** routes, screens, tabs (`app/`, `screens/`, `pages/`, navigation config,
  SwiftUI views, Compose screens, storyboards). List each screen with what it shows.
- **The aha feature and differentiators:** what the app does that others don't. Look at onboarding, paywall
  copy, README, store listing text, release notes.
- **Brand:** color tokens and theme files, fonts (local files to reuse), logo, app icon, existing mascot or
  illustrations in assets.
- **Copy voice:** strings files, onboarding and paywall wording.
- **How to run it with demo data:** seed or fixture files, mock modes, debug flags, simulator or emulator
  setup.

Then write `brief.md`: app, audience, category, platforms, positioning, brand (colors as hex, fonts,
assets), feature list ranked by appeal, proof with sources, **big idea** (one emotional frame for the whole
set, e.g. "picture yourself having a calm day"), and competitors (what everyone in the category does).

### 4. Reference board (mandatory, from the library)

Follow `references/inspiration-playbook.md`:

- Read `inspiration/contact-sheets/INDEX.md`. From the category and the user's taste words, choose the
  primary folder and one adjacent folder.
- View **every page** of the primary folder's sheet (`<folder>-1.jpg`, `-2.jpg`...) and page 1 of the
  adjacent one, plus `before-after` pages 2 to 4 once per project.
- Pick 4 to 6 shots with different jobs (anchor, hook, proof, wildcard), open only those at full size from
  `inspiration/library/by-audience/<folder>/`, and write the `## Reference board` table into `brief.md`:
  file, what to borrow, which slide.
- Write **3 concepts** (big idea + world + character) inspired by the board but not copying any reference.

Borrow techniques (composition, type scale, how proof is shown, where the character sits), never another
app's art, layout wholesale, wording or brand. Re-read `preferences.md` afterwards: the user's taste beats
the library.

Don't open `_source/`, `_unique/`, `_rejected/`, `TAXONOMY.md`, `manifest.csv` or the library runbook here:
they're for maintaining the library, not using it.

### 5. Storyboard (6 to 10 slides, the first 3 do most of the work)

For each slide write: the job, a caption of 2 to 6 words written as a benefit, the source screen, the
layout and effect (`references/style-catalog.md`), the assets it needs, and its **reference letter** from the
board (or "own"). Order:

1. **Hook:** the outcome or feeling, the hero screen, the character, proof if strong.
2. **Core action:** the aha feature.
3. **Differentiator:** what competitors can't show.
4. **Proof:** rating, users, award, press, or a real testimonial.
5. and on: **Breadth:** other features, platforms, widgets, integrations; optionally a final brand slide.

Apply the before→after lessons by default: headline-size captions, a character or a face, objects breaking
the frame, one world across the set, saturated brand color, zoomed callouts on what matters.

Show the concepts and storyboard to the user before capturing or generating anything.

### 6. Generate assets (agy subagent)

Follow `references/asset-generation.md`. Only for things code can't draw: the mascot and its poses,
illustrations, 3D-style props, stickers, painted or photographic backgrounds, panoramas.

- Mascot first: generate it, show the user, get approval, then generate poses as "the same character as
  <file>".
- One shared style block per batch (style, palette from the brief, lighting, plain background, no text, no
  UI) so everything matches.
- Post-process in code: cut out, trim, slice panoramas. Log every asset with its prompt in
  `assets/ASSETS.md`.

### 7. Capture the real screens

- **iOS:** boot the simulator, load demo data, set a clean status bar
  (`xcrun simctl status_bar booted override --time 9:41 --batteryState charged --batteryLevel 100`),
  navigate, then `xcrun simctl io booted screenshot out.png`.
- **Android:** turn on emulator demo mode, then `adb exec-out screencap -p > out.png`.
- **Web or desktop:** Playwright screenshots at 2x or 3x.
- Or import files the user provides. Never modify originals. Keep them in `screenshots/<app>/captures/`.

Use realistic, aspirational demo data (full calendars, good numbers, believable names) with no real personal
info. The screen must prove the caption.

### 8. Build the slides in code (write `spec.json`, then render)

- Fill in the spec using `references/spec-format.md`, starting from `templates/example/spec.json`. Place
  generated assets with `mascot` or `objects` (front or `behind: true` the device), backgrounds with
  `background: {type: image}`.
- Render: `python3 scripts/render.py screenshots/<app>/spec.json --out screenshots/<app>/v001 --targets iphone-6.9,play-phone`
  (needs `pip install playwright pillow` and `playwright install chromium` once).
- **Variations:** render the hero slide in 5 distinct looks (the 3 concepts plus 2 variants of the
  strongest) with `--only 1` and five spec copies. Show them as a contact sheet. When the user picks one,
  build the full set in that system and offer "more like this" variants.

### 9. Review (look at every image yourself)

- Thumbnail test: view the set at about 15% scale. Caption readable? Hook clear in one second? Would it stand
  out in the category sheet you studied? Put it next to the reference board shots and compare honestly.
- Craft: nothing cropped awkwardly, consistent type, caption position and background family, assets cut
  cleanly, no generated text or fake UI anywhere.
- Run `references/store-compliance.md` (real UI, real proof, Play caption variant without "#1"/"Free"/
  "Download", store-correct frames, exact sizes) and the checklist in `references/principles.md`.
- Build a contact sheet of the set for the user.

### 10. Iterate and remember

- Each round goes to a new folder (`v001`, `v002`, ...) so nothing is lost. Add a line to `history.md`
  saying what changed and why.
- When the user states a preference or corrects a shot, append it to `preferences.md`.

### 11. Export

- Sizes are built into the renderer (`iphone-6.9`, `iphone-6.5`, `ipad-13`, `play-phone`,
  `play-tablet-10`). Verify current requirements in App Store Connect and Play Console.
- Export the App Store and Play sets separately when captions or frames differ.
- For localization, duplicate the spec per language, translate the captions, re-render, and check that long
  words still fit.

## Rules

- Benefit captions, not feature names. "Plan a calm day" beats "Daily view".
- One idea per slide. Big caption in the top third.
- One system across the set: same type, caption position, background family and character style.
- Show real UI captured from the app. Characters and illustrations support the UI, they never replace it.
- Fit the brand to the audience: professional audiences get calm and premium, playful ones can go bold.
- Only real testimonials, ratings, awards and numbers, with sources. No unprovable "#1". No other companies'
  trademarks unless the app really integrates with them.
- Never copy another app's screenshot design or art. Learn the technique from the board, then make your own.
- agy generates image assets only; everything else is code.

## References

- `inspiration/contact-sheets/INDEX.md`: **start here for inspiration.** Labeled sheet pages per audience
  folder, plus `before-after`
- `references/inspiration-playbook.md`: how to pick folders, build the reference board, the before→after
  lessons, category conventions, starting-point shots
- `references/asset-generation.md`: running agy for characters and illustrations, the brief template,
  cutting out and logging assets
- `references/store-compliance.md`: App Store and Google Play rules to check before export
- `references/principles.md`: what makes screenshots convert, the checklist
- `references/style-catalog.md`: layouts, backgrounds, finishes, effects and devices, with when to use each
- `references/spec-format.md`: every spec.json field
- `references/roadmap.md`: what's planned (help-center, changelog, social, video, the website screenshot skill)
- `inspiration/examples/`: before/after references
- `templates/example/`: a working spec, a sample screen and a rendered preview

## Maintaining the inspiration library (not for screenshot work)

Use this section **only** when the user asks to add, re-sort or remove inspiration references (for example
"new images are in `_inbox`, update the library"). Don't read these files while creating, critiquing or
exporting screenshots.

- `references/inspiration-library-plan.md`: how the library was built, how to categorize, and the
  step-by-step runbook (ingest, sort with agy through a subagent, verify, merge, rebuild sheets)
- `scripts/library.py`: ingest, dedupe, agent batches, verify, merge, check, reject
- `scripts/build_contact_sheets.sh`: rebuilds `inspiration/contact-sheets/` after the library changes
- `inspiration/library/TAXONOMY.md`, `manifest.csv`, `agy-brief-template.md`: the folder definitions, the
  shot list and the sorting agent's brief
