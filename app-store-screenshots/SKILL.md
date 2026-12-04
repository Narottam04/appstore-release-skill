---
name: app-store-screenshots
description: Plan, design and render production-ready App Store and Google Play screenshot sets for the user's app - short intake, study of the app's codebase, a reference board picked with the user from a 700-set inspiration library, a close study copy of the anchor reference evolved into an original, app components rebuilt in code and staged big, real UI captured with dummy data, generated environments and characters (agy / Nano Banana), deliberate device placement, panorama and mixed set structures, code-rendered slides at exact store sizes, compliance review, iterate, export. Use when the user asks to create, redesign, critique or export app store screenshots, ASO visuals, or device mockups.
---

# App Store screenshots

Screenshots are the biggest conversion lever on a store page. People skim images, they don't read
descriptions. Treat each set as an **ad for the feeling of using the app**, not UI documentation.

Five rules shape everything below:

1. **Know the app before designing.** A short intake, then read the codebase for screens, brand and copy.
2. **Never start from scratch: copy, then make it original.** Every set starts from a reference board picked
   from the inspiration library (`inspiration/contact-sheets/INDEX.md`), ideally with the user. Rebuild the
   anchor reference closely with the app's own content to reach its quality. Then change it until it's the
   app's own and contains something the library doesn't (step 8).
3. **agy draws assets, code builds slides.** Characters, illustrations, props and backgrounds come from agy
   (image model Nano Banana) through a subagent. Layout, type, devices, real UI, rebuilt components, effects
   and export are code (`scripts/render.py`, HTML, ImageMagick). Never generate a finished slide, text, a
   device or app UI with agy.
4. **Show the product big, not just screenshots.** Rebuild the app's key components in code from its own
   source and stage them large on the slide (step 8). Captured screens support them, they don't carry the set.
5. **Dummy data, never the user's.** When screens depend on user data, feed the build realistic dummy
   values and capture that (step 7). Never the user's real data or the app's database.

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
  setup. Look for the project's own run instructions (README, CLAUDE.md or AGENTS.md, scripts, launch
  configs) and follow them over the generic commands in step 7: projects often start their emulator or dev
  server in their own way.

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
- **Let the user pick.** Send the user the primary folder's sheet pages and your shortlist, and ask which
  sets they like. A set they point at becomes the anchor, even over your own pick: the user's eye is the
  best filter against a set that looks generic or AI-made. If they don't answer, go on with your board.
- Write **3 concepts** (big idea + world + character), each built on a different anchor or blend from the
  board.

Re-read `preferences.md` afterwards: the user's taste beats the library.

Don't open `_source/`, `_unique/`, `_rejected/`, `TAXONOMY.md`, `manifest.csv` or the library runbook here:
they're for maintaining the library, not using it.

### 5. Storyboard (6 to 10 slides, the first 3 do most of the work)

For each slide write:
- the job;
- a caption of 2 to 6 words, written as a benefit;
- the source screen;
- the **component to rebuild** and show big;
- the **device placement** and why;
- the layout and effect (`references/style-catalog.md`);
- the assets it needs;
- its **reference letter** from the board (or "own").

Order:

1. **Hook:** the outcome or feeling, the hero screen, the character, proof if strong.
2. **Core action:** the aha feature.
3. **Differentiator:** what competitors can't show.
4. **Proof:** rating, users, award, press, or a real testimonial. Google Play doesn't allow rankings,
   awards or testimonials in screenshots. Give this slide a Play variant (for example a trust or privacy
   slide), and keep the proof for the App Store set.
5. and on: **Breadth:** other features, platforms, widgets, integrations; optionally a final brand slide.

Apply the before→after lessons by default:
- headline-size captions;
- a character or a face, or the app's own hero component in that role when a generated person would look AI-made;
- objects breaking the frame;
- one world across the set;
- saturated brand color;
- zoomed callouts on what matters.

Show the concepts and storyboard to the user before capturing or generating anything.

### 6. Generate assets (agy subagent)

Follow `references/asset-generation.md`. Only for things code can't draw: the mascot and its poses,
illustrations, 3D-style props, stickers, painted or photographic backgrounds, panoramas. Prefer
environments (sky, clouds, landscapes) to generated people and objects: those often look AI-made. Read
"What to generate, what to avoid" in that file.

- Mascot first: generate it, show the user, get approval, then generate poses as "the same character as
  <file>".
- One shared style block per batch (style, palette from the brief, lighting, plain background, no text, no
  UI) so everything matches.
- Post-process in code: cut out, trim, slice panoramas. Log every asset with its prompt in
  `assets/ASSETS.md`.

### 7. Capture the real screens

- **Status bar:** both stores are strict about the top bar (time, signal, battery). Hide it by default:
  crop it off, or let the UI run to the top. Where one shows, it must be clean: 9:41, full signal, full
  Wi-Fi and full battery, no carrier, no notifications, no debug labels. Never put an Android status bar
  in an iPhone set. See "Status bar" in `references/store-compliance.md`.
- **iOS:** boot the simulator, load demo data, set a clean status bar
  (`xcrun simctl status_bar booted override --time 9:41 --dataNetwork wifi --wifiBars 3 --cellularBars 4 --batteryState charged --batteryLevel 100`),
  navigate, then `xcrun simctl io booted screenshot out.png`. iPhone sets need iOS captures.
- **Android:** turn on emulator demo mode with full icons and no notifications, then
  `adb exec-out screencap -p > out.png`:
  ```
  adb shell settings put global sysui_demo_allowed 1
  adb shell am broadcast -a com.android.systemui.demo -e command enter
  adb shell am broadcast -a com.android.systemui.demo -e command clock -e hhmm 0941
  adb shell am broadcast -a com.android.systemui.demo -e command battery -e level 100 -e plugged false
  adb shell am broadcast -a com.android.systemui.demo -e command network -e wifi show -e level 4
  adb shell am broadcast -a com.android.systemui.demo -e command network -e mobile show -e level 4 -e datatype none
  adb shell am broadcast -a com.android.systemui.demo -e command notifications -e visible false
  ```
  Turn it off afterwards (`-e command exit`).
- **Web or desktop:** Playwright screenshots at 2x or 3x.
- Or import files the user provides. Never modify originals. Keep them in `screenshots/<app>/captures/`.

Use realistic, aspirational demo data (full calendars, good numbers, believable names) with no real personal
info. The screen must prove the caption.

**Apps that depend on user data** (health, finance, accounts, synced content, anything empty on a fresh
install): use dummy data, never the user's own data or the app's database.

1. Use the app's own demo or seed mode if it has one.
2. Otherwise write dummy input values (for example 60 days of sleep and heart-rate records) and run them
   through the app's own calculation code, so the scores on screen are what the app would really show.
3. Feed the result to a debug build through a temporary, clearly named shim (for example
   `screenshot-demo.ts`) at the point where the UI reads its state. Don't write to storage or the database.
4. Also override anything that would show a warning on screen (stale-sync banners, "incomplete import",
   empty states, dev-only labels).
5. Capture, then remove the shim completely. Restore any edited file byte for byte (compare a hash with a
   copy saved before editing). Grep that no reference remains, and leave the user's own uncommitted
   changes alone.
6. Note in `brief.md` that the captures use dummy data and how it was produced.

### 8. Build the slides in code (write `spec.json`, then render)

- Fill in the spec using `references/spec-format.md`, starting from `templates/example/spec.json`. Place
  generated assets with `mascot` or `objects` (front or `behind: true` the device), backgrounds with
  `background: {type: image}`.
- Render: `python3 scripts/render.py screenshots/<app>/spec.json --out screenshots/<app>/v001 --targets iphone-6.9,play-phone`
  (needs `pip install playwright pillow` and `playwright install chromium` once).
- **Copy first, then make it original.** Rebuilding a strong reference closely is the fastest way to reach
  its level. Stopping there is not allowed.
  1. **Study copy.** Rebuild the anchor reference's slide structure as closely as you can, using the app's
     own UI, dummy data, brand colors and captions. Match its composition, type scale and weight, caption
     position, device size, angle and crop, background treatment, and how components pop out. Render the
     hero and one more slide into `draft/study/`. Compare them side by side with the reference at thumbnail
     size, and fix them until they hold up.
  2. **Make it original.** Change the study until no one could mistake it for the reference:
     - the world and background come from the app's own big idea;
     - the hero object is one of the app's own components;
     - a second reference's technique is blended in, plus the wildcard;
     - the palette, type and voice are the app's;
     - at least one idea is not found anywhere in the library.

     Example from LOOP: copying a black giant-numbers workout set led to one day of sky running from
     sunrise to night, with LOOP's score rings rising as the sun.
  3. **Ship only the original.** The study stays in `draft/` and is never exported. Never use the
     reference's art, photos, mascot, illustrations, wording, logos or brand colors, not even in the study.
  4. **Log it.** In `history.md`, note which reference was copied and what changed to make it original.
- **Rebuild components, don't just frame screenshots.** A captured screen shrunk into a phone is small and
  generic. For each slide, find the one component that proves the caption (a score ring, a progress card, a
  chart, a chat answer, a set logger), open its source file, and rebuild it in HTML/CSS/SVG with the same
  labels, colors, icons, shapes and data the app shows. Then stage it big and creatively:
  - popped out of the phone and larger than life;
  - turned into the hero object (for example score rings rising like a sun);
  - as giant numbers;
  - as floating glass cards and chips around a device;
  - on its own, with no phone at all.

  Use the same dummy values as the captures, so slides and screens agree. Use a captured screen behind or
  beside it where the whole screen helps. Rebuilt components must stay faithful: never invent a feature,
  label or number the app doesn't produce. Keep a real captured screen on some slides (see
  `references/store-compliance.md`). When the renderer's layouts can't express a slide, write the slide as
  HTML (a small generator script in `screenshots/<app>/vNNN/src/`) and screenshot it at the store size with
  headless Chromium or Edge.
- **Place the product per slide, on purpose.** Before building, add one line per slide to the storyboard:
  where the device sits and why, given what the slide says. For example:
  - a sleep slide might have the phone lying back under a moon;
  - a workout slide might have it tilted mid-action;
  - a privacy slide might have no device at all.

  Avoid repeating one centred phone on every slide. The patterns to draw from are in "Device staging" in
  `references/style-catalog.md`: tilt, crop at the edge, span a boundary, pop components out, rise out of
  the scenery, no device, paired devices. It also lists their limits. Treat them as a palette, not a recipe,
  and invent a placement when a slide's idea calls for one.
- **Variations:** render the hero slide in 5 distinct looks (the 3 concepts plus 2 variants of the
  strongest) with `--only 1` and five spec copies. Show them as a contact sheet. When the user picks one,
  build the full set in that system and offer "more like this" variants.
- **Set structures (2 to 3, from the same look and content):** once the look is chosen, don't stop to ask
  which structure to use. Build the full set in 2 or 3 structures that differ in how the slides relate,
  show them side by side, and let the user pick or mix:
  - **Panorama:** the whole set is one wide scene, sliced into slides. The background, scenery and at
    least one device cross slide boundaries.
  - **Mixed:** each slide is composed on its own, with its own placement. Use a panorama link only where
    two slides belong together (for example "log it" → "see progress").
  - **A third structure of your choosing:** whatever suits this app, for example all standalone with no
    devices, hand-held phones, or a split hero.

  The structures share captions, components and dummy data, so one generator with a mode switch can make
  all of them. Within each structure, every slide's composition stays open: don't make the structures
  copies of each other with different cropping.

### 9. Review (look at every image yourself)

- Thumbnail test: view the set at about 15% scale. Caption readable? Hook clear in one second? Would it stand
  out in the category sheet you studied? Put it next to the reference board shots and compare honestly.
- Craft: nothing cropped awkwardly, consistent type, caption position and background family, assets cut
  cleanly, no generated text or fake UI anywhere.
- **Does it look AI-made?** Glossy generated people, chrome logo objects, abstract glow ribbons and
  over-lit renders read as AI and cheapen the set. Generated *environments* (sky, clouds, landscapes,
  textures) read as real. So do real UI and components rebuilt from the app. If a generated subject
  dominates a slide, replace it with the app's own component, or with a real-looking environment.
- Run `references/store-compliance.md` and the checklist in `references/principles.md`. The compliance
  file covers:
  - app in use on more than half the slides;
  - a clean or hidden status bar;
  - no prices;
  - a Play variant without rankings, awards, testimonials, "Free" or calls to action;
  - store-correct frames: the App Store set frameless or with Apple bezels as is, the Play set with no
    iPhone frame;
  - exact sizes.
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
- Show real UI: key components rebuilt in code from the app's source and shown big, backed by captured
  screens. Characters and illustrations support the UI, they never replace it.
- User-data apps are shown with dummy data run through the app's own logic, never the user's data or
  database. Remove every temporary shim after capture.
- Fit the brand to the audience: professional audiences get calm and premium, playful ones can go bold.
- Only real testimonials, ratings, awards and numbers, with sources. No unprovable "#1". No other companies'
  trademarks unless the app really integrates with them. No prices anywhere.
- Status bars hidden, or clean (9:41, full icons, no carrier, no notifications). Each store's set shows
  only its own platform.
- Copy a reference's structure in a private study, then ship only an original that has moved past it. Never
  use another app's art, photos, mascot, wording, logos or brand colors.
- Let the user pick from the sheets. Their eye beats the agent's pick.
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
