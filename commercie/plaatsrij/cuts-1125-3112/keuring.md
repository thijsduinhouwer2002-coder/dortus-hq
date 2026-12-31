# Keuring Click Cuts 1.1.25, 31 dec 2026, aparte keurder
Wat ik keurde: de niet-gecommitte wijziging in `producten/blender-splitser`, `teksten.md` in deze map, en de proef `breed-2400x1200.jpg` en `breed-1920x1080.jpg`.
Akkoord: **nee** (code nee, tekst nee, beeld ja). Na de moet-punten hieronder is het van mij een ja.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | De waarschuwing werkt: model met dunne cape geeft 20%, rood boven de uitslag, in 4.2 en 5.3. Een gewoon model erna: geen oude waarschuwing. | feit | hoog | eigen proef en het log van de volle toets |
| A2 | Geen vals alarm bij holle bol, Suzanne en kegel, in mm en in meters, voxel 1 en 4 mm (hoogste 0,01%). | feit | hoog | eigen proef, 5.3 |
| A3 | **De waarschuwing verdwijnt bij een tweede "Make watertight" op de kopie.** De tweede kopie wordt met de eerste vergeleken, daar is de cape al weg. Uitslag: "2 parts, all fit the bed", groen vinkje, cape weg. | feit | hoog | eigen proef, 4.2 en 5.3 |
| A4 | **Een vlakke cape van één laag geeft geen waarschuwing.** "Close holes" legt er een tweede vlak op, het model telt dan als dicht. De cape blijft met 0,0 mm³ in twee groene delen zitten. Dit gedrag bestond al, maar zin C belooft nu een waarschuwing bij juist dit voorbeeld. 4.2 stopt hier met een foutmelding. | feit (dat een slicer hem weglaat: vermoeden) | hoog | eigen proef, 5.3 |
| A5 | De waarschuwing hangt aan de naam van de kopie: hernoemen haalt hem uit het paneel (bij wissen volgt dat uit dezelfde code). | feit | hoog | eigen proef |
| A6 | Leeg model en los punt: nette foutmelding. Plat vlak en vlak zonder oppervlak: geen crash. | feit | hoog | eigen proef, 4.2 en 5.3 |
| A7 | Kruimel onder 0,3 mm weg, 5 mm blijft. | feit | hoog | log van de volle toets |
| A8 | Bij precies 3 miljoen vlakken zegt het paneel "about 9 GB", tekst en CHANGELOG zeggen 8. | feit | hoog | `geheugen_tekst(3_000_000, "MANIFOLD")` |
| A9 | Zin D en het beeld kloppen met de cijfers: 350 mm, bed 256, 4 + 2 + 4 delen, 14 + 4 + 8 pennen, alles groen, grootste maat van een deel 219 mm. | feit | hoog | `breed.json` |
| A10 | "about 5 GB" en "the panel still said all fit" staan ook op dortus.com, en Superhive heeft een vervolgzin over 8 GB. Die staan niet in de plaatslijst. | feit voor dortus.com (curl); Superhive uit `winkel/faq.md`, live gaf 403 | hoog / midden | |

## Deel B: onze regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De geheugentoets is terecht aangepast: de verwachting volgt een nieuwe meting, de grens van 8 GB bleef gelijk en het paneel waarschuwt nu eerder. De meting zelf staat alleen als opmerking in de code; ik heb hem niet overgedaan. | feit | midden | tests niet aanpassen om te slagen |
| B2 | De lopende volle toets gebruikt een oudere zip. Enig verschil met de eindzip: de geheugengetallen. De nieuwe geheugenregels zijn dus nog niet in de toets gedraaid. | feit | hoog | zelf getest voor klaar |
| B3 | `HASHTABEL` in teksten.md is nog leeg. | feit | hoog | uitbrengen |
| B4 | Geen persoonsgegevens, geen bewering dat wij printten, "3D render" staat erbij. | feit | hoog | eerlijk |

## Deel C: goed genoeg?
| Vraag | Beeld | Tekst | Waarom |
|---|---|---|---|
| Top, op het niveau van de beste in de winkel? | 8 | 7 | Beeld naast [SnapSplit](https://assets.superhivemarket.com/store/productimage/1346053/image/xlarge-36ed4672ca1765be503ff783a40e1ca6.jpg) en [Cleave](https://assets.superhivemarket.com/store/productimage/1382774/image/xlarge-1d041584654c22028689b7890686595c.png), die een schermfoto tonen: heel boven, geknipt onder is meteen duidelijk. Past bij onze andere beelden. |
| Zou ik het kopen of bekijken? | 8 | 7 | Op 600 px zijn titel, dieren en delen goed te lezen; de pennen zijn dan klein. De tekst belooft op één punt te veel (A4). |
| Zou Thijs er trots op zijn? | 8 | 7 | Tekst is eerlijk en gewoon van toon, na de moet-punten een 8. |

Code: 7, na M1 en M2 een 8. Het beeldakkoord geldt voor deze scène; kijk de scherpe versie nog één keer na op fouten in de render.

## Moet
- **M1 (code, A3)** `gesloten.py`, in `_klaar`, vlak voor `if deel_kwijt >= KWIJT_VANAF:`:
  `deel_kwijt = max(deel_kwijt, float(bron.get("sj_kwijt", 0.0)))  # a copy of a copy: what was lost stays lost`
  Met een toets: cape, Make watertight op de kopie, Split to fit, waarschuwing staat er nog.
- **M2 (B2)** De zip opnieuw bouwen en de toets met de geheugenregels op die eindzip draaien, 4.2 en 5.3.
- **M3 (tekst, A4)** Zin C, nieuw:
  `Open surfaces without thickness, such as a cape or a helmet shell, can disappear, so give them some thickness first. From version 1.1.25 Click Cuts warns you when the closed copy of your model lost about half a percent of its surface or more. It does not catch everything: a flat cape can stay in the parts without any thickness, and smaller bits can go without a warning. Look at every part before you print.`
- **M4 (tekst, A4)** Blok A, eerste punt, na `with the percentage.`:
  `It does not warn about a flat surface without thickness that stays in the parts.`
- **M5 (tekst, A10)** Superhive punt 7, het hele antwoord:
  `Very large models (3 million faces) need a lot of memory: about 9 GB in Blender 4.2 to 4.4, and about 8 GB in Blender 5.3. A computer with 8 GB can run out, so reduce the number of faces first.`
- **M6 (tekst, A10)** dortus.com erbij in punt 5:
  - `about 5 GB in Blender 5.3.` wordt `about 8 GB in Blender 5.3.`
  - `and the panel still said “all fit the bed”.` (ridder) wordt `and the panel still said “all fit the bed”. From version 1.1.25 the panel warns when the voxel copy lost about half a percent of the surface or more.`
  - Japans, na `パネルには「すべてベッドに収まります」と表示されました。`: `1.1.25 からは、ボクセルのコピーで表面の約0.5%以上が失われた場合、パネルに警告が表示されます。`
- **M7 (B3)** `HASHTABEL` vullen met de hashes van de eindzips.

## Kan
- CHANGELOG, geheugenregel: `and the panel now says so before you click` wordt `and the panel now warns you before you click` (A8).
- De waarschuwing bij Split ook op de scene bewaren, zodat hernoemen of wissen van de kopie hem niet weghaalt (A5).
- Volgende versie: ook waarschuwen als "Close holes" een los vlak zonder dikte dicht maakt (A4).
- Gumroad, Japans deel: na `消えることがあります。` erbij `1.1.25 からは、閉じたコピーで表面の約0.5%以上が失われた場合に警告が表示されます。`
- Beeld: `Each 350 mm, bed 256 mm` wordt duidelijker als `Longest side 350 mm, bed 256 mm`.
- De geheugenmeting (2 en 3 miljoen vlakken, 5,0 en 8,0 GB) als regel in `architectuur.md`.
