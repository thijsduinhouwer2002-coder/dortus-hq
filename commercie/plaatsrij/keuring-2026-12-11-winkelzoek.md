# Keuring winkelzoek Click Joints, vr 11 dec 2026, aparte keurder (Claude)
Wat ik keurde: commercie/plaatsrij/2026-12-11-winkelzoek.md (ongecommit), onderbouwing commercie/vindbaar/meting-2026-12-11.md
Akkoord: ja (na nakeuring 11:06 NL; eerst nee om de tag bjd)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Printables "oud" klopt letterlijk: 1931596 "Click Joints: Free Blender Add-on for Ball Joints in Articulated, Poseable Figures"; 1944474 naam en tags `figure, anime, articulated, hinge, poseable, action, cc0, vrm, vroid` | feit | hoog | GraphQL, curl 11 dec |
| A2 | Superhive Pro "oud" klopt: 12 tags, zelfde set als de kaart (3d-print, 3d-printing, action-figure, articulated, articulated-figure, ball-joint, hinge, joints, mixamo, poseable, vrchat-avatar, vroid) | feit | hoog | curl productpagina |
| A3 | itch gratis "oud" klopt: 10 tags, met `miniatures` | feit | hoog | curl itch-pagina |
| A4 | BOOTH: ♡ klopt (gratis 2, kit 4, Pro 2); Pro heeft 34 tags, gratis 24, kit 11. Geen van de drie heeft al `BJD` of `アクションフィギュア` | feit | hoog | `booth.pm/ja/items/<id>.json` |
| A5 | Tekenaantallen BOOTH wijken af: het JSON-veld `description` geeft gratis 3729 en Pro 13268 tekens, de kaart zegt 1604 en 5915. Waarschijnlijk telt de JSON opmaak of blokken mee; voor de ♡-regel (27 tekens, alleen gratis en kit) maakt het niets uit | vermoeden | midden | lengte tellen in het bewerkscherm van BOOTH |
| A6 | "Ball Joint Generator" voor de gratis add-on klopt: de gratis versie zet een kogelgewricht op de 3D-cursor (tagline manifest: "ball joints, bend range"; paneel.py "Ball centre ... past cursor"). Geen overbelofte | feit | hoog | producten/blender-gewrichten/click_joints/ |
| A7 | De redenering volgt de meting: Printables zoekt op titel en woorden naast elkaar (top "poseable figure" heeft het aaneen), "joint generator" heeft 3 Printables-uitslagen, Superhive "joint generator" gedragen door ARTICULATOR en SPLIT IT !, itch "joint generator" zonder 3D-print-product. Elke keuze heeft een regel in de meting | feit | hoog | meting tabel en "Waarom we waar staan" |
| A8 | Maar: de meting toont aanbod, geen vraag. Op Printables is "joint generator" leeg omdat bijna niemand het zoekt (GOK). De nieuwe naam 1931596 laat "Add-on" vallen, een woord waar Blender-gebruikers wel op zoeken. Winst op een leeg woord kan verlies op een gezocht woord kosten | vermoeden | midden | nameten op "blender addon" en "ball joint" vóór en na |
| A9 | Nieuwe naam 1944474 is voor een koper even leesbaar, niet beter: "Figure" staat er nu twee keer in en "9 Joints" valt weg (nuttige informatie). Wel logisch dat "Poseable Figure" vooraan staat | vermoeden | midden | blik van een koper; nameten plek 29 |
| A10 | Superhive: `hinge` eruit is jammer, want het scharnier met eindstop is ons voordeel volgens de lat. Valt `bjd` weg (B1), dan is er plek om `hinge` te houden | feit | midden | organisatie/lat/click-joints-pro.md, tabel Product |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De tag `bjd` (Superhive) en `BJD` (BOOTH Pro en gratis) botsen met eerdere gekeurde lijn: kaarten vindbaar-artstation en vindbaar-gumroad (10 dec) zeggen "bjd niet: een BJD hangt aan elastiek (v1.3, niet uit)", en de keuringen vindbaar-winkels en vindbaar-jinxxy-artstation (10 dec) schrijven "bjd terecht weggelaten". Een BJD-koper die op deze tag klikt verwacht elastiekkanalen. Daarbij is "BJD" op BOOTH poppenkleding (meting), dus de tag levert daar ook weinig op | feit | hoog | CLAUDE.md regel 5 (niet meer beloven dan getest is; v1.3 pas noemen als het er is) |
| B2 | Geen AI in titels, geen v1.3-functies (behalve B1), geen bewering over prints, geen cijfers in de plaktekst | feit | hoog | regel 5 |
| B3 | Cijfers in kaart en meting staan met GEZIEN, DERDEN (Gumroad-link) of GOK | feit | hoog | regel 5 |
| B4 | Controle (check_bestand.py) op kaart en meting: geen melding; geen gedachtestreepjes, geen persoonsgegevens, geen "not print tested" | feit | hoog | regel 2 en 8 |
| B5 | Plaatsen doet de hoofdchat; de kaart zegt dat. Tags zonder keuring, titels en ♡-regel na keuring: klopt met CLAUDE.md | feit | hoog | Werken, Plaatsen |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | ♡-regel 「役に立ったら♡（スキ）を押してもらえるとうれしいです。」 is natuurlijk, beleefd Japans, gewoon op BOOTH, zonder druk of belofte. Schaadt niets. De knop heet op BOOTH "スキ!"; (スキ!) zou het exacte knoplabel zijn | （スキ!） schrijven | klein |
| C2 | 1931596: "Free Blender Ball Joint Generator" zegt in één blik wat het doet, duidelijker dan "Add-on for Ball Joints". Prima, op A8 na | "Add-on" ergens houden, bijv. "Free Blender Add-on: Ball Joint Generator for ..." | klein |

## Deel C: is het goed genoeg? (alleen de tekst)
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Titels zijn helderder dan de top op Printables ("Male and Female poseable Figure") en gelijk aan ARTICULATOR - Easy figure joint generator op Superhive (https://superhivemarket.com/products/articulator). Kit-titel iets omslachtig (A9) |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | "Free", "Ball Joint Generator", "Poseable Figure", "CC0" zijn de woorden waar ik op klik |
| Zou Thijs er trots op zijn? | 8 | Zakelijk, eerlijk, klein en meetbaar; de ♡-regel is netjes |

## Moet (blokkeert akkoord)
1. `bjd` eruit bij Superhive en `BJD` eruit bij BOOTH Pro en gratis (B1), tot v1.3 met elastiekkanalen uit is. Op Superhive dan `hinge` laten staan in plaats van `bjd` (A10). Nakeuring alleen op dit punt.

## Kan (mag later)
1. 1931596: "Add-on" in de nieuwe naam houden (A8, C2).
2. 1944474: "9 Joints" terug als het past, of "Figure" één keer (A9).
3. ♡-regel met （スキ!） zoals het knoplabel (C1).
4. Tekenaantal BOOTH in het bewerkscherm nakijken vóór Pro ooit langer wordt (A5).
5. Nameten na plaatsen, ook op "blender addon" en "ball joint" (Printables), niet alleen op de nieuwe woorden.

Nakeuring 11:06 NL: akkoord ja. bjd en BJD staan nergens meer als tag (Superhive, BOOTH, MakerWorld), Superhive houdt hinge, 1931596 houdt "Add-on" ("Free Blender Add-on, Ball Joint Generator for ..."), ♡-regel met （スキ!）. check_bestand.py: geen melding.
