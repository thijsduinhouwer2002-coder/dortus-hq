# Keuring tagline Click Joints 0.1.3 (issue 585), 30-11-2026, automatische keurder
Wat ik keurde: commit 6084c38ff (alleen `blender_manifest.toml` en `e2e/toets_zips.py`)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nieuwe tagline is 63 tekens (zelf geteld), eindigt zonder punt en past binnen de 64 die de nieuwe toets eist. | Feit | hoog | Groene run van `toets_zips.py`. |
| 2 | De tagline noemt alleen gratis functies (kogelgewrichten, buigbereik) en geen Pro. Dat past bij ToS 6.2 en de regel dat de gratis versie niet naar betaald verwijst. | Feit | hoog | Niets nodig. |
| 3 | De claim dat het zoekvak in Blender op naam en tagline zoekt staat alleen in een commentaarregel, zonder bron. De wijziging bewijst dus niet dat we nu beter gevonden worden. | Vermoeden | midden | Een zoekopdracht in Blender 4.2 en 5.2 op "articulated" en "poseable" waarbij Click Joints in de lijst staat. |
| 4 | De add-on zelf (alle code) is gelijk gebleven. Ik zie alleen één regel in het manifest veranderen. | Feit | hoog | Groene run met de sha256 per bestand. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De pin-hash van het manifest is bijgewerkt, maar er is ook een nieuwe toets op de tagline bijgekomen. Dat is geen test die is aangepast om te slagen. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Of de nieuwe hash `38db9997...` echt bij het gewijzigde manifest hoort, kan ik uit tekst niet narekenen. Alleen een run bewijst dat. | Vermoeden | midden | Run van `toets_zips.py` in de CI |
| 3 | Het stap-label zegt nog "gelijk aan de gekeurde stand 014172e", terwijl het manifest daar nu van afwijkt. De melding is dus misleidend als hij faalt. | Feit | hoog | Duidelijke toetsen |
| 4 | Het manifest bevat een bestaand zakelijk contactadres. Het is niet gewijzigd. Ik herhaal het hier niet. | Feit | hoog | Geen persoonsgegevens |
| 5 | De 0.1.3-regel in `CHANGELOG.md` noemt de taglinewijziging niet. Dat is goed, want de gebruiker merkt er niets van. De architectuurnotitie hoeft niet mee. | Feit | midden | architectuur.md bijgewerkt |

## Deel C: is het goed genoeg?
De tagline is het eerste wat een koper in de lijst van Blender leest. Ik kon hem niet naast die van Cleave of Cut Flex leggen (geen links of beelden meegekregen). Alle cijfers zijn dus vermoedens met lage zekerheid.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Het is een stapeling van zoekwoorden met een dubbele punt en zegt niet wat je ermee doet. De vorige tagline ("Ball joints for poseable 3D print figures, with bend range") las als een echte zin. Er is geen vergelijking met een concurrent gemaakt. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Het vertelt wel dat het over articulated prints gaat en over buigbereik, maar niet wat het doet. |
| Zou Thijs er trots op zijn? | 7 | Vermoeden. Gevonden worden is belangrijker dan mooi lezen, maar een tagline die ook goed leest kan allebei. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Deel C zit onder de 8 en is niet naast een concurrent gelegd. Dat is verplicht bij alles wat een klant ziet. Daan moet de tagline naast die van Cleave en Cut Flex leggen. Zijn er twee alternatieven, dan beslist hij welke het wordt (bijvoorbeeld "Make articulated, poseable 3D print figures: ball joints and bend range", mits die binnen 64 tekens blijft).

**Kan**
1. Pas het stap-label in `toets_zips.py` aan, zodat duidelijk is dat de pin sinds 0.1.3 een nieuwere stand dan 014172e volgt.
2. Zet bij de zoekclaim in het commentaar een bron (GEZIEN, DERDEN of GOK) en meet of de nieuwe woorden Click Joints in het zoekvak echt boven laten komen.
3. In het zichtbare deel van `ontwerp.md` staat geen akkoord voor 0.1.2 of 0.1.3 (vermoeden, want de tekst is afgekapt). Het commentaar in de toets zegt zelf dat 0.1.3 nog op keuring van Daan wacht. Brengt niets uit voor die keuring er is.

---
Automatische keurder, model `claude-sonnet-5-5`, 19405 tokens in, 4822 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
