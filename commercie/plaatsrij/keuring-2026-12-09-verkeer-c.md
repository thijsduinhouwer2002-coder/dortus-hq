# Keuring verkeer-c, 9 dec 2026, keurder-agent
Wat ik keurde: `commercie/plaatsrij/2026-12-09-verkeer-c.md` (repo dortus-hq, main f63e709), drie plakklare Engelse berichten. Ik heb dit werk niet gemaakt en verbeter niets.
Gekeurd tegen de bronbestanden in de repo (curl naar andere sites dan GitHub geeft 403 in deze cloud): `commercie/vermeldingen/alternativeto-knipper.md` (A), `commercie/plaatsrij/2026-12-09-clickcuts.md`, `2026-12-09-splitpro-itch.md` (I), `2026-12-09-splitpro-3.md`, `2026-12-09-splitpro-5.md`, `2026-12-09-verkeer.md` plek 3 en 5, `commercie/geplaatst.md`, de itch-keuring `producten/blender-splitser/webtool/keuring/2026-12-09-itch-tekst.md`, de Click Cuts-code (`split_joints/eigenschappen.py`, `e2e/test_logica.py`, `e2e/toetsen_naven.py`) en de blindtest-uitslagen.

Akkoord: nee (alle drie plekken hebben een klein moet-punt; na verwerken is een korte nakeuring genoeg)

| Plek | Akkoord |
|---|---|
| 1 Product Hunt | nee |
| 2 r/cosplayprops | nee |
| 3 r/BambuLab | nee |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | (a) "It does not add the inner bosses, so a thin wall gets no pins there, and the README says which parts to glue" (plek 2). Staat niet letterlijk in een bron, maar volgt eruit: de knipper "cuts straight lines only" (A), "a cut face too thin for a 3 mm pin gets no pins (the page tells you, and you glue that cut)" (I), "the README says which ones" (A). Naafjes zijn een functie van Click Cuts 1.1.21 (clickcuts.md r. 53); geen bron noemt ze bij de knipper. Klopt in strekking. "a thin wall" is wel breder dan de bron ("too thin for a 3 mm pin"). | feit (bronnen), vermoeden (de webtoolcode zelf staat niet in deze repo) | hoog | knip.js in repo dortus nalezen op naven/boss |
| A2 | (b) "D-pin with one flat side, so the part can't spin" en "turns parts 90 degrees where that helps them fit" (plek 3): staan letterlijk in A ("turns parts 90 degrees where that helps them fit", "A face with room for only one pin gets a D-pin with one flat side, so the part cannot spin"). Bevestigd in de itch-keuring A2 en A4 tegen de live pagina. | feit | hoog | |
| A3 | (c) Split Pro-features live: magneetgaten (Split Pro live 7 dec 22:44), genummerde snijvlakken (8 dec 23:07), plat leggen en "adds three things" op Gumroad (regel 447), "Try Split Pro on this model" (splitpro-proberen live 9 dec 00:47). Alles staat in geplaatst.md. | feit | hoog | |
| A4 | Click Cuts 1.1.21 live (geplaatst.md 9 dec 00:42). "Thin walls: add inner bosses" staat zo in `eigenschappen.py`; de resultaatregel "{} pins ({} in inner bosses)" staat in `test_logica.py`, dus "like 8 pins (8 in inner bosses)" klopt. Twee per snede, buitenkant blijft gelijk, alleen voor pennen, lijmmelding bij magneten/staven of geen ruimte: clickcuts.md r. 53 en 61. Staven voor zwaarden en staffen: r. 56. | feit | hoog | |
| A5 | (g) "Our automated tests use walls of 2 and 3 mm": `e2e/toetsen_naven.py` test een halve bol (helm) met Solidify 3 mm en 2 mm in Blender. De zin is eerlijk: hij zegt "automated tests", niet dat er geprint is, en niet "not print tested". | feit | hoog | |
| A6 | (f) Plek 1 "plus one 3MF for Bambu Studio, PrusaSlicer or OrcaSlicer" en plek 3 "plus one 3MF for Bambu Studio": de live tool zegt alleen "One 3MF for your slicer"; de slicernamen op de pagina gaan over 3MF inlezen. De itch-keuring van 9 dec (A7, B3, moet-punt 1) vond geen test waarin de 3MF van de tool in die slicers is geopend, en liet de zin daarom veranderen in "one 3MF with every part for your slicer". A (8 dec) is op dit punt achterhaald. Ik vond ook nu geen test. Belooft meer dan getest. | feit (tekst wijkt af van live tool), vermoeden (dat het in die slicers opent) | hoog | de 3MF van de tool openen in Bambu Studio, PrusaSlicer en OrcaSlicer en dat vastleggen |
| A7 | Plek 1 overig: browser, geen upload, geen account, geen watermerk, printer of bedmaat, langste zijde, 2 mm marge, pengaten beide kanten, pennen als eigen STL, 0.20 mm, nummers en README: A. Geen eigen snijlijnen, 3 mm-pen en lijmen, "print a pin and two small parts first", $19 eenmalig met drie extra's, proberen voor je koopt: I. Klopt. | feit | hoog | |
| A8 | Plek 3 overig: A1-pagina 256x256x256 (splitpro-5), Cut tool sneller bij één of twee sneden en de gids split-stl-in-slicer (verkeer plek 5, gids live 8 dec 03:57), kleuren en instellingen niet bewaard (plek 5), 3MF uit Bambu Studio erin (A). Klopt. De A1-pagina is nog niet live (geen regel in geplaatst.md); de voorwaarde "pas na merge en curl 200, anders vervangzin" staat er goed bij. | feit | hoog | curl 200 op /tools/split/bambu-lab-a1/ na merge |
| A9 | (d) utm: plek 1 één link met `utm_source=producthunt`; plek 2 twee links, beide `reddit-cosplayprops`; plek 3 drie links, alle `reddit-bambulab`. Elke plek een eigen bron, geen overlap met eerdere bronnen (reddit-3dprinting, reddit-meshy, itch-split-*). Gumroad krijgt de bron via utm-door.js (live 9 dec 00:16). | feit | hoog | |
| A10 | (h) Beelden: `alternativeto-knipper.png` GESLAAGD (Gemini gemiddeld 1,5, uitslag 8 dec 01:45). `split-pro-omslag-1280x720.png` GESLAAGD (gemiddeld 2,0, 8 dec 23:04); de thumbnail 600x600 is NIET geslaagd en wordt terecht niet gebruikt. Plek 2 zonder beeld: goed. Maar Product Hunt vraagt voor een lancering een thumbnail (het vierkantje in de dagelijst, het eerste wat een bezoeker ziet). De plaatsrij zegt alleen "Logo is niet blind getest" en noemt geen thumbnail met GESLAAGDE test. Zonder dat kan de hoofdchat plek 1 niet plaatsen volgens de regel. | feit | hoog | blinde test van een vierkante thumbnail tegen PartFit 3D en andere splitters op Product Hunt |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens; account- en sleutelvragen verwijzen naar Thijs. Alleen de voornaam Thijs in de maker comment, die al openbaar op itch en de site staat. | feit | hoog | 2 |
| B2 | Cijfers in de plaatsrij gemerkt: PartFit 7 upvotes en #36 als DERDEN met link, makeraccount persoonlijk als GOK, topics als GOK. | feit | hoog | 5 |
| B3 | Geen AI in titels; AI-vraag op Product Hunt: eerlijk ja. | feit | hoog | 5 |
| B4 | Nergens beweerd dat wij printten of dat iets klikt of past (behalve "every part fits your bed", wat de tool meet). Geen "not print tested". Maar het klaarantwoord bij plek 2 "not from a print we can show you" suggereert dat er wel een print is die we niet laten zien. Dat is niet eerlijk. | feit | hoog | 5 |
| B5 | (e) Toon: alle drie zeggen openlijk dat wij het maken ("Full disclosure", "Disclosure up front", "(Blender, we make the add-on)" in de titel), geven eerst iets nuttigs (handmatige naafjesmethode, Cut tool-gids), noemen grenzen, eindigen met een echte vraag. Nergens om upvotes gevraagd; Product Hunt-regel daarover staat erbij. Eén bericht per plek; r/BambuLab en r/3Dprinting hooguit één per week. Geen spam. | feit | hoog | 4 |
| B6 | Plaatsen, account en zijbalkregels liggen bij de hoofdchat; de verkeerkapitein plaatst niets. Regels van de subs zijn niet gelezen en dat staat er eerlijk bij als check. | feit | hoog | 4, 7 |
| B7 | "Webpagina's lees je met `curl` in Bash, nooit met WebFetch." staat letterlijk in de plaatsrij. | feit | hoog | 3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Plek 2 is de sterkste: het leert eerst een truc die je met de hand kunt doen, en pas daarna het product. Dat past bij een propsgroep. | niets nodig | |
| C2 | Plek 2 zonder beeld: in r/cosplayprops scoren posts met een beeld veel beter (GOK). `toetsen_naven.py` schrijft `naven_3mm.png` en `naven_2mm.png` (snijvlak met naafjes). | zo'n beeld blind laten testen en dan meegeven | midden |
| C3 | Plek 3 en r/3Dprinting (verkeer plek 5) lijken bijna woord voor woord op elkaar. Wie in beide subs zit ziet twee keer hetzelfde. | de afspraak "één per week" houden, of plek 3 meer op A1 en Bambu Studio richten | klein |
| C4 | Plek 1: de jury van de blinde test van de Split Pro-omslag zei "Use a recognizable, complex 3D model instead of simple abstract geometric shapes". Op Product Hunt telt het eerste beeld zwaar. | voor de galerij liever het itch-beeld met het zwaard in 5 delen (`itch-2-parts.png`, onderdeel van itch r2) als het een geslaagde test heeft | klein |
| C5 | Plek 2 titel is lang (ruim 130 tekens). | korter kan, bijv. "Thin helmet shell too big for your bed? Pins without touching the outside (we make a Blender add-on for it)" | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Plek 1: 7. Plek 2: 8. Plek 3: 8. | Plek 1 vergeleken met de PartFit 3D-lancering (https://www.producthunt.com/products/partfit-3d, niet te openen vanuit deze cloud): tekst is sterk, maar zonder geteste thumbnail is de lancering niet af. Plek 2 en 3: eerlijke makerposts met grenzen en een vraag, het niveau van goede tool-posts op Reddit. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Plek 1: 8. Plek 2: 8. Plek 3: 8. | Duidelijk probleem, duidelijke oplossing, gratis eerst. |
| Zou Thijs er trots op zijn? | Plek 1: 7. Plek 2: 8. Plek 3: 8. | Ja, als de 3MF-belofte en het print-antwoord kloppen; plek 1 pas met een getest beeld. |

## Moet (blokkeert akkoord)
1. **Plek 1, maker comment.** Oud: "You get a zip with every part plus one 3MF for Bambu Studio, PrusaSlicer or OrcaSlicer." Mis: belooft meer dan getest (live tool zegt "One 3MF for your slicer"; zie itch-keuring 9 dec A7). Wordt: "You get a zip with every part, or one 3MF with every part for your slicer."
2. **Plek 1, beeld.** Oud: "Logo is niet blind getest." (en geen thumbnail genoemd). Mis: Product Hunt vraagt een thumbnail, het eerste beeld in de lijst; zonder GESLAAGDE blinde test mag het niet (CLAUDE.md, skill keuren). Wordt: een vierkante thumbnail met GESLAAGDE blinde test noemen, of plek 1 op "wacht op thumbnail" zetten.
3. **Plek 2, antwoord bij "did you print this?".** Oud: "the 2 and 3 mm numbers come from automated tests in Blender, not from a print we can show you." Mis: suggereert dat er een print is die we niet laten zien (regel 5, eerlijk). Wordt bijvoorbeeld: "the 2 and 3 mm numbers come from automated tests in Blender on a test helmet, so there's no print photo from us."
4. **Plek 3, plaktekst.** Oud: "You download a zip with every part plus one 3MF for Bambu Studio." Mis: zelfde als moet 1, niet getest dat de 3MF van de tool in Bambu Studio opent. Wordt: "You download a zip with every part, or one 3MF with every part for your slicer."

## Kan (mag later)
1. Plek 2: "so a thin wall gets no pins there" preciezer maken: "so a wall too thin for a 3 mm pin gets no pins there" (zelfde woorden als de bron).
2. Plek 2: beeld van een snijvlak met naafjes (`naven_3mm.png` uit de e2e-test) blind testen en meegeven (C2).
3. Plek 2: kortere titel (C5).
4. Plek 1: liever een herkenbaar model in de galerij dan de abstracte vuurtoren (C4).
5. Plek 3: minder overlap met de r/3Dprinting-tekst (C3).

## Nakeuring
Wat ik nakeurde: dezelfde plaatsrij na verwerking door kapitein Verkeer, alleen de moet-punten en kan-punt 1.

| Moet | Nu in de plaatsrij | Klopt |
|---|---|---|
| 1 | Plek 1 (r. 37): "You get a zip with every part, or one 3MF with every part for your slicer." | ja, gelijk aan de live tool en de itch-keuring |
| 2 | Plek 1 (r. 47): "Product Hunt vraagt een vierkante thumbnail: er is er geen met GESLAAGDE blinde test. Plek 1 wacht daarop." | ja |
| 3 | Plek 2 (r. 86): "...automated tests in Blender on a test helmet, so there's no print photo from us." | ja, eerlijk, geen printbewering, geen "not print tested" |
| 4 | Plek 3 (r. 113): "You download a zip with every part, or one 3MF with every part for your slicer." | ja |
| Kan 1 | Plek 2 (r. 78): "so a wall too thin for a 3 mm pin gets no pins there" | ja, zelfde woorden als de bron |

Kleine opmerking (geen moet): de interne herkomstregel van plek 1 (r. 48) zegt nog "zip plus 3MF voor drie slicers: A". Dat is geen plaktekst, maar kan bij gelegenheid gelijk getrokken worden.

| Plek | Akkoord |
|---|---|
| 1 Product Hunt | ja voor de tekst, plaatsen pas met een vierkante thumbnail met GESLAAGDE blinde test |
| 2 r/cosplayprops | ja |
| 3 r/BambuLab | ja (plaatsen pas na merge split-printerpaginas en curl 200 op /tools/split/bambu-lab-a1/, anders de vervangzin) |
