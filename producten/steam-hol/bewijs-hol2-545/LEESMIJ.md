# Bewijs #545: les, bordje en tuin in beeld na verdieping 3 (Iris #533 zwaarste punt)

Olaf, 29 nov 2026, tak `hol2-proef`. Gespeeld met Godot 4.3 (Linux, Xvfb, `--write-movie`, 4 beelden per s), zaad 7, hoogte 120. De beelden zijn het spelbeeld van 120 spelpx; de 2x-beelden zijn 2 keer vergroot zoals het venster op een scherm met schaal 2 (spelbeeld 960 breed).

## Wat er veranderde voor de speler

1. **De strook schuift niet vanzelf zolang de les of het keuzebordje staat.** Eerst schoof hij na 10 s zonder muis naar de troon, ook als de les van verdieping 3 nog stond; dan viel de tekst boven de rand. Nu wacht hij tot de les weg is (30 s of de eerste opwaardering) en het bordje dicht is. Een les die ook op de rustplek helemaal in beeld staat (de les van de eerste minuut, rustplek de tuin) houdt hem niet tegen; anders kwam de strook na de besturen-stand niet terug (Windows-run 46283527412 op 8aedff9c, stap focus, nu opgelost). In de film met les3=1 schuift hij pas op 31,2 s, na de les (GEZIEN, log). (`lus_teken.gd` `houdt_strook`, `hol2.gd` `_werk_scroll`)
2. **Het bordje van verdieping 1 staat onder de val als het boven niet past.** Rust de strook bij de troon (48 spelpx omlaag), dan begon het bordje op y 40, dus 8 spelpx boven de rand. Nu staat het onder de vloerbalk (y 75 tot 92, beeld 48 tot 168, GEZIEN in toets_hol2). Ook de lestekst gaat nooit meer boven de bovenrand van wat je ziet. (`lus_teken.gd` `menu_rect`, `_teken_les`)
3. **Rijpe hoeden in beeld terwijl de strook bij de troon rust: de tuinwijzer.** Staat de strook 12 spelpx of meer omlaag en is er een rijpe hoed, dan hangt er bovenaan, recht boven dat bed, een donker plaatje met een gouden pijl omhoog, de hoed en het aantal rijpe hoeden; de rand knippert zacht. Een klik erop schuift de strook naar de tuin. Het plaatje blijft links van het doel en de stuurknop. (nieuw bestand `hol2/tuinwijzer.gd`)

## Beelden

| Bestand | Wat je ziet |
|---|---|
| `les-16s-1x.png`, `les-16s-2x.png` | film=3 les3=1 op 16 s (15 s zonder muis): de les "CLICK A TRAP TO MAKE IT STRONGER." met kader en pijl staat helemaal in beeld, de strook is niet geschoven (log: geen "schuift terug") |
| `bordje-v1-bij-troon-1x.png`, `-2x.png` | film=3 op 6,5 s: strook bij de troon (schuift terug naar 48 op 1,2 s), bordje van de val op verdieping 1 (x 1120) staat onder de val, helemaal in beeld |
| `tuinwijzer-1x.png`, `-2x.png` | film=3 tuin3=1 op 3 s: strook bij de troon, linksboven twee tuinwijzers (elk 2 rijpe hoeden) |

Zelf maken: `godot --path producten/steam-hol/godot --write-movie f.png --fixed-fps 4 -- hoogte=120 film=3 zaad=7 duur=17 schaal=1 les3=1` (of zonder `les3`, of met `tuin3=1`).

## Toetsen

De 11 van main en toets_hol2: 0 FOUT (GEZIEN, lokaal Godot 4.3 Linux). Nieuw: `systemen/toetsen/hol2_rand.gd` met 10 regels (rustplek 48, les houdt de strook, na 30 s niet meer, les van de eerste minuut houdt de strook niet weg van de tuin, bordje houdt de strook, bordje onder de val in beeld, muis houdt het bordje eronder open, geen tuinwijzer bij de tuin, tuinwijzer boven het juiste bed met 2 hoeden, klik schuift naar de tuin). De Windows-toetsen en de .exe draaien in de workflow `steam-hol2-proef.yml` op deze push.
