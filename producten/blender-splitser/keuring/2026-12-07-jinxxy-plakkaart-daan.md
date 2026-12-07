# Keuring plakkaart Click Cuts op Jinxxy, ma 7 dec 2026, Daan
Wat ik keurde: `producten/blender-splitser/winkel/plak-jinxxy-click-cuts.md` (commit 5ce807d, #1051, keurissue #1054)
Akkoord: ja

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt het?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Elke zin uit 2b die van Gumroad komt, staat letterlijk of ingekort op de live pagina duinhouwer8.gumroad.com/l/click-cuts (zin voor zin naast elkaar gelegd, curl ma 7 dec ±16:10 NL, GEZIEN). Inkortingen (Export zonder "more beds side by side", magneten zonder "1.2 mm wall") veranderen de betekenis niet. | feit | hoog | curl Gumroad |
| A2 | Prijzen kloppen: price_cents 1900, Supporter +1000 met "Same add-on. Pick Supporter if you want to support updates." (GEZIEN). | feit | hoog | productgegevens Gumroad |
| A3 | Titel is precies 100 tekens, eerlijk ("Split Cosplay Props and Statues ... to Fit Your Printer Bed"), past bij wie op Jinxxy props zoekt. | feit | hoog | telling |
| A4 | FREE EXAMPLE: Printables 1945573 bestaat ("Cosplay Sword 1030 mm, Split to Fit a 256 mm Bed, with Pins and Part Numbers", Printables API, GEZIEN); live gezet 14:05 volgens geplaatst.md. dortus.com/click-cuts/ geeft 200. | feit | hoog | curl |
| A5 | Zip opnieuw gebouwd met `cuts-zip-vast.sh bouw HEAD ...`: "GELIJK aan de geteste zip", 33 bestanden zonder submap (GEZIEN). | feit | hoog | script |
| A6 | Installtest in de vorm van Download All (map `click_cuts-1.1.17/` met de 33 bestanden, gezipt), Blender **5.3.0** (bpy), Install from Disk: "Installed click_cuts", add-on aan, paneel `SPLIT_JOINTS_PT_paneel` (GEZIEN). Samen met de 4.2-test van de bouwer: beide uiteinden werken. | feit | hoog | eigen test |
| A7 | Hoofdbeeld zwaard vierkant bekeken: duidelijk (kop, 1030 mm, gouden doos 256 mm, 5 delen met nummers, inzet pennen en nummer). Blinde test GESLAAGD (uitslag 7 dec 12:01). | feit | hoog | Read, blindtest-uitslag |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | AI-meldveld aan, tekst eerlijk: code, tests, teksten en render-scripts met hulp van AI; beelden zijn Blender-renders, geen generatieve beeld-, video- of geluidsmodellen. Zwaard-script door een agent geschreven staat erin. | feit | hoog | besluit 3 dec 15:48 |
| B2 | Geen AI in titel; "models made in AI tools like Meshy or Tripo" alleen als soort model van de klant, zoals op Gumroad. | feit | hoog | besluit 5 dec 10:45 |
| B3 | Geen print- of klikbelofte, geen foto's van prints. | feit | hoog | harde regel 5 |
| B4 | thijs@dortus.com is het zakelijke adres van Dortus, zoals op Pro op Jinxxy; geen persoonsgegevens. | feit | hoog | harde regel 2 |
| B5 | Link naar de gids heeft utm_source=jinxxy. | feit | hoog | meten |

## Deel C: koper
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De zin "It does not run in VRChat or Unity" voorkomt verkeerde kopen op een avatar-markt. Goed. | | |
| C2 | De kaart zegt zelf eerlijk: vraag op Jinxxy klein (4 printproducten), effect GOK laag. Kost bijna niets, dus prima als kleine zet. | | |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op niveau van de beste in de winkel? | 8 | Jinxxy heeft geen splitser (75 Blender-add-ons, GEZIEN door bouwer); naast onze eigen Pro-pagina op Jinxxy (#977) gelijk van opbouw, beeld sterker dan de meeste add-ons daar |
| Zou ik het kopen op basis hiervan? | 8 | in 10 seconden duidelijk wat het doet, met gratis voorbeeld |
| Trots? | 8 | eerlijk en compleet |

## Moet / Kan
- Moet: niets.
- Kan: na plaatsen de zip van Download All nakijken (33 bestanden, zelfde namen en grootte), zoals de kaart al zegt.
