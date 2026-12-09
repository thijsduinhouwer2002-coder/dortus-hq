# Keuring TikTok 'Will it fit your printer? Part 4' versie 3, nakeuring eerste beeld (0 tot 1,5 s), 9 dec 2026, aparte keurder
Wat ik keurde: groei/tiktok/fit-4/film-stil.mp4 en eerste-beeld.png (commit 0b79440), LEESMIJ.md kop "Versie 3", opening.mjs, maak_opening.py, BRON.md. Alleen de moet-punten van Lotte (commercie/filmpjes/keuring/2026-12-09-will-it-fit-4-1254-lotte.md).
Akkoord: nee, alleen omdat de blinde test nog geen uitslag heeft. **Akkoord beeld: ja.**

Gekeken: ffprobe: 1080x1920, 30/1 bps, 545 beelden, 18,17 s, één videospoor en geen geluidsspoor (GEZIEN). Beelden met Read op 0,0 / 0,5 / 1,0 / 1,4 / 1,5 / 1,6 s, plus een uitsnede van 400x400 op ware grootte van beeld 0. eerste-beeld.png is precies beeld 0 van de film (md5 van de pixels gelijk, GEZIEN). Helderheid per beeld 0 tot 2,2 s: 192 tot 193 in de opening, 214 daarna, nergens zwart (GEZIEN signalstats). Beeldverschil per beeld: elk beeld 0 tot 1,5 s verschilt van het vorige (scene score 0,00002 tot 0,004), één harde knip op beeld 45 (1,5 s, score 0,28), geen bevroren of dubbele beelden in de opening (GEZIEN). rauw/open-som.txt: "4 numbered parts, all fit the bed" (GEZIEN).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | (1) Beeld 0 toont de olifant schuin van voren opzij: opgekrulde slurf, slagtand, oor, kop rood, lijf groen, poten geel en blauw, met de cijfers 1 tot 4. Je ziet meteen een olifant in 4 delen. Rond 1,0 s staat hij puur opzij. Het vorige achteraanzicht (klodder) is weg. Op 1,4 s draait de kop iets van je af en wordt de slurf minder goed zichtbaar, maar dat duurt een paar beelden | Feit (beeld), vermoeden (hoe kijkers het lezen) | hoog / midden | Blinde test op het nieuwe eerste-beeld.png |
| A2 | (2) Geen muispijl in 0,0 / 0,5 / 1,0 / 1,4 s. De opname zijn schermafdrukken van alleen de kijker (opening.mjs, locator screenshot), daar tekent Chromium geen muis in. Pas op 1,6 s (de oude film, buiten de opening) staat er weer een pijl op "choose a file" | Feit | hoog | Beelden 0 tot 1,4 s |
| A3 | (3) Randen scherp: uitsnede op ware grootte van beeld 0 toont strakke randen van slurf en slagtand, cijferrondjes scherp, geen korrel of blokjes. Opname 1080x874 (deviceScaleFactor 2), bijgesneden 940x761 en 1,15 keer vergroot (maak_opening.py); dat zie je niet op een telefoon | Feit | hoog | zoom van beeld 0 |
| A4 | (4) Aansluiting rond 1,5 s: geen zwart beeld, geen haper, geen dubbele beelden; het is een harde knip van de draaiende olifant naar de lege bedpasser ("No model yet") met de band "A 39 cm elephant. One file." Dat is dezelfde knip als in versie 1 en past bij "eerst het antwoord, dan hoe". Het blijft wel een sprong van een volle olifant naar een leeg formulier (zie Lotte kan-punt A5) | Feit | hoog | 1,4 / 1,5 / 1,6 s |
| A5 | (5) Tekst in beeld 0 tot 1,5 s: "Will it fit your printer?", "PART 4", "Free, in your browser". Vier genummerde delen in beeld, dat klopt met de tooluitslag "4 numbered parts, all fit the bed". Geen bewering over printen of klikken | Feit | hoog | open-som.txt, beeld 0 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "printed", geen "clicks", geen "not print tested", geen AI in beeld of in de code van de opening | Feit | hoog | regel 5 |
| B2 | Model CC0 van Poly Haven met naam van de maker in BRON.md en de posttekst; geen merk of bekend figuur | Feit | hoog | vrije licentie |
| B3 | Geen geluidsspoor | Feit | hoog | geen geluid uit code |
| B4 | Blinde test: set groei-tiktok-fit-4.json staat klaar, maar er is nog geen uitslag in organisatie/blindtest/uitslag/ en geen regel in wachtrij.txt. De set heet nog "versie 2" en noemt een "houten olifant" terwijl het beeld gekleurde delen toont; kleine slordigheid, de url wijst wel naar het nieuwe beeld | Feit | hoog | blinde test |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Sterke haak: vier felle kleuren met grote cijfers op een rustige achtergrond lezen meteen als "het is al in stukken"; dat maakt nieuwsgierig hoe | niets nodig | |
| C2 | De olifant beslaat maar ongeveer de helft van de breedte en een derde van de hoogte; boven (y 270 tot 500) en onder (y 1150 tot 1380, en onder de band) is veel leeg vlak | Iets dichterbij (opening.mjs UIT, of minder bijsnijden van de lege rand) zodat hij groter in beeld staat | klein |
| C3 | Draai gaat op 1,4 s net voorbij het mooiste zijaanzicht en de slurf verdwijnt half | Opening een paar beelden eerder laten eindigen of STAP iets kleiner | klein |

## Deel C: is het goed genoeg?
Naast elkaar met Read: fit-4 eerste-beeld.png en fit-3 eerste-beeld.png (slaagde voor de blinde test op plek 1).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Scherp, schoon, herkenbaar dier, kleuren knallen. fit-3 toont een kat in een rode doos met de printerlijst (meer bewijs, meer onrust en een muispijl); fit-4 is rustiger en kleurrijker en toont al het antwoord. Kost een punt: olifant wat klein in een groot leeg vlak |
| Zou ik stoppen met scrollen? | 8 | Ja: een olifant in vier genummerde kleuren met de vraag erboven is vreemd genoeg om te blijven kijken. fit-3 trekt met "past het in de doos"; fit-4 met "hoe is hij zo in stukken" |
| Zou Thijs er trots op zijn? | 8 | Echte tool, eerlijk, geen pijl en geen vage vergroting meer |

Het akkoord voor plaatsen geldt pas met blinde test GESLAAGD (set organisatie/blindtest/sets/groei-tiktok-fit-4.json). Mijn eigen oordeel over het beeld: **Akkoord beeld: ja.**

## Moet (blokkeert akkoord)
1. Blinde test GESLAAGD op het nieuwe eerste-beeld.png (set groei-tiktok-fit-4.json). Zonder die uitslag geen plaatsen.

Alle beeldpunten van Lotte zijn opgelost (zijaanzicht, geen muispijl, scherp).

## Kan (mag later)
- C2: olifant groter in beeld.
- C3: opening laten eindigen op het zuivere zijaanzicht (rond 1,0 tot 1,2 s).
- B4: titel en naam in de set bijwerken naar "versie 3, gekleurde delen".
- Lotte A5 blijft staan: band "A 39 cm elephant" pas als de tool de maat toont.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
