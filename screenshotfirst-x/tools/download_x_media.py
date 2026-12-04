"""Download the images listed in a tweets JSON made by collect_x_timeline.js,
and write the tweet text next to them.

Usage:
  py -I download_x_media.py <tweets.json> <output folder>

Output:
  <out>/images/YYYY-MM-DD_<tweet id>_<n>.<ext>   original-size images, flat (ready for an _inbox)
  <out>/video-posters/...                          poster frames of videos (not the videos)
  <out>/tweets.md                                  every post: date, link, text, its image files
  <out>/tweets.csv                                 same, one row per post
  <out>/tweets.json                                copy of the collected data

Safe to rerun: files already downloaded are skipped.
"""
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
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r, open(dest + ".part", "wb") as f:
                shutil.copyfileobj(r, f)
            os.replace(dest + ".part", dest)
            return "ok"
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (attempt + 1))
    if os.path.exists(dest + ".part"):
        os.remove(dest + ".part")
    return f"fail: {err}"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], sys.argv[2]
    data = json.load(open(src, encoding="utf-8"))
    tweets = data["tweets"]
    img_dir = os.path.join(out, "images")
    vid_dir = os.path.join(out, "video-posters")
    os.makedirs(img_dir, exist_ok=True)
    os.makedirs(vid_dir, exist_ok=True)
    shutil.copy2(src, os.path.join(out, "tweets.json")) if os.path.abspath(src) != os.path.abspath(os.path.join(out, "tweets.json")) else None

    stats = {"ok": 0, "skip": 0, "fail": 0}
    failures = []
    for t in tweets:
        day = t["date"][:10]
        t["image_files"], t["poster_files"] = [], []
        for n, url in enumerate(t.get("images", []), 1):
            name = f"{day}_{t['id']}_{n}.{ext_for(url)}"
            res = fetch(url, os.path.join(img_dir, name))
            stats["ok" if res == "ok" else "skip" if res == "skip" else "fail"] += 1
            if res.startswith("fail"):
                failures.append((url, res))
            else:
                t["image_files"].append(name)
            time.sleep(0.15)
        for n, url in enumerate(t.get("videoPosters", []), 1):
            name = f"{day}_{t['id']}_video{n}.jpg"
            res = fetch(url, os.path.join(vid_dir, name))
            if not res.startswith("fail"):
                t["poster_files"].append(name)

    with open(os.path.join(out, "tweets.md"), "w", encoding="utf-8") as md:
        md.write(f"# @{data['handle']} posts since {data['cutoff'][:10]}\n\n")
        md.write(f"Collected {data['collected'][:10]}: {len(tweets)} posts.\n\n")
        for t in tweets:
            flags = [f for f, on in (("pinned", t.get("pinned")), ("repost", t.get("repost")),
                                     ("text cut off by X", t.get("truncated"))) if on]
            md.write(f"## {t['date'][:10]}  [{t['id']}]({t['url']})" + (f"  ({', '.join(flags)})" if flags else "") + "\n\n")
            md.write((t.get("text") or "_(no text)_").strip() + "\n\n")
            for f in t["image_files"]:
                md.write(f"- images/{f}\n")
            for f in t["poster_files"]:
                md.write(f"- video-posters/{f} (video)\n")
            md.write("\n")

    with open(os.path.join(out, "tweets.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "id", "url", "author", "pinned", "repost", "truncated", "text", "image_files", "video_posters"])
        for t in tweets:
            w.writerow([t["date"], t["id"], t["url"], t["author"], t.get("pinned"), t.get("repost"), t.get("truncated"),
                        t.get("text", ""), "|".join(t["image_files"]), "|".join(t["poster_files"])])

    print(f"{len(tweets)} posts; images downloaded {stats['ok']}, already there {stats['skip']}, failed {stats['fail']}")
    for url, why in failures:
        print("  FAILED", url, why)


if __name__ == "__main__":
    main()
