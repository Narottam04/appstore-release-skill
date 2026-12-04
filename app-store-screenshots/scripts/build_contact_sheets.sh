#!/usr/bin/env bash
# Build one labeled contact sheet per audience folder, plus an index.
# The sheets are the agent's entry point to the inspiration library:
# look at a sheet, pick 3-5 shots, then open only those files.
#
# Usage: bash scripts/build_contact_sheets.sh   (run from the skill folder)
# Needs: ImageMagick 7 (`magick`).
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
LIB="$SKILL_DIR/inspiration/library"
OUT="$SKILL_DIR/inspiration/contact-sheets"
MANIFEST="$LIB/manifest.csv"

mkdir -p "$OUT"
rm -f "$OUT"/*.jpg "$OUT"/INDEX.md

{
  echo "# Inspiration contact sheets (agent entry point)"
  echo
  echo "One sheet per audience folder. Each tile is labeled with its filename; the full-size file is"
  echo "\`inspiration/library/by-audience/<folder>/<filename>\`. Open the sheet for the app's audience,"
  echo "pick 3 to 5 shots, then open only those files. Rebuild with \`bash scripts/build_contact_sheets.sh\`."
  echo
  echo "| Folder | Shots | Sheet |"
  echo "| --- | --- | --- |"
} > "$OUT/INDEX.md"

details=""
for dir in "$LIB"/by-audience/*/; do
  name="$(basename "$dir")"
  mapfile -t files < <(cd "$dir" && ls -1 | grep -Ei '\.(webp|png|jpe?g)$' | sort)
  count=${#files[@]}
  [ "$count" -eq 0 ] && continue

  sheet="$name.jpg"
  # Tiles 480px wide, 4 columns, filename under each tile, folder title on top.
  (cd "$dir" && magick montage "${files[@]}" \
      -resize 480x360 -tile 4x -geometry +8+8 \
      -background '#f4f4f4' -fill '#222' -pointsize 15 \
      -set label '%f' \
      -title "$name  ($count shots)" \
      -quality 82 "$OUT/$sheet")

  echo "| \`$name\` | $count | [$sheet]($sheet) |" >> "$OUT/INDEX.md"

  details+=$'\n'"## $name"$'\n\n'
  for f in "${files[@]}"; do
    line=""
    if [ -f "$MANIFEST" ]; then
      # app and summary from manifest.csv (columns: file,primary,also,app,summary)
      line="$(grep -F "$f," "$MANIFEST" | head -1 | sed -E 's/^[^,]*,[^,]*,[^,]*,//')"
    fi
    details+="- \`$f\` ${line}"$'\n'
  done
done

printf '%s\n' "$details" >> "$OUT/INDEX.md"
echo "Wrote sheets and INDEX.md to $OUT"
