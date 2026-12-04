"""Build a clean posts + images dataset from one or more collected X JSON files.

Usage:
  py -I build_dataset.py <dataset dir> <raw.json> [<raw.json> ...]

Raw files come from the browser collector (via x_receiver.py) and are kept in
<dataset>/raw/. Several raw files are merged by post id (richest version wins,
so you can add a newer collection later and rebuild).

Writes:
  <dataset>/posts.jsonl            one JSON object per post (text + its image files)
  <dataset>/posts.csv              same, as a spreadsheet
  <dataset>/images/                original-size images: YYYY-MM-DD_<post id>_<n>.<ext>
  <dataset>/images/metadata.jsonl  one row per image (Hugging Face "imagefolder" layout)
  <dataset>/video-posters/         poster frames of videos (not the videos)
  <dataset>/README.md              dataset card with counts

Safe to rerun: images already on disk are not downloaded again.
"""
import collections
import csv
import json
import os
import shutil
import sys
import time
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


def ext_for(url):
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    fmt = (q.get("format") or ["jpg"])[0].lower()
    return "jpg" if fmt == "jpeg" else fmt


def fetch(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return "skip"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    err = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r, open(dest + ".part", "wb") as f:
                shutil.copyfileobj(r, f)
            os.replace(dest + ".part", dest)
            time.sleep(0.15)
            return "ok"
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (attempt + 1))
    if os.path.exists(dest + ".part"):
        os.remove(dest + ".part")
    return f"fail: {err}"


def merge(paths):
    merged, meta = {}, {}
    for p in paths:
        d = json.load(open(p, encoding="utf-8"))
        meta = meta or d
        for t in d["tweets"]:
            old = merged.get(t["id"])
            if not old:
                merged[t["id"]] = dict(t)
                continue
            for k in ("images", "videoPosters"):
                if len(t.get(k) or []) > len(old.get(k) or []):
                    old[k] = t[k]
            if not t.get("truncated") and (old.get("truncated") or len(t.get("text", "")) > len(old.get("text", ""))):
                old["text"], old["truncated"] = t.get("text", ""), False
    return meta, sorted(merged.values(), key=lambda t: t["date"], reverse=True)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out, raws = sys.argv[1], sys.argv[2:]
    img_dir, vid_dir = os.path.join(out, "images"), os.path.join(out, "video-posters")
    os.makedirs(img_dir, exist_ok=True)
    os.makedirs(vid_dir, exist_ok=True)
    meta, posts = merge(raws)

    stats, failures = collections.Counter(), []
    rows, image_rows = [], []
    for t in posts:
        day = t["date"][:10]
        kind = t.get("kind") or ("pinned" if t.get("pinned") else "post")
        files, posters = [], []
        for n, url in enumerate(t.get("images") or [], 1):
            name = f"{day}_{t['id']}_{n}.{ext_for(url)}"
            res = fetch(url, os.path.join(img_dir, name))
            stats[res if res in ("ok", "skip") else "fail"] += 1
            if res.startswith("fail"):
                failures.append((url, res))
                continue
            files.append(name)
            image_rows.append({"file_name": name, "post_id": t["id"], "date": t["date"], "kind": kind,
                               "image_index": n, "image_count": len(t["images"]), "post_url": t["url"],
                               "source_url": url, "text": t.get("text", "")})
        for n, url in enumerate(t.get("videoPosters") or [], 1):
            name = f"{day}_{t['id']}_video{n}.jpg"
            if not fetch(url, os.path.join(vid_dir, name)).startswith("fail"):
                posters.append(name)
        rows.append({"id": t["id"], "date": t["date"], "url": t["url"], "author": t.get("author"), "kind": kind,
                     "text": t.get("text", ""), "text_complete": not t.get("truncated"),
                     "images": files, "image_count": len(files), "video_posters": posters,
                     "note": t.get("note", "")})

    with open(os.path.join(out, "posts.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(img_dir, "metadata.jsonl"), "w", encoding="utf-8") as f:
        for r in image_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(out, "posts.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "id", "kind", "author", "url", "image_count", "images", "video_posters", "text_complete", "text", "note"])
        for r in rows:
            w.writerow([r["date"], r["id"], r["kind"], r["author"], r["url"], r["image_count"], "|".join(r["images"]),
                        "|".join(r["video_posters"]), r["text_complete"], r["text"], r["note"]])

    kinds = collections.Counter(r["kind"] for r in rows)
    months = collections.Counter(r["date"][:7] for r in rows)
    with_img = sum(1 for r in rows if r["images"])
    card = f"""# @{meta.get('handle', '?')} posts dataset

Posts and images from X account @{meta.get('handle', '?')} (The Screenshot First Company), from
{meta.get('cutoff', '')[:10]} to {rows[0]['date'][:10] if rows else '?'}. Private reference material for
the app-store-screenshots inspiration library: learn techniques, don't copy designs.

Collected {meta.get('collected', '')[:10]} from a logged-in browser. Source: {meta.get('source', 'profile timeline')}.

## Counts

- Posts: {len(rows)} ({', '.join(f'{k} {v}' for k, v in kinds.most_common())})
- Posts with images: {with_img}; images: {len(image_rows)}; video posters: {sum(len(r['video_posters']) for r in rows)}
- Text complete for {sum(r['text_complete'] for r in rows)} of {len(rows)} posts
- Image downloads this build: {stats['ok']} new, {stats['skip']} already present, {stats['fail']} failed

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

{chr(10).join(f'- {m}: {c}' for m, c in sorted(months.items()))}

## Rebuild or extend

```
py -I tools/build_dataset.py dataset dataset/raw/*.json
```

Collect newer posts with `tools/collect_x_timeline.js` (see `tools/README.md`), save the new raw JSON into
`dataset/raw/`, and rebuild: posts are merged by id and existing images are not downloaded again.
"""
    open(os.path.join(out, "README.md"), "w", encoding="utf-8").write(card)
    print(f"{len(rows)} posts ({dict(kinds)}); images new {stats['ok']}, present {stats['skip']}, failed {stats['fail']}")
    for url, why in failures:
        print("  FAILED", url, why)


if __name__ == "__main__":
    main()
