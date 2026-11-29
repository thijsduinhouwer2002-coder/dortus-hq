# Kopersreis vanaf Blender Extensions (Iris, #581), 1 dec 2026 ±00:45 NL

Rol: een nieuwe gebruiker met een probleem (een figuur die moet bewegen, of een model te groot voor het bed), die in Blender of op extensions.blender.org zoekt. Alles met curl, nooit WebFetch.

## 1. Gevonden worden

**Site** (zoekpagina, zoals een bezoeker hem ziet): `curl -s "https://extensions.blender.org/search/?q=<term>"` en waar nodig `&page=2`, 1 dec ±00:30 NL. Volgorde zoals de site hem geeft.

| Term | Treffers | Plek Click Joints | Top 3 | |
|---|---|---|---|---|
| joint | 16 | **1** | Click Joints, Better Ragdoll, LinkForge | GEZIEN |
| ball joint | 1 | **1** | Click Joints | GEZIEN |
| 3d print | 32 | **14** | Bake Shape Keys, SnapSplit, Easy-Print | GEZIEN |
| split | 32 | **niet** (ook niet op pagina 2) | SnapSplit, DirectX X format, Import Build Map | GEZIEN |
| articulated | 4 | **4** (laatste) | LinkForge, Smear, Dynamic Skinning | GEZIEN |
| action figure | 2 | **1** | Click Joints, Gp Select | GEZIEN |

**In Blender zelf** (Edit, Preferences, Get Extensions): lijst uit `curl -s https://extensions.blender.org/api/v1/extensions/` (1719 extensies, 1407 add-ons, GEZIEN). Ik nam aan dat het zoekvak filtert op naam en tagline en op naam sorteert (GOK op de werkwijze; de lijst zelf GEZIEN).

| Term | Treffers | Plek | Eerste |
|---|---|---|---|
| joint | 2 | 2 | Better Ragdoll, Click Joints |
| ball joint | 1 | 1 | Click Joints |
| 3d print | 9 | 2 | 3D Print Toolbox, Click Joints, Easy-Print |
| split | 6 | niet | Batch Texture Converter, EasySlice Print, ... SnapSplit |
| articulated | 0 | niet | (niemand) |
| action figure | 0 | niet | (niemand) |

Click Cuts Lite staat nog niet in de lijst (0 treffers, GEZIEN); plakken wacht (#556, `producten/blender-splitser/lite/plakkaart.md`).

**Lezing:** wie "joint" of "ball joint" zoekt, vindt ons meteen. Wie zijn probleem in eigen woorden zoekt ("articulated", "action figure") vindt ons in Blender niet, omdat die woorden alleen in de lange beschrijving staan. Op "split" bestaan we niet; dat is het werk van Lite.

## 2. Onze pagina (https://extensions.blender.org/add-ons/click-joints/, GEZIEN 00:30)

- 467 downloads, versie 0.1.1, tags Mesh en Modeling, 0 beoordelingen zichtbaar als getal.
- Links: Website `dortus.com/click-joints`, Report Issues `github.com/.../click-joints/issues`, Support `thijs@dortus.com`.
- In de beschrijving: een blok **"Click Joints Pro"** met Pro-functies (rig, schouders, ellebogen, heupen, knieën, scharnieren, Fit test strip) en "Get Click Joints Pro on Superhive or Gumroad" (Gumroad-link met `utm_source=blender-extensions`).

## 3. Stappen tot een koopknop

| Vanaf | Stappen | Waar |
|---|---|---|
| Site, zoekuitslag | 1 kaart klikken, 2 scrollen naar het Pro-blok en "Gumroad" klikken, 3 optie Personal $19 staat al gekozen, knop "I want this!" | Gumroad 200, `price_cents` 1900, opties Personal, Studio +$40, Supporter +$5 (GEZIEN). **3 klikken.** |
| Site, via Website | 1 kaart, 2 Website, 3 dortus.com: knop naar `.../click-joints-pro/CYBER25`, 4 koopknop | **4 klikken** (GEZIEN) |
| In Blender | Get Extensions, add-on uitklappen, 1 Website (browser), 2 Pro-knop op dortus.com, 3 koopknop | **3 klikken plus de browser** (GOK: de lange beschrijving staat niet in Blender) |
| Naar Click Cuts | geen weg: dortus.com en dortus.com/click-joints/ noemen Click Cuts 0 keer (GEZIEN); tegel-tak `claude/click-cuts-tegel` in repo dortus nooit samengevoegd, 3 voor en 8 achter op main (GEZIEN) | **geen weg** |

## 4. Drempels en issues

1. **Pro-blok in de beschrijving tegen regel 6.2** (DERDEN: https://extensions.blender.org/terms-of-service/, "Showcasing features from commercial versions will be considered an advertisement and is not allowed"). Het besluit van 22 nov stond alleen één steunzin toe. Risico op ons enige groeiende kanaal; de steunzin met link houdt de weg van 3 klikken. Issue **#584** (Bram).
2. **Tagline mist de woorden van de zoeker** ("articulated", "poseable"): 0 treffers in Blender. Mee in 0.1.3. Issue **#585** (Bram).
3. **Geen weg naar Click Cuts** vanaf Extensions of dortus.com/click-joints/. Issue **#586** (Productbouwer).

Los, voor de hoofdchat: dortus.com/click-joints/ zegt "25% off from November 27 to December 1" en linkt naar `/CYBER25`; na vandaag is dat verouderd (GEZIEN tekst, gevolg GOK).

## Cijfers voor de reis (GOK)

Gevonden worden 7 (goed op het woord "joint", slecht in eigen woorden), weg naar Pro 8 (3 klikken), weg naar Click Cuts 0.
