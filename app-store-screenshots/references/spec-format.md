# spec.json format

See `templates/example/spec.json` for a working example. Paths are relative to the spec file.

```json
{
  "app": "Name",
  "targets": ["iphone-6.9", "ipad-13", "play-phone", "play-tablet-10"],
  "global": {
    "accent": "#2459E0",
    "ink": "#14161F",
    "font": "'Fraunces', Georgia, serif",
    "body_font": "'Inter', -apple-system, sans-serif",
    "font_files": [{"family": "Fraunces", "path": "fonts/Fraunces.ttf", "weight": 500}],
    "background": {"type": "gradient", "value": "linear-gradient(180deg,#E9E6FF,#FFF3EA)"}
  },
  "slides": [ { ...slide... } ]
}
```

## Targets (pixel sizes)
| Target | Size | Device drawn |
|---|---|---|
| `iphone-6.9` | 1320×2868 | iPhone |
| `iphone-6.5` | 1284×2778 | iPhone |
| `ipad-13` | 2064×2752 | iPad |
| `play-phone` | 1080×1920 | Android |
| `play-tablet-10` | 1600×2560 | Tablet |

## Slide fields
| Field | Type | Notes |
|---|---|---|
| `id` | string | Used in the file name |
| `layout` | `device-bottom` / `device-center` / `tilted` / `two-devices` / `caption-only` | |
| `caption` | string | `\n` for a line break, `==x==` for a highlight, `**x**` for the accent color |
| `subcaption` | string | Optional smaller line |
| `caption_size` | number | Logical px (default 34). The canvas is 440 px wide |
| `align` | `center` / `left` | |
| `screenshot`, `screenshot2` | path | Raw captures (`screenshot2` for `two-devices`) |
| `device` | `iphone` / `android` / `ipad` / `tablet` | Defaults to the target's device |
| `device_width`, `device_top` | number | Logical px and canvas fraction |
| `background` | `{type: gradient|solid|image, value, finish?, grain?}` | Overrides `global` |
| `lift` | `{x, y, w, h, top, width}` | Fractions of the screenshot. `top` and `width` are fractions of the canvas |
| `loupe` | `{x, y, r, size, left, top}` | Centre fractions; `r` is the half-size as a fraction of screenshot width |
| `testimonial` | `{text, author, stars, top}` | Real reviews only |
| `mascot`, `mascot_pos` | path, `{left, top, w}` | PNG with transparency |
| `objects` | list of `{src, left, top, w, rotate?, behind?, shadow?}` | Generated assets (characters, props, stickers) placed anywhere, to break the frame. `left`/`top` are fractions of the slide, `w` is in the same units as `mascot_pos.w`, `rotate` in degrees, `behind: true` puts it behind the device, `shadow` defaults to true |
| `badge` | string | Small eyebrow at the top |
| `accent`, `ink`, `font` | | Per-slide overrides |

## CLI
```
python3 scripts/render.py spec.json --out out_dir [--targets iphone-6.9,play-phone] [--only 1,3] [--html-only]
```
Needs Python with `playwright` and `Pillow`, plus Chrome or Chromium (set `CHROME_PATH` if it isn't found). Web fonts load from Google Fonts if the network allows. For reliable output, put font files in `font_files`.
