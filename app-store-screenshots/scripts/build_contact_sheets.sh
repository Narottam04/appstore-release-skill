#!/usr/bin/env bash
# Build labeled contact sheets for each audience folder, plus an index.
# The sheets are the agent's entry point to the inspiration library:
# look at a folder's sheet pages, pick 3-5 shots, then open only those files.
#
# Each page holds at most PAGE_SIZE shots (4 columns x 5 rows) so tiles stay
# readable as folders grow: <folder>-1.jpg, <folder>-2.jpg, ...
# Folders starting with "_" (like _needs-review) are skipped: not inspiration.
#
# Usage: bash scripts/build_contact_sheets.sh   (run from the skill folder)
# Needs: ImageMagick 7 (`magick`).
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
LIB="$SKILL_DIR/inspiration/library"
OUT="$SKILL_DIR/inspiration/contact-sheets"
MANIFEST="$LIB/manifest.csv"
PAGE_SIZE=20

mkdir -p "$OUT"
rm -f "$OUT"/*.jpg "$OUT"/INDEX.md

{
  echo "# Inspiration contact sheets (agent entry point)"
  echo
  echo "Labeled sheets per audience folder, at most $PAGE_SIZE shots per page. Each tile is labeled with its"
  echo "filename; the full-size file is \`inspiration/library/by-audience/<folder>/<filename>\`."
  echo "Open the pages for the app's audience folder, pick 3 to 5 shots, then open only those files."
  echo
  echo "\`before-after\` is not an audience: each shot shows one app's old and new set side by side. Use it to"
  echo "learn what changed and why the new set works, never as a style to copy."
  echo
  echo "| Folder | Shots | Pages |"
  echo "| --- | --- | --- |"
} > "$OUT/INDEX.md"

details=""
for dir in "$LIB"/by-audience/*/; do
  name="$(basename "$dir")"
  case "$name" in _*) continue ;; esac
  mapfile -t files < <(cd "$dir" && ls -1 | grep -Ei '\.(webp|png|jpe?g)$' | sort)
  count=${#files[@]}
  [ "$count" -eq 0 ] && continue

  pages=$(( (count + PAGE_SIZE - 1) / PAGE_SIZE ))
  links=""
  details+=$'\n'"## $name"$'\n'
  for (( p = 1; p <= pages; p++ )); do
    chunk=("${files[@]:$(( (p - 1) * PAGE_SIZE )):$PAGE_SIZE}")
    sheet="$name-$p.jpg"
    # Tiles 480px wide, 4 columns, filename under each tile, folder title on top.
    (cd "$dir" && magick montage "${chunk[@]}" \
        -tile 4x -geometry 480x360+8+8 \
        -background '#f4f4f4' -fill '#222' -pointsize 15 \
        -set label '%f' \
        -title "$name  page $p/$pages  ($count shots)" \
        -quality 82 "$OUT/$sheet")
    links+="[$p]($sheet) "
    details+=$'\n'"### Page $p ($sheet)"$'\n\n'
    for f in "${chunk[@]}"; do
      line=""
      if [ -f "$MANIFEST" ]; then
        # app and summary from manifest.csv (columns: file,primary,also,app,summary)
        line="$(grep -F "$f," "$MANIFEST" | head -1 | sed -E 's/^[^,]*,[^,]*,[^,]*,//')"
      fi
      details+="- \`$f\` ${line}"$'\n'
    done
  done
  echo "| \`$name\` | $count | $links|" >> "$OUT/INDEX.md"
done

printf '%s\n' "$details" >> "$OUT/INDEX.md"
echo "Wrote $(ls "$OUT"/*.jpg | wc -l) sheet pages and INDEX.md to $OUT"
