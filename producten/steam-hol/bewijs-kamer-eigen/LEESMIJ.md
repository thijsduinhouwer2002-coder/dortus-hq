# Elke kamer een eigen stuk, en leven dat beweegt (Sanne, #497, Iris #594), alleen op tak `hol2-proef`

Iris gaf het warme hol (7fd5eaa) mooi 8 op 2x en 7 op ware maat. Haar twee punten: elke kamer is dezelfde kamer (fakkel, plank, vlag, ton op dezelfde plek), en op 120 px bewegen alleen helden en Gloop. De blinde test van 7fd5eaa gaf plek 3,5 en 4,0 (GEZIEN, `organisatie/blindtest/uitslag/hats-speelscherm-hol2-7fd5eaa-2026-11-30-0248.md` op main).

Wat er veranderde voor de speler:
- **Elke kamer heeft een stuk dat alleen daar staat** (`hol2/sier.gd`): een bed met rode deken, een hoop goud met een hoedje, een kookpot op een vuurtje, een boekenkast, een harnas met pluim, een spin in een groot web, de botten van een gevallen held met zijn hoed, een kapstok met drie hoeden. Buren zijn nooit gelijk en het stuk staat om en om links en rechts; ton en kist schuiven naar de andere kant. Op zaad 11 (216 px) heeft 15 van de 18 open kamers zijn stuk; in de andere 3 staat er een ladder of bouwplek (GEZIEN, toets).
- **Fakkellicht flakkert**: elke fakkel een eigen zacht ritme (twee golven, sterkte 0,03 tot 0,13), zodat het niet als knipperen leest (`hol2/sier_leven.gd`).
- **Vleermuizen**: in één op drie kamers fladdert er een vleermuis 14 s golvend langs het plafond en hangt hij daarna 8 s ondersteboven in de hoek.
- Geen rng in het bewegende deel en een eigen vast zaad in de sier: kaart, kopers en balans blijven precies gelijk. Nog steeds 120 beelden per 10 s (GEZIEN, film=3, 216).

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 -- film=3 zaad=11 schaal=1 hoogte=216 duur=802`.
- `strook-216-links-2x.png`, `strook-216-rechts-2x.png`: de hele strook op 2x.
- `kamers-4x.png`: vier kamers van dichtbij (bed, botten met hoed, hangende vleermuizen).
- `vleermuis-en-licht-2x.gif`: 60 beelden van hetzelfde stuk, de vleermuizen en het licht bewegen.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met 2 regels erbij in `systemen/toetsen/hol2_sier.gd` (eigen stuk in minstens 2 op 3 open kamers en buren nooit gelijk; vleermuis blijft in zijn kamer boven de vallen, beweegt, en het licht blijft zacht). film=2 op 120 en film=3 op 216: 0 SCRIPT ERROR. Alleen bestanden in `hol2/` en de hol2-toets veranderden, main niet.
