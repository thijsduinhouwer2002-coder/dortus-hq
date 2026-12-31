# Keuring blender-gewrichten (Pro 1.2.34 en gratis Click Joints 0.1.16), 31-12-2026, automatische keurder
Wat ik keurde: commits 5bafbd1..f3b2126 (191849045, e70f60ab7, 7274ea21a, 11606812d), alleen de tekst en diff. De twee zips zijn niet meegestuurd.
Akkoord: ja

Ik kon niets draaien. Uitslagen die ik noem komen uit de keuringsbestanden en de toetsen in de wijziging, niet uit eigen proef.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De rem (`zwaar.py`) stopt een snede die niet in het geheugen past met een melding. `gewricht.bak` roept hem aan, en `snij_heel`, `plaats` en `plaats_scharnier` vangen `TeZwaar` netjes op (voor `RuntimeError`, dus de volgorde klopt). | feit (code gelezen) | hoog | `e2e/toetsen_zwaar.py` in CI: 0 FOUT in 4.2 en 5.3, Pro en gratis |
| A2 | De oorzaak (een goede hulpvorm werd afgekeurd, daarna Exact met Self Intersection) is aangepakt. Boven de grens telt nu de echte huid (`h_echte_huid`). Dat staat in de keuring 1.2.34 als gemeten op trein en robot (piek 1,3 tot 1,8 GB). | vermoeden (alleen uit de keuringstekst) | midden | Dezelfde trein en robot opnieuw draaien op een Blender zonder venster |
| A3 | De schatting zonder Self Intersection kan te laag zijn (0,22 geschat tegen 1,28 GB echt, volgens de keuring). De zin "no longer runs out of memory" is in de tekst al teruggebracht naar "needs far less memory". Dat is eerlijk. | feit | hoog | Een echt figuur dat met Exact zonder Self Intersection boven het geheugen komt |
| A4 | Op macOS bestaat `SC_PHYS_PAGES` waarschijnlijk niet. Dan rekent `zwaar.geheugen()` met 8 GB en weigert hij eerder dan nodig, vanaf ongeveer 200.000 driehoeken met Self Intersection. | vermoeden | laag | De workflow click-joints-mac-windows draaien en `zwaar.geheugen()` loggen |
| A5 | Gratis 0.1.16 weigert meer dan 0.1.15 in 4.2.23 (9 plekken tegen 2, waarvan 4 die eerst goed gingen). Het geeft ook 0 valse "Good fit" met kogel en kom in elkaar, tegen 6 eerder. De meldingen zeggen wat er is. De bouwer heeft dit bewust als "kan" gelaten. | feit (keuring gratis) | midden | De route uit First steps op 4.2.23 draaien |
| A6 | De CHANGELOG-zin over Make watertight is na de nee-keuring teruggebracht tot wat gemeten is (open beker, schuin deel onder uitgerekte ouder). Er staan 5 regels onder 0.1.16, dus binnen de grens. | feit | hoog | |
| A7 | De zips en de sha's (0624c689, dad7fe09) kon ik niet nakijken. De sha's in `wissel_0116.py` komen wel overeen met de keuringstekst. `bouw_0116.py` bouwt deterministisch (vaste datum, gesorteerd) en stopt bij een conflict of een gewijzigde oude zip. | vermoeden | midden | `python3 uitgave/bouw_0116.py` draaien en de sha vergelijken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen toets is versoepeld. In `toets_zips.py` zijn alleen de hashes van `een_lid.py` en `gewricht.py` bijgewerkt en `zwaar.py` toegevoegd, met uitleg erbij. Dat past bij het vastzetten van gekeurde code. | feit | hoog | tests niet aanpassen om te slagen |
| B2 | `architectuur.md` is bijgewerkt (zwaar.py, 0.1.16, het bouwscript) en CHANGELOG ook. Er staan geen persoonsgegevens, sleutels of wachtwoorden in de diff. | feit | hoog | architectuur bijwerken, geen persoonsgegevens |
| B3 | `zwaar.py` is 78 regels en `toetsen_zwaar.py` 109, dus netjes apart. `gewricht.py` (±644) en `een_lid.py` (±546) zaten al boven de 400 regels. Dit is geen nieuwe overtreding. | feit (volgens keuring) | midden | bestanden onder ±400 regels |
| B4 | Cijfers in `zwaar.py` en `architectuur.md` dragen GEZIEN. "20 KB per driehoek" is een afgeleide schatting. De zin "In 4.2 crashte 1.2.33 op de trein niet" heeft geen eigen label. | feit | midden | cijfers met GEZIEN/DERDEN/GOK |
| B5 | De keuring 1.2.34 geldt voor 191849045. Het scharnierbericht en de volgorde van de tips zijn daarna nog aangepast in e70f60ab7, met alleen een eigen toets van de bouwer. De gratis keuring leunt voor het geheugen op die ene keuring. | feit | hoog | opnieuw keuren na wijziging |
| B6 | Er ligt een tweede, andere `click_joints-0.1.16.zip` in `concept-0116-gratis/`. De sha-controle in de workflow vangt verwisseling op. | feit (uit keuringstekst) | midden | verwarring voorkomen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De melding noemt het aantal GB, zegt dat er niets is gesneden en geeft een uitweg. Dat is duidelijk voor de gebruiker. Of hij op het scherm goed leest, kan ik niet zien. | Daan of Iris laten kijken in een echt venster | klein |
| C2 | "Go back to your original model" kost iemand met al geplaatste gewrichten die gewrichten. De tekst noemt nu eerst een plek verderop, wat beter is. | Bij een tweede weigering op dezelfde plek een kortere tip tonen | klein |
| C3 | Meer weigeringen op 4.2 (A5) kunnen stroef voelen bij de eerste stappen. | Probeer na een weigering automatisch een volgende snijmethode (K2 in de gratis keuring) | midden |

## Deel C: is het goed genoeg?
Er zijn geen nieuwe beelden, winkelplaatjes of schermen in deze wijziging. Een blinde test is niet van toepassing. Cijfers geef ik niet: uit tekst kan ik niet zien hoe het eruitziet of voelt, dus dit oordeel mag niet als "goed genoeg" gelezen worden. Het gaat om foutherstel en een hulptekst die al in 0.1.15 live stond.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Laat een tweede keurder 7274ea21a en 11606812d nog eens naast e70f60ab7 leggen, omdat de keuring 1.2.34 daarvoor was. Draai ook `toetsen_zwaar.py` op beide zips.
2. Zet in `zwaar.geheugen()` een fallback voor macOS (bijvoorbeeld `sysctl hw.memsize`), zodat de rem daar niet vast op 8 GB staat.
3. Kijk na waarom 0.1.16 op 4.2.23 vaker weigert (A5): probeer de volgende methode voor je opgeeft.
4. Zet een label op de uitspraak over 4.2 en de trein in `architectuur.md`.
5. Laat Daan of Iris de weigeringsmelding in een echt Blender-venster bekijken. De publicatiestappen (tag, upload, `site2`, `repo`, `pers`) horen in de volgorde van de plakkaart.

---
Automatische keurder, model `claude-sonnet-5-5`, 49310 tokens in, 9599 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
