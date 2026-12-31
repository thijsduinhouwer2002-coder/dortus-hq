# Keuring blender-gewrichten gratis Click Joints 0.1.16 (klaargezet, niet live), 31-12-2026, automatische keurder
Wat ik keurde: commit 7274ea21a (reeks a892e1e..657c009): CHANGELOG, architectuur.md, `e2e/toets_hulp_gratis.py`, `uitgave/bouw_0116.py`, `uitgave/wissel_0116.py`. De twee zips kreeg ik niet te zien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
Er is geen aparte opdracht voor 0.1.16. Ik toets tegen de commitbelofte: "main plus de hulp uit 0.1.15", niet live.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bouw_0116.py` neemt de gratis `.py`-bestanden van main, voegt `paneel.py` van main en 0.1.15 samen (met 0.1.14 als voorouder) en zet versie 0.1.16 in het manifest. Dat past bij de belofte. | Feit (uit de code) | Hoog | n.v.t. |
| 2 | Of de twee zips echt gelijk zijn aan wat het script maakt, en of de hulp erin zit, kan ik niet zien. | Vermoeden | Midden | Zelf `python3 uitgave/bouw_0116.py` draaien en de sha256 vergelijken met `NIEUW` en `DIRECT` in `wissel_0116.py`. |
| 3 | De bouw neemt alleen `*.py` uit de map en het manifest. Een ander bestand in `click_joints/` (licentie, data) zou ontbreken. | Vermoeden | Laag | `e2e/toets_zips.py` en de toets met echte klikken op deze zips. |
| 4 | De regel in de CHANGELOG over te zware snedes ("stops with a message and leaves your model unchanged") komt overeen met `zwaar.py` in architectuur.md (`TeZwaar`, model blijft heel). | Feit (tekst tegen tekst) | Hoog | n.v.t. |
| 5 | Er is geen run-id of uitslag van `toets_hulp_gratis.py` op de 0.1.16-zip. De toets bestaat, maar ik zie niet dat hij groen was. | Feit (er staat geen uitslag in de wijziging) | Hoog | Een groene run met `[hulp] KLAAR 0 FOUT` en drie STL's. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande toets aangepast. Er is alleen een nieuwe toets bijgekomen. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Alle nieuwe bestanden zijn korter dan 400 regels (162, 84 en 100). | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | architectuur.md is bijgewerkt met een regel over 0.1.16, de bouw, de toets en wat er niet in zit. | Feit | Hoog | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens of sleutels gezien in de getoonde bestanden. | Feit (voor de getoonde delen) | Midden | Geen persoonsgegevens |
| 5 | De docstring zegt dat het script stopt als "een van de twee oude zips anders is". Voor 0.1.14 staat de hash op `None`, dus die zip wordt niet gecontroleerd. | Feit | Hoog | Kloppende uitleg (kan) |
| 6 | De CHANGELOG heeft 5 regels onder 0.1.16 (de grens) en staat op "not released yet". Het script weigert de repo-stap zolang die tekst er staat. | Feit | Hoog | CHANGELOG: maximaal 5 regels |
| 7 | Het is niet te zien of de toets in een workflow draait. Hij geeft ook geen foutcode bij FOUT, alleen een regel in het log. | Vermoeden | Midden | Toets moet falen als er iets fout is (kan) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik zie hier geen beeld of spel, alleen tekst. De hulp "First steps: two knees" zelf is niet te beoordelen. Dat moeten Daan of Iris doen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De toets klikt op vaste plekken (3,65 / 3,5 / 3,85 maal de UI-eenheid) om de hulp te openen. Het paneel kan dus zomaar verspringen. | Het hulpkopje zoeken via de paneelstatus in plaats van via een positie. | Klein |
| 2 | De toets maakt zeven schermfoto's (`1-dicht` tot `7-export`). Daan kan daarop de eerste indruk beoordelen. | De foto's op tak `schermen` zetten en aan Daan geven. | Klein |

## Deel C: is het goed genoeg?
Niet te beoordelen: ik zie geen beeld, geen venster en geen vergelijking met een concurrent. Ik geef daarom geen cijfers en verzin ze niet. Dit is geen hoofdbeeld, dus de blinde test geldt hier niet. Dit is een klaargezette versie en nog niet live. Het oordeel op plezier en uiterlijk hoort bij Daan en Iris, vóór uitbrengen.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Niet gezien, alleen tekst. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Niet gezien. |
| Zou Thijs er trots op zijn? | geen cijfer | Niet gezien. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen. Er is niets gevonden dat nu al kapot is. Het ja geldt alleen voor het klaarzetten. Het is geen akkoord om uit te brengen.

**Voor uitbrengen (voorwaarden, geen blokkade van deze commit):**
- Een groene run van `toets_hulp_gratis.py` en `toets_zips.py` op precies deze twee zips, met de sha256 uit `wissel_0116.py`.
- Een akkoord van Daan op de schermfoto's, want er staat nog geen ja voor 0.1.16 in `ontwerp.md`.

**Kan:**
- Geef de 0.1.14-zip ook een hash in `OUD`, of pas de docstring aan.
- Laat de toets een foutcode geven bij FOUT.
- Maak het openklikken van de hulp in de toets minder afhankelijk van vaste posities.
- `kijk` in `wissel_0116.py` accepteert elke `0.1.16` op de Blender-Extensions-pagina als bewijs. Dat is te los, kijk liever naar de versie in het pakketoverzicht.
- Deflate-uitvoer kan per zlib-versie verschillen, dus de bytes zijn misschien niet overal gelijk. Het script stopt dan netjes met een fout.

---
Automatische keurder, model `claude-sonnet-5-5`, 29153 tokens in, 5864 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
