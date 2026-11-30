# Keuring Click Cuts 1.1.12, veld Print size (mm) (#692, #693), 30 nov 2026, Daan
Wat ik keurde: tak `claude/click-cuts-1.1.12`, commit 84c1adc, diff tegen main (eigenschappen.py, in_een_klik.py, paneel.py, splitsen.py, e2e toetsen_klik.py, CHANGELOG); paneelfoto `2026-11-30-692-print-size-5.3.png` met Read bekeken; e2e-run 46496080567 conclusie success op 84c1adc (gh api, GEZIEN).
Akkoord: ja (8)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Veld staat onder de modelregel, boven Split to fit, en laat de langste zijde in mm zien; typen schaalt gelijkmatig (verhouding 0,3 blijft in de toets). Dicht het gat met BedSplit uit de lat. | feit | hoog | e2e-toetsen "maat: Print size 300", paneelfoto |
| A2 | Getter uit bound box maal schaal (met delta) in plaats van `ob.dimensions`: twee keer zetten zonder update blijft 300 (toets). Goed opgelost. | feit | hoog | e2e "twice without an update" |
| A3 | Gedraaid model: bound box is lokaal, schaal ook lokaal, dus het veld geeft de langste zijde van het model zelf, los van de draaiing, net als `ob.dimensions`. Dat is de juiste maat voor printen. | vermoeden (uit de code) | hoog | e2e met model 90° gedraaid |
| A4 | Ouder: schaal van de ouder per as erbij. Klopt bij een gelijkmatige oudersschaal, ook gedraaid; dat is het gewone geval na FBX-import (lege ouder 0,01, kind 100, ouder X 90°). Bij een ongelijke oudersschaal én draaiing tussen ouder en kind kloppen de assen niet (Blender scheeftrekken); zeldzaam. | vermoeden | midden | e2e met FBX-achtige ouder (zie K1) |
| A5 | `maat_anders` en `sj_maat_bij_split` meten met `ob.dimensions` (zonder ouder), het veld met ouder. Ze vergelijken alleen met zichzelf, dus "Size changed" werkt; geen fout, wel twee manieren van meten. | vermoeden | midden | K1 dekt het mee |
| A6 | Na een nieuwe maat worden oude verschoven snedes niet bewaard maar opnieuw gepland; rode regel "Wrong unit" verdwijnt na typen. Beide in de toets. | feit | hoog | e2e |
| A7 | Een model dat 1.000 keer te groot binnenkomt (500 m) laat ±500.000 zien terwijl `max=100000.0`. Ik weet niet zeker of Blender de getoonde waarde dan op 100.000 afkapt; de toets kijkt alleen naar zetten, niet naar wat het veld toont. De changelog belooft juist dit geval. | vermoeden | laag | schermfoto van het veld met de te grote doos (K2) |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Bestaande toetsen niet aangepast, alleen een blok erbij; e2e groen in 4.2.23 en 5.3.0. | feit | hoog | bouwen.md |
| B2 | Kleine wijziging, bestanden niet over de grens; ontwerp.md en CHANGELOG bijgewerkt; versie in manifest omhoog. | feit | hoog | bouwen.md |
| B3 | Lite heeft een eigen kopie, veld zit er niet in (rechtzetting in #693); prima, Lite blijft één snede. | feit | hoog | |
| B4 | Changelog eerlijk, geen cijfers zonder bron, geen AI. | feit | hoog | regel 5 |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Precies de vraag die een koper heeft: "hoe groot wordt hij?". Eén veld, op de plek waar je kijkt, geen eenheden of schaalrekenen. Paneel blijft rustig. | | |
| C2 | "Print size (mm) 410" naast een bed van 200 zegt niet welke zijde; de tooltip zegt "longest side". | Kan: tekst "Print size, longest side (mm)" als het past, anders zo laten. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | BedSplit vraagt de maat in een losse stap; wij in het paneel zelf, met "Size changed: press Split to fit again". Cleave, Split en SnapSplit hebben geen veld (lat). |
| Zou ik het zelf kopen op basis van dit? | 8 | Neemt het meest gestelde probleem (verkeerde eenheid) in één keer weg. |
| Zou Thijs er trots op zijn? | 8 | Klein, af, getest. |

## Moet
Geen.

## Kan (mag later, liefst in dezelfde update als het klein blijft)
- **K1** (A4, A5): e2e-toets met een FBX-achtige ouder: lege ouder schaal 0,01 en X 90°, kind schaal 100; Print size 300 moet 300 mm geven en splitsen moet passen. Overweeg `maat_anders` en `sj_maat_bij_split` ook via `_maat_get` te laten meten, dan is er één maat.
- **K2** (A7): paneelfoto van het veld met de 1.000 keer te grote doos in een m-scene. Toont het 100000 in plaats van ±500000, haal `max` dan weg of zet hem op 10.000.000.
- **K3** (C2): "longest side" in de veldnaam als het niet wordt afgekapt.
