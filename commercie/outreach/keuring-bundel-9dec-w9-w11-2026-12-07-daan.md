# Keuring bundel wo 9 dec, Deel 4 (W9 tot W11), ma 7 dec 2026, Daan
Wat ik keurde: `commercie/outreach/bundel-2026-12-09.md` Deel 4, commit 7a0ee60 (#1052)
Akkoord: W9 nee, W10 ja, W11 ja

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

Alles hieronder met curl nagekeken, ma 7 dec ±16:00 NL (GEZIEN), tenzij anders gezegd.

## Deel A: klopt wat de mail zegt?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | W9: de producttekst van Inori zegt letterlijk "For bugs/issues related to this model, Email me. For other requests/inquires: Linktree, Twitter/X". Het adres in de mailto is dus alleen voor fouten in het model. Een aanbod daar sturen gaat tegen wat de maker zelf vraagt. | feit | hoog | producttekst rolo-inori |
| A2 | W9: Blender 4.2, VRM en VRChat kloppen ("created in Blender ver 4.2", "VRChat Unity Package, VRM file"). Laatste update 01-08-25, "Published over 1 year ago". | feit | hoog | zelfde pagina |
| A3 | W10: "white and pink robot", gedeeld in stukken voor resin klopt ("white with hot pink details", "split into multiple parts"). Adresregel "feel free to contact me by email" staat op de Alien-pagina en de droid-pagina: zakelijk contact is uitgenodigd. | feit | hoog | pw01-droid, alien--3d-print |
| A4 | W10: Pro-zinnen kloppen met de live Gumroad-pagina (één knop, scharnier dat stopt waar de rig stopt, kogelgewricht schouders, heupen, nek, 3D-cursor, fit test strip). "Gap you set in millimetres": live staat "with the clearance you set", in orde. | feit | hoog | duinhouwer8.gumroad.com/l/click-joints-pro |
| A5 | W10: de mail belooft niets op 100 mm ("I haven't tried it on a figure as small as your droid"). Eerlijk. | feit | hoog | mailtekst |
| A6 | W11: "Robotic Female Character (Cat ears)" bestaat en is van Ed3D.Blend (Sketchfab API, 15 jan 2021). Emoji-beeldjes: ".blend, all exported individually to .stl ready for print" klopt; OpenMoji wordt in de mail niet als eigen ontwerp genoemd. Linktree heeft een mailknop naast "Blender 3D Generalist & CGI Artist": zakelijk contact. | feit | hoog | Sketchfab API, Superhive, linktr.ee/ed3d |
| A7 | W9 en W11 kitzinnen kloppen met dortus.com/avatar/free-kit/ ("30 cm tall, 10 parts, 9 joints", "all 10 parts fit on one bed", "we did not print this figure ourselves"). | feit | hoog | free-kit |
| A8 | Ontdubbeld: grep op roloart, rolo-inori, danilo, kstro, ed3d, edjan in commercie, organisatie, berichten: alleen toevalstreffers in andere woorden. | feit | hoog | grep |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen adressen in de repo, alleen de plek. | feit | hoog | harde regel 2 |
| B2 | Geen AI-woorden, geen "het klikt", geen "wij printten"; overal "not tried on yours". | feit | hoog | harde regel 5 |
| B3 | Elke link heeft een eigen utm_source (mail-roloart, mail-danilocastro, mail-ed3d) en utm_medium=avatar. | feit | hoog | meten |
| B4 | W9 schendt de wens van de maker over het contactkanaal (A1): dat is wat CLAUDE.md "geen spam" bedoelt. | feit | hoog | harde regel 4 |

## Deel C: zou de ontvanger antwoorden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | W10 is echt persoonlijk: zijn droid, zijn resin-stukken, en een eerlijke zin over het formaat. Zwak: hij is ±1 jaar stil op Superhive. | niets nodig | |
| C2 | W11 noemt twee echte werken van hem en legt de stap van beeldje naar beweegbare figuur logisch uit. Zwak: Sketchfab-werk is vooral 2020 tot 2023. | niets nodig | |
| C3 | W9 is goed geschreven, maar gaat via het verkeerde kanaal. | alleen via Linktree of X, en dat is een DM: niet in deze bundel | |

| Vraag | W10 | W11 | Waarom, en waarmee vergeleken |
|---|---|---|---|
| Persoonlijk, niet als sjabloon? | 8 | 8 | elk noemt een eigen werk en een eigen zwak punt; naast de goedgekeurde mails van 8 dec (#1002 tot #1005) gelijkwaardig |
| Zou ik antwoorden? | 8 | 8 | kort, een gratis licentie, geen druk, eerlijk over wat niet getest is |
| Zou Thijs er trots op zijn? | 8 | 8 | eerlijk en specifiek |

## Moet / Kan
- **Moet:** W9 Rolo niet versturen. Het mailadres op Inori is alleen voor fouten in het model; voor andere vragen verwijst Rolo naar Linktree of X.
- **Kan:** hoofdchat kijkt bij W10 en W11 vlak voor versturen in Verzonden op het adres (zoals de bundel al zegt).
