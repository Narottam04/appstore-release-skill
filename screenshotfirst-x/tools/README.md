# X posts → dataset tools

Collects an X account's posts (text + original-size images) from your logged-in Chrome and builds a dataset in `../dataset/`. Built for @screenshotfirst, works for any handle.

| File | What it does |
| --- | --- |
| `collect_x_timeline.js` | Runs on `x.com/<handle>`. Scrolls the Posts timeline back to `CUTOFF`, opens each long post for its full text, then sends everything to the receiver. |
| `x_receiver.py` | Local server on `127.0.0.1:8765`. Writes the collector's data into a file and exits. This avoids Chrome's "download multiple files" block. |
| `build_dataset.py` | Merges raw files by post id, downloads images (skipping ones already on disk), and writes `posts.jsonl`, `posts.csv`, `images/metadata.jsonl` and `README.md`. |

## Refresh or extend the dataset

Run these from the `screenshotfirst-x/` folder.

1. **Start the receiver**, naming the new raw file:
   ```
   py -I tools/x_receiver.py dataset/raw/collected-<YYYY-MM-DD>.json
   ```
2. **Collect.** In Chrome, logged in, open `https://x.com/screenshotfirst` (Posts tab). Edit `CUTOFF` at the top of `collect_x_timeline.js` if needed: to fetch only new posts, set it to the newest date already in the dataset. Then paste the whole file into DevTools → Console and press Enter. Or ask Claude to inject it through Claude in Chrome.
   - Keep the tab in front while it scrolls. `__xc.status()` in the console shows progress.
   - When it finishes, the tab moves to `127.0.0.1:8765` and shows "Saved ... bytes". The receiver exits.
   - If the receiver wasn't running, type `__xc.download()` to save to Downloads instead. Chrome allows only one automatic download per site unless you allow more.
3. **Build:**
   ```
   py -I tools/build_dataset.py dataset dataset/raw/*.json
   ```
   Posts are merged by id, the richest version wins, and only new images are downloaded.

## What the timeline misses, and how we filled it (2026-12-04 run)

- **Scroll gaps:** a second pass with smaller scroll steps found the same 459 posts, so the timeline collection is complete. `SCROLL_STEP = 0.6` is the safe default.
- **Long posts** show "Show more" on the timeline. The collector opens each one and reads the full text (79 posts in the first run).
- **Posts that never appear on the profile timeline:** own replies, and one client post. They were found with an X search run in the same tab, `from:screenshotfirst filter:images since:2024-07-15` (Latest), and added with `kind: reply` / `client-post`. X search is incomplete by itself (it found 320 posts against 459 on the timeline), so use it only as a supplement.

## Notes

- Only what the logged-in page shows is read. No passwords or tokens are handled.
- Images come from `pbs.twimg.com` at `name=orig`. Videos aren't downloaded, only their poster frames.
- Dates are UTC. Image files are named `YYYY-MM-DD_<post id>_<n>.<ext>` so each traces back to its post.
