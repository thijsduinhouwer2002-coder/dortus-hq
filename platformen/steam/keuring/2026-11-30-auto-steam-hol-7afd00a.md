# Keuring steam-hol (Hol 2.0 keuringen van Iris), 30-11-2026, automatische keurder
Wat ik keurde: commits 94cb7e8..7afd00a (KAART.md, vier keuringsteksten van Iris, logs en beelden onder `producten/steam-hol/keuring-iris/`)
Akkoord: ja

Dit is een wijziging zonder code: alleen keuringen, logs, beelden en één regel op de kaart. Het akkoord gaat over dat vastleggen. Het is geen groen licht voor beeld, winkel of live zetten. De beelden (png) en het 15-minutenlog van e4f97bd kreeg ik niet te zien.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging bevat geen code en verandert geen spelgedrag. | Feit | hoog | Diff van de bestandenlijst. |
| 2 | De meetclaims "120 beelden per 10 s" kloppen met de meegestuurde logs. Voor 89f987b en d35eb8b zijn dat 15 van 15 metingen op ware maat en 6 van 6 en 5 van 5 op 2x. De 121 in de 2x-run van d35eb8b staat zo ook in de tekst. | Feit | hoog | Regels `beelden ... in 10.0 s` in de logs. |
| 3 | De eigen klikken staan in de logs. Vlak voor elk bordje of elke klik staat een regel "muisbeweging aangekomen", bijvoorbeeld 84,8 en dan 85,2, en 124,8 en dan 125,1. Dat past bij de beschreven klikken, ook die op de vloerlijn (#588 a). | Feit | midden | Klikcoördinaten staan niet in het log, alleen de uitkomst. |
| 4 | Het log van 7fd5eaa film2 loopt tot 224,5 s zonder eindregel, terwijl de tekst "190 s" zegt. Het 2x-log stopt op 57,6 s zonder meting op 60 s, terwijl de tekst "60 s" zegt. De nieuwere logs hebben wel een eindregel. | Feit (verschil), oorzaak vermoeden | midden | Een eindregel in de logs, of de zin dat het een langere of afgekapte run is. |
| 5 | De beeldclaims zijn niet na te kijken: kamers lezen verschillend, twee lege kamers, stempels, vleermuis in 3 beelden. De png's zijn niet meegestuurd. | Vermoeden | laag | Read op de png's, en de ware-maat- en 2x-beelden naast elkaar. |
| 6 | De claims van de 15 minuten als nieuwe speler (verdieping 3 op 570 s, 79 vangsten, 19 aankopen) kon ik niet nalopen: het log is te groot meegestuurd. | Vermoeden | laag | `hol2-e4f97bd-nieuw-15min.log` volledig lezen. |
| 7 | Het weekdoel op de kaart noemt 89f987b als gekeurde basis voor Thijs. Er zijn nieuwere builds (d35eb8b, 85f7fd32). Welke build Thijs speelt staat er niet. | Feit | midden | Eén regel op de kaart met de build die Thijs krijgt. |
| 8 | `ontwerp.md` beschrijft de eerste Het Hol, niet Hol 2.0. Toetsen aan de belofte van Hol 2.0 kan dus niet uit de meegestuurde tekst. | Feit | hoog | Het Hol 2.0-ontwerp meesturen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast, want er is geen code gewijzigd. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | De keuringsteksten labelen hun cijfers met GOK, GEZIEN of DERDEN. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 3 | De nieuwe kaartregel van 30 nov (85f7fd32: "geen lege kamer", "toets 0 FOUT") heeft geen label. Het bewijs staat op een tak buiten deze wijziging. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Ik zag geen persoonsgegevens of sleutels in de teksten en logs. De namen zijn spelnamen van helden. De png's en het grote log zag ik niet. | Feit | midden | Geen persoonsgegevens |
| 5 | Het 15-minutenlog is 28085 tekens, naar schatting 400 regels of meer. De regel gaat over code, dus ik zie geen bezwaar. | Vermoeden | laag | Bestanden onder ±400 regels |
| 6 | `architectuur.md` hoeft niet bij, want er is geen code gewijzigd. | Feit | hoog | architectuur.md bijgewerkt |
| 7 | Iris geeft "mooi 8" op ware maat in d35eb8b. De blinde test van 89f987b gaf plek 3,0 en 2,5 van 4 en was NIET GESLAAGD. Iris schrijft dat zelf op en gebruikt haar 8 niet als bewijs voor het winkelbeeld. De test van d35eb8b is pas gestart. | Feit | hoog | Blinde test voor eerste beelden |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Dit komt uit Iris' tekst. Ik zag zelf geen beeld.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Thema's herhalen zich in één strook: twee keukens, twee bibliotheken en twee spinnenkamers in dezelfde opstelling. Wie kijkt ziet stempels. | Spiegelen, een ander klein stuk of een andere wandtint per herhaling. | klein |
| 2 | Twee van de 13 open kamers hebben geen thema en vallen naast de volle kamers nu extra op. | Een negende thema of een los stuk voor elke kamer. | klein |
| 3 | Op ware maat beweegt alleen de vleermuis, de helden en Gloop. Het fakkelflakkeren is op 1x niet te zien. | Een bewegend ding dat op 120 px leesbaar is, bijvoorbeeld een flakkering met meer contrast. | midden |
| 4 | Helden zijn op ware maat ±8 px, dus wie valt of vlucht zie je pas als je zoekt. Dat is de kern van het spel. | Een groter of duidelijker silhouet of teken boven de held op ware maat. | groot |
| 5 | Het doel zegt vijf keer achter elkaar "BUILD A HAT BED". Dat voelt als een lijstje. | Het doel afwisselen of een keuze geven. | klein |
| 6 | Het winkelbeeld heeft lege lucht en een zwarte band boven het gras. Daar reageerde de blinde test viermaal op. | Het etalagebeeld opnieuw maken met het hol groter in beeld. | midden |

## Deel C: is het goed genoeg?
Er zit in deze wijziging geen hoofdbeeld, omslag of thumbnail. De png's zijn bewijs bij de keuringen. Ik kan geen beeld zien en geen cijfer onderbouwen met een naast elkaar gelegd voorbeeld van een concurrent.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Iris zelf: 8 op 2x en 7 tot 8 op ware maat (GOK). Blinde test 89f987b: 3,0 en 2,5 van 4 (DERDEN). De test van d35eb8b loopt nog. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zie hierboven. |
| Zou Thijs er trots op zijn? | niet te geven | Iris: "beter dan 89f987b, geen nieuwe fouten". Wat Thijs vindt moet hij zelf zeggen. |

Zodra een winkelbeeld uit deze build komt, geldt de blinde test GESLAAGD als voorwaarde. Zonder die uitslag is het akkoord dan nee.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet bij de kaartregel van 30 nov een label (GEZIEN of GOK) en het pad naar het bewijs van 85f7fd32.
- Maak de kaart duidelijk over welke build Thijs speelt: 89f987b, d35eb8b of 85f7fd32.
- Leg uit waarom `hol2-7fd5eaa-film2-zaad7-echte-klikken.log` tot 224,5 s loopt zonder eindregel terwijl de tekst 190 s zegt. Hetzelfde geldt voor het 2x-log, dat stopt op 57,6 s waar de tekst 60 s zegt.
- Stuur het volledige 15-minutenlog of een samenvatting mee. Zonder die claims zijn de claims over verdieping 3 op 570 s en de aantallen niet te controleren.
- Geef Daan de nog open punten uit Iris' lijst: de lege kamers, de stempels en de kale aarde.

---
Automatische keurder, model `claude-sonnet-5-5`, 49534 tokens in, 10872 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
