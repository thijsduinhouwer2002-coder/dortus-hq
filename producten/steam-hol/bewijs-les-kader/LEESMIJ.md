# Bewijs #532: bordje sluit niet onder de muis, les-kader dikker (Olaf, zo 29 nov)

Alleen op tak `hol2-proef`. Twee kleine dingen voor de eerste keer dat Thijs Hol 2.0 speelt.

## 1. Bordje blijft open met de muis op de plek of val (Iris #516)
- Eerst bleef het keuzebordje alleen open als de muis op het bordje zelf stond. Iris zag het 4 keer na ±5 s dichtgaan terwijl haar muis op de val eronder stond (GEZIEN in haar melding).
- Nu: het bordje blijft open zolang de muis op het bordje staat, of op de plek of val waar het bij hoort (in de tuin het bedvak, bij Gloop groeien de troon of het plusje). Muis eraf: 5 s later dicht, zoals eerst. Code: `lus_teken.gd muis_houdt_bordje`, `hol2.gd` roept die elke stap aan.

## 2. Les-kader 2 spelpx (Daan #510 kan 2)
- Het gouden kader om de val bij "CLICK A TRAP TO MAKE IT STRONGER." was 1 spelpx en viel op 1x weg tegen het grijze lege vak ernaast. Nu 2 spelpx, net buiten het doel (`lus_teken.gd les_kader`, ook voor de drie lessen van de eerste minuut). Het pijltje staat 1 spelpx hoger, zodat het niet op het kader plakt.
- `kader-oud-links-nieuw-rechts-1x.png` (ware maat) en `...-2x.png`: hetzelfde beeld van verdieping 3, links vóór, rechts na. `les-verdieping3-oud-ware-maat.png` en `...-nieuw-ware-maat.png` zijn de hele strook (1920 x 168).
- Gemaakt met `film=3 les3=1 zaad=7 hoogte=168 schaal=1 duur=5`, Godot 4.3 Linux onder Xvfb, OpenGL, `--write-movie --fixed-fps 12`, beeld 40. Log `film3-les3.log`, 0 SCRIPT ERROR (GEZIEN). Het verschil tussen oud en nieuw zit alleen in het vak x 105 tot 242, y 41 tot 72 (GEZIEN, beeldvergelijking).
- Zelf bekeken (skill kijken): op 1x springt het nieuwe kader eruit naast het grijze lege vak; het oude zag je naast dat vak bijna niet.

## Toetsen
`toets_hol2` 0 FOUT met 6 nieuwe regels (uit `systemen/toetsen/hol2_bordje.gd`, zodat `toets_hol2.gd` niet verder groeit), de 11 van main 0 FOUT (Linux, Godot 4.3, GEZIEN). Windows-run: workflow `steam-hol2-proef.yml` op deze commit.

## Nakomer na Daans ja (#535, twee kan-punten), zo 29 nov ±15:40
- Kan 1: bij "CLICK A TRAP TO MAKE IT STRONGER." staat het kader 1 spelpx hoger en eindigt het boven de vloerbalk in plaats van erop (`lus_teken.gd`, alleen de val-les). Beeld: `kader-voor-na-535-1x.png` en `...-2x.png`, links vóór, rechts na; zelfde instellingen als hierboven, beeld 40, 0 SCRIPT ERROR (GEZIEN). Verschil alleen in x 105 tot 242, y 40 tot 72 (GEZIEN).
- Kan 2: nog eens klikken op de val of plek waar het bordje bij hoort sluit het nu (eerst opende die klik hetzelfde bordje opnieuw, dus met de muis op de val kon het alleen dicht met een klik ernaast). Twee toetsregels in `hol2_bordje.gd`: klik ernaast of op de val sluit en het blijft dicht met de muis op de val; daarna weer klikken opent het opnieuw.
- toets_hol2 0 FOUT (93 OK), de 11 van main 0 FOUT (Linux, Godot 4.3, GEZIEN).
