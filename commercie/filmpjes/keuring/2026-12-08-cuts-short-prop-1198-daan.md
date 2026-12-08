# Keuring Click Cuts-Short prop (war hammer 1 m in 4 delen, stem Max), 8 dec 2026, Daan
Wat ik keurde: `prop-short.mp4` uit release `regisseur-68` (run 48010269992), plus `voorlees.md` en `LEESMIJ.md` in `commercie/filmpjes/regisseur-68/`.
Akkoord: nee (één moet)

## Wat ik zelf deed
Film gehaald, ffprobe, 31 beelden (1 per seconde) bekeken als blad (`2026-12-08-cuts-short-prop-1198-daan-blad.jpg`), losse beelden op 0 s, 12 s en 30,5 s groot bekeken, stiltes in het geluid gemeten en naast `tijden.json` gelegd, eerste beeld vergeleken met het geteste beeld. Alles GEZIEN. Ik kon de stem niet beluisteren: of het echt Max is en hoe hij klinkt, heb ik niet gecontroleerd.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bron |
|---|---|---|---|---|
| 1 | 1080x1920, 31,0 s, 30/1, beeld en geluid even lang. | feit | hoog | ffprobe |
| 2 | Ondertitels en stem synchroon: de pauzes in het geluid vallen binnen 0,03 s op de zinsgrenzen uit `tijden.json` (bijv. stilte 1,65 tot 2,00 s, zin 2 begint 1,98 s). Hook uitgesproken in 1,65 s. | feit | hoog | silencedetect |
| 3 | Eerste beeld is het geteste beeld (gemiddeld verschil 0,8 van 255); blinde test GESLAAGD (Gemini plek 1,0). | feit | hoog | blindtest-uitslag |
| 4 | Elke zin klopt met wat in beeld gebeurt: A1 gekozen, Split to fit, "4 parts, all fit the bed / 3 pins, 0.20 mm clearance", delen 250 mm hoog, snijvlak met pengat en ingegraveerd nummer, pennen, fit test, Exploded view, Export parts. | feit | hoog | blad, metingen.txt |
| 5 | Nergens beweerd dat wij printten of dat iets klikt; "Print the fit test first: every printer is different." | feit | hoog | voorlees.md, beeld |
| 6 | **Laatste 2,5 s (28,5 tot 31,0 s): stil, geen ondertitel, alleen de delen in de 3D-weergave.** Het is opvulling om boven de 30 s te komen. Nergens in de film staat in beeld waar je Click Cuts haalt: de naam staat 1 s als ondertitel ("CLICK CUTS,"), geen eindkaart, geen "link in description", geen dortus.com. | feit | hoog | beeld 29 tot 31 |
| 7 | Op 2 s gaat de muis over "Bambu Lab A1 mini" in de lijst voor hij A1 kiest; even lijkt het of de mini gekozen wordt (180 mm), terwijl de stem 256 mm zegt. Daarna staat A1 duidelijk in beeld. | feit | midden | beeld 3 en 4 |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Echte opname, geen AI-beeld; model CC0 met bron in de beschrijving. | feit | hoog | regel 5 |
| 2 | Eigen meetlink `utm_source=youtube-cuts-prop`. | feit | hoog | meten |
| 3 | Bron per zin in voorlees.md. | feit | hoog | eerlijk |

## Deel C: is het goed genoeg?
Lat: de Cleave-Shorts en CatPin uit de blinde test (`organisatie/blindtest/uitslag/cuts-short-prop-eerste-2026-12-07-1149.md`) en `organisatie/lat/click-cuts.md` (Cleave verkoopt met een eigen kanaal van korte films).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | echte Blender, sterke hook (model steekt ver boven het kader uit), grote ondertitels, rustig tempo, snijvlak met nummer dichtbij |
| Zou ik kopen of klikken op basis hiervan? | 7 | na 28 s weet ik wat het doet, maar niet waar ik het haal; de film eindigt in een stille, lege staart. Een Short die moet verkopen, moet eindigen met naam en waar. |
| Zou Thijs er trots op zijn? | 8 | eerlijk en echt |

## Moet
1. **Eindkaart in de laatste 2,5 s** (de staart die nu stil en leeg is): grote tekst "Click Cuts for Blender" plus "Link in description" (of "dortus.com/click-cuts"), in dezelfde stijl als de hook, op het beeld van de vier delen. Geen extra stem nodig; de lengte blijft 31,0 s. Daarna: ffprobe, zelf het laatste beeld bekijken.

## Kan
- Zin 2: knip de stap in de lijst zo dat de muis niet eerst op "A1 mini" staat, of start het stuk op het moment dat A1 gekozen is.
- Het ingegraveerde nummer is klein en schuin in beeld; iets langer of dichterbij maakt "engraved part number" overtuigender.

Nakeuring: alleen moet 1 (één beeld van de eindkaart plus ffprobe is genoeg).
