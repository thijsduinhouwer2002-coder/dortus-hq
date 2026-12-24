# E45 · Click Bind in januari: waarom betalen? · do 24 dec 2026
**Voor Thijs.** Mensen betalen voor dit soort add-ons omdat het hun tijd scheelt en ze niet zelf gewichten hoeven te schilderen; bijna gelijk zijn aan gratis is dus geen reden om ons te kiezen. Zonder nieuwsvideo verwacht ik in 30 dagen ongeveer 2 verkopen, met een nieuwsvideo ongeveer 25, en de kans op zo'n video is klein (rond 1 op 10). De beste zin is: "Automatic Weights failed? One click, and your character moves." Eén functie maakt het verschil met gratis echt groter: Click Bind probeert drie manieren en houdt de beste, en dat had met de vorige versie op onze 98 figuren 57 bruikbare gegeven in plaats van 45 (achteraf uitgerekend, nog niet gebouwd). Eerst moet versie 0.3 de meting op de 98 halen; lukt dat niet, of verkopen we er in 14 dagen minder dan 5, dan stoppen we.
Register: Click Bind staat er als live, geen nieuw product. GEZIEN = zelf nagerekend of gelezen, DERDEN = van een ander, GOK = schatting. Niets in Blender gedraaid. Superhive weigert curl (403): citaten met * komen uit zoekresultaten van 24 dec, datum van de beoordeling niet te zien. Klachten met paginanummer zijn gelezen op 16 dec (`organisatie/codex/click-bind/klachten.md`).
## 1. Waarom betalen mensen?
| Betaald | Prijs, teller (Addon Radar, 24 dec, DERDEN) | Kopers prijzen | Kopers klagen |
|---|---|---|---|
| [Auto-Rig Pro](https://addonradar.com/addon/auto-rig-pro/) | $50, 73.000+, 5,0 uit 451 | "enormous time saver", "saves hours of frustration" * | wenkbrauw trekt voorhoofd mee ([p3](https://superhivemarket.com/products/auto-rig-pro/ratings?page=3)); oogleden met de hand * |
| [Voxel Heat](https://addonradar.com/addon/voxel-heat-diffuse-skinning/) | $30, 13.300+ in 9 jaar, 5,0 uit 77 | "Much better than Blender's Automatic Weights, huge time-saver!"; kleding en spullen in een keer goed * | lijf door kleding, veel instellingen proberen ([p8](https://superhivemarket.com/products/voxel-heat-diffuse-skinning/ratings?page=8)); uitleg lastig (p5) |
| [Adaptive Auto Skinning](https://addonradar.com/addon/adaptive-auto-skinning/) | $29,75, 1.300+ in 5 maanden, 5,0 uit 26 | "solved an absolute weight painting nightmare for me in seconds" * | bij harnas en kleding onduidelijk wat misgaat ([p3](https://superhivemarket.com/products/adaptive-auto-skinning/ratings?page=3)) |
| [Smooth Weights](https://addonradar.com/addon/smooth-weights/) | $17,99, 500+ in 4 maanden, 5,0 uit 5 | niet gezien | niet gezien |
| [SkinKit](https://addonradar.com/addon/skinkit/), [Weight Layer](https://addonradar.com/addon/weight-layer/) | $19 en $35, elk 10+ | geen beoordelingen | geen |
| [WeightMend](https://addonradar.com/addon/weightmend/), [Weight Pilot](https://addonradar.com/addon/weightpilot/) | $15 en $14,50, geen teller | Weight Pilot 2,0 uit 1 | niet gezien |

- **Wat men koopt is tijd en rust, niet procenten.** Maar dezelfde belofte alleen verkoopt niet: de twee nieuwe die liepen (Adaptive, Smooth Weights) stonden in een nieuwsvideo, de vier onderaan niet (DERDEN).
- **Gratis wordt drukker.** [CageSkin](https://github.com/PieroFra/CageSkin) kwam gisteravond op GitHub (23 dec, 0 sterren, geen uitgave): een klik, voxelkopie, gemaakt voor Meshy, Tripo en Hunyuan. [SkinReady Lite](https://github.com/mendbox/skinready-lite) doet gratis een klik tot 15.000 punten. "Voxelkopie in een klik" is dus geen reden meer om te betalen. Beide niet getest.
## 2. Welke belofte?
| Zin | Waar 0.3 nu staat (20 figuren, GEZIEN) | Meting die hem waar maakt (98 figuren) |
|---|---|---|
| **A, mijn keuze: "Automatic Weights failed? One click, and your character moves."** | Automatic Weights was niet bruikbaar bij 15; 0.3 wel bij 12 daarvan | bruikbaar bij minstens 54 van de 90 waar Automatic Weights faalt (0.2.4: 39), en GRENS.md gehaald |
| B: "Start posing in seconds, not after an evening of weight painting." | midden 7,6 s, langste 44 s; 16 van 20 bruikbaar | midden onder 15 s, 9 van 10 onder 45 s, plus een klokproef: hoeveel bijwerken blijft over? Zonder klokproef niet gebruiken |
| C: "Body, clothes and loose parts, bound to the rig you already have in one click." | geen enkel punt zonder gewicht bij 20 van 20 | los tellen op figuren met kleding of losse delen, minstens 60% bruikbaar. Zwakker: Adaptive en SkinKit zeggen hetzelfde |

Bij elke zin hoort meteen: "It won't save every model: X of our 98 test characters came out as a usable start." Niet beloven: gezichten, "beter dan gratis", "nooit meer schilderen". "Veel figuren achter elkaar" kan 0.3 niet: een rig per klik.
## 3. Welke functie? Probeer drie manieren, houd de beste
**Nagerekend op de 98 ruwe uitslagen (0.2.4, GEZIEN).** Per figuur gekozen op de kleinste rek in de proefhouding, dus zonder het goede antwoord te kennen:
| | Bruikbaar van 98 | Van de 90 die niet uit eigen proeven komen |
|---|---|---|
| Click Bind 0.2.4 | 45 | 37 |
| Beste losse gratis weg (voxelkopie) | 40 | 35 |
| Alle vier gratis wegen proberen en zelf de beste kiezen | 52 | 47 |
| **Click Bind + voxelkopie + losse delen, automatisch gekozen** | **57** | **49** |

Tegen 0.2.4 alleen: 31 beter, 62 gelijk, 5 slechter. Extra rekentijd: midden 3 s. De tweede en derde manier zijn gewone Blender-stappen. **Grenzen:** achteraf bedacht op dezelfde 98; de rek telt ook mee in "bruikbaar"; met 0.3 erin nog niet te rekenen. Bij de 20 geeft 0.3 plus losse delen 17 in plaats van 16, dus de winst kan met 0.3 veel kleiner zijn.
- **Geen keurmerk:** 25 keer leek de rek goed terwijl het figuur niet bruikbaar was. Dus nooit zeggen "we tell you if it's good".
- **Bestaat het gratis?** Niet gevonden op GitHub (11 zoekopdrachten) en het web. Betaald: WeightForge Pro ($45 *) heeft drie manieren, maar jij kiest. Dat niemand dit heeft is niet bewezen.

| Andere functie | Bestaat al? | Agentwerk (GOK; ijkpunt: E2 bouwde en mat de snelle kern in rond 80 minuten) | Oordeel |
|---|---|---|---|
| **Drie manieren, beste houden** | gratis niet gevonden | 1 tot 2 uur, plus de meting in Blender | **eerste keus** |
| Voor en na vergelijken | geen gratis knop gevonden | rond 1 uur | zit half in de eerste keus; los te mager |
| Map vol figuren | Adaptive kan het met een [script](https://jessyleite.dev/posts/autoskin-faq/); gratis knop niet gevonden | rond 1 uur | geen enkele koper gevonden die erom vraagt: niet doen |
| Alleen slechte plekken | Blender gratis per bot (Assign Automatic from Bones, zelfde rekenwijze die faalt); Adaptive per punt en bot | 2 tot 3 uur | wij vinden slechte plekken nog niet betrouwbaar |

**Eerst rekenen, dan pas bouwen:** zodra de 98 met 0.3 binnen zijn, dezelfde som opnieuw (minuten werk, `unie.py` in kladmap zwerm/E45). Bouwen alleen als de keuze minstens 7 figuren meer geeft dan 0.3 alleen, minstens 60 haalt, en dat daarna standhoudt op 20 nieuwe figuren. **Dit is geen tweede kans voor 0.3:** haalt die GRENS.md niet, dan stopt Click Bind.
## 4. Verkopen in 30 dagen
Vergelijking (DERDEN, 9.081 pagina's van E1, zelf geteld): betaald, $10 tot $20, 20 tot 65 dagen oud, maker zonder ander product met 500 of meer verkopen. De teller begint pas bij 10.
| | Zonder nieuwsvideo | Met video |
|---|---|---|
| Zulke add-ons | 453 | 22 |
| Onder 10 verkocht | 399 (88%) | 2 (9%) |
| 50 of meer | 5 (1%) | 13 (59%), midden 70 |
| **Wij, 30 dagen (GOK)** | **1 tot 4, midden 2: ongeveer $30** | **10 tot 40, midden 25: ongeveer $375** |

Bedragen voor winkelkosten. Met video reken ik lager dan 70, want kanalen kiezen ook wat al loopt. Kans op een video: 5% in deze groep, 8% bij rig (E20); met goede tips 10% (GOK). **Samen dus ongeveer 4 verkopen, rond $65.** Een kleine proef, geen weg naar 20.000 euro.
**Stoppen als:** (1) 0.3 haalt de 98 niet: geen tips, niets bouwen; (2) dag 14 minder dan 5 betaald na terugbetalingen: laten staan, geen bouwtijd; (3) dag 30 geen video: geen lijstkanalen meer voor dit product; (4) wel een video en 14 dagen later minder dan 10 verkocht: geen nieuwe functies, want 20 van de 22 haalden dat. Regel 2 en 3 zijn van D72 en schuiven niet.
