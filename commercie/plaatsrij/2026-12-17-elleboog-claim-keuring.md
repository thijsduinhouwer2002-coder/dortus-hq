# Keuring elleboog-claim Click Joints, 17 dec 2026, keurder (aparte Claude)
Wat ik keurde: `commercie/plaatsrij/2026-12-17-elleboog-claim.md`, getoetst aan `organisatie/codex/droombeelden/controle-d/keuring-claude.md`, curl op de live pagina's (17 dec) en grep in dortus-site (commit 0e03d28).
Akkoord: nee (alleen tekstpunten; na de Moet-punten hieronder is het akkoord, geen nieuwe meting nodig)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Alle "Nu"-zinnen in de steekproef staan letterlijk live: Gumroad free-vroid-figure, Gumroad Pro (beide zinnen), Superhive Pro (beide), BOOTH 9318023 (JSON, ひじ、ひざ：ヒンジ（0°〜135°）), /avatar/free-kit/, /ja/avatar/free-kit/, /avatar/, /ja/avatar/, /avatar/vroid-figure/, /click-joints/docs/ (Placed 9 en 7, twee keer "placed with a range of 0 to 135°"), de gidsen | Feit (curl en grep) | hoog | |
| 2 | Grep op dortus-site vindt geen elleboog-135-bereik buiten de kaart. Alle 17 plekken met "0 to 135", "0° to 135" of "〜135" staan op de kaart | Feit | hoog | |
| 3 | "about 130" bij gemeten 129,78 en 129,82° is houdbaar: afgerond 130, en "about" dekt het. Knie 0 tot 135 blijft terecht (134,98°, binnen de speling) | Feit | hoog | |
| 4 | "about 0° to 130°" en "約0°〜130°" zetten "about" voor de 0, niet voor de 130. Een koper leest dat de rust onzeker is; het onzekere getal is 130 | Feit | hoog | |
| 5 | De nieuwe Pro-zin heeft een komma-splitsing ("can touch sooner, on our free VRoid figure...") en "bend to about" leest stroef | Feit | hoog | |
| 6 | "135度のストッパーより先に前腕が上腕に当たります": より先に kan "voorbij" betekenen; 手前で is eenduidig "ervoor" | Vermoeden (taalgevoel) | midden | Japanse moedertaalspreker |
| 7 | De "end stop at 90, 115 or 135"-zinnen, "135° by default", "preset: 135° for elbows and knees", 90°・115°・135° (ja, ko, zh) en de knie-video-alt mogen blijven: ze gaan over de aanslag die je kiest of over de knie, niet over hoe ver een elleboog echt buigt | Feit | hoog | |
| 8 | De hinge-gids zegt "Click Joints measures the real stop on the cut parts". Dat is waar voor de aanslag (114,96° bij 115), maar dezelfde beweegproef mist vlees verderop (de productfout op de kaart). Niet onwaar voor dat voorbeeld, wel randje | Vermoeden | midden | fix van de beweegproef in scharnier.py |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Cijfers met bron en GEZIEN; Mixamo en MakeHuman niet nagemeten en daar alleen de aanslag genoemd: eerlijk | Feit | hoog | regel 5 |
| 2 | Geen gedachtestreepjes in de Nederlandse tekst, geen persoonsgegevens | Feit | hoog | regel 2 en 8 |
| 3 | Jinxxy en ArtStation niet te controleren met curl; terecht naar de hoofdchat (Chrome) | Feit | hoog | regel 3 en 7 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het verkoopt de droom nauwelijks slechter: 130 tegen 135 is voor een koper geen verschil, en eerlijk zijn over waar het vlees raakt wekt vertrouwen | | |
| 2 | Op de Pro-pagina is het VRoid-detail lang voor een opsomming | Kort houden, zie Moet 2 | klein |

## Moet (blokkeert akkoord)
1. Overal "about" voor de 130 in plaats van voor de 0:
   - Gumroad free-vroid-figure en /avatar/free-kit/: `Elbows: hinges that bend 0° to about 130°`
   - BOOTH 9318023 en /ja/avatar/free-kit/: `・ひじ：ヒンジ（0°〜約130°）` (site zonder ・: `ひじ：ヒンジ（0°〜約130°）`)
   - /avatar/: `Knees: hinges that bend 0 to 135°. Elbows: 0 to about 130°, where the forearm meets the upper arm before the 135° stop. The VRoid rig sets no limits, so 135° is the preset stop.`
   - /avatar/vroid-figure/: `Knees: hinges that bend 0 to 135°. Elbows: 0 to about 130°, where the forearm meets the upper arm.`
   - 7 Engelse gidsen: `The knees got hinges that bend 0 to 135° and the elbows hinges that bend 0 to about 130°,`
   - 2 Japanse gidsen: `ひざは0〜135度、ひじは0〜約130度曲がるヒンジ`
   - /click-joints/docs/ VRoid (9): `both knees as hinges that bend 0 to 135° and both elbows as hinges that bend 0 to about 130°,`
2. Gumroad Pro en Superhive Pro, eerste zin: `hinges at the elbows and knees that stop where the rig says (a 135° end stop when the rig sets no limit; a full arm can meet itself sooner: on our free VRoid figure the elbows stop at about 130°)`
3. /ja/avatar/: `ひざ：0〜135度曲がるヒンジ。ひじ：0〜約130度（135度のストッパーの手前で前腕が上腕に当たります）。このリグには曲がる範囲の設定がないので、135度はプリセットのストッパーです。`

## Kan (mag later)
- De README in de gratis kit-ZIP ("Hinge · 0–135°" per gewricht) bij de volgende uitgave gelijk trekken.
- Hinge-gids "measures the real stop on the cut parts" en Pro "Every joint shows how far it bends" herzien zodra de beweegproef vlees buiten de bol meetelt.
- De tweede Pro-zin ("or at an end stop of 90, 115 or 135 degrees") is goed zo.
