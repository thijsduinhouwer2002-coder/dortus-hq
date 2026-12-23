# Testfiguren

`node modellen/haal.mjs` haalt ze op naar `modellen/bestanden`. Ze staan niet in de repo. De lijst met links, controlegetallen en licenties is `modellen.json`.

**De 15 combinaties:** elke `avatar` (3) met elke `outfit` (5). Van een outfit worden alleen de oppervlakken met `kind: "clothes"` aangetrokken.

- Van Sendagaya_Shibu, Sakurada_Fumiriya, Victoria_Rubin en beide HairSample-figuren zegt het bestand zelf CC0. Seed-san heeft de VRM Public License 1.0 en staat aanpassen, verspreiden en commercieel gebruik toe, met naamsvermelding: Seed-san model by VirtualCast, Inc.
- Van fem_vroid en masc_vroid staat commercieel gebruik in het bestand op toegestaan, maar er is geen licentietekst bij. Alleen voor testen, niet in beelden of in het product.
- **Zwakke plek van deze set:** vier van de vijf outfits en alle drie de lijven komen uit VRoid. Die lijken op elkaar. Alleen Seed-san is echt voor een ander lijf gemaakt. Een goede uitslag hier bewijst dus nog niet dat gekochte kleding van BOOTH lukt.
- **Zelf gemaakt:** `node modellen/maak.mjs` maakt de jas, rok en broek in `modellen/eigen`. Ze hebben geen lijf erin en eigen botnamen, en tellen apart mee, buiten de 15.
- MoonGirl.fbx is alleen om het inlezen van FBX te testen.
- **Testpakket:** `python modellen/pakket.py` maakt `testpakket.unitypackage` van de jurk van Victoria_Rubin, de kleding van HairSample_Male (beide CC0) en onze eigen jas. Vraagt bpy, xxhash en pillow.
