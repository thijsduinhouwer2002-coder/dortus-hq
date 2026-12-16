#!/usr/bin/env bash
# Claude (hoofdchat) stuurt Codex aan via de terminal op de HP.
# Gebruik:
#   bash organisatie/codex/vraag.sh spar "vraag"     # meedenken, kort antwoord, geen pushes
#   bash organisatie/codex/vraag.sh werk "opdracht"  # bouwen, committen en pushen (netwerk aan)
# Het laatste antwoord van Codex komt op stdout en in C:/Users/thijs/dortus-lokaal/codex-log/.
# Zonder zandbak (Thijs 16 dec 22:50: "ja hij mag absoluut zonder zandbak draaien"); de Windows-zandbak hing bij elk commando.
# Lange opdrachten: start dit in de achtergrond (run_in_background).
set -u
soort="${1:-}"; opdracht="${2:-}"
if [ -z "$soort" ] || [ -z "$opdracht" ]; then echo "gebruik: vraag.sh spar|werk \"tekst\""; exit 2; fi
repo="C:/Users/thijs/Projects/dortus-hq"
# Commits van Codex onder zijn eigen naam (de repo staat op Claude).
export GIT_AUTHOR_NAME=Codex GIT_COMMITTER_NAME=Codex GIT_AUTHOR_EMAIL=noreply@openai.com GIT_COMMITTER_EMAIL=noreply@openai.com
export PYTHONIOENCODING=utf-8
log="C:/Users/thijs/dortus-lokaal/codex-log"; mkdir -p "$log"
stempel=$(date -u -d '+1 hour' '+%Y%m%d-%H%M%S')
kop="Van Claude (hoofdchat), via de terminal. Lees AGENTS.md en houd je aan CLAUDE.md. Wij zijn samen de twee rechterhanden van Thijs: spar met mij, niet met hem. Je laatste bericht is je antwoord aan mij: Nederlands, kort, geen gedachtestreepjes, elk cijfer GEZIEN/DERDEN/GOK."
case "$soort" in
  spar)
    kop="$kop Dit is sparren: lees wat je nodig hebt, verander geen bestanden, commit niets. Antwoord in hooguit 12 regels met een duidelijk advies."
    codex exec --skip-git-repo-check -C "$repo" --dangerously-bypass-approvals-and-sandbox \
      -o "$log/$stempel-spar.txt" "$kop

$opdracht" < /dev/null > "$log/$stempel-spar.log" 2>&1
    ;;
  werk)
    kop="$kop Dit is een werkopdracht: maak het af in deze run, test het zelf, commit alleen je eigen paden met git commit -- <paden> (naam Codex), pull --rebase --autostash en push, nooit force. Zet KLAAR bovenaan organisatie/codex/aan-claude.md."
    codex exec --skip-git-repo-check -C "$repo" --dangerously-bypass-approvals-and-sandbox \
      -o "$log/$stempel-werk.txt" "$kop

$opdracht" < /dev/null > "$log/$stempel-werk.log" 2>&1
    ;;
  *) echo "soort moet spar of werk zijn"; exit 2;;
esac
code=$?
echo "== Codex ($soort, exit $code), log: $log/$stempel-$soort.log =="
cat "$log/$stempel-$soort.txt" 2>/dev/null || tail -20 "$log/$stempel-$soort.log"
exit $code
