#!/usr/bin/env bash
# Controle na het plakken van plak-beschrijving-584.md (issue #584).
# Leest de pagina met curl en telt de Pro-woorden in de beschrijving.
set -u
URL="https://extensions.blender.org/add-ons/click-joints/"
html=$(curl -s "$URL") || { echo "FOUT: pagina niet opgehaald"; exit 1; }
besch=$(printf '%s' "$html" | python3 -c '
import sys
s=sys.stdin.read()
a=s.find("<p>Turn a sculpt")
b=s.find("ext-detail-changelog")
print(s[a:b] if a>=0 and b>a else "")
')
[ -n "$besch" ] || { echo "FOUT: beschrijving niet gevonden op de pagina"; exit 1; }
fout=0
for woord in "shoulders" "hinges" "Fit test strip" "superhivemarket.com" "Want the whole figure"; do
  n=$(printf '%s' "$besch" | grep -o "$woord" | wc -l)
  if [ "$n" -eq 0 ]; then echo "GOED  0 keer \"$woord\""; else echo "FOUT  $n keer \"$woord\""; fout=1; fi
done
n=$(printf '%s' "$besch" | grep -o 'href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=blender-extensions"' | wc -l)
if [ "$n" -eq 1 ]; then echo "GOED  1 keer de Gumroad-link met Personal voorgekozen"; else echo "FOUT  $n keer de Gumroad-link (moet 1)"; fout=1; fi
for zin in "stays free" "articulated, poseable" "Support: thijs@dortus.com"; do
  if printf '%s' "$besch" | grep -q "$zin"; then echo "GOED  \"$zin\" staat er"; else echo "FOUT  \"$zin\" mist"; fout=1; fi
done
[ "$fout" -eq 0 ] && echo "ALLES GOED" || { echo "NIET GOED"; exit 1; }
