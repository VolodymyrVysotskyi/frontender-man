#!/usr/bin/env bash
# review-interface: статичні підказки для ревʼю реалізації інтерфейсу.
# Кандидати, а не вердикт: кожну знахідку перевір у коді (SKILL.md, knowledge/checks/candidates.md).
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

[ -z "$files" ] && { echo "Немає файлів для скану."; exit 0; }

printf '%s\n' "$files" | perl -e '
use strict; use warnings;
my @files = map { chomp; $_ } <STDIN>;
my $count = 0;
my ($dark, $scheme) = (0, 0);
sub line_of { my ($text, $pos) = @_; return 1 + (() = substr($text, 0, $pos) =~ /\n/g); }
sub hit { my ($tag, $f, $ln, $s) = @_; $s =~ s/\s+/ /g; $s = substr($s, 0, 140);
          print "[$tag] $f:$ln: $s\n"; $count++; }

for my $f (@files) {
  open(my $fh, "<", $f) or next; local $/; my $t = <$fh>; close $fh;

  # cand-form-01: поля з даними людини без autocomplete
  while ($t =~ /(<input\b(?:[^>{]|\{[^}]*\})*>)/gs) {
    my ($tag, $p) = ($1, $-[1]);
    next if $tag =~ /autocomplete\s*=|autoComplete\s*=/;
    next if $tag =~ /type\s*=\s*["\x27](hidden|submit|button|checkbox|radio|file|range|color|search)["\x27]/;
    if ($tag =~ /type\s*=\s*["\x27](email|tel|password)["\x27]/ ||
        $tag =~ /name\s*=\s*["\x27{][^"\x27}]*(email|phone|tel|name|address|city|zip|postal|card|otp|code|password)/i) {
      hit("input-no-autocomplete", $f, line_of($t, $p), $tag);
    }
  }
  # cand-form-04: блокування вставки
  while ($t =~ /(onPaste\s*=|addEventListener\(\s*["\x27]paste["\x27]|\.onpaste\s*=)/g) {
    hit("paste-blocked?", $f, line_of($t, $-[1]), (split /\n/, substr($t, $-[1], 100))[0]);
  }
  # cand-form-05: шрифт полів < 16px
  while ($t =~ /([^{}]*\b(?:input|textarea|select)\b[^{}]*)\{([^}]*)\}/g) {
    my ($sel, $body, $p) = ($1, $2, $-[2]);
    if ($body =~ /font-size\s*:\s*((?:1[0-5]|[0-9])(?:\.\d+)?px|0?\.\d+r?em)/) {
      $sel =~ s/^\s+//; hit("input-font<16", $f, line_of($t, $p), "$sel { font-size: $1 }");
    }
  }
  while ($t =~ /(<(?:input|textarea|select)\b[^>]*class(?:Name)?\s*=\s*["\x27][^"\x27]*\btext-(?:xs|sm)\b[^>]*>)/gs) {
    hit("input-font<16", $f, line_of($t, $-[1]), $1);
  }
  # cand-nav-01: div/span/li з onClick
  while ($t =~ /(<(?:div|span|li|td|tr)\b(?:[^>{]|\{[^}]*\})*?\bon[Cc]lick\b(?:[^>{]|\{[^}]*\})*>)/gs) {
    my ($tag, $p) = ($1, $-[1]);
    next if $tag =~ /role\s*=\s*["\x27](button|link|tab|menuitem|option)["\x27]/;
    hit("div-onclick", $f, line_of($t, $p), $tag);
  }
  # cand-touch-02: заборона масштабу
  while ($t =~ /(user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b|userScalable\s*:\s*false|maximumScale\s*:\s*1\b)/g) {
    hit("zoom-disabled", $f, line_of($t, $-[1]), $1);
  }
  # cand-touch-03: обробники перетягування (знайти альтернативу)
  while ($t =~ /(\bonDrag\w*\s*=|\bdraggable\b|\bdrag\s*=\s*["\x27{]|\buseDrag\b|["\x27]pointermove["\x27]|\bonPointerMove\s*=|["\x27]touchmove["\x27])/g) {
    hit("drag-handler", $f, line_of($t, $-[1]), (split /\n/, substr($t, $-[1], 80))[0]);
  }
  # cand-a11y-01: outline: none без :focus-visible у файлі
  if ($t !~ /focus-visible/) {
    while ($t =~ /(outline\s*:\s*(?:none|0)\b|\boutline-none\b)/g) {
      hit("outline-none", $f, line_of($t, $-[1]), $1);
    }
  }
  # cand-a11y-02: кнопка без тексту і без aria-label
  while ($t =~ /<button\b((?:[^>{]|\{[^}]*\})*)>(.*?)<\/button>/gs) {
    my ($attrs, $inner, $p) = ($1, $2, $-[0]);
    next if $attrs =~ /aria-label(?:ledby)?\s*=|title\s*=/;
    (my $txt = $inner) =~ s/<(?:[^>{]|\{[^}]*\})*>//gs; $txt =~ s/\{[^}"\x27`]*\}//gs; $txt =~ s/&nbsp;|\s//g;
    hit("icon-button-no-label", $f, line_of($t, $p), "<button$attrs>") if $txt eq "";
  }
  # cand-a11y-03: toast без role=status / aria-live
  if ($t =~ /\b(toast|Toast|snackbar|Snackbar)\b/ && $t !~ /role\s*=\s*["\x27](status|alert)["\x27]|aria-live/ && $f !~ /\.(css|scss|sass|less)$/) {
    hit("toast-no-live?", $f, 0, "згадано toast, але немає role=status / aria-live (може бути в бібліотеці)");
  }
  $dark   ||= ($t =~ /prefers-color-scheme\s*:\s*dark|\[data-theme\s*=\s*["\x27]?dark|\.dark\b/);
  $scheme ||= ($t =~ /(?<!prefers-)color-scheme/);
}
# cand-theme-01: темна тема без color-scheme
if ($dark && !$scheme) { print "[no-color-scheme] проєкт: є темна тема, немає color-scheme ніде\n"; $count++; }
print "---\nКандидатів: $count. Перевір кожного в коді; правила — knowledge/checks/candidates.md.\n";
'
