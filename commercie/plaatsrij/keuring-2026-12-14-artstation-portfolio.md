# Keuring ArtStation-portfolio (3 stukken), ma 14 dec 2026 01:15, aparte keurder (Claude, niet de maker)
Wat ik keurde: commercie/plaatsrij/2026-12-14-artstation-portfolio.md (ongecommit), alle 10 beelden zelf bekeken met Read, Gumroad Pro met curl gelezen (14 dec 01:1x), extensions.blender.org 200, check.py OK, ArtStation-zoekpagina gaf 403 op curl (overgeslagen).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Beschrijvingen 103, 90 en 105 woorden (zelf geteld), Engels, onder 120. Links kloppen: Gumroad Pro met utm_source=artstation-droom, -gratis, -rig en extensions.blender.org/add-ons/click-joints/ (200). | Feit | hoog | |
| A2 | Feiten tegen de Pro-pagina (curl): Figure from rig, eindstop zodat een knie niet achteruit buigt, 9 van 9 op de VRoid-voorbeeldavatar, dunne kleding zoals rokken blijft in de delen, Fit test strip 5 gewrichten 0,10 tot 0,30 mm, "Results differ per model ... skipped, and the list tells you why", gratis: ball en pin, buigbereik in graden, fit-kleur, Auto size, STL/3MF. Alles staat er. Geen v1.3-functies (pin komt alleen voor als keuze in de gratis versie, niet als standaard). | Feit | hoog | |
| A3 | Stuk 3: "hinges with an end stop ... with the angles taken from your rig". Gumroad zegt "end stops from your rig hinges with an end stop at 90, 115 or 135 degrees", terwijl pro-rig.jpg 0 tot 140 en 0 tot 120 graden toont. De screenshot is echt, maar tekst, beeld en winkel zeggen net iets anders over de hoeken. Kopers zien dat zelden; geen blokkade. | Feit (verschil), vermoeden (dat het niemand stoort) | midden | Bouwer of kapitein: komen de hoeken uit de rig (dan klopt het beeld) of uit drie standen (dan Gumroad)? |
| A4 | Titels: geen AI, wel vindbaar (VRoid, Blender, poseable, 3D print, ball joints). Stuk 1 en 3 zetten de droom voorop. Stuk 2 begint met techniek ("Ball Joints for 3D Printed Figures"), niet met de droom. | Feit | hoog | |
| A5 | Tags 10, 10 en 10; software Blender; mature nee. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nep-rok: de vroid-front, -exploded en -joints renders tonen GEEN rokkleur op heup of dij. De rok hoort bij het rompdeel (zelfde blauw), de dijen hebben elk een eigen kleur (bruin, groen). Klopt met de nep-rok-check ("nee", 943404a). droom-poster.jpg in de repo is sinds 3c1ff983 (12 dec 20:25) de eerlijke vervanger uit Pro 1.2.25, md5 bc4aedde... gelijk aan dortus-site click-joints/droom-poster.jpg (383a998). eerste-2x1-en en gratis-16x9-en zijn de vervangers van 12 dec 21:00 en 21:20. | Feit | hoog | eerlijk, opdracht |
| B2 | pro-rig.jpg: grijze kale basisfiguur zonder gezicht of kenmerken, geen kleding, lichte lichaamsvorm. Dit is een standaard oefenpop (zelfde soort als de MakeHuman-basis uit de testset, CC0), geen persoon en niet bloot in de zin van ArtStation (geen geslachtsdelen, neutraal grijs). Acceptabel. De keuze om de mixamo-rig-renders weg te laten is goed. | Feit (wat te zien is), vermoeden (hoe ArtStation het ziet) | hoog / midden | geen personen |
| B3 | Geen AI-beelden: alle beelden zijn renders of Blender-schermen; de robot in gratis-vs-pro is eigen werk (figuur_robot.py, keuring 24 nov B7). | Feit | hoog | regel 5 |
| B4 | Label Render: de drie droombeelden dragen "Render" in het beeld, de rest heet render of screenshot in de tekst. MAAR de thumbnail van stuk 1 (vierkant uit de rechterhelft van de 2400x1200) kan het label niet bevatten: "Render" staat op x 50 tot 240, de figuur op x 1500 tot 1900. In het raster staat dan een fotorealistisch figuurtje op een snijmat naast een theekop, zonder label en zonder het woord render in de titel. Dat leest als een foto van een print. | Feit | hoog | regel 5 (nooit suggereren dat wij printten) |
| B5 | Thumbnail stuk 2 (vierkant uit de linkerhelft van gratis-16x9-en, 1080x1080 vanaf x 0) houdt "Render" en "Made with Pro" wel in beeld. | Feit | hoog | |
| B6 | Blinde test. Stuk 1 en 2: de render zelf is GESLAAGD (droom-poster 12 dec, Gemini 1.0; gratis-pro 12 dec 21:01, Gemini 1.0), een vierkante uitsnede van een geslaagd beeld zonder nieuwe tekst reken ik als hetzelfde beeld. Stuk 3: pro-rig.jpg is op 11 dec wel GESLAAGD, maar precies op de grens (Gemini 2.0, Mistral deed niet mee), als volledig 16:9-beeld met de gewrichtenlijst, en tegen Superhive-add-onbeelden. De ArtStation-tegel is een vierkant rond de figuur zonder de lijst, tussen character art. Dat is een ander beeld voor een ander publiek: die uitslag volstaat niet. | Feit (uitslagen), vermoeden (dat de uitsnede slechter scoort) | hoog / midden | blindtest-regel: nieuw hoofdbeeld of thumbnail pas na GESLAAGD |
| B7 | Geen persoonsgegevens in de kaart, check.py OK. | Feit | hoog | regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Profielraster: tegel 1 en tegel 2 zijn hetzelfde figuurtje in dezelfde houding op dezelfde snijmat. Wie het profiel opent ziet twee keer hetzelfde en één grijs Blender-scherm: het profiel oogt dun. Stuk 3 gebruikt de droom-render bovendien nog een derde keer als beeld 3. | Stuk 2 een eigen tegel geven die over de gratis versie gaat (houten ledenpop met groene ring uit gratis-vs-pro, of bend.jpg "Red means too far"). | klein (uitsnede) plus blinde test |
| C2 | Stuk 2 gaat over de gratis versie, maar de tegel draagt "Made with Pro". Wie op de tegel klikt voor gratis, ziet eerst Pro. | Zelfde oplossing als C1. | klein |
| C3 | De vroid-*-renders zijn grof: zichtbare facetten, rafelig haar, in vroid-joints zweeft de figuur scheef zonder vloer en is de schouderkogel nauwelijks te zien (de kaart zegt "schouderkogel en knie zichtbaar"). Naast de nette droom-render vallen ze tegen. | Een of twee renders van de echte delen uit Pro 1.2.25 met dezelfde belichting als de droom-render (uit elkaar, met kogels zichtbaar). Of ze gewoon weglaten: 2 beelden per stuk mag. | midden |
| C4 | pro-rig als tegel: grijze pop in de Blender-interface tussen afgewerkte character art. Voor een sculptor zegt het "werkpaard", niet "mijn personage als figuur". De gradenlabels zijn wel sterk. | Tegel met de figuur en de groene gewrichten groot, eventueel met de lijst "9 joints" erbij; eigen blinde test. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | De droom-render (stuk 1) is op niveau en won twee keer de blinde test. Maar het profiel als geheel: twee gelijke tegels, een grijs Blender-scherm, en grove vroid-renders. ArtStation-zoekresultaten kon ik niet ophalen (403); vergeleken met de concurrenten uit de blinde test (Superhive JointLab, NB Figure Joints, Cut Flex) en wat op ArtStation gewoon is: afgewerkte renders per stuk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Stuk 1 wel, stuk 2 voegt in het raster niets toe, stuk 3 alleen voor wie al rigt. |
| Zou Thijs er trots op zijn? | 6 | Tekst eerlijk en sterk; het raster niet. |

## Moet (blokkeert akkoord)
1. Thumbnail stuk 1 moet het label "Render" in beeld houden. De vierkante uitsnede uit de rechterhelft van eerste-2x1-en laat het weg en leest dan als foto van een print. Maak een Engelse vierkante versie zoals 2026-12-12-eerste-vierkant-ja-1200x1200.jpg (label linksonder) en gebruik die als thumbnail.
2. Stuk 2 krijgt een eigen tegel die niet weer hetzelfde figuurtje met "Made with Pro" is (bijvoorbeeld de linkerhelft van gratis-vs-pro-2x1.jpg met de houten ledenpop en groene ring, of een vierkant uit bend.jpg), en die tegel gaat eerst door de blinde test. Wil je niet testen: plaats nu alleen stuk 1 en 3 en stuk 2 later.
3. Stuk 3: eigen blinde test van de vierkante tegel uit pro-rig.jpg, met als rol een character artist of sculptor op ArtStation en drie ArtStation-tegels van poseable of ball-jointed figuren als concurrenten. De uitslag van 11 dec (Gemini 2.0, precies op de grens, volledig 16:9-beeld met gewrichtenlijst, tegen Superhive-beelden) volstaat niet voor deze uitsnede en dit publiek.

## Kan (mag later)
- Titel stuk 2 met de droom voorop, bijvoorbeeld "Make Your Character Poseable: Free Blender Add-on for Ball Joints in 3D Printed Figures".
- Stuk 3 bij beeld 3 (droom-poster) een ander beeld kiezen, zodat de droom-render niet in alle drie de stukken terugkomt.
- vroid-*-renders vervangen door een nette render van de echte delen uit Pro 1.2.25, of weglaten (2 beelden per stuk mag). In de kaart bij vroid-joints "schouderkogel zichtbaar" schrappen: die is nauwelijks te zien.
- Hoeken van de eindstop gelijk trekken: pro-rig.jpg (140 en 120 graden "from rig") tegen Gumroad ("90, 115 or 135 degrees"). Daarna in stuk 3 eventueel "with the hinge angles taken from your rig" schrijven, zodat het niet lijkt alsof ook de kogels hun hoek uit de rig halen (die zijn preset ±20).

## Nakeuring 14 dec
Alleen de 3 moet-punten en de meegenomen kan-punten. Drie tegels zelf bekeken met Read, bijgewerkte kaart en set `organisatie/blindtest/sets/artstation-portfolio-tegels.json` gelezen.

| Moet | Opgelost | Waarom |
|---|---|---|
| 1 Tegel stuk 1 met label Render | ja | stuk1-tegel-1200.jpg: figuur groot op de snijmat met theekop en toetsenbord, "Render" linksonder goed leesbaar, geen nieuwe tekst. Zelfde render als de geslaagde blinde test, dus geen nieuwe test nodig. |
| 2 Eigen tegel stuk 2, blind getest | ja, voorwaardelijk | stuk2-tegel-1200.jpg: houten ledenpop met groen gewricht, "Free: one joint at a time", "Click where it bends", "Recorded in Blender". Geen anime-figuur en geen "Made with Pro" meer, dus duidelijk anders dan stuk 1 en past bij de gratis versie. Staat in de set; uitslag nog niet binnen. |
| 3 Eigen blinde test tegel stuk 3 | ja, voorwaardelijk | stuk3-tegel-1200.jpg: menubalk weg, figuur en gradenlabels groot, label "Blender viewport". Set heeft de ArtStation-rol (character artist of sculptor die door vierkante tegels scrolt). ArtStation-tegels als concurrenten kon niet (403); de drie Superhive-gewrichtenbeelden zijn een redelijke vervanger en dezelfde lat als de eerdere tests. |

Kan-punten: titel stuk 2 begint nu met de droom ("Make Your Character Poseable"), stuk 3 zegt "hinge angles", vroid-joints uit stuk 3 (nu 2 beelden, mag), tekst "a Blender screenshot and a render" klopt met de beelden. Beschrijving stuk 3 106 woorden, onder 120.

Nog klein, geen blokkade: onderaan stuk3-tegel zit een dunne zwarte rand van zo'n 30 px (rest van de statusbalk); de ledenpop-tegel heeft veel lege donkere ruimte boven de arm.

Voorwaarde (blindtest-regel, LEESMIJ): stuk 2 en 3 pas plaatsen als `organisatie/blindtest/uitslag/artstation-portfolio-tegels-*.md` die tegel GESLAAGD noemt (Gemini gemiddeld plek 2 of beter) en Daan er ja op zegt. Zakt een tegel: alleen dat stuk niet plaatsen. De kaart zegt dit al bovenaan.

Akkoord: ja (stuk 1 meteen; stuk 2 en 3 elk pas na GESLAAGD in de uitslag en een ja van Daan)
