# Keuring steam-hol, 01-12-2026, automatische keurder
Wat ik keurde: commits 5c76ff1..3cc9f7e (alleen tekst en script gezien: KAART.md, BOUWPLAN.md, LEESMIJ.md, itch/maak_schermen.py; alle beelden en de spelcode op de tak hol2-proef zijn niet meegestuurd)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | BOUWPLAN punt 3: een baas die de schat haalt "pakt 10% van je goud". De opdracht (punt 3) zegt: nooit straffen, wie ontsnapt neemt niets mee dat jij kwijt bent. | Feit (tekst tegen tekst) | hoog | Een besluit van Thijs dat dit mag, of de regel schrappen of omzetten naar iets wat je niet kwijtraakt. |
| 2 | In `maak_schermen.py` laat het masker `v > 0` alleen zuiver zwart door als bureaublad. Echt zwart in het spel (rand of schaduw) zou dan ook doorzichtig worden. | Vermoeden | laag | Het winkelbeeld bekijken op gaten of een lichte rand in de figuren. |
| 3 | De commits beweren dat Daans punten (#733 klok, #712, #700, #707) zijn verwerkt: aarde, kamerkleuren, klok. Ik zie alleen het script en geen beeld. | Vermoeden | midden | Beelden in `bewijs-hol2-*` bekijken en Daans nakeuring #740 of #743 lezen. |
| 4 | BOUWPLAN punt 6.4 zegt dat de demo "niet hard stopt". `ontwerp.md` laat de demo na 2 uur stoppen met groeien. | Feit (tegenspraak, mogelijk bedoeld voor Hol 2.0) | midden | Eén regel die zegt welk demo-einde voor Hol 2.0 geldt. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen tests aangepast en geen bestand boven ±400 regels in deze wijziging (BOUWPLAN is 104 regels). | Feit | hoog | Tests, bestandsgrootte |
| 2 | Spelerstekst in BOUWPLAN staat als concept ("concept", "tekst is van Thijs"). Cijfers hebben GEZIEN, DERDEN of GOK. | Feit | hoog | Hats: spelerstekst alleen CONCEPT, cijfers met label |
| 3 | De 12 toetsen 0 FOUT in KAART.md (GEZIEN) kan ik niet nalopen: het log zit niet in de wijziging. | Vermoeden | midden | Cijfers met GEZIEN |
| 4 | BOUWPLAN zegt "terwijl je weg was" hoogstens 8 uur. `ontwerp.md` zegt een plafond van 12 uur (Bram). | Feit | midden | Ontwerp en plan moeten kloppen |
| 5 | KAART.md heeft maar twee nieuwe regels (#686 en #716). Aarde, kamerkleuren (#688 ronde 2) en #716 ronde 2 en 3 staan er niet in. | Feit | midden | Logboek bijhouden |
| 6 | Geen persoonsgegevens of sleutels gezien. Het beeld wordt door een script gemaakt, geen AI-beeld. | Feit | hoog | Geen persoonsgegevens, geen AI-beeld op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het plan geeft een nieuw ding per 1 tot 3 minuten en een baas per verdieping. Dat past bij de klachten over Rusty en Deskrawl. Of het speelt, kan ik niet zien. | Iris speelt eerst stap 1 (zoals gepland) en let op saaie stukken. | klein |
| 2 | De heks "tovert een val dicht" en de baas heeft 3 hartjes. Dat kan voor een nieuwe speler als straf voelen, ook al is het nooit verplicht. | De heks alleen laten schrikken en goud geven, de val niet dichttoveren. | klein |
| 3 | Eén nepbureaublad met "11:21 AM" en "Mon 30 Nov" in elk winkelbeeld. Dat is herhalend, maar klopt als mockup. | Per beeld een andere tijd, een ander bureaublad. | klein |

## Deel C: is het goed genoeg?
Ik kan geen beeld bekijken. Het laatst bekende cijfer in de tekst is blinde test ronde 2: NIET GESLAAGD, 2,5 op het begrotingsvenster. Ronde 3 (`hats-speelscherm-hol2-...`) is opnieuw gestart zonder uitslag GESLAAGD. Zonder die uitslag is het akkoord nee.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Beelden niet meegestuurd. Het enige bekende cijfer is 2,5, onder de 8. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Geen beeld naast Rusty's Retirement of Deskrawl gelegd. |
| Zou Thijs er trots op zijn? | niet te geven | Daan #733 stond op "moet" (klok) en Daans nakeuring ontbreekt in de tekst. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Blinde test van het speelscherm: geen uitslag GESLAAGD na ronde 3. De laatste bekende uitslag is NIET GESLAAGD (2,5). Zet de uitslag van ronde 3 erbij, en bij een cijfer onder 8 opnieuw.
2. BOUWPLAN punt 3: "10% van je goud" pakken botst met "nooit straffen" in `ontwerp.md`. Schrap het, of leg een besluit van Thijs vast.

**Kan**
1. Maak het demo-einde in BOUWPLAN (6.4) en `ontwerp.md` (2 uur) gelijk, of schrijf dat het voor Hol 2.0 anders is.
2. Maak 8 uur (BOUWPLAN) en 12 uur (`ontwerp.md`) gelijk.
3. Vul KAART.md aan voor aarde, kamerkleuren, #716 ronde 2 en 3 en #688.
4. Controleer het masker `v > 0` in `maak_schermen.py` op gaten in zwarte randen.
5. Laat de heks de val niet dichttoveren.
6. Laat Daan de klok en de aarde keuren met de beelden erbij; ik kon ze niet zien.

---
Automatische keurder, model `claude-sonnet-5-5`, 29133 tokens in, 5348 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
