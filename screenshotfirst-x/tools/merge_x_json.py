"""Merge several collector passes and a full-text file into one tweets JSON.

Usage:
  py -I merge_x_json.py <out.json> <pass1.json> [<pass2.json> ...] [--fulltext <fulltext.json>]

- Posts are matched by id; the richest version wins (more images, longer text).
- --fulltext is a {id: full text} map (from the "show more" pass); it replaces
  cut-off text and clears the truncated flag.
"""
import json
import sys


def main():
    args = sys.argv[1:]
    full = {}
    if "--fulltext" in args:
        i = args.index("--fulltext")
        full = json.load(open(args[i + 1], encoding="utf-8"))
        del args[i:i + 2]
    if len(args) < 2:
        sys.exit(__doc__)
    out, inputs = args[0], args[1:]
    merged, meta = {}, None
    for path in inputs:
        d = json.load(open(path, encoding="utf-8"))
        meta = meta or d
        for t in d["tweets"]:
            old = merged.get(t["id"])
            if not old:
                merged[t["id"]] = t
                continue
            for k in ("images", "videoPosters"):
                if len(t.get(k, [])) > len(old.get(k, [])):
                    old[k] = t[k]
            if len(t.get("text", "")) > len(old.get("text", "")):
                old["text"] = t["text"]
            old["truncated"] = old.get("truncated") and t.get("truncated")
    fixed = 0
    for tid, text in full.items():
        if tid in merged and text:
            merged[tid]["text"] = text
            merged[tid]["truncated"] = False
            fixed += 1
    tweets = sorted(merged.values(), key=lambda t: t["date"], reverse=True)
    json.dump({"handle": meta["handle"], "cutoff": meta["cutoff"], "collected": meta["collected"],
               "count": len(tweets), "tweets": tweets}, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    per = [len(json.load(open(p, encoding="utf-8"))["tweets"]) for p in inputs]
    print(f"merged {per} -> {len(tweets)} posts; full text applied to {fixed}; "
          f"still truncated {sum(1 for t in tweets if t.get('truncated'))}")


if __name__ == "__main__":
    main()
