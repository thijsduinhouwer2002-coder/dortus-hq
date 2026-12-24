#!/usr/bin/env bash
# D57: zet gekeurde patches voor dortus.com in de goede volgorde op een schone kopie van de live site, controleert alles
# en zet een commit klaar. PUSHT NIETS. Stopt bij de eerste fout met de reden.
#   bash d57-plaats.sh nu-ja            partner (gratis Pro: ja), Japans, Japanse gidsen
#   bash d57-plaats.sh nu-nee           hetzelfde, gratis Pro overal weg
#   bash d57-plaats.sh 29dec            uitgave 0.1.15 en hulppagina (na de groene upload, zie d47)
#   bash d57-plaats.sh japans gidsen    losse onderdelen: partner-ja partner-nee cijfers japans gidsen uitgave hulp
# cijfers = eerlijke testcijfers op de partnerpagina, zoals sinds 24 dec op de rest van de site (nog kort te keuren).
# Alleen voor een oefening: PROEF=2026-12-29 (doet alsof het die dag is), SITE=<andere kloon>, KOPIE=<map>
set -uo pipefail
export PYTHONUTF8=1
R=$(cygpath -m "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)")
SITE=${SITE:-C:/Users/thijs/Projects/dortus-site}
DAG=${PROEF:-$(date +%F)}
KOPIE=${KOPIE:-$(cygpath -m "${TEMP:-/tmp}")/d57-site-$(date +%d%H%M%S)}
LOG=$KOPIE.log
STAP="0 voorbereiding"; GEMAAKT=; MAAKBASIS=98271e2627dd0ce58786764dc86feb9318079893   # live site waarop de d57-patches zijn gemaakt
stop() {
  echo; echo "GESTOPT bij stap $STAP"; echo "REDEN: $*"; echo "Er is niets gepusht en geen commit gemaakt."
  [ -n "$GEMAAKT" ] && echo "Kopie opruimen: git -C $SITE worktree remove --force $KOPIE"
  exit 1
}
stap() { STAP="$*"; echo "== $STAP"; }
g() { git -C "$KOPIE" -c core.autocrlf=false "$@"; }

# 0. wat is gekozen, los van de volgorde waarin het is getypt
KEUS=" "
[ $# -gt 0 ] || { sed -n 2,10p "$0"; exit 2; }
for a in "$@"; do case $a in
  nu-ja) KEUS+="partner-ja japans gidsen ";; nu-nee) KEUS+="partner-nee japans gidsen ";; 29dec) KEUS+="uitgave hulp ";;
  partner-ja|partner-nee|cijfers|japans|gidsen|uitgave|hulp) KEUS+="$a ";;
  *) stop "onbekend onderdeel: $a";;
esac; done
heeft() { [[ $KEUS == *" $1 "* ]]; }
heeft partner-ja && heeft partner-nee && stop "kies partner-ja of partner-nee, niet allebei"
[[ $DAG =~ ^2[0-9]{3}-[01][0-9]-[0-3][0-9]$ ]] || stop "datum klopt niet: $DAG"
# Kerst voorbij? De korting stopt zo 27 dec 05:59 UTC.
if [ -n "${PROEF:-}" ]; then [[ $DAG < 2026-12-27 ]] && NA_KERST= || NA_KERST=1
else [ "$(date -u +%s)" -ge "$(date -u -d '2026-12-27 05:59' +%s)" ] && NA_KERST=1 || NA_KERST=; fi
heeft uitgave && [[ $DAG < 2026-12-29 ]] && stop "de uitgave 0.1.15 is pas op 29 dec, na de groene upload (d47, stap 2)"
ZIP=$R/../../../../../dortus-uitgaven/click-joints-0.1.15/click_joints_direct-0.1.15.zip
heeft uitgave && [ ! -f "$ZIP" ] && stop "de winkelzip bestaat nog niet. Eerst: python $R/d47-bouw-direct.py (en toetsen, d47 stap 0b)"
declare -A BESTAND=([partner-ja]=d57-partner-gratis-ja.patch [partner-nee]=d57-partner-gratis-nee.patch
  [cijfers]=d57-partner-cijfers.patch [japans]=d57-japans.patch [gidsen]=d57-gidsen.patch [hulp]=d45-hulppagina-2312.patch)
# waaraan je ziet dat een onderdeel al live staat: bestand|tekst
declare -A KENMERK=([partner-ja]='partners/index.html|<html' [partner-nee]='partners/index.html|<html'
  [cijfers]='partners/index.html|it placed 8, 6, 3, 3, 2 and 0' [japans]='ja/click-joints/free/index.html|<html'
  [gidsen]='ja/click-joints/vroid/index.html|テンペランス（平均的）' [uitgave]='click-joints/index.html|zip, 0.1.15'
  [hulp]='click-joints/free/index.html|id="show-us"')
for f in d57-controle.py m61-kerst-weg-2312.py d47-wissel.py "${BESTAND[@]}"; do [ -s "$R/$f" ] || stop "bestand ontbreekt: $R/$f"; done

stap "1 schone kopie van de live site"
[ -e "$KOPIE" ] && stop "de map bestaat al: $KOPIE"
git -C "$SITE" fetch -q origin main || stop "ophalen van de live site lukt niet (internet of toegang)"
BASIS=$(git -C "$SITE" rev-parse --verify -q FETCH_HEAD) || stop "geen commit van de live site gevonden"
git -C "$SITE" -c core.autocrlf=false worktree add -q --detach "$KOPIE" "$BASIS" || stop "de kopie maken lukt niet"
GEMAAKT=1
[ -z "$(g status --porcelain)" ] || stop "de kopie is niet schoon"
echo "   live site: ${BASIS:0:7}, datum $DAG, kopie $KOPIE"
if [ -n "$NA_KERST" ]; then
  python "$R/m61-kerst-weg-2312.py" "$KOPIE" --controle > "$LOG" 2>&1 \
    || stop "de kerstkorting is voorbij maar staat nog op de live site. Eerst m61-kerst-weg-2312.md deel A. Plekken: $LOG"
fi

# de uitgangstekst van d57-gidsen.patch klaarleggen, zodat samenvoegen kan als de live site daarna is veranderd
if heeft gidsen; then
  (export GIT_INDEX_FILE=$KOPIE.idx; g read-tree $MAAKBASIS && g apply --cached "$R/d57-japans.patch") > /dev/null 2>&1; rm -f "$KOPIE.idx"
fi
SITEMAP=()
for p in partner-ja partner-nee cijfers japans gidsen uitgave hulp; do
  heeft $p || continue
  stap "2 $p erop zetten"
  grep -qsF -- "${KENMERK[$p]#*|}" "$KOPIE/${KENMERK[$p]%%|*}" && stop "$p staat al op de live site; laat dit onderdeel weg"
  if [ $p = uitgave ]; then
    python "$R/d47-wissel.py" site1 "$KOPIE" > "$LOG" 2>&1 || stop "d47-wissel.py site1: $(tail -1 "$LOG")"
    g add -A || stop "git add"
    continue
  fi
  F=$R/${BESTAND[$p]}
  if [ $p = hulp ]; then grep -q "zip, 0\.1\.15" "$KOPIE/click-joints/index.html" || stop "de hulppagina hoort bij 0.1.15, en die staat nog niet op de site. Kies: uitgave hulp"; fi
  if ! g apply --index --exclude=sitemap.xml "$F" 2> "$LOG"; then
    FOUTREGEL=$(grep -m1 error "$LOG")
    [ $p = cijfers ] && [ ! -f "$KOPIE/partners/index.html" ] && stop "cijfers past alleen op de partnerpagina. Kies: partner-ja cijfers (of partner-nee cijfers)"
    [ $p = gidsen ] && [ ! -f "$KOPIE/ja/click-joints/free/index.html" ] && stop "gidsen past alleen na japans. Kies: japans gidsen"
    # de live site is intussen veranderd: samenvoegen zoals git dat bij een merge doet, en stoppen zodra twee mensen dezelfde regel wijzigden
    g apply --3way --exclude=sitemap.xml "$F" > "$LOG" 2>&1 || stop "de patch past niet meer op de live site: $FOUTREGEL. Botst: $(g diff --name-only --diff-filter=U | tr '\n' ' ')"
    echo "   LET OP: de live site was hier veranderd, samengevoegd zonder botsing. Lees na: ${FOUTREGEL#error: patch failed: }"
  fi
  SITEMAP+=("$F")
done
if [ -n "$NA_KERST" ] && [ -f "$KOPIE/partners/index.html" ]; then
  stap "3 kerstregel uit de nieuwe partnerpagina"
  sed -i '/class="plans-note sale-xmas"/d; /src="\/sale-2212\.js"/d' "$KOPIE/partners/index.html" && g add partners/index.html || stop "kerstregel weghalen lukt niet"
fi

if heeft partner-nee; then
  stap "3 gratis Pro-licentie nergens meer op de site"
  OVER=$(cd "$KOPIE" && grep -rlPz --include=*.html --include=*.txt 'free\s+Pro\s+licen[cs]e' .); CODE=$?
  [ $CODE = 1 ] || stop "de gratis Pro-licentie staat nog op: ${OVER:-(zoeken mislukt)}"
fi

stap "4 sitemap: nieuwe pagina's erbij, datums op $DAG"
python "$R/d57-controle.py" sitemap "$KOPIE" "$BASIS" "$DAG" ${SITEMAP[@]+"${SITEMAP[@]}"} || stop "sitemap klopt niet, zie de regel hierboven"
g add sitemap.xml || stop "git add"

stap "5 links, ankers, dubbele id's en sitemap"
python "$R/d57-controle.py" links "$KOPIE" "$BASIS" || stop "er zijn nieuwe fouten in links of pagina's, zie hierboven"
[ -z "$(g diff --name-only)$(g ls-files --others --exclude-standard)" ] || stop "er staan bestanden buiten de commit: $(g status --short | head -3)"

stap "6 kerstscript m61"
[ -n "$NA_KERST" ] && OPTIE=--controle || OPTIE=
python "$R/m61-kerst-weg-2312.py" "$KOPIE" $OPTIE > "$LOG" 2>&1; CODE=$?
[ $CODE = 0 ] && grep -q "^UITSLAG: SCHOON" "$LOG" || { grep FOUT "$LOG" | head -5; stop "m61 eindigt niet op SCHOON (code $CODE), log: $LOG"; }
[ -z "$(g diff --name-only)" ] || stop "m61 heeft iets gewijzigd, dat hoort hier niet"
echo "   SCHOON"

stap "7 persoonsgegevens en sleutels"
TREE=$(g write-tree) && PROEFCOMMIT=$(g commit-tree "$TREE" -p "$BASIS" -m proef) || stop "git write-tree"
[ "$TREE" != "$(g rev-parse "$BASIS^{tree}")" ] || stop "er is niets veranderd"
(cd "$KOPIE" && python "$R/../../../controle/check.py" "$BASIS" "$PROEFCOMMIT") > "$LOG" 2>&1 || stop "check.py: $(tail -3 "$LOG")"
echo "   goed"

stap "8 commit klaarzetten"
g commit -q -m "Site:${KEUS% }" || stop "git commit"
STAP="8 (de commit bestaat al, wel nakijken)"
[ "$(g rev-parse HEAD^)" = "$BASIS" ] && [ "$(g rev-parse 'HEAD^{tree}')" = "$TREE" ] && [ -z "$(g status --porcelain)" ] || { echo "FOUT: commit is niet wat er gekeurd is; niet pushen"; exit 1; }
g --no-pager show --stat --format='   %h %s' HEAD
echo
echo "KLAAR, niet gepusht. Bekijk: git -C $KOPIE show"
echo "Pushen:   git -C $KOPIE push origin HEAD:main     (geweigerd? iemand was eerder: dit script opnieuw draaien)"
echo "Opruimen: git -C $SITE worktree remove $KOPIE     (pas na het pushen)"
