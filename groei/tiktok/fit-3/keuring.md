# Keuring TikTok "Will it fit your printer? Part 3", 8 dec 2026, aparte keurder (Claude, niet de bouwer)
Wat ik keurde: groei/tiktok/fit-3/ (film-stil.mp4, eerste-beeld.png, LEESMIJ.md, BRON.md, opname.mjs, maak_film.py, maak_model.py, delen.mjs, rauw/)
Akkoord: nee

Gekeken: ffprobe, 25 losse beelden (0,0 / 0,7 / 1,4 / 2,2 / 2,9 / 3,1 / 4,5 / 5,1 / 5,3 / 6,8 / 6,95 / 8,1 / 8,3 / 8,5 / 8,7 / 8,9 / 9,1 / 9,5 / 10,8 / 11,6 / 11,8 / 13,0 / 14,1 / 14,3 / 16,5 s), beeld 1 naast Part 1 en 2, STL nagemeten met trimesh, delen nagemeten met delen.mjs plus een eigen telling van inhoud per deel (scratchpad, niet in de repo), curl op Poly Haven en op live dortus.com.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | ffprobe: h264, 1080x1920, 30/1 bps, 514 beelden, 17,13 s, alleen een beeldspoor. LEESMIJ zegt 17,2 s, maak_film.py kop zegt nog "15 s" | Feit | hoog | ffprobe |
| A2 | kat-320mm.stl: 173,4 x 282,6 x 320,0 mm, 491.792 driehoeken, dicht, 1 stuk. Klopt met BRON.md en met "Model: 173 x 283 x 320 mm" in de knipper (8,3 s) | Feit | hoog | trimesh |
| A3 | delen.mjs zelf gedraaid (10,8 s): A1MINI 4 delen, 12 pennen, [169,133,160] [173,133,160] [119,108,160] [109,108,87]; MK4 3 delen, 8 pennen. Precies wat LEESMIJ zegt; elk deel past binnen 180 mm | Feit | hoog | delen.mjs |
| A4 | Moet-punt 1 (geen snippertje) gehaald in de cijfers: inhoud per deel 1783, 1895, 975 en 247 cm3 van 4902 cm3; kleinste deel 5 procent, elk deel 1 stuk | Feit | hoog | eigen telling met manifold |
| A5 | Maar in beeld (11,8 tot 14,2 s) staat de kat in zijaanzicht en stil. Deel 2 (geel, juist het grootste deel, 1895 cm3) en deel 4 (rood) lijken daardoor dunne reepjes langs de rug. Een kijker ziet "snippers", ook al zijn ze het niet | Feit (beeld), vermoeden (hoe kijkers het lezen) | hoog / midden | beeld 11,8 en 14,1 |
| A6 | Moet-punt 2 (iets nieuws: knipper in actie, delen in beeld) is gebouwd: tik op "Split it for this printer", knipper opent met A1 mini ingevuld, "Split to fit", 4 gekleurde genummerde delen. Echt nieuw tegenover Part 1 en 2 | Feit | hoog | beelden 8,3 tot 11,8 |
| A7 | Maar de tik zelf is onzichtbaar: van 8,2 tot ongeveer 9,2 s ligt de ondertitelbalk "Tap "Split it for this printer"" (hoogte 1010) precies over de rij van de A1 mini en over de link waarop getikt wordt. Je ziet alleen het puntje van de muis onder de balk. Het nieuwe moment van deze film valt weg | Feit | hoog | strook 8,5 / 8,7 / 8,9 / 9,1 s |
| A8 | Van 11,7 tot 14,2 s bedekt de balk "4 parts. Each fits the A1 mini." de eigen regel van de tool erboven ("4 numbered parts, all fit the bed", rauw/som.txt). Het bewijs van de tool zelf staat dus niet in beeld; de film beweert het alleen | Feit | hoog | beeld 11,8 en 13,0 |
| A9 | Ondertitel tegen kijkerlabel: 1,5 tot 3,0 "A 32 cm cat statue" (eerst nog lege tool, daarna A1-label): goed. 3,0 tot 5,15 "Only 1 of 9": label A1 en daarna H2D, lijst telt: goed. 5,15 tot 6,85 "Bambu H2D: fits." met label "Bambu Lab H2D: fits", groene doos: klopt. 6,85 tot 8,2 "Bambu A1 mini: too big." met label "Bambu Lab A1 mini: too big", rode doos: klopt. 8,2 tot 11,7 "Tap ..." blijft staan terwijl het scherm al de knipper toont en op "Split to fit" wordt getikt, en ook nog 0,1 s over de delen (11,6 s): klein verschil | Feit | hoog | beelden |
| A10 | Lijst in beeld gelijk aan rauw/rijen.json: 1 van 9 past (H2D). "Only 1 of 9 printers fits it" klopt | Feit | hoog | beeld 4,5, rijen.json |
| A11 | Lokale site gelijk aan live: sha256 van tools/split/knip.js (ffd48c31...) en tools/fit/app.js (53ca7fd4...) lokaal en via curl op dortus.com gelijk; repo dortus op c7fb56d zoals BRON.md zegt | Feit | hoog | curl |
| A12 | Van 9,1 tot 11,6 s (2,5 s) staat een grijs formulier met slot-vak "Split Pro locked" en "Cut 1: 0 parts ready". Echt, maar het oogt als wachten | Feit | hoog | beeld 9,5 en 10,8 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Licentie: curl api.polyhaven.com/info/concrete_cat_statue geeft "Concrete Cat Statue", auteurs Riley Queen (All) en Rico Cilliers (Guidance); polyhaven.com/license: CC0. BRON.md en posttekst noemen dat goed | Feit | hoog | vrije licentie met bron |
| B2 | Geen "printed", geen "clicks", geen "not print tested", nergens AI in beeld of tekst. "Each fits the A1 mini" is gedekt door de tool ("all fit the bed") en door A3 | Feit | hoog | regel 5 |
| B3 | Geen merk of bekend figuur in het model. Printernamen staan alleen als lijst van de tool, en in hashtags #bambulab #prusa #a1mini (gangbaar, geen claim van samenwerking) | Feit | hoog | geen merken |
| B4 | Cijfers in LEESMIJ hebben GEZIEN met bron (rijen.json, som.txt, delen.mjs) | Feit | hoog | GEZIEN/GOK |
| B5 | geluid_check geeft FOUT "geen geluidsspoor": verwacht bij film-stil, de stem komt later. Na de stem opnieuw draaien | Feit | hoog | geluid_check |
| B6 | STL, rauw/, tekst/, bron/ staan in .gitignore: goed (repo openbaar, 24 MB STL blijft buiten) | Feit | hoog | repo |
| B7 | Blinde test: blindtest.yml is op dit moment stuk (opdracht, en Lotte #1242 B1). Feit genoteerd; mijn oordeel hangt er niet van af, Daan keurt beeld 1 daarna | Feit | hoog | blinde test |
| B8 | Kleine onjuistheid in maak_film.py kopregel ("15 s") en LEESMIJ (17,2 tegen 17,13 s). Geen klantentekst | Feit | hoog | netheid |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Beeld 1 haalt moet-punt 3: de kop van de kat steekt duidelijk boven de rode doos van de A1 mini uit, veel beter dan de kabouter van Part 2. Maar de balk "Free, in your browser" snijdt de onderkant van de kat en de doos af, en het labeltje "too big" is klein | Balk lager (onder de kijker) of weg in beeld 1; de rode doos helemaal laten zien | klein |
| C2 | Beeld 1 is naast Part 1 en 2 bijna dezelfde plaat: zelfde gele vraag, zelfde balk, zelfde lijst. Wie Part 1 of 2 zag, herkent het (goed voor een reeks) maar krijgt geen reden om te stoppen. De eerste 1,5 s is een stilstaand beeld (0 wissels gemeten) | Iets dat beweegt in de eerste 1,5 s, of de kat groter en dichterbij; de lijst eronder telt niet mee voor de haak | midden |
| C3 | De tik op "Split it for this printer" valt onder de ondertitel (A7). Dat is precies het moment waar deze film om draait | Ondertitel in dit stuk bovenaan (bij de kijker) of de rij van de A1 mini in beeld laten | klein |
| C4 | Delen staan 2,5 s stil in zijaanzicht, de kat is klein in het vak; geel en rood lijken reepjes (A5). Geen draai, geen uit elkaar | In de opname de kijker een halve slag laten draaien (slepen) of schuin van achter, zodat alle 4 delen als blokken zichtbaar zijn; de kat groter | midden |
| C5 | 2,5 s grijs formulier met "Split Pro locked" en "Cut 1: 0 parts ready" (A12) is het saaiste stuk | Dit stuk inkorten tot ongeveer 1 s en de tijd aan de delen geven | klein |
| C6 | Muispijl staat in beeld 1 nog op de naam van de A1 mini (Part 2, C4) | Naast de rij | klein |
| C7 | Eindbeeld is helder en over te typen | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Strak, leesbaar, echt beeld. Maar het nieuwe moment (de tik) ligt onder de balk en de delen ogen als reepjes. Naast de voorbeelden in `organisatie/lat/tiktok-2026-12-07-middag.md` (één tool in actie, de actie zelf groot in beeld) mist juist de actie |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De haak werkt beter dan Part 2 (de kat is echt te groot), maar oogt als Part 1 en 2; en de beloning (de delen) is klein en stil |
| Zou Thijs er trots op zijn? | 7 | Eerlijk en echt, alle cijfers kloppen. Niet trots op een film waar de ondertitel precies de klik bedekt |

## Moet (blokkeert akkoord)
1. **A7/C3:** de tik op "Split it for this printer" moet zichtbaar zijn: de ondertitel van 8,2 tot ongeveer 9,2 s niet over de rij van de A1 mini (bijvoorbeeld bovenaan over de kijker zetten).
2. **A5/C4:** de delen zo in beeld dat geen deel als reepje oogt: de kijker laten draaien of schuin zetten, kat groter. Cijfers zijn goed (kleinste deel 247 cm3), alleen het beeld moet dat ook laten zien.
3. **A8:** de eigen regel van de tool "4 numbered parts, all fit the bed" niet afdekken (ondertitel elders), zodat de bewering in beeld door de tool gedekt is.

## Kan (mag later)
- C1: balk in beeld 1 lager zodat de hele rode doos en de kat zichtbaar zijn.
- C2: beweging of andere uitsnede in de eerste 1,5 s, zodat Part 3 niet als Part 1 en 2 oogt.
- C5: grijs formulier inkorten.
- C6: muispijl naast de rij in beeld 1.
- A9: ondertitel "Tap ..." eindigen bij het openen van de knipper, eventueel "Split to fit" als eigen kort bord.
- B8: "15 s" in maak_film.py en "17,2 s" in LEESMIJ rechtzetten.
- B5: geluid_check opnieuw draaien zodra de stem eronder staat.

Nakeuring alleen op de moet-punten en beeld 1; daarna Daan op beeld 1 (blinde test zodra blindtest.yml weer werkt).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Nakeuring versie 2, 8 dec 2026, dezelfde aparte keurder
Wat ik keurde: film-stil.mp4 versie 2 (nieuwe opname), maak_film.py, LEESMIJ.md, rauw/tijden.json
Akkoord: ja

ffprobe: 1080x1920, 30/1 bps, 545 beelden, 18,17 s, alleen een beeldspoor (LEESMIJ zegt 18,2 s: klopt). rauw/som.txt is nog steeds "4 numbered parts, all fit the bed". Ik heb 14 beelden bekeken met Read: 0,5 / 6,0 / 7,5 / 8,4 / 8,7 / 9,0 / 10,5 / 11,9 / 12,8 / 13,6 / 14,6 / 15,1 / 15,4 / 17,5 s.

| # | Moet-punt | Uitslag | Bewijs |
|---|---|---|---|
| 1 | De tik op "Split it for this printer" is te zien | Opgelost. Op 8,4 en 9,0 s staan de rij van de A1 mini, de link "Split it for this printer (12 pins)" en de muis erop vrij in beeld. De ondertitel staat op y 1450, over de rijen X1 / P1 en H2D, die er hier niet toe doen | beeld 8,4 en 9,0 |
| 2 | Geen deel oogt als reepje | Opgelost. Van 12,8 tot 15,1 s zoomt de kijker in en draait hij naar een achteraanzicht. Op 13,6 s zijn alle 4 delen grote blokken, en deel 2 (geel) is zichtbaar het grootste. De kat is groter in het vak | beeld 12,8 / 13,6 / 14,6 / 15,1 |
| 3 | De regel van de tool niet afdekken | Opgelost. "4 numbered parts, all fit the bed" en "12 pins, 0.20 mm clearance, bed 180 x 180 x 180 mm." staan vrij in beeld boven de ondertitel | beeld 11,9 en 13,6 |

Niets nieuws stuk:
- Beeld 1 (0,5 s): de kat en de hele rode doos van de A1 mini staan nu vrij in beeld (oud kan-punt C1 is daarmee ook opgelost). De band ligt over de rij van de H2D, wat in beeld 1 niet uitmaakt.
- De ondertitel en het labeltje in de kijker kloppen nog steeds: op 6,0 s "H2D: fits" en op 7,5 s "A1 mini: too big", met een groene en een rode doos.
- Op 10,5 s dekt de band de knop "Get Split Pro, $19 once" af. Dat haalt geen bewering weg: kan.
- Tijdens het draaien staat de muispijl op het model (12,8 tot 14,6 s). Dat hoort bij het slepen en is echt: kan.
- Het eindbeeld (15,4 tot 18,2 s) is ongewijzigd en goed.
- geluid_check geeft nog FOUT "geen geluidsspoor". Dat is verwacht bij de stille film; na de stem opnieuw draaien.
- Eerlijk-regels: ongewijzigd goed (geen printed, geen clicks, nergens AI).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | De actie zelf staat nu groot in beeld: de tik, de knipper, en de delen die draaien en als blokken uit elkaar staan. Dat is wat de lat vraagt (één tool in actie) |
| Zou ik het bekijken? | 8 | De haak laat echt "te groot" zien, en de beloning (de draaiende delen) komt op 12 tot 15 s en is het mooiste beeld van de reeks tot nu toe |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, alle cijfers nagemeten, en de film laat nu zelf zien wat hij zegt |

Blijft kan (niet blokkerend): beeld 1 oogt nog als Part 1 en 2, en de eerste 1,5 s staat stil (C2); het grijze formulier kan korter (C5); de muispijl staat in beeld 1 op de naam van de A1 mini (C6); "15 s" in de kop van maak_film.py.

De blinde test (blindtest.yml) is nog stuk. Daarna keurt Daan beeld 1.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
