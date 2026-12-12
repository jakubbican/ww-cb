#!/bin/bash
# OCR every PDF listed in $1 (one filename per line, in priority order) into /home/claude/hist/ocr/<name>/pNNN.txt
PDF=/home/claude/hist/pdf
OUT=/home/claude/hist/ocr
mkdir -p "$OUT"
ocr_one() {
  f="$1"; n="${f%.pdf}"; d="$OUT/$n"
  [ -f "$d/.done" ] && return
  mkdir -p "$d"
  pdftoppm -r 150 -gray -png "$PDF/$f" "$d/p" 2>/dev/null
  for img in "$d"/p-*.png; do
    [ -e "$img" ] || continue
    tesseract "$img" "${img%.png}" -l ces --psm 6 >/dev/null 2>&1
  done
  touch "$d/.done"
}
export -f ocr_one; export PDF OUT
xargs -a "$1" -P 2 -I{} bash -c 'ocr_one "$@"' _ {}
echo ALLDONE > "$OUT/.alldone"
