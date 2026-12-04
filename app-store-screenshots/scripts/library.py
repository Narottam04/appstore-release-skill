"""Inspiration library pipeline: ingest new shots, dedupe, batch them for an
agent to categorize, then verify and merge its results.

Run from the skill folder (app-store-screenshots/) with the Windows `py`
launcher or python3. Needs ImageMagick 7 (`magick`) on PATH.

  py -I scripts/library.py ingest [--hints <file>]   # _inbox/ -> _source/ + _unique/, makes a run folder with batches + prompts
                                             # --hints: jsonl (file_name,text) or csv (file,hint) of post text per image
  py -I scripts/library.py verify <run>      # check the agent's manifests for that run
  py -I scripts/library.py merge <run>       # append the run's rows to manifest.csv
  py -I scripts/library.py check             # whole-library consistency check
  py -I scripts/library.py reject <file>...  # drop shots: move to _rejected/, remove rows and folder copies

Then rebuild the contact sheets: bash scripts/build_contact_sheets.sh
Full runbook: references/inspiration-library-plan.md
"""
import csv
import json
import datetime
import os
import re
import shutil
import subprocess
import sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(SKILL, "inspiration", "library")
INBOX = os.path.join(LIB, "_inbox")
SOURCE = os.path.join(LIB, "_source")
UNIQUE = os.path.join(LIB, "_unique")
REJECTED = os.path.join(LIB, "_rejected")   # shots dropped on review; ingest skips their re-downloads
WORK = os.path.join(LIB, "_work")
BY = os.path.join(LIB, "by-audience")
MANIFEST = os.path.join(LIB, "manifest.csv")
TEMPLATE = os.path.join(LIB, "agy-brief-template.md")
IMG = (".webp", ".png", ".jpg", ".jpeg")
BATCH_SIZE = 33
# Mean gray difference of 16x12 thumbnails. Calibrated on the first 244 files:
# same picture at two sizes <= 0.028, different shots >= 0.066.
DUP_THRESHOLD = 0.045
FIELDS = ["file", "primary", "also", "app", "summary"]


def images(folder):
    if not os.path.isdir(folder):
        return []
    return sorted(f for f in os.listdir(folder) if f.lower().endswith(IMG))


def folders():
    tax = open(os.path.join(LIB, "TAXONOMY.md"), encoding="utf-8").read()
    return re.findall(r"^\| `([^`]+)` \|", tax, re.M)


def sig(path):
    out = subprocess.run(
        ["magick", path, "-resize", "16x12!", "-colorspace", "gray", "-depth", "8", "gray:-"],
        capture_output=True, check=True).stdout
    return out


def dist(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a) / 255


def width(path):
    return int(subprocess.run(["magick", "identify", "-format", "%w", path + "[0]"],
                              capture_output=True, check=True, text=True).stdout)


def clean_name(name):
    stem, ext = os.path.splitext(name)
    stem = re.sub(r"\s*\(\d+\)$", "", stem)          # drop " (1)" download suffixes
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", stem).strip("-") or "shot"
    return stem + ext.lower()


def load_hints(path):
    """Map original image filename -> short hint text, from a jsonl (file_name, text) or csv (file, hint)."""
    out = {}
    if path.endswith(".jsonl"):
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            out[r["file_name"]] = r.get("text", "")
    else:
        for r in csv.DictReader(open(path, encoding="utf-8-sig", newline="")):
            out[r["file"]] = r.get("hint", "")
    return {k: " ".join(v.split())[:400] for k, v in out.items() if v and v.strip()}


def ingest(hints_path=None):
    hints = load_hints(hints_path) if hints_path else {}
    new = images(INBOX)
    if not new:
        sys.exit(f"Nothing in {INBOX}. Drop new images there first.")
    os.makedirs(SOURCE, exist_ok=True)
    os.makedirs(UNIQUE, exist_ok=True)

    print(f"Signing {len(images(UNIQUE))} existing + {len(images(REJECTED))} rejected shots...")
    existing = {f: sig(os.path.join(UNIQUE, f)) for f in images(UNIQUE)}
    existing.update({f"_rejected/{f}": sig(os.path.join(REJECTED, f)) for f in images(REJECTED)})

    kept = {}      # unique filename -> signature, for this run
    origin = {}    # unique filename -> original inbox filename
    skipped = []
    for f in new:
        p = os.path.join(INBOX, f)
        s = sig(p)
        match = next((u for u, us in existing.items() if dist(s, us) < DUP_THRESHOLD), None)
        if match:
            skipped.append((f, f"already in library as {match}"))
        else:
            twin = next((u for u, us in kept.items() if dist(s, us) < DUP_THRESHOLD), None)
            if twin:
                # same picture twice in this drop: keep the wider one
                if width(p) > width(os.path.join(UNIQUE, twin)):
                    shutil.copy2(p, os.path.join(UNIQUE, twin))
                skipped.append((f, f"same picture as {twin} (kept the larger)"))
            else:
                name = clean_name(f)
                base, ext = os.path.splitext(name)
                i = 2
                while os.path.exists(os.path.join(UNIQUE, name)):
                    name = f"{base}-{i}{ext}"
                    i += 1
                shutil.copy2(p, os.path.join(UNIQUE, name))
                kept[name] = s
                origin[name] = f
        # keep every original in _source/, never overwrite one
        dest = os.path.join(SOURCE, f)
        base, ext = os.path.splitext(f)
        i = 2
        while os.path.exists(dest):
            dest = os.path.join(SOURCE, f"{base}-{i}{ext}")
            i += 1
        shutil.move(p, dest)

    print(f"Inbox: {len(new)} files -> {len(kept)} new unique shots, {len(skipped)} skipped as duplicates")
    for f, why in skipped:
        print(f"  skip {f}: {why}")
    if not kept:
        print("No new shots to categorize.")
        return

    run = datetime.datetime.now().strftime("run-%Y%m%d-%H%M")
    rundir = os.path.join(WORK, run)
    os.makedirs(rundir)
    names = sorted(kept)
    template = open(TEMPLATE, encoding="utf-8").read()
    hint_rows = [(n, hints[origin[n]]) for n in names if origin.get(n) in hints]
    if hint_rows:
        with open(os.path.join(rundir, "hints.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["file", "hint"])
            w.writerows(hint_rows)
        print(f"Hints: post text for {len(hint_rows)} of {len(names)} shots in _work/{run}/hints.csv")
    batches = [names[i:i + BATCH_SIZE] for i in range(0, len(names), BATCH_SIZE)]
    for n, b in enumerate(batches):
        open(os.path.join(rundir, f"batch-{n:02d}.txt"), "w", encoding="utf-8").write("\n".join(b) + "\n")
        prompt = (template.replace("{{LIBRARY}}", LIB.replace("\\", "/"))
                          .replace("{{BATCH_FILE}}", f"_work/{run}/batch-{n:02d}.txt")
                          .replace("{{MANIFEST_FILE}}", f"_work/{run}/manifest-{n:02d}.csv")
                          .replace("{{HINTS_FILE}}", f"_work/{run}/hints.csv"))
        open(os.path.join(rundir, f"prompt-{n:02d}.md"), "w", encoding="utf-8").write(prompt)
    print(f"\nRun folder: _work/{run}  ({len(batches)} batch(es) of up to {BATCH_SIZE})")
    print("Next: run one agy per prompt (see references/inspiration-library-plan.md), then:")
    print(f"  py -I scripts/library.py verify {run}")
    print(f"  py -I scripts/library.py merge {run}")
    print("  bash scripts/build_contact_sheets.sh")


def read_rows(path):
    if not os.path.exists(path):
        return []
    return [{k: (v or "").strip() for k, v in r.items()}
            for r in csv.DictReader(open(path, encoding="utf-8-sig", newline=""))]


def run_rows(run):
    """Rows per batch for a run; manifest-NN-fix.csv rows override manifest-NN.csv."""
    rundir = os.path.join(WORK, run)
    if not os.path.isdir(rundir):
        sys.exit(f"No run folder {rundir}")
    out = []
    for bf in sorted(f for f in os.listdir(rundir) if re.match(r"batch-\d+\.txt$", f)):
        n = bf[6:8]
        batch = [l.strip() for l in open(os.path.join(rundir, bf), encoding="utf-8") if l.strip()]
        rows = {}
        for m in (f"manifest-{n}.csv", f"manifest-{n}-fix.csv"):
            for r in read_rows(os.path.join(rundir, m)):
                rows[r["file"]] = r
        out.append((n, batch, rows))
    return out


def targets(r):
    return [r["primary"]] + [x.strip() for x in r.get("also", "").split("|") if x.strip()]


def verify(run):
    valid = set(folders())
    ok = True
    for n, batch, rows in run_rows(run):
        missing = [f for f in batch if f not in rows]
        extra = [f for f in rows if f not in batch]
        bad = []
        for f, r in rows.items():
            t = targets(r)
            if len(t) > 3:
                bad.append(f"{f}: more than 2 also folders")
            for fo in t:
                if fo not in valid:
                    bad.append(f"{f}: unknown folder '{fo}'")
                elif not os.path.exists(os.path.join(BY, fo, f)):
                    bad.append(f"{f}: no copy in by-audience/{fo}/")
        status = "OK" if not (missing or extra or bad) else "PROBLEMS"
        ok &= status == "OK"
        print(f"batch {n}: {len(rows)}/{len(batch)} rows  {status}")
        for f in missing:
            print(f"  missing row: {f}")
        for f in extra:
            print(f"  not in batch: {f}")
        for b in bad:
            print(f"  {b}")
    if not ok:
        print("\nFix: put the missing filenames in batch-NN-fix.txt, rerun agy on it writing manifest-NN-fix.csv, verify again.")
        sys.exit(1)
    print("All batches OK.")


def merge(run):
    existing = read_rows(MANIFEST)
    have = {r["file"] for r in existing}
    added = []
    for n, batch, rows in run_rows(run):
        for f in batch:
            if f not in rows:
                sys.exit(f"{f} has no row; run verify first.")
            if f not in have:
                added.append(rows[f])
    with open(MANIFEST, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(FIELDS)
        for r in existing + added:
            w.writerow([r.get(k, "") for k in FIELDS])
    print(f"manifest.csv: {len(existing)} + {len(added)} new = {len(existing) + len(added)} rows")
    review = [r for r in added if "_needs-review" in targets(r)]
    for r in review:
        print(f"  needs review: {r['file']}  {r['summary']}")
    check()


def check():
    valid = set(folders())
    rows = read_rows(MANIFEST)
    expected = {(fo, r["file"]) for r in rows for fo in targets(r)}
    for d in valid:
        os.makedirs(os.path.join(BY, d), exist_ok=True)
    actual = {(d, f) for d in os.listdir(BY) for f in images(os.path.join(BY, d))}
    uniq = set(images(UNIQUE))
    problems = []
    problems += [f"stray copy by-audience/{d}/{f} (not in manifest)" for d, f in sorted(actual - expected)]
    problems += [f"missing copy by-audience/{d}/{f}" for d, f in sorted(expected - actual)]
    problems += [f"unknown folder in manifest: {d}" for d in {d for d, _ in expected} - valid]
    problems += [f"{f} in _unique/ but not in manifest" for f in sorted(uniq - {r['file'] for r in rows})]
    print(f"Library: {len(uniq)} unique shots, {len(rows)} manifest rows, {len(actual)} folder copies")
    for d in sorted(valid):
        print(f"  {len(images(os.path.join(BY, d))):3d}  {d}")
    if problems:
        print("Problems:")
        for p in problems:
            print("  " + p)
        sys.exit(1)
    print("Consistent.")


def reject(files):
    os.makedirs(REJECTED, exist_ok=True)
    rows = read_rows(MANIFEST)
    for f in files:
        if os.path.exists(os.path.join(UNIQUE, f)):
            shutil.move(os.path.join(UNIQUE, f), os.path.join(REJECTED, f))
        for d in os.listdir(BY):
            p = os.path.join(BY, d, f)
            if os.path.exists(p):
                os.remove(p)
        print(f"rejected {f}")
    keep = [r for r in rows if r["file"] not in set(files)]
    with open(MANIFEST, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(FIELDS)
        for r in keep:
            w.writerow([r.get(k, "") for k in FIELDS])
    check()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "ingest":
        ingest(sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--hints" else None)
    elif cmd in ("verify", "merge") and len(sys.argv) > 2:
        (verify if cmd == "verify" else merge)(sys.argv[2])
    elif cmd == "check":
        check()
    elif cmd == "reject" and len(sys.argv) > 2:
        reject(sys.argv[2:])
    else:
        print(__doc__)
