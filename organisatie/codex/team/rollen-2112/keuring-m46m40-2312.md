# Keuring M46 en M40, wo 23 dec 2026 (aparte keurder)

| Onderdeel | Uitslag |
|---|---|
| A. dortus.com/click-bind/ (M46) | **GOEDGEKEURD met 5 verbeteringen**, al in `keuring-m46.patch` |
| A. Gumroad Click Bind (M46) | **AANGEPAST**; plak alleen de velden hieronder, niet die uit M46 |
| B. Bone Heat Chinees en Koreaans (M40) | **GOEDGEKEURD met verbeteringen**, al in `keuring-m40.patch`. Niet door een Chinees of Koreaan gelezen |

**Patches:** passen samen, in beide volgordes, op GitHub-HEAD 29c395e. LF, `git apply --check` goed. HTML sluit, JSON-LD, sitemap, interne links en ankers goed; hreflang is op alle vier de versies gelijk (en, ja, ko, zh-Hans, x-default). Bekeken op 375 en 1280 breed: niets steekt uit, geen kapotte beelden. Gebruik deze in plaats van de patches van M46 en M40.

## A. Wat er mis was in M46
1. **Vijf seconden:** nergens in de eerste tekst stond dat Click Bind een Blender-add-on is, alleen klein in het beeld. Staat er nu, met de foutmelding letterlijk erbij en de droom nog steeds eerst.
2. **"with nothing else to download"** was op 23 dec goedgekeurd (M15), maar staat nog niet live en maakt de zin langer. Weg; "It works offline" staat al live.
3. **Gumroad-naam** "your Blender character moves with its rig" belooft het zonder voorwaarde, en de zoekwoorden verdwenen. **Samenvatting** miste de foutmelding.
4. "Full refund." zonder termijn in de kop: nu "within 30 days". De regel eronder is gelijk aan de live winkel (GEZIEN 23 dec).
5. "The fingers bent on their own" leest als "vanzelf": nu "followed their own bones", zoals de live kop op de site.
6. Gumroad blok 3 stuurde de koper vlak bij de prijs weg naar de gratis gids. De link staat nu bij "Before you buy". Op de site mag hij blijven: eigen pagina, eigen meting.
Kleiner: "Keep using them", en meer ruimte boven het prijsblok.

Feiten tegen de live pagina's gelegd: arm en knie op drie VRoid-avatars, 25.152 punten, schoen, prijs $14.99, versie 0.2.3 (de zip op Gumroad is 39.758 bytes, gelijk aan onze 0.2.3). Het beeld in blok 2 toont de foutmelding en "3D render".

## Gumroad, veld voor veld
<!-- gumroad-bind-name-begin -->
Click Bind: pose your character when Automatic Weights fail
<!-- gumroad-bind-name-eind -->
<!-- gumroad-bind-summary-begin -->
Raise an arm, bend a knee and pose your character on the rig you already have. A Blender add-on for when Automatic Weights fail with "Bone Heat Weighting: failed to find solution". Tested on VRoid avatars. Results vary by model. Not usable on your character? Full refund within 30 days.
<!-- gumroad-bind-summary-eind -->

**Blok 1.** Kop, beeld en onderschrift blijven. De twee alinea's tussen kop en beeld worden samen:
<!-- gumroad-bind-blok1-tekst-begin -->
Bend a knee, too, and see your character strike its first pose. Click Bind is a Blender add-on for when Automatic Weights fail. Select the body, clothes and hair along with the rig you already have, then click Bind to rig. It works offline.
<!-- gumroad-bind-blok1-tekst-eind -->

**Blok 2.** Vervangt de kop "Bone Heat Weighting: failed to find solution" en de tekst eronder:
<!-- gumroad-bind-blok2-kop-begin -->
Stuck in a T-pose. Then the arm goes up.
<!-- gumroad-bind-blok2-kop-eind -->
<!-- gumroad-bind-blok2-tekst-begin -->
With Automatic Weights, Blender said "Bone Heat Weighting: failed to find solution for one or more bones" and the arm stayed put. We bound the same character to the same rig with Click Bind. The arms followed the rig and the fingers followed their own bones. The shoe still tore when we bent the leg deeply.

The test: a VRoid sample avatar, its weights removed, in Blender 5.3. Automatic Weights left most of the vertices without weights. Click Bind gave all 25,152 a weight.
<!-- gumroad-bind-blok2-tekst-eind -->
Zet hieronder het beeld "The arm follows the bone." De oude kop "Same character, same rig, two binds." met tekst en beeld gaat weg.

**Blok 3.** Nieuw, boven "Three steps to a character that moves.":
<!-- gumroad-bind-blok3-kop-begin -->
$14.99 once. Not usable on your character? Full refund within 30 days.
<!-- gumroad-bind-blok3-kop-eind -->
<!-- gumroad-bind-blok3-tekst-begin -->
Reply to your Gumroad receipt within 30 days and we refund you in full. No subscription. Prices exclude tax. Sales tax or VAT is added at checkout where it applies.
<!-- gumroad-bind-blok3-tekst-eind -->

**Before you buy**, als eerste vraag erbij (vraag vet; "our free guide" is de link):
<!-- gumroad-bind-gratis-begin -->
**Can I fix the error for free?**
Try that first: [our free guide](https://dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=gumroad-bind-gratis&utm_medium=winkel&utm_campaign=bind) uses only Blender.
<!-- gumroad-bind-gratis-eind -->

**Onderste regel** ("Pictures: ..."): vervangen door de zin "Image credits" uit `keuring-m41m31m33-2312.md`. Die stond bij mijn controle nog niet live. De rest blijft ongewijzigd, ook "Version 0.2.3" zolang die zip erop staat.

## B. Chinees en Koreaans
- **Menunamen en foutmelding** zelf nagezocht in de taalbestanden van Blender 4.2.23 en 5.3.0: kloppen. In het Koreaans heten enkele menu's in 4.2 iets anders; de pagina zegt dat en zet het Engels erbij.
- **Prijs** $14.99, belastingregel en 30 dagen: gelijk aan Gumroad en de Engelse pagina.
- **Bijna een tegenspraak:** beide talen zeiden alleen dat groter maken niet hielp. De Engelse gids zegt dat het bij heel kleine, dichte vlakken wel kan helpen. Die zin staat er nu bij, met link naar stap 5.
- **Zin over hoe wij iets maken:** "testmodellen die we maakten" is nu "de fout nagebootst met twee eenvoudige testmodellen".
- **Taal:** ZH `手动修` is `手动调整`. KO: de kop van stap 1, de kop over schaal en normalen, "굽혔을 때", en de linkzin op `/ko/avatar/` en `/ko/click-joints/` lopen nu natuurlijker.
- Geen tegenspraak met de Japanse pagina; die verkoopt via BOOTH (¥1,500) en houdt zijn eigen stap 3.

## Voor de hoofdchat
1. Eerst beide patches live, dan Gumroad. Daarna met curl de vier gidsen en `/click-bind/` controleren.
2. Het beeld bovenaan de site met het rode foutlabel is ongewijzigd. Het Gumroad-beeld is sterker, maar moet eerst door de blinde test.

## Niet gedaan
Superhive en BOOTH niet bekeken. Bereikbaarheid in China niet getest. Het invoerscherm van Gumroad niet gezien: kapt het de samenvatting af, laat dan de laatste twee zinnen weg.
