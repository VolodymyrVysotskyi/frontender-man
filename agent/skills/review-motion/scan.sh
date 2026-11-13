#!/usr/bin/env bash
# review-motion: статичні підказки для ревʼю руху. Це кандидати, а не вердикт:
# кожну знахідку перевір у коді (див. SKILL.md, STANDARDS.md).
# Використання: bash scan.sh [шлях...]   (за замовчуванням — поточна папка)
set -u

paths=("$@")
[ ${#paths[@]} -eq 0 ] && paths=(.)

files=$(find "${paths[@]}" -type f \
  \( -name '*.css' -o -name '*.scss' -o -name '*.sass' -o -name '*.less' \
     -o -name '*.js' -o -name '*.jsx' -o -name '*.ts' -o -name '*.tsx' -o -name '*.mjs' \
     -o -name '*.vue' -o -name '*.svelte' -o -name '*.astro' -o -name '*.html' \) \
  -not -path '*/node_modules/*' -not -path '*/.git/*' -not -path '*/dist/*' \
  -not -path '*/build/*' -not -path '*/.next/*' -not -name '*.min.*' 2>/dev/null)

[ -z "$files" ] && { echo "Немає файлів CSS/JS для скану."; exit 0; }

count=0
report() { # $1 = мітка, $2 = регулярка (perl)
  local out
  out=$(printf '%s\n' "$files" | while IFS= read -r f; do
    perl -ne 'BEGIN{$re=shift} print "$ARGV:$.: $_" if /$re/; close ARGV if eof' "$2" "$f"
  done)
  if [ -n "$out" ]; then
    printf '%s\n' "$out" | sed "s/^/[$1] /"
    count=$((count + $(printf '%s\n' "$out" | wc -l)))
  fi
}

report "transition-all"   '(transition(-property)?\s*:\s*all\b)|\btransition-all\b'
report "scale-0"          '(scale\(\s*0\s*\))|(\bscale\s*:\s*0\s*[,}])'
report "ease-in"          '(\bease-in(?!-out)\b)|(\beaseIn\b)'
report "duration>300ms"   '(\b(30[1-9]|3[1-9]\d|[4-9]\d\d|\d{4,})ms\b)|(\bduration-(500|700|1000)\b)|(\bduration\s*:\s*(0?\.(3[1-9]|[4-9])\d*|[1-9]\d*(\.\d+)?)\s*[,}\s])|(\bduration\s*:\s*(30[1-9]|3[1-9]\d|[4-9]\d\d|\d{4,})\b)|((transition|animation)[^;]*\s(0?\.(3[1-9]|[4-9])\d*|[1-9]\d*(\.\d+)?)s\b)'
report "layout-prop"      '(transition(-property)?\s*:[^;]*\b(width|height|top|left|right|bottom|margin|padding)\b)|(animate=\{\{[^}]*\b(width|height|top|left)\s*:)'

# Layout-властивості всередині @keyframes
kf=$(printf '%s\n' "$files" | while IFS= read -r f; do
  perl -ne '
    if (/\@keyframes/) { $in = 1; $depth = 0 }
    if ($in) {
      $depth += () = /\{/g; $depth -= () = /\}/g;
      print "$ARGV:$.: $_" if /(^|[{;])\s*(width|height|top|left|right|bottom|margin[\w-]*|padding[\w-]*)\s*:/;
      $in = 0 if $depth <= 0 && /\}/;
    }
    close ARGV if eof' "$f"
done)
[ -n "$kf" ] && { printf '%s\n' "$kf" | sed 's/^/[keyframes-layout] /'; count=$((count + $(printf '%s\n' "$kf" | wc -l))); }

# :hover без @media (hover: hover) у тому самому файлі
while IFS= read -r f; do
  if grep -q ':hover' "$f" && ! grep -Eq 'hover:[[:space:]]*hover' "$f"; then
    grep -n ':hover' "$f" | sed "s|^|[hover-ungated] $f:|"
    count=$((count + $(grep -c ':hover' "$f")))
  fi
done <<< "$files"

# Рух без prefers-reduced-motion
rm_re='prefers-reduced-motion|useReducedMotion|reducedMotion|matchMedia\([^)]*reduce'
motion_re='transition[[:space:]]*:|animation[[:space:]]*:|@keyframes|\.animate\(|<motion\.|gsap\.'
any_rm=0
printf '%s\n' "$files" | xargs grep -Elq "$rm_re" 2>/dev/null && any_rm=1
while IFS= read -r f; do
  if grep -Eq "$motion_re" "$f" && ! grep -Eq "$rm_re" "$f"; then
    if [ $any_rm -eq 0 ]; then
      echo "[no-reduced-motion] $f: рух є, prefers-reduced-motion немає ніде в проєкті"
    else
      echo "[no-reduced-motion?] $f: рух є, reduced-motion у цьому файлі немає (може бути в іншому — перевір)"
    fi
    count=$((count + 1))
  fi
done <<< "$files"

echo "---"
echo "Кандидатів: $count. Перевір кожного в коді; ease-in на зникненні й height в accordion — допустимі."
