# Keuring blender-gewrichten Pro 1.2.14 plakkaart (VRoid-zin), 04-12-2026, automatische keurder
Wat ik keurde: commit 8b9d9a8 (1e45c7f..8b9d9a8), bestand `producten/blender-gewrichten/winkel/plak-1.2.14.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: de VRoid-zin in de plakkaart mag niet beloven dat je de heupen met de hand plaatst (Daan, moet 1). De zin moet kloppen met de eigen proef.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De zin is op vier plekken gelijk aangepast: 2b, 3a, 3b en de bronnentabel. In deze diff staat nergens meer "you place the neck and hips by hand". | Feit | Hoog | Een zoekopdracht op "by hand" in de rest van het bestand. Dat deel zit niet in de diff. |
| 2 | De nieuwe zin ("met Bone Dir Temperance ook de nek, heupen overgeslagen") past bij de bron in de tabel: 6 gewrichten bij Bone Dir "Blender", 7 bij "Temperance". | Feit (volgens de tekst) | Midden | Het script `proeven/vroid/proef_vroid.py` opnieuw draaien. Ik heb het niet gezien. |
| 3 | De proef met Temperance staat alleen als telling (7 gewrichten). Of knieën en ellebogen dan nog naar de goede kant buigen, staat nergens. De zin klinkt alsof dat gelijk blijft. | Vermoeden | Laag | De buigkant meten met Bone Dir Temperance, zoals `e2e/toetsen_rig_omhoog.py` dat voor "Blender" doet. |
| 4 | De claim "Daan ja na moet 1 (#886)" kan ik niet controleren. Het Keur-issue zit niet in de tekst. | Vermoeden | Midden | De ja van Daan in #886 lezen. Staat die op de nieuwe zin of op de oude? |
| 5 | e2e 47422513637 staat als groen in 4.2.23, 5.2.3 en 5.3.0 op commit 9c6e695. Ik zie de run niet. De zipbouw staat op ±22:00 en de tekstwijziging op 22:25. Dat past, want alleen tekst veranderde. | Vermoeden | Midden | De run openen en kijken of 9c6e695 de commit van de zip is. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Alleen een plakkaart (tekst) gewijzigd. Geen test aangepast, dus niets om slagend te maken. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | Hoog | Geen persoonsgegevens |
| 3 | De nieuwe cijfers en run-ids staan met GEZIEN. De zin "Tested on one VRoid sample avatar at 300 mm" blijft eerlijk over hoe smal de proef is. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | `architectuur.md` is niet gewijzigd. Dat hoeft ook niet, want er is geen code veranderd. | Feit | Hoog | architectuur.md bijgewerkt |
| 5 | De lengte van het bestand kan ik niet zien (de diff is een uitsnede). | Vermoeden | Laag | Bestanden onder ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De zin is nu eerlijker: wie een VRoid-avatar importeert, weet wat hij moet verwachten. Dat geeft minder teleurgestelde kopers. | Niets nodig. | klein |
| 2 | "Bone Dir set to Temperance" is een instelling in de glTF-importer. Een koper die dat niet kent, weet niet waar hij hem vindt. | Eén bijzin met het pad, bijvoorbeeld "(glTF import options, Bone Dir)". | klein |
| 3 | De zin in 3a is lang. Hij wordt er niet vlotter op met drie dingen tussen haakjes ("tested…; neck with…; hips skipped…"). | Splitsen in twee korte zinnen. | klein |

## Deel C: is het goed genoeg?
Ik zie alleen tekst. Ik heb de winkelpagina en de concurrent niet naast elkaar gezien, dus ik geef geen cijfers. Het is geen beeld dat een klant als eerste ziet, dus de blinde test is hier niet van toepassing.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Alleen tekst gezien. Vergelijken met de Cut Flex-pagina kan ik niet. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Een tekstwijziging zegt daar weinig over. Daan of Iris kijkt op de echte pagina. |
| Zou Thijs er trots op zijn? | geen cijfer | Idem. De eerlijke afbakening ("one sample avatar") is wel een plus. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Bij bevinding A3 de buigkant van knie en elleboog meten met Bone Dir Temperance. Doe dat voor je in de winkeltekst laat staan dat het "ook" de nek plaatst, of maak de zin smaller.
- Bij A4 en A5 de ja van Daan (#886) en de e2e-run zelf nalopen voor het plakken. Ik kon ze niet zien.
- Bij C2 en C3 de zin korter maken en uitleggen waar Bone Dir staat.
- Controleren of "by hand" nergens anders in de plakkaart over VRoid blijft staan, bijvoorbeeld in de avatar-pagina. Dat deel zat niet in de diff.

---
Automatische keurder, model `claude-sonnet-5-5`, 21871 tokens in, 4817 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
