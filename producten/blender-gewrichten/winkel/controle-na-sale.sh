#!/usr/bin/env bash
# Controle na de Cyber Week-sale (issue #723, Bram, di 1 dec 2026).
# Leest elke plek met curl en telt de salewoorden. Per plek GOED of FOUT.
# Draaien: bash producten/blender-gewrichten/winkel/controle-na-sale.sh
# Na het plakken van plak-na-sale-2dec.md moet het eindigen op ALLES GOED
# (Superhive mag tot en met wo 2 dec WACHT geven: die sale loopt vanzelf af).
set -u
HIER="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HIER/../../.." && pwd)"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
UA="Mozilla/5.0"
WOORDEN=("CYBER25" "25% off" "Cyber Week" "14.25")
fout=0; wacht=0

tel() { # $1 bestand -> regel met tellingen, zet $som
  som=0; uit=""
  for w in "${WOORDEN[@]}"; do
    n=$(grep -o -- "$w" "$1" | wc -l); som=$((som+n)); [ "$n" -gt 0 ] && uit="$uit $n x \"$w\";"
  done
}

plek() { # $1 naam, $2 url
  local f="$TMP/p"; local code
  code=$(curl -sL -A "$UA" -o "$f" -w '%{http_code}' "$2")
  if [ "$code" != "200" ]; then echo "FOUT   $1: pagina gaf $code ($2)"; fout=1; return; fi
  tel "$f"
  if [ "$som" -eq 0 ]; then echo "GOED   $1: geen salewoorden"; else echo "FOUT   $1:$uit"; fout=1; fi
}

echo "Controle na de sale, $(TZ=Europe/Amsterdam date '+%a %d %b %H:%M') NL"
plek "dortus.com/"               "https://dortus.com/"
plek "dortus.com/yt"             "https://dortus.com/yt/"
plek "dortus.com/click-joints"   "https://dortus.com/click-joints/"
plek "dortus.com/click-cuts"     "https://dortus.com/click-cuts/"
plek "dortus.com/tt"             "https://dortus.com/tt/"
plek "Gumroad Pro"               "https://duinhouwer8.gumroad.com/l/click-joints-pro"
plek "Gumroad gratis"            "https://duinhouwer8.gumroad.com/l/click-joints-free"
# Pro-link op Gumroad gratis kiest Personal voor (#752): anders "Choose an option" en een tik extra.
curl -sL -A "$UA" -o "$TMP/gg" "https://duinhouwer8.gumroad.com/l/click-joints-free"
kaal=$(python3 - "$TMP/gg" <<'PY'
import html, re, sys
s = html.unescape(html.unescape(open(sys.argv[1], encoding="utf-8").read()))
links = re.findall(r"https://duinhouwer8\.gumroad\.com/l/click-joints-pro[^\s\"<\\]*", s)
goed = [l for l in links if "option=1mHrvgaPRTHFGYM4QWZSCA" in l]
# layout=profile is de kaart "meer van deze maker" van Gumroad zelf, niet onze tekst
kaal = [l for l in links if l not in goed and "/CYBER25" not in l and "layout=profile" not in l]
print("%d %d" % (len(goed), len(kaal)))
PY
)
set -- $kaal
if [ "${1:-0}" -ge 1 ] && [ "${2:-1}" -eq 0 ]; then echo "GOED   Gumroad gratis Pro-link: Personal voorgekozen"
else echo "FOUT   Gumroad gratis Pro-link: ${1:-0} met option=, ${2:-?} zonder (moet 0)"; fout=1; fi
# Landt die option-code nog echt op Personal? (Daan #762: hernoemde variant = stil terug naar "Choose an option")
if command -v node >/dev/null && node -e "require('playwright')" 2>/dev/null; then
  node "$HIER/controle-kassa.js" || fout=1
else
  echo "WACHT  Kassa Pro-link: geen node met playwright hier, sla over"
fi
plek "Gumroad Click Cuts"        "https://duinhouwer8.gumroad.com/l/click-cuts"
plek "Blender Extensions"        "https://extensions.blender.org/add-ons/click-joints/"

# Gumroad-cover: mag niet meer de salecover zijn (sticker "-25% CYBER25").
curl -sL -A "$UA" -o "$TMP/g" "https://duinhouwer8.gumroad.com/l/click-joints-pro"
cover=$(grep -oE 'og:image" content="[^"]+' "$TMP/g" | head -1 | sed 's/.*content="//')
if [ -n "$cover" ] && curl -sL -o "$TMP/cover" "$cover"; then
  oordeel=$(python3 -W ignore - "$TMP/cover" "$ROOT/ontwerp/pro-hoofdbeeld-held/beelden" <<'PY'
import sys
from PIL import Image
def klein(p): return list(Image.open(p).convert("L").resize((96, 54)).getdata())
live = klein(sys.argv[1])
def afstand(naam):
    r = klein(sys.argv[2] + "/" + naam)
    return sum(abs(a - b) for a, b in zip(live, r)) / len(live)
sale = afstand("held-knie-r4-gumroad-sale-1920x1080.jpg")
gewoon = afstand("held-knie-r4-gumroad-1920x1080.jpg")
if sale < 2 and sale < gewoon: print("SALE %.1f" % sale)
elif gewoon < 2: print("GEWOON %.1f" % gewoon)
else: print("ANDERS sale %.1f gewoon %.1f" % (sale, gewoon))
PY
  )
  case "$oordeel" in
    SALE*)   echo "FOUT   Gumroad Pro cover: is nog de salecover held-knie-r4-gumroad-sale ($oordeel)"; fout=1 ;;
    GEWOON*) echo "GOED   Gumroad Pro cover: held-knie-r4-gumroad zonder sticker" ;;
    *)       echo "GOED   Gumroad Pro cover: geen van beide held-covers, kijk zelf of er geen sticker op staat ($oordeel)" ;;
  esac
else
  echo "FOUT   Gumroad Pro cover: niet opgehaald"; fout=1
fi

# #680: Pro zet de gratis zelf uit sinds 1.2.9; de oude installeerstap mag niet meer op Gumroad staan.
oud=$(grep -o "turn the free one off first" "$TMP/g" | wc -l)
if [ "$oud" -eq 0 ]; then echo "GOED   Gumroad Pro installeerstap: geen \"turn the free one off first\""
else echo "FOUT   Gumroad Pro installeerstap: nog $oud x \"turn the free one off first\" (plak-rest-680.md stap 1)"; fout=1; fi

# Superhive: eigen sale van 35% tot en met wo 2 dec, loopt vanzelf af.
# Onze beschrijving heeft een eigen regel "Cyber Sale: 35% off ..." die we na afloop weghalen.
curl -sL -A "$UA" -o "$TMP/s" "https://superhivemarket.com/products/click-joints-pro"
tel "$TMP/s"
eigen=$(grep -o "Cyber Sale: 35% off" "$TMP/s" | wc -l)
opsale=$(grep -o '"on_sale":true' "$TMP/s" | wc -l)
vandaag=$(TZ=Europe/Amsterdam date +%Y%m%d)
if [ "$som" -eq 0 ] && [ "$eigen" -eq 0 ] && [ "$opsale" -eq 0 ]; then
  echo "GOED   Superhive Pro: geen sale meer, geen saleregel"
elif [ "$vandaag" -le 20261202 ]; then
  echo "WACHT  Superhive Pro: sale loopt nog tot en met wo 2 dec (on_sale $opsale, eigen saleregel $eigen,$uit salewoorden $som)"; wacht=1
else
  echo "FOUT   Superhive Pro: na wo 2 dec nog on_sale $opsale, eigen saleregel \"Cyber Sale: 35% off\" $eigen,$uit salewoorden $som"; fout=1
fi
# #680: het update log onderaan de Overview moet de live versie noemen.
if grep -q "1.2.9 to 1.2.12 (30 Nov 2026)" "$TMP/s"; then echo "GOED   Superhive update log: noemt 1.2.12"
else echo "FOUT   Superhive update log: stopt bij 1.2.8 (plak-rest-680.md stap 2)"; fout=1; fi

# YouTube: de beschrijving van elk filmpje in de RSS van het kanaal.
curl -sL -A "$UA" -o "$TMP/y" "https://www.youtube.com/feeds/videos.xml?channel_id=UCTspMNCOwnBkGT2LZ7tB2dg"
yt=$(python3 - "$TMP/y" <<'PY'
import re, sys, html
s = open(sys.argv[1], encoding="utf-8").read()
woorden = ["CYBER25", "25% off", "Cyber Week", "14.25"]
n = 0
for e in s.split("<entry>")[1:]:
    vid = re.search(r"<yt:videoId>(.*?)<", e).group(1)
    m = re.search(r"<media:description>(.*?)</media:description>", e, re.S)
    d = html.unescape(m.group(1)) if m else ""
    n += 1
    hits = ["%d x \"%s\"" % (d.count(w), w) for w in woorden if d.count(w)]
    print(("FOUT   YouTube %s: " % vid + "; ".join(hits)) if hits else "GOED   YouTube %s" % vid)
if n == 0: print("FOUT   YouTube: RSS leeg of niet gelezen")
PY
)
printf '%s\n' "$yt"
printf '%s' "$yt" | grep -q "^FOUT" && fout=1

echo
if [ "$fout" -eq 0 ] && [ "$wacht" -eq 0 ]; then echo "ALLES GOED"
elif [ "$fout" -eq 0 ]; then echo "GOED, alleen Superhive wacht nog (vanzelf voorbij na wo 2 dec)"
else echo "NIET GOED"; exit 1; fi
