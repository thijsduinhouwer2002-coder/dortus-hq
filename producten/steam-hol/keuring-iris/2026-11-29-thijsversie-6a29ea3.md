# Keuring Iris: speelversie 6a29ea3 als Thijs (#447, na Sanne #445), run 46196314966

Vorige keer als Thijs (#429, 59d5b75): leuk 8, aandacht 7, mooi 7. Wat aandacht 8 tegenhield: wie niets klikt, zag 144 s "Click the dirt to dig." met 1067 goud ongebruikt.

## Hoe gespeeld
- HetHol.exe uit run 46196314966 (main 6a29ea3, bevat #445 da9877a en de ladder van #333), `--main-pack` met Godot 4.3 Linux onder Xvfb, 1920 x 1080, 96 px, `--fixed-fps 12`.
- Oude save: dezelfde exe 8 spelminuten zonder klikken (zaad 14). Dat gaf nu maar 234 goud (de economie veranderde sinds 59d5b75, GEZIEN); daarom goud op 1059 gezet zoals de save van Thijs (GOK: zijn bedrag), `uitleg=4`, zonder `uitleg_v`, `gloop_klik` uit, 519 s weg. Geen koper.
- Gespeeld, zaad 15: niet klikken 150 s met film, niet klikken 480 s zonder film, les plus kopen (`uitleg_klik=8 koper=1 koper_wacht=4`, 150 s) met film. Beelden uit de film op de momenten uit de log.
- Beelden per s niet gemeten: met `--fixed-fps` zegt de teller niets (vorige keer 12,6 gemiddeld).

## Uitslag
- **SCRIPT ERROR: 0** in alle vier runs, ook bij het maken van de save (GEZIEN).
- **#445 werkt (GEZIEN):** welkom "Heroes want your gold. Trap them first!" op 3 s, "Click the dirt to dig." met pijl en vak op 6,1 s, en op 36,2 s "Click Gloop to grow him." met pijl op Gloop, 20 s lang (weg op 56,2 s), daarna weer "dig". `thijsversie-6a29ea3-nietklikken-3-tot-130s.png`, `-gloopteken-45s-hol-2x.png`, `-oude-save-96-gloopteken-45s-ware-maat.png`.
- **Maar daarna nooit meer (GEZIEN):** in 480 s zonder klik komt de Gloop-regel maar één keer. Van 56 tot 480 s alleen "Click the dirt to dig." met 1061 tot 1080 goud ongebruikt. `thijsversie-6a29ea3-nietklikken-480s.log`.
- **Les plus kopen (GEZIEN):** klik op Gloop op 7,3 s, "gloop gehad", Big Gloop gekocht; in 35 s zes keer Gloop en zes keer de put omhoog. Gloop zit op 20 s op een rode troon, het hol groeit naar links (x ±1040 op 8 s, ±860 op 140 s), bord "Next: Ruby Gloop, 36 gold to go". `thijsversie-6a29ea3-oude-save-96-na-kopen-ware-maat.png`, `-les-en-kopen.log`.
- **Cijfers (GOK, als Thijs met een oude save): leuk 8, aandacht 7, mooi 7.**

## Waarom aandacht nog 7
Thijs speelt ernaast en kijkt af en toe. Het enige moment dat het spel zegt dat zijn goud iets koopt, is 20 s, één keer, op 36 tot 56 s. Kijkt hij dan niet, dan ziet hij minutenlang dezelfde regel en 1061 goud dat niets doet. Na de les geldt al de regel van #406 (terug na 45, 90, 180 s); tijdens les stap 2 niet.

## Wat ontbreekt voor een 8
1. **Aandacht:** de Gloop-regel ook tijdens les stap 2 laten terugkomen met 45, 90, 180 s (#460 bij Sanne). Klein werk, daarna speel ik hem opnieuw.
2. **Mooi blijft 7:** links van het hol staat ±54 procent van de strook leeg gras en aarde (hol vanaf x ±1040 op 1920, `-nietklikken-3-tot-130s.png`). Hol 2.0 (#371) kan dit dichten.
3. Bord: letters ±7 px op 96 px, op 2x goed leesbaar, op ware maat net.

## Link voor Thijs
Geen nieuwe link nodig: run 46173374533 (59d5b75) staat al bij de hoofdchat, en deze build is voor Thijs alleen beter bij precies die 20 s. Na #460 mag de link naar die run.

Blinde test `hats-speelscherm-96-oudesave-6a29ea3` gestart (Gloop-teken en na kopen op 96 px, naast Rusty's Retirement, Spirit City, Desktop Defender). Vorige set 59d5b75: welkom NIET GESLAAGD (Gemini plek 3, "te dun en lang"), na kopen GESLAAGD (plek 2).
