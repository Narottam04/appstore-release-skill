# Asset generation: agy draws, code builds

**Split of work (fixed rule):**

- **agy (Antigravity CLI, image model "Nano Banana") creates image assets only:** mascots and characters,
  character poses, illustrations, 3D-style objects and props, stickers, painted or photographic
  backgrounds, textures, lifestyle scenes without UI.
- **Code does everything else:** layout, captions and type, device frames, placing real app screenshots,
  callouts and zooms, badges, laurels, ratings, cutouts, color matching, resizing, rendering and export
  (`scripts/render.py`, ImageMagick). Never ask agy for a finished slide, text, a device or app UI.

Why: generated text and UI come out wrong or fake (and fake UI breaks store rules), while code gives exact
sizes, crisp type and repeatable edits. agy is only for what code can't draw.

## Run it through a subagent

Spawn a subagent (general-purpose) with this task, one call per batch of assets:

```
Run from the asset folder:
  cd "<project>/screenshots/<app>/assets/raw"
  agy --dangerously-skip-permissions -p "<brief>"
Wait for it to finish (it can take several minutes; use a timeout of 10 minutes).
Then list the files it saved with their pixel sizes, and report the paths. Don't edit or move anything else.
```

Tested 2026-12-04: agy hands the job to its `image-generator` subagent (`generate_image` tool), saves the
file where the prompt says, and returns its path. Output was 1024×1024. It keeps a copy under
`~/.gemini/antigravity-cli/brain/`. Expect about 1 minute per image.

## Brief template (fill every line)

```
Generate <N> images with your image generation tool. Save each as PNG in the current folder with the
exact names given. Reply with each file's absolute path and pixel size.

Shared style for every image (keep it identical across all of them):
- Style: <e.g. flat vector illustration, soft shading, thick rounded outlines / glossy 3D clay render / film photo>
- Palette: <brand hex colors from the brief>, plus neutrals
- Lighting and mood: <e.g. warm morning light, cheerful>
- Background: plain solid <#FFFFFF, or a color not used in the subject> with nothing else, unless the image is a background
- No text, letters, logos, watermarks, phones, screens or app UI anywhere

Images:
1. <file name>.png: <subject, pose, expression, what it holds, framing>, <square | portrait 3:4 | landscape>
2. ...
```

Tips:

- **Character sheet first.** Generate the mascot once, approve it with the user, then ask for every new pose
  as "the same character as in <path>, now <pose>", attaching the approved file path in the prompt, so it
  stays consistent.
- Name files by slide and role: `s1-mascot-wave.png`, `s3-coins.png`, `bg-panorama.png`.
- For a background running across the whole set, ask for one very wide image (for example a 5:1 landscape)
  and let code slice it per slide.
- Keep to the brand palette from the codebase study, and to the world and concept the user chose.
- Real-looking people: fine as lifestyle imagery, but never present them as real users, reviewers or
  testimonials.

## Post-process in code

Raw files go to `screenshots/<app>/assets/raw/`, processed ones to `screenshots/<app>/assets/`.

- **Cut out** a subject on a plain background (flood fill from the corner, so whites inside the subject stay):
  ```
  magick raw/s1-mascot.png -fuzz 6% -fill none -draw "alpha 0,0 floodfill" -trim +repage s1-mascot.png
  ```
  If a corner touches the subject, flood fill from another corner, or regenerate with a background color
  that isn't in the subject. Check the edge on a dark and a light color before using it.
- **Slice a panorama** into slides: `magick raw/bg-panorama.png -crop 5x1@ +repage bg-%d.png`, then let the
  spec scale each slice to the slide.
- **Upscale** only modestly: generated images are about 1024 px, so use them for elements up to about half
  the slide width, or as softly blurred backgrounds. For a sharp full-bleed background, ask agy for a
  larger or wider image.
- Place assets with spec fields (`background.image`, `mascot`, `objects`, see `references/spec-format.md`).

Log every asset in `screenshots/<app>/assets/ASSETS.md`: file, prompt used, date, and which slides use it,
so it can be regenerated or varied later.

## What to generate, what to avoid (lessons from real sets)

- **Environments work best.** Sky, clouds, landscapes, water, textures and soft photographic backgrounds read
  as real and make a set feel premium. A foreground layer (a cloud bank on black, cut out by luminance:
  `magick in.png \( +clone -colorspace gray -level 3%,75% \) -alpha off -compose copy-opacity -composite out.png`)
  lets devices rise out of the scene.
- **Subjects that read as AI:** glossy generated athletes, chrome versions of the logo, abstract glow ribbons
  and over-lit 3D renders. Use them small and sparingly, or not at all. Let the app's own components be the
  hero instead.
- **Hardware and products** come out looking like famous brands (a "generic smartwatch" looked like an Apple
  Watch). Check that every product fits the app's platform (an Android app shouldn't show Apple-looking
  hardware) and resembles no brand. If it does, don't use it.
- **One environment, many moods in code.** When you need the same world at different times or tints (day,
  dusk, night), generate one or two strong images. Then derive the rest in code (crop, desaturate, CSS
  gradients above, filters) instead of generating each one.
- **Quota:** agy's image model can return `429 RESOURCE_EXHAUSTED` partway through a batch. Check which
  files were really saved. Build with what you have, deriving the missing ones in code. Tell the user when
  the quota resets, so the missing images can be generated later.
