# Kopersreis van gratis Click Joints naar Pro, in Blender en daarna (Iris, #626), ma 30 nov 2026 ±10:45 NL

Rol: nieuwe gebruiker. Schone Blender 5.3.0 (eigen lege gebruikersmap, `--factory-startup`), de zip die Get Extensions nu geeft, een pop van 40 mm met arm, één kogelgewricht, export. Schermfoto's van het echte scherm (Xvfb, 1920x1080) in `kopersreis-in-blender/`, script `kopersreis-in-blender/reis.py`. Sites met curl en Playwright, nooit WebFetch.

## Wat de nieuwe gebruiker krijgt

- **Versie 0.1.1, niet 0.1.3.** Extensions geeft nog 0.1.1 (API en pagina, GEZIEN); de zip is byte voor byte `uitgave/click_joints-0.1.1.zip` (sha256 `d1643ba5...`, GEZIEN). 0.1.3 wacht op plakken (KAART).
- Installeren en aanzetten: lukt, add-on staat aan als `bl_ext.user_default.click_joints` (GEZIEN).
- Paneel: tabblad "Click Joints" als vierde verticale tab in de zijbalk (N), na Item, Tool, View, Animation (GEZIEN, `3-blender-heel-na-export.jpg`). Place joint gaf Good fit, Bends ±20°, Wall 1,54 mm; Export STL gaf 2 STL-bestanden (GEZIEN, `2-paneel-na-export.jpg`).

## Elke plek waar Pro genoemd wordt

| Plek | Pro genoemd? | Bron |
|---|---|---|
| Paneel in Blender (alle staten) | **0 keer** | GEZIEN, schermfoto's en grep op de zip 0.1.1 en 0.1.3 (extensions-zip): geen "Pro", "Gumroad", "Superhive" |
| Kaart in Preferences, Get Extensions | 0 keer; wel "Website: dortus.com" | GEZIEN, `1-voorkeuren-kaart.jpg` |
| dortus.com/click-joints/ (via die link) | ja, blok `#pro` op 5.705 van 9.260 px | GEZIEN, Playwright 1366x768 |
| Extensions-pagina (beschrijving) | ja, blok met Superhive en Gumroad (utm) | GEZIEN, curl; mag niet volgens regel 6.2, al issue #584 |

0 keer in Blender is goed en moet zo blijven: regels 6.1 en 6.3 verbieden koopteksten en links naar commerciële versies in de Blender-UI (DERDEN: https://extensions.blender.org/terms-of-service/). De weg naar Pro loopt dus alleen buiten Blender.

## Tikken tot de kassa

Vanaf het paneel, voor wie Pro zoekt: 1 Edit, 2 Preferences, 3 Get Extensions (of Add-ons), typen "click", 4 kaart uitklappen, 5 "dortus.com" (browser), 6 scrollen 7,4 schermen naar Pro of zelf `#pro` kennen (niet in het menu), 7 "Get Click Joints Pro on Gumroad", 8 optie kiezen, 9 "I want this!". **9 handelingen plus typen** (GEZIEN stap 1 tot 5 in Blender en 6 tot 7 op de site; 8 en 9 GEZIEN in #610). Niets in Blender vertelt dat er een Pro is; wie het niet al weet, vindt de weg niet (GOK, maar elke stap hierboven is gezien).

Ter vergelijking vanaf de Extensions-pagina: 3 klikken (#581). Dat blok gaat weg door #584; daarna blijft dortus.com de enige weg.

## Drempels

| # | Wat | Waar | Schermfoto | Issue |
|---|---|---|---|---|
| 1 | Pro staat niet in het menu van dortus.com/click-joints/; eerste scherm is een film zonder tekst, de knop heet "Install" voor iemand die hem al heeft | dortus.com/click-joints/ | `4-dortus-eerste-scherm-1366.jpg`, `5-...-390.jpg` | **#638** (nieuw) |
| 2 | Blok Pro pas na 7,4 schermen (1366) en 5,9 schermen (390); Gumroad-knop na 9,9 en 8,1 schermen | idem | idem | **#638** |
| 3 | Gumroad-knop zonder `option=` (2 tikken extra) en zonder utm | idem | | **#638** |
| 4 | Website-link in het manifest zonder utm: de Meter ziet de weg uit Blender niet | Preferences, kaart | `1-voorkeuren-kaart.jpg` | **#639** (nieuw) |
| 5 | Pro-blok op Extensions tegen regel 6.2 | extensions.blender.org | (#581) | #584 (open) |
| 6 | Tagline zonder articulated/poseable | Get Extensions zoekvak | (#581) | #585 (open) |
| 7 | Superhive: nog Lite $3 (sale $1,95) in plaats van gratis $0, Pro $7,80 | Superhive | GEZIEN curl | #417 (wacht op plakken) |
| 8 | Gumroad op de telefoon: Subscribe-blok, oude omslag | Gumroad | (#610) | #616 (open) |

Los: de Gumroad-kassa met `/CYBER25` geeft $14,25 en noemt de sale tot di 1 dec 23:59 CET (GEZIEN); de tekst op dortus.com klopt dus nog tot morgenavond.

## Vergelijking met de lat

ND (114.986 gratis downloads, ±1% betaalt, GOK in de lat) en Blendkit hebben geen koopknop in de add-on; de gratis versie verwijst naar hun site, en daar staat het betaalde meteen in beeld met een utm per plek (`organisatie/lat/click-joints-pro.md`, broncode nd en blenderkit). Wij hebben de verwijzing (Website-link), maar de site behandelt de bezoeker uit Blender als nieuwe bezoeker en meet hem niet.

## Cijfers (GOK)

Gebruik van de gratis add-on 8 (installeren, tabblad, Good fit, export in één keer). Weg naar Pro vanuit Blender 3: 9 handelingen en geen enkele aanwijzing dat Pro bestaat. Met #638 en #639 kan dat naar 6 handelingen (Pro in het menu, voorkeuze) en wordt het meetbaar.
