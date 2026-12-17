# Keuring pasproef-uitleg (nakeuring), 17 dec 2026, onafhankelijke keurder (Claude, halfuur-ronde)
Wat ik keurde: `organisatie/codex/droombeelden/pasproef/fit-readme.txt` zoals op origin/main (commit 68b2a6d750), plus de link https://dortus.com/click-joints/click-joints-free.zip. strip.py zet deze tekst als README.txt in de nieuwe proef-ZIP, in plaats van de README van de kit.
Akkoord: nee

## Deel A: doet het wat beloofd is?
(getoetst tegen de vijf punten van de eerste lezer en tegen de bestanden zelf)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Punt 1 verwerkt: A staat als "(ball)", B als "(socket)". Klopt met de geometrie: GEZIEN fit_ball_0_20_A heeft een bol van r 5,985 mm met alle 3516 vlaknormalen naar buiten (kogel), fit_ball_0_20_B een bol van r 6,19 mm met alle 3020 normalen naar binnen (holte). Zelfde beeld bij 0_15 en de opening-paren. | Feit (eigen script, STL uit D.zip) | hoog | |
| A2 | Punt 2 verwerkt: te strak naar 0_25 (meer speling), te los naar 0_15 (minder). Richting klopt: GEZIEN holte r 6,142 / 6,19 / 6,243 mm bij 0_15 / 0_20 / 0_25 tegen kogel r ±5,99, dus speling ±0,15 / 0,20 / 0,25 mm. | Feit | hoog | |
| A3 | Punt 3 verwerkt: "They all use 0.20 mm clearance". GEZIEN holte r 6,187 / 6,186 mm bij opening 0_96 en 1_00, meting.txt geeft 0,2 voor alle drie. Opening GEZIEN 95,88 / 97,87 / 99,84% (meting.txt), dus "96% to 98% to 100%" klopt afgerond. | Feit | hoog | |
| A4 | Punt 4 verwerkt: "Here 0_20 means 0.20 mm clearance". | Feit | hoog | |
| A5 | Punt 5 verwerkt: directe link. GEZIEN HTTP 200, 74644 bytes, SHA256 a40d4067...0091, gelijk aan de eerder gedownloade free.zip. blender_manifest.toml: version = "0.1.14". | Feit (curl, 17 dec ±17:15 NL) | hoog | |
| A6 | Paneel in 0.1.14: GEZIEN eigenschappen.py `speling_mm` met naam "Clearance (mm)" (standaard 0,2) en `opening` met naam "Opening", beschrijving "0.98 = 98%", bereik 0,90 tot 1,0; paneel.py r132 tot 134 toont Opening alleen bij soort KOGEL ("Ball"). "Enter 0.98 for a 98% opening" klopt. | Feit (code gelezen) | hoog | Niet zelf in Blender geklikt; strip.md meldt rekenproef in Blender 4.3.2 |
| A7 | Alle genoemde bestanden bestaan in D.zip: fit_ball 0_15 / 0_20 / 0_25 A en B, fit_ball_opening 0_96 / 0_98 / 1_00 A en B, fit_hinge 0_10 tot 0_30 A en B (26 STL plus README). | Feit | hoog | |
| A8 | "Click Joints Pro can place joints from your character's rig": er is bewijs. Pro-bron betaald/rig.py heeft operator `click_joints.figuur_uit_rig`, label "Figure from rig" (r1019 tot 1020), leest Rigify, Mixamo, MMD en gewone botnamen; keuring 2026-12-13-pro-1227 bevestigt "a character on a rig". | Feit | hoog | |
| A9 | GAT: de oude README zei "The figure uses 0.20 mm and 98%". Die zin is weg, en deze tekst vervangt de README in de proef-ZIP. Een maker leest nu niet waarom hij met 0_20 begint, en niet wat hij doet als 0_20 goed past (dan past de figuur zo, print hem). Dat is het doel van de hele proef. | Feit (strip.py r35, tekst vergeleken) | hoog | Een zin als "The Avatar D figure uses 0.20 mm and 98%. If this pair fits, print the figure as it is." |
| A10 | "Hard to insert? Compare fit_ball_opening pairs" geeft geen richting (1_00 gaat er makkelijker in, 0_96 houdt strakker). Wel half gedekt door "A wider opening can reduce retention". | Feit | midden | |
| A11 | Te strak of te los na 0_20 leidt naar Blender of Free. Eerlijk ("the downloaded Avatar D files" zijn vast), maar voor een maker zonder Blender is dat een doodlopend pad. | Vermoeden over de lezer | midden | Leesproef met iemand zonder Blender |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen belofte dat het klikt of dat wij printten: "Stop if it takes too much force", "Check whether the joint turns and holds". Netjes. | Feit | hoog | 5 |
| B2 | Geen AI-claim, geen persoonsgegevens (alleen dortus.com en de openbare release). | Feit | hoog | 2, 5 |
| B3 | De Free-link heeft geen utm_source, terwijl elke link naar buiten er een hoort te krijgen. Kanttekening: dortus.com meet met Umami (GEZIEN in de HTML), en een directe ZIP draait geen script, dus GOK een utm op de ZIP meet niets. | Feit (link), GOK (meetbaarheid) | midden | Meten |
| B4 | Cijfers in klanttekst (98%, 0,20 mm) zijn GEZIEN in de bestanden; geen label nodig in de klanttekst zelf. | Feit | hoog | 5 |
| B5 | De oude kit-README zegt "Click Joints Pro lets you set both yourself"; deze tekst zegt dat Free 0.1.14 het kan. Het nieuwe is juist (A6), maar de twee teksten spreken elkaar tegen voor wie beide ZIP's heeft. | Feit | midden | eerlijk |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Eerste stap is duidelijk: map fit_test openen, twee bestanden printen, recht indrukken. | | |
| C2 | Na de proef mist "en nu?": figuur printen als het past. | Eén zin (zie A9) | klein |
| C3 | De feedbacklink uit de oude README is weg; die gaf ons printfoto's en meldingen. | Feedbacklink met utm terugzetten | klein |
| C4 | Opening-regel zonder richting. | "1_00 pushes in easiest, 0_96 holds tightest" | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kort, feitelijk, één ding tegelijk. Geen concurrentievoorbeeld van een pasproef-uitleg naast elkaar gelegd (niet gezocht deze ronde); oordeel is daarom eigen lezing. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Het doel van de proef (weten of de figuur past) staat er niet meer in (A9). |
| Zou Thijs er trots op zijn? | 8 | Eerlijk en zonder loze beloftes. |

## Moet (blokkeert akkoord)
1. Zet terug dat de Avatar D figuur 0,20 mm en 98% gebruikt, en wat de maker doet als 0_20 goed past (figuur zo printen). (A9, C2)

## Kan (mag later)
1. Richting bij de opening-paren: 1_00 gaat er het makkelijkst in, 0_96 houdt het strakst. (A10)
2. Feedbacklink met utm uit de oude README terug. (C3)
3. utm op de Free-link, of bewust zonder laten omdat een ZIP niet meetbaar is; zet dat besluit dan in strip.md. (B3)
4. Oude kit-README ("Pro lets you set both") gelijktrekken met Free 0.1.14. (B5)
5. Sleeplink op de productpagina noemt nog 0.1.11 (GEZIEN 1 keer 0.1.11 en 3 keer 0.1.14 in de HTML). (strip.md meldt dit al)
