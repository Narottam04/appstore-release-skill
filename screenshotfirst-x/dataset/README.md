# @screenshotfirst posts dataset

Posts and images from X account @screenshotfirst (The Screenshot First Company), from
2024-07-15 to 2026-12-03. Private reference material for
the app-store-screenshots inspiration library: learn techniques, don't copy designs.

Collected 2026-12-04 from a logged-in browser. Source: profile timeline (2 passes) + from:screenshotfirst filter:images search + per-post pages for full text.

## Counts

- Posts: 476 (post 458, reply 16, pinned 1, client-post 1)
- Posts with images: 409; images: 926; video posters: 26
- Text complete for 476 of 476 posts
- Image downloads this build: 50 new, 876 already present, 0 failed

## Files

| File | What |
| --- | --- |
| `posts.jsonl` | one post per line: `id, date, url, author, kind, text, text_complete, images, image_count, video_posters, note` |
| `posts.csv` | the same, as a spreadsheet (UTF-8) |
| `images/` | original-size images, named `YYYY-MM-DD_<post id>_<n>.<ext>` so each traces back to its post |
| `images/metadata.jsonl` | one row per image: `file_name, post_id, date, kind, image_index, image_count, post_url, source_url, text` (loads with Hugging Face `imagefolder`) |
| `video-posters/` | the poster frame of each video post (videos themselves are not downloaded) |
| `raw/` | the collector's original JSON, untouched |

`kind`: `post` (own post on the profile timeline), `pinned`, `reply` (own reply with images, found by search,
often a critique of someone's screenshots), `client-post` (a client's post of a set they designed).

## Posts per month

- 2024-07: 10
- 2024-08: 8
- 2024-09: 16
- 2024-10: 16
- 2024-11: 21
- 2024-12: 18
- 2025-01: 6
- 2025-02: 4
- 2025-03: 3
- 2025-04: 3
- 2025-05: 31
- 2025-06: 6
- 2025-07: 12
- 2025-08: 16
- 2025-09: 30
- 2025-10: 17
- 2025-11: 16
- 2025-12: 13
- 2026-01: 15
- 2026-02: 14
- 2026-03: 49
- 2026-04: 12
- 2026-05: 17
- 2026-06: 24
- 2026-07: 22
- 2026-08: 13
- 2026-09: 16
- 2026-10: 18
- 2026-11: 28
- 2026-12: 2

## Rebuild or extend

```
py -I tools/build_dataset.py dataset dataset/raw/*.json
```

Collect newer posts with `tools/collect_x_timeline.js` (see `tools/README.md`), save the new raw JSON into
`dataset/raw/`, and rebuild: posts are merged by id and existing images are not downloaded again.
