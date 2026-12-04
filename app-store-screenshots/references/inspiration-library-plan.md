# The inspiration library: how it's built and how to grow it

> **Maintenance only.** Read this file only when adding, re-sorting or removing inspiration references. Don't read it while creating screenshots: for that, `SKILL.md` step 5 and `inspiration/contact-sheets/INDEX.md` are all you need.

Goal: a categorized folder of strong screenshot sets that the agent reviews before styling, so output reaches the level of The Screenshot First Company. The agent only ever sees a small, relevant slice of it, never the whole library.

**Adding more images later?** Jump to [Runbook: add new images](#runbook-add-new-images). The short version for Claude: *"New images are in `inspiration/library/_inbox/`. Update the library by following `references/inspiration-library-plan.md`."*

## Principle: folders first, index second

Dumping every image (or one giant JSON describing them all) into the agent's context is noise. So the library is built in layers:

1. **Phase 1, done: audience folders + contact sheets.** Every shot is sorted by the app's core audience into `by-audience/<category>/`. A shot that fits two audiences is copied into both. Each folder gets one labeled contact sheet. The agent views one sheet, picks 3 to 5 shots, and opens only those.
2. **Phase 2, next: per-folder vibe index.** One small index inside each audience folder that tags its shots by tone, background, layout, typography and effects. Built one folder at a time, so each index stays short.
3. **Phase 3, later: search.** Only if the library grows past a few hundred shots: image embeddings (for example CLIP) for "find shots that look like this", stored per folder. Not needed at the current size.

## Layout

```
app-store-screenshots/
  inspiration/
    contact-sheets/          ENTRY POINT for the skill: INDEX.md + one labeled sheet per folder (generated)
    library/
      TAXONOMY.md            the 18 audience folders and the sorting rules
      manifest.csv           one row per unique shot: file,primary,also,app,summary
      agy-brief-template.md  the brief each sorting agent gets ({{placeholders}} filled by ingest)
      _inbox/                DROP NEW IMAGES HERE
      _source/               every original download, never edited or deleted
      _unique/               one copy per distinct shot, at the largest resolution
      _rejected/             shots dropped on review (ingest skips their re-downloads)
      _work/run-<date>/      one folder per sorting run: batches, prompts, agent manifests, logs
      by-audience/<folder>/  copies from _unique/, one folder per audience
  scripts/
    library.py               ingest | verify <run> | merge <run> | check | reject <file>...
    build_contact_sheets.sh  rebuilds inspiration/contact-sheets/
```

Tools needed: ImageMagick 7 (`magick`), the Windows `py` launcher (or `python3`), and the Antigravity CLI (`agy`) for sorting.

## How the first library was built (2026-12-04)

1. **Collected** 244 downloads from The Screenshot First Company's Dribbble (each image is one shot showing 3 to 5 store slides of one app).
2. **Deduped.** 112 files were the same shot saved twice at different sizes (`x.webp` and `x (1).webp`, usually 1200 px and 400 px). Each pair was confirmed identical by comparing small thumbnails, and only the larger copy went to `_unique/`. Result: 132 unique shots. Originals stay in `_source/`.
3. **Picked the folders** by looking at contact sheets of the whole library, then wrote `TAXONOMY.md`: 18 audience folders based on who the app is for, not how it looks.
4. **Sorted with agents.** The 132 shots were split into 4 batches of 33. One Antigravity CLI process ran per batch, in parallel, started by a Claude subagent. Each agy instance opened every image in its batch, chose a primary folder plus 0 to 2 extra ones, copied the file into each, and wrote a CSV row. A one-image smoke test came first, to prove agy really reads images: it named Zenly from the slide captions.
5. **Verified and merged.** Every file got exactly one row, every folder name was valid, and every copy existed. The four CSVs were merged into `manifest.csv`. Result: 104 shots in one folder, 28 in two, none in three.
6. **Reviewed.** Two `_needs-review` files (a doodle icon and a multi-app collage) were rejected into `_rejected/`. Final library: 130 shots, 158 folder copies.
7. **Built the contact sheets**, one per folder, as the skill's entry point.

The first run's batches, prompts, CSVs and logs are archived in `_work/run-20261204-initial/`.

## Second batch: The Screenshot First Company's X posts (2026-12-04)

- **Source:** 926 images from @screenshotfirst's posts, Jul 15, 2024 to Dec 3, 2026, collected into the dataset at `../screenshotfirst-x/dataset/` (outside the skill). That folder's `tools/README.md` explains how to refresh it.
- **Filter, not dump:** the X images mix four kinds: finished sets, before/after comparisons, captures of other apps' current listings (shown for critique), and junk (announcements, charts). So TAXONOMY rule 0 was added: finished sets go to audience folders, comparisons to `before-after`, everything else to `_needs-review`, then `_rejected/`.
- **Hints:** `ingest --hints ../screenshotfirst-x/dataset/images/metadata.jsonl` gave agy each image's post text, which often names the app. The image still decides.
- **Ingest:** 926 files became 732 new unique shots. The 194 skipped were frames reused across posts. None matched the Dribbble shots, because X uses different crops of the same sets.
- **Paged sheets:** with the library about to triple, contact sheets became pages of 20 tiles (`<folder>-1.jpg`, `-2.jpg`...) so they stay readable.

## How to categorize

The full folder table is in `inspiration/library/TAXONOMY.md`. The rules:

0. **Decide what kind of image it is first.** A finished screenshot set goes to an audience folder. A before → after comparison goes to `before-after` (no also folders, audience in the summary). Anything else goes to `_needs-review`: a capture of an app's current store listing, an announcement, a chart, a logo or a collage.
1. **Look at the image itself.** Read the captions and the UI. Never guess from the filename.
2. **Sort by core audience**, meaning who the app is for and what job it does for them. Ignore visual style: a playful-looking finance app is still `finance`.
3. **One primary folder**: where a store browser would file the app.
4. **Extra folders only for a strong second fit**, at most 2. For example, a party game for friends goes in `games` + `social-community`, and an AI language tutor with a character in `education-learning` + `ai-companion`. Most shots get none.
5. **`_needs-review`** is for anything that isn't a single app's screenshot set (logos, collages) or is impossible to tell. A human decides: re-sort it by hand, or reject it.

**Adding a new category:** only when a group of 5 or more shots clearly doesn't fit any folder (for example `sports` if many sports apps arrive).
1. Add a row to the table in `TAXONOMY.md`. The scripts read the folder list from that table, in the format `` | `folder-name` | ... | ``.
2. Create `by-audience/<folder>/`.
3. Move the matching shots into it and update their rows in `manifest.csv`.
4. Run `py -I scripts/library.py check`.

## Runbook: add new images

Run every command from the `app-store-screenshots/` folder.

### 1. Drop and ingest

Put the new images (webp, png, jpg) in `inspiration/library/_inbox/`, then run:

```
py -I scripts/library.py ingest
py -I scripts/library.py ingest --hints <file>   # optional: post text per image, as jsonl (file_name,text) or csv (file,hint)
```

With `--hints`, each run folder gets a `hints.csv` that the agy prompts point to. Use it when the images come with captions, for example the X dataset's `images/metadata.jsonl`.

This does the following:
- Compares every new image against `_unique/` and `_rejected/` and skips copies of shots already in the library. The comparison uses 16x12 grayscale thumbnails, so a shot at a different resolution still counts as the same shot. The threshold is 0.045: in the first library, same-shot pairs scored at most 0.028 and different shots at least 0.066.
- Collapses same-shot pairs within the drop and keeps the larger one.
- Copies each new distinct shot into `_unique/` under a clean name, with no spaces and no ` (1)`.
- Moves every inbox file into `_source/` and empties the inbox.
- Creates `_work/run-<date>/` with `batch-NN.txt` (up to 33 files each) and a ready-made `prompt-NN.md` per batch, filled in from `agy-brief-template.md`.

It prints the run name, which the next steps need.

### 2. Sort with agy, through a subagent

Give this to Claude, which starts a subagent to drive agy (replace `<run>`):

> Use a general-purpose subagent to run the Antigravity CLI on run `<run>` of the inspiration library (`app-store-screenshots/inspiration/library/_work/<run>/`).
> 1. If agy hasn't been used on this machine recently, smoke-test it first. Copy `batch-00.txt` to `batch-test.txt` with only its first line, and make a matching prompt that writes `manifest-test.csv`. Run it and check that the summary describes what is really in the image. Then delete the test copies from `by-audience/` and the test files.
> 2. For each `prompt-NN.md`, run from the library folder, all in parallel in the background:
>    `agy --dangerously-skip-permissions -p "$(cat _work/<run>/prompt-NN.md)" > _work/<run>/agy-NN.log 2>&1`
> 3. When all finish, run `py -I scripts/library.py verify <run>` from the skill folder. If any batch has problems, put the missing filenames in `batch-NN-fix.txt`, run agy on a prompt that writes `manifest-NN-fix.csv`, and verify again.
> 4. Do not touch `_source/`, `_unique/` or `TAXONOMY.md`. Report the verify output and any `_needs-review` rows.

To run agy yourself instead, use the same command from step 2, once per prompt file. Each run ends by printing `DONE <rows>`.

### 3. Verify and merge

```
py -I scripts/library.py verify <run>    # every file has one row, valid folders, copies exist
py -I scripts/library.py merge <run>     # appends new rows to manifest.csv, then runs check
```

`merge` lists any `_needs-review` shots. For each one, either move it to the right folder by hand (and fix its row in `manifest.csv`) or drop it:

```
py -I scripts/library.py reject <file> [<file> ...]   # moves to _rejected/, removes its rows and folder copies
```

### 4. Rebuild the contact sheets

```
bash scripts/build_contact_sheets.sh
```

This rewrites `inspiration/contact-sheets/`: pages of up to 20 shots per non-empty folder, `<folder>-1.jpg`, `-2.jpg`... (4 columns, filename under each tile, folder name, page and count on top; folders starting with `_` are skipped) and `INDEX.md` (folder table plus each folder's files with app and summary from `manifest.csv`). Empty folders get no sheet.

### 5. Spot-check

Open 2 or 3 of the changed folders' sheets and check that the shots belong there. At any time, `py -I scripts/library.py check` confirms that the manifest, folder copies and `_unique/` agree.

## Phase 2: per-folder vibe index (schema)

One entry per shot, kept inside its audience folder:

```json
{
  "file": "0005ac0b4888ebcf95f53b594a88824c.webp",
  "app": "Zenly",
  "tone": "playful-bold",
  "background": "gradient",
  "layouts": ["device-center", "caption-top"],
  "typography": "rounded-sans",
  "effects": ["sticker", "rating-badge"],
  "palette": ["#5B5BFF", "#FFFFFF"],
  "first_slide_hook": "Make your map yours",
  "what_to_learn": "Oversized italic headline breaking out of the frame"
}
```

Controlled vocabularies:

- **Tone:** calm-professional, premium-editorial, playful-bold, minimal, energetic, dark-moody.
- **Background:** gradient, painted-scene, photo, solid, texture, illustration.
- **Typography:** serif-display, geometric-sans, rounded-sans, handwritten, mixed.
- **Layouts and effects:** use the names in `style-catalog.md`.

Once built, step 3 of the runbook gains one more step: tag new shots in their folder's index.

## Sources

1. **The Screenshot First Company:** Dribbble `dribbble.com/thescreenshotfirstcompany` and X `@screenshotfirst`.
2. Category leaders on the live stores (Calm, Headspace, Things, Todoist, Duolingo, Structured, Opal and others).
3. Your own past sets (before and after).
