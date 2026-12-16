# Keuring kortere Gumroad-titels, 16 dec 2026, Lotte
Wat ik keurde: `commercie/plaatsrij/2026-12-16-titels-gumroad.md` en `commercie/plaatsrij/2026-12-16-titels-gumroad-afkijken.md` (niet gecommit, werkmap 16 dec avond)
Akkoord: nee

Nagekeken met curl op 16 dec avond: alle 8 pagina's op duinhouwer8.gumroad.com (data-page: name, summary, description_html), de broncode searchable.rb (main), CatPin, Hair Tool en Blosm op Gumroad, Superhive-zoeken op "action figure" en "poseable", en de Superhive-titel van Click Joints Pro.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle 10 nieuwe titels zijn korter dan of gelijk aan 58 tekens en hebben geen haakjes. Mijn telling klopt met de tabel (57, 53, 49, 48, 50, 42, 48, 44, 58, 50). | feit | hoog | |
| A2 | De oude titels en samenvattingen in de tabel kloppen met wat live staat (Pro 117, free 31, Bind 70, Cuts 82, bundel 66, figuur 70, Split Pro 87, zwaard 47 tekens; figuur en zwaard hebben geen samenvatting). | feit | hoog | |
| A3 | Broncode-claim klopt: `simple_query_string` over `name creator_name description tags` met `default_operator :and` (regel 206 tot 209), `summary` komt in het hele bestand niet voor, suggesties alleen op `name` (regel 488), `MAX_NUMBER_OF_TAGS = 9`, de opmerking over 5 tags staat er (regel 7). Klein verschil: de standaardvolgorde (`FEATURED` of leeg, regel 368 tot 370) sorteert eerst op `total_fee_cents` (de Gumroad-kosten over 3 maanden, regel 578) en pas daarna op `sales_volume`. In de praktijk hetzelfde (omzet telt), maar de tekst zegt "is `sales_volume`". "Bij gelijke stand de nieuwste eerst" heb ik niet in dit sorteerblok gezien. | feit | hoog | |
| A4 | Meta description van Gumroad = begin van de beschrijving, niet de samenvatting: klopt op alle 8 pagina's. Het advies om zoekwoorden in de eerste zin te zetten is dus juist. | feit | hoog | |
| A5 | Steekproef afkijk-links: Hair Tool ("Hair Tool for Blender", 21, 1.016 beoordelingen, geen samenvatting), Blosm (59, 1.659, geen samenvatting) en CatPin (`<title>` "CatPin - Blender Add-on for Splitting 3D Models for Printing", eigen pagina) kloppen. | feit | hoog | |
| A6 | Samenvatting Pro: "exports STL files" klopt (Quick Start stap 6: "click Export STL. One file per part"); "No Blender experience needed" staat op de pagina (twee keer) en mag volgens CLAUDE.md; "hinges that stop where your rig stops" klopt met "stop where the rig says". | feit | hoog | |
| A7 | **Samenvatting bundel** zegt "Two Blender add-ons for your VRoid, VRChat or Mixamo character". De bundelpagina zelf zegt over Click Bind: "we have not tested Mixamo, Meshy or Tripo models with it yet", en Bind is niet getest op VRChat (de bouwer schrijft dat zelf en laat daarom "vrchat" uit de tags van de bundel). Naast de koopknop belooft de bundel dan meer dan de pagina eronder. | feit | hoog | bundelpagina met curl, zin "we have not tested Mixamo" |
| A8 | Samenvatting Bind: "Tested on a VRoid avatar where Automatic Weights failed" klopt (pagina: drie VRoid-voorbeeldavatars). Tag "mixamo" bij Bind: de Bind-pagina noemt vijf Mixamo-figuren, bij twee volgde alles, bij twee moesten kleine delen bij; als tag houdbaar. | feit | hoog | |
| A9 | Samenvatting VRoid-figuur (10 STL-delen, 9 gewrichten, 30 cm, CC0, "print the fit test first") en zwaard (1030 mm, 5 delen, 256 mm bed, pin holes en nummers, .blend) kloppen met de pagina. De pagina van het figuur zegt zelf "we did not print this figure ourselves"; de nieuwe titel en samenvatting suggereren niets anders. | feit | hoog | |
| A10 | Tag "vtuber" bij Pro: het woord VTuber staat nergens op de Pro-pagina. Een tag is geen belofte, maar wie via die tag binnenkomt leest er niets over. | feit | hoog | |
| A11 | Superhive: Click Joints Pro staat nu op plek 1 bij "action figure" en bij "poseable" (opnieuw GEZIEN, 16 dec avond), met beide woorden in de titel. De nieuwe Superhive-titel "Click Joints Pro - 3D Print Your VRoid or Mixamo Character" haalt "Action Figure", "Poseable" en "Articulated" uit de titel. De lat zegt zelf (regel 104) dat bij "articulated" en "action figure" de tag weinig helpt en "het woord moet in de titel". We ruilen dus twee plekken 1 in voor een gok op "3d print" (nu niet in de top 46). | feit (plek), vermoeden (dat we zakken) | hoog / midden | Superhive-zoekplek op "action figure" en "poseable" een dag na plakken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "AI" in een titel, geen belofte dat het klikt of past, niets over dat wij printten. "Ready to print" bewust weggelaten bij figuur en zwaard: goed. | feit | hoog | regel 5 |
| B2 | Superhive-titels gebruiken " - " met spaties tussen merknaam en belofte ("Click Joints Pro - 3D Print ...", "Click Bind - When ..."). Dat werkt als gedachtestreepje; op Gumroad kiest dezelfde agent wel een dubbele punt. | feit | hoog | regel 8 en opdracht Thijs |
| B3 | Split Pro en Click Cuts: alleen de titel ingekort, samenvatting, beschrijving en tags blijven. Goed. | feit | hoog | vriezer |
| B4 | Cijfers hebben GEZIEN/DERDEN met link; `check.py` op het voorstel: "Controle openbare repo: OK". Geen persoonsgegevens in voorstel of afkijken. | feit | hoog | regel 2 en 5 |
| B5 | De zin "is `sales_volume`" in het afkijkbestand is net niet juist (zie A3). | feit | hoog | regel 5 (eerlijk) |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Pro op Gumroad: "Click Joints Pro: 3D print your VRoid or Mixamo character". De droom (een figuur die beweegt, op je bureau) is uit de titel. Een koper leest dit als "VRoid naar STL", wat elk exportscript ook kan. Het verschil met de rest van de winkel is juist "poseable" en "action figure". CatPin zegt wél wat het doet ("for Splitting 3D Models for Printing"). | "poseable" of "action figure" terug in de titel, bv. "Click Joints Pro: your VRoid character as a poseable 3D print" (61) | klein |
| C2 | VRoid-figuur en zwaard: "Free poseable VRoid figure STL to 3D print" en "Free full-size cosplay sword STL to 3D print" lezen als een rijtje zoekwoorden, geen zin. Ecorche ("Free Ecorche 3D Print File (STL)") en Spider Man ("Spider Man 3D Print") houden het korter. | bv. "Free poseable VRoid anime figure to 3D print" of "Free full-size cosplay sword to 3D print"; STL staat al in tags en samenvatting | klein |
| C3 | Bind, gratis versie, bundel, Cuts en Split Pro: helder, kort, één belofte. Bind spreekt de koper aan in zijn eigen frustratie; dat is sterk. | | |
| C4 | Pro-samenvatting is nu drie zinnen; de pagina's die het best verkopen (Buildify, Wolverine) houden het op één korte zin. | eventueel de laatste zin ("No Blender experience needed.") laten staan en de middelste inkorten | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Zes van de acht titels zijn op het niveau van [Hair Tool](https://bartoszstyperek.gumroad.com/l/hairtool) en [Blosm](https://prochitecture.gumroad.com/l/blender-osm). Maar ons hoofdproduct verliest in de titel wat het uniek maakt (C1), en figuur en zwaard lezen als zoekwoordenrij (C2). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Op "Click Bind: when Blender's Automatic Weights fail" zou ik klikken. Op de Pro-titel denk ik "weer een STL-exporter"; [CatPin](https://alexsokol.gumroad.com/l/catpin) zegt in 60 tekens precies wat je krijgt. |
| Zou Thijs er trots op zijn? | 8 | Kort, eerlijk, zonder haakjes en technische taal: precies zijn opdracht. Na C1 en A11 zeker. |

## Moet (blokkeert akkoord)
1. **Pro-titel Gumroad:** zet "poseable" of "action figure" terug in de titel, binnen ±60 tekens, bv. "Click Joints Pro: your VRoid character as a poseable 3D print" (61). De droom moet in de titel, niet alleen "3D print".
2. **Pro-titel Superhive:** houd "Action Figure" en "Poseable" in de titel; daar staan we nu op plek 1 (GEZIEN 16 dec). Bv. "Click Joints Pro: Your VRoid as a Poseable 3D Print Action Figure" (65; op Superhive telt de winkelzoeker zwaarder dan de Google-lengte).
3. **Samenvatting bundel:** haal "VRChat" weg en noem Mixamo niet voor beide add-ons, zolang de bundelpagina zegt dat Bind niet op Mixamo getest is. Bv. "Two Blender add-ons for your VRoid character, one price." (en de verouderde Mixamo-zin op de bundelpagina als aparte taak bijwerken, dan mag Mixamo terug).
4. **Geen " - " in de Superhive-titels:** gebruik een dubbele punt, zoals op Gumroad ("Click Bind: When Blender's Automatic Weights Fail").

## Kan (mag later)
1. Titels figuur en zwaard als zin in plaats van zoekwoordenrij (C2).
2. Afkijkbestand: "standaard sorteert op `total_fee_cents` (3 maanden), daarna `sales_volume`" in plaats van "is `sales_volume`", en "bij gelijke stand de nieuwste eerst" weghalen of met regelnummer onderbouwen.
3. Tag "vtuber" bij Pro pas als het woord VTuber ook op de pagina staat (bv. in de eerste zin: "Your VRoid, VRChat or VTuber avatar ...").
4. Pro-samenvatting inkorten tot één of twee zinnen (C4).

## Nakeuring (16 dec avond, Lotte)
Akkoord: ja

Alleen de moet- en kan-punten opnieuw bekeken in het bijgewerkte voorstel en afkijkbestand.
| Punt | Uitkomst |
|---|---|
| Moet 1, Pro Gumroad | "Click Joints Pro: your VRoid character as a poseable 3D print" (61): droom en zoekwoord vooraan. Opgelost. |
| Moet 2, Pro Superhive | "Click Joints Pro: Your VRoid as a Poseable 3D Print Action Figure" (65): "Poseable" en "Action Figure" blijven, "3D Print" binnen 60 tekens. Opgelost. |
| Moet 3, bundel | Samenvatting "Two Blender add-ons for your VRoid character, one price"; geen vrchat en mixamo meer in de bundeltags. Opgelost. |
| Moet 4, streepjes | Superhive-titels met dubbele punt. Opgelost. |
| Kan 1 tot 4 | Figuur (44) en zwaard (40) nu als zin; sorteerzin klopt met de broncode (de regel over gelijke stand staat er echt: "In the event of a tie, sort by newest", rond regel 395); vtuber nergens; Pro-samenvatting korter, zonder STL-claim. |

| Vraag | Cijfer |
|---|---|
| Top niveau | 8 |
| Zelf kopen of bekijken | 8 |
| Thijs trots | 9 |

Geen nieuwe moet-punten. Blijft staan als aparte taak (niet blokkerend): de verouderde zin "we have not tested Mixamo" op de bundelpagina.
