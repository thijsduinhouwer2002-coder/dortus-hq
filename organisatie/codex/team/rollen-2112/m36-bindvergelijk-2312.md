# M36 · Vergelijkpagina gewichten in Blender · wo 23 dec 2026
**Stand: concept, nog niet gekeurd, niet geplaatst.** Adres: `https://dortus.com/click-bind/gids/automatic-weights-alternatives/`
**Bestanden:** `m36-bindvergelijk-2312/index.html` en `m36-bindvergelijk-2312/m36-bindvergelijk.patch` (pagina, sitemapregel, `llms.txt`, en links vanaf `/click-bind/`, de Bone Heat-gids en de gidsenlijst). Past op site-HEAD d25dcd6 (`git apply --check` goed).

## Bewijs per cel (alles GEZIEN met gewone curl op 23 dec, op de pagina van de maker)
| Optie | Prijs | Wat het doet, voor wie | Bron |
|---|---|---|---|
| Automatic Weights | gratis, zit in Blender | afstand tot het bot, "you will have to manually alter the weights" als het tegenvalt | [handleiding](https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html); eigen uitslag: live `/click-bind/` |
| Voxelkopie met de hand | gratis | eigen proef op twee kleine modellen, kruimel weghalen bij een | live Bone Heat-gids, stap 6 |
| Robust Weight Transfer | GPL-3.0 op GitHub, $0.00 op Jinxxy | "transfer weights from the body"; "Please credit me when using it commercially!"; v1.2.0 van 15 dec, 2.93 en 5.3.1 | [GitHub](https://github.com/sentfromspacevr/robust-weight-transfer), [Jinxxy](https://jinxxy.com/SentFromSpaceVR/robust-weight-transfer) |
| Voxel Heat Diffuse Skinning | $30, **pagina van 2 april 2022** | "solid statue", rekent op de processor, 2.78 tot 3.3, gewichten van gekozen punten bewaren, vingers en tenen beter met Automatic Weights | [Mesh Online](https://www.mesh-online.net/voxel.html) |
| Adaptive Auto Skinning | $35 eenmalig, 30 dagen geld terug, geen proefversie | een ronde op de videokaart, 4.2 tot 5.3+, Mirror werkt, gezicht alleen bij Auto-Rig Pro en "experimental" | [product](https://jessyleite.dev/posts/autoskin/), [vragen](https://jessyleite.dev/posts/autoskin-faq/), [meting](https://jessyleite.dev/posts/automatic-skinning-benchmark-comparison-1-4-4/) |
| SkinReady | $20; Lite gratis tot 15.000 punten | massieve voxelversie, testhoudingen, controle voor Unity, Unreal, Godot, rig buiten het model is zwakker | [product](https://mendboxstudio.com/addons/skinready), [Lite](https://github.com/mendbox/skinready-lite), [garantie](https://mendboxstudio.com/refunds) |
| Click Bind | $14.99 (Gumroad gaf 14.99) | alleen zinnen die al live staan, met de zwakke punten | live `/click-bind/` |

De kolom "Look at it when" is onze lezing, geen uitslag. Dat staat onder de tabel.

## Eerst weten
- **Superhive geeft 403 op curl.** Winkelprijs, korting en versie van Voxel Heat zijn dus niet gekeken. De pagina zegt dat eerlijk en stuurt naar de winkel. DERDEN: [CGDive](https://addons.cgdive.com/tools/voxel-heat-diffuse-skinning) noemt nieuwere functies (Auto Fusion Skinning, voorinstellingen voor Rigify en Auto-Rig Pro). Die staan niet op de pagina, want ze komen niet van de maker. **Hoofdchat: open de winkelpagina een keer in Chrome en werk prijs en versies bij; dat is eerlijker voor die maker.**
- M15 noemde $29,75 voor Adaptive Auto Skinning (Addon Radar, winkelactie). De maker zelf noemt $35; dat staat er, met "sales not included".
- Prijzen verouderen: elke maand nakijken en de datum aanpassen.

## Netjes en juridisch (eigen lezing, geen advies van een jurist)
- Vergelijkende reclame mag in de EU als ze niet misleidt, controleerbare punten vergelijkt, niemand afkraakt en geen verwarring geeft over merken ([richtlijn 2006/114/EG, artikel 4](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32006L0114); uit het hoofd, niet opnieuw gelezen).
- Daarom: bovenaan staat dat Click Bind van ons is, namen zoals de maker ze schrijft, geen logo's of beelden van anderen, "not affiliated" onderaan, geen winnaar, geen verdienlinks, en een adres voor makers die iets willen laten verbeteren.
- Per optie staat wat wij niet testten. De meting van Adaptive Auto Skinning noemen we zonder cijfers, met de zin dat Click Bind er niet in zit.

## Nagekeken en niet gedaan
- HTML sluit, gegevens geldig, eigen links en ankers bestaan, sitemap geldig met 70 adressen. Alle links naar buiten 200, behalve Superhive (403).
- Eigen meetlink: `utm_source=gids-weights-compare`. Mijn linkcontrole gaf daarop een bezoek aan onze Gumroad-pagina; niet meetellen.
- **Niet met eigen ogen bekeken** (geen Chrome voor agents). Keurder: tabel op 375 px. Geen van de vier andere add-ons gedraaid.
