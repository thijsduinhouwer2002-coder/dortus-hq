# Hol 2.0 figuren met rand, bord als plank (#716), Olaf 1 dec 2026

Daan #712 (kan 1, 3, 5): "de figuren blijven klein en grijs", Gemini: "muted and hard to read at a glance"; het zwarte blok rechtsboven hing los op de lucht van het bureaublad.

**Wat er veranderde (tak `hol2-proef`):**
- Helden en Gloop krijgen bij de start een donkere rand van 1 kunstpixel en iets meer kleur (verzadiging x 1,3, helderheid x 1,06, donkere lijntjes blijven). Nieuw bestand `hol2/rand.gd`. Elk beeld krijgt 1 px ruimte links, rechts en boven; anker en hoogte gaan 1 omhoog, dus elke kunstpixel blijft op zijn plek. Kost per beeld niets (één keer bij de start).
- Doel, stuurknop, goud en hoeden staan op één houten plank met twee paaltjes in het gras (`plank` in `hol2/bord.gd`), in plaats van twee halfdoorzichtige zwarte blokken op de lucht. Schuif je naar beneden, dan blijft de plank 3 spelpx onder de bovenrand zonder paaltjes.
- `bewijs-hol2-687/LEESMIJ.md`: "tot en met 809 hoog schaal 1".
- `itch/maak_schermen.py`: waar het spel niets tekent (zwart in Xvfb) komt bij x0 = -1 het bureaublad, zoals op Windows.

**Bewijs (GEZIEN, Linux, Godot 4.3, Xvfb 1920x1080, film=2, zaad 7):**
- `strook-1080-schaal2-rand-plank.png`: de strook op 94 s, schaal 2 (240 schermpx). Voor: `voor-687-strook.png`.
- `figuren-met-rand-2x.png` (30 s, rechterhelft 2x) en `plank-op-gras-2x.png` (bord 2x).
- `bureau-1080-schaal2-ware-maat.png`: op ware maat op een bureaublad, voor de blinde test (set `organisatie/blindtest/sets/hats-hol2-716-rand.json`).
- Toetsen: de 11 van main en toets_hol2 0 FOUT, met 2 nieuwe regels in toets_hol2 (rand: beeld 19 x 17, anker 5, figuur op dezelfde plek, 35 randpixels; plank: paaltjes tot in het gras). Film 100 s: 0 SCRIPT ERROR.

## Ronde 2, 1 dec ±07:40 NL (Olaf): figuren groter
Blinde test ronde 1 (`organisatie/blindtest/uitslag/hats-hol2-716-rand-2026-12-01-0718.md`): GESLAAGD, Gemini 2 keer plek 2 (GEZIEN), maar ronde 2 zei nog "Increase color contrast and character size so the underground activities pop out more clearly". De figuren stonden dus nog als zwak punt in de opmerkingen; issue #716 vraagt dat dat weg is.
- Tak `hol2-proef` a80190c0: helden 16 naar 20 spelpx, Gloop 20 naar 24 (`maak_kunst.py` `HELD_H` en `GLOOP_H`, dezelfde renders van Mila, tegels en hoeden gelijk: md5 gelijk, GEZIEN). Lijf en icoon van Gloop groeien mee (22 breed). Een verdieping is 44 spelpx, dus een held is nu bijna de helft van de kamer, zoals bij Rusty.
- `itch/maak_schermen.py`: de heuvel van het bureaublad loopt nu door tot de taakbalk, zodat achter de lege lucht van de strook rechts geen zwarte balk meer staat (die stond er in ronde 1 nog).
- Bewijs (GEZIEN, Linux, Godot 4.3, Xvfb 1920x1080, film=2, zaad 7, schaal 2): `strook-1080-groter.png` (94 s), `figuren-groter-2x.png` (30 s, rechterhelft 2x), `bureau-1080-groter-ware-maat.png` (voor de blinde test, set `hats-hol2-716-rand` ronde 2).
- Toetsen lokaal (Linux): de 11 van main en toets_hol2 0 FOUT; toets_hol2 leest de maat nu uit `kunst.json`. Film 110 s: 0 SCRIPT ERROR.
- CPU: elk beeld evenveel figuren, alleen iets grotere plaatjes; geen meetbaar verschil verwacht (GOK). Ronde 4 (rand en plank, run 46545434079, GEZIEN in `steam-hol2-cpu/cpu.txt` op `schermen`): proef 0,87 en 1,08 (zelfde build twee keer) tegen voor 0,58 op 120, 1,26 tegen 0,89 op 216, CPU-s per 10 s; het verschil tussen de twee gelijke builds is even groot als dat tussen voor en na, dus niet merkbaar hoger.

## Ronde 3, 1 dec ±07:40 NL (Olaf): rustiger venster
Ronde 2 (`uitslag/hats-hol2-716-rand-2026-12-01-0731.md`, GEZIEN): NIET GESLAAGD, Gemini 2,5 (plek 2 en 3). Over de figuren geen woord meer; beide opmerkingen gaan over het begrotingsvenster ("spreadsheet overlay makes it look stressful instead of cozy"). Het spel is gelijk; alleen het venster erboven verandert: `bureau-1080-groter-notes.png` (Notes.txt met "check on Gloop") en `bureau-1080-groter-web.png` (recept), beide als kandidaat in de set.

## Moet uit Daan #733, 1 dec ±11:00 NL (Olaf): klok gelijk aan de notities
In `bureau-1080-groter-notes.png` zei de klok "Sat 28 Nov" en de notities "Monday". De klok zegt nu "Mon 30 Nov"; alleen die regel in de taakbalk is veranderd (verschil tussen voor en na alleen in het vak 1825 tot 1895 x 1060 tot 1069, GEZIEN). `itch/maak_schermen.py` tekent voortaan ook "Mon 30 Nov", zodat een nieuw beeld gelijk blijft. Geen nieuwe blinde test nodig (Daan #733).
