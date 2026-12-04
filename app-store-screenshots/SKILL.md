---
name: app-store-screenshots
description: Plan, design and render App Store and Google Play screenshot sets (and later help-center, changelog and social images) from an app's real screens, with an agent-driven workflow - capture, style, five variations, review, iterate, export at exact store sizes. Use when the user asks to create, redesign, critique or export app store screenshots, ASO visuals, or device mockups.
---

# App Store screenshots

Screenshots are the biggest conversion lever on a store page. People skim images, they don't read descriptions. Treat each set as an **ad for the feeling of using the app**, not UI documentation.

This skill copies the groundwork of agent-first screenshot studios like Moon Jar. You describe the asset, the agent captures screens, styles them in a consistent look, offers five variations, files everything by product, keeps every version, and remembers preferences. Here that's done with files plus `scripts/render.py`.

Status: **initial version.** For inspiration, the only entry point is `inspiration/contact-sheets/INDEX.md`, with one contact sheet per audience folder.

## Workflow

### 1. Recall

Read `screenshots/<app>/brief.md` and `screenshots/<app>/preferences.md` in the project, if they exist. Preferences are notes the user gave earlier, for example "no device frames for this app" or "likes painted backgrounds". Apply them without being asked again.

### 2. Brief (write `screenshots/<app>/brief.md`)

- App, audience (from data if possible), category, price, and positioning (playful or professional).
- **Big idea:** one emotional frame for the whole set. Ellie's was "picture yourself having a calm day."
- **Brand:** colors, fonts (local files), mascot or illustration assets, logo.
- Competitors' current screenshots. Note what everyone does, so we can stand apart.
- Social proof available: real reviews, ratings, awards, press. Never invent any.

### 3. Storyboard (6 to 10 slides, the first 3 do most of the work)

For each slide write: the job (hook, core benefit, differentiator, proof, breadth, CTA), a caption of 3 to 6 words written as a benefit, the source screen, and a layout and effect from `references/style-catalog.md`. Order:

1. **Hook:** the outcome or feeling, with the hero screen.
2. **Core action:** the aha feature (for Ellie, the brain dump).
3. **Differentiator:** for Ellie, time boxing by dragging tasks onto the calendar.
4. **Proof:** a testimonial on the slide, a rating, or an award.
   5+. Breadth: other features, platforms, widgets, and a final brand or CTA slide.

Show the storyboard to the user before capturing anything.

### 4. Capture the source screens

- **iOS:** boot the simulator, load demo data, set a clean status bar (`xcrun simctl status_bar booted override --time 9:41 --batteryState charged --batteryLevel 100`), navigate, then run `xcrun simctl io booted screenshot out.png`. Use realistic, aspirational demo data with no real personal info. Blur or redact anything private.
- **Android:** turn on emulator demo mode, then `adb exec-out screencap -p > out.png`.
- **Web or desktop:** Playwright screenshots at 2x or 3x.
- Or import files the user provides. Never modify originals. Keep them in `screenshots/<app>/captures/`.

### 5. Style (write `screenshots/<app>/spec.json`, then render)

- Fill in the spec using `references/spec-format.md`. Start from `templates/example/spec.json`.
- Run: `python3 scripts/render.py screenshots/<app>/spec.json --out screenshots/<app>/v001 --targets iphone-6.9,play-phone`
- **Variations:** for the hero slide, render 5 distinct looks (different background family, layout and effect), using `--only 1` with five spec copies. Present them as a contact sheet. When the user picks one, generate "more like this" variants.
- **Inspiration (entry point: `inspiration/contact-sheets/INDEX.md`):** never load the library image by image. First read `INDEX.md`, pick the app's audience folder (plus one adjacent folder if useful, for example `ai-companion` next to `dating`), and view that folder's contact sheet (`inspiration/contact-sheets/<folder>.jpg`, every shot in one image, labeled by filename). From the sheet pick the 3 to 5 shots closest to the app's tone, then open only those at full size from `inspiration/library/by-audience/<folder>/`. Write two lines in `screenshots/<app>/history.md` on which techniques you're borrowing and why. Take techniques (composition, type scale, how proof is shown), never the layout or art wholesale. Re-read `preferences.md` afterwards, because the user's taste beats the library. Don't open `_source/`, `_unique/`, `TAXONOMY.md`, `manifest.csv` or the library runbook while making screenshots: they're for maintaining the library, not using it.

### 6. Review

- Look at every output image yourself. Check: caption readable at thumbnail size (view at about 15% scale), nothing cropped awkwardly, consistent style across the set, store-safe content.
- Build a contact sheet of the set for the user, at the same sizes as on the store.
- Run the checklist in `references/principles.md`.

### 7. Iterate and remember

- Each round goes to a new folder (`v001`, `v002`, ...) so nothing is lost. Add a line to `screenshots/<app>/history.md` saying what changed and why.
- When the user states a preference or corrects a shot, append it to `preferences.md`.

### 8. Export

- The required sizes are built into the renderer (`iphone-6.9`, `ipad-13`, `play-phone`, `play-tablet-10`). Verify current requirements in App Store Connect and Play Console.
- For localization, duplicate the spec per language, translate the captions, and re-render.

## Rules

- Use benefit captions, not feature names. "Plan a calm day" beats "Daily view".
- Use one idea per slide. Put a big caption in the top third.
- Keep a consistent system across the set: same type, caption position and background family.
- Show real UI (stores require the app to be shown). Mascots and illustrations support the UI, they don't replace it.
- Make the brand fit the audience. Professional audiences get calm and premium, playful audiences can go bold. Check the user's data.
- Use only real testimonials, ratings and awards. No "#1" claims you can't prove. No other companies' trademarks.
- Never copy another app's screenshot design or art. Learn the technique, then make your own.

## References

- `references/principles.md`: what makes screenshots convert, the before/after lesson, the checklist
- `references/style-catalog.md`: layouts, backgrounds, finishes, effects and devices, with when to use each
- `references/spec-format.md`: every spec.json field
- `inspiration/contact-sheets/INDEX.md`: **start here for inspiration.** One labeled sheet per audience folder
- `references/roadmap.md`: what's planned (help-center, changelog, social, video, the website screenshot skill)
- `inspiration/examples/`: before/after references
- `templates/example/`: a working spec, a sample screen and a rendered preview

## Maintaining the inspiration library (not for screenshot work)

Use this section **only** when the user asks to add, re-sort or remove inspiration references (for example "new images are in `_inbox`, update the library"). Don't read these files while creating, critiquing or exporting screenshots.

- `references/inspiration-library-plan.md`: how the library was built, how to categorize, and the step-by-step runbook (ingest, sort with agy through a subagent, verify, merge, rebuild sheets)
- `scripts/library.py`: ingest, dedupe, agent batches, verify, merge, check, reject
- `scripts/build_contact_sheets.sh`: rebuilds `inspiration/contact-sheets/` after the library changes
- `inspiration/library/TAXONOMY.md`, `manifest.csv`, `agy-brief-template.md`: the folder definitions, the shot list and the sorting agent's brief
