STATUS: LIVE sinds 31 dec 2026 14:31 tot 14:37 NL op Gumroad, itch, BOOTH en Superhive; BlendKit geüpload 14:40, wacht op hun controle. e2e groen op main f43b6cb7 in 4.2.23, 5.2.3 en 5.3.0 (run 52591712332); Mac en Windows groen voor de rem (run 52591831135). Ja van Thijs op 31 dec 08:19 NL op de kaart "Breng de crashfix voor Pro direct uit of eind januari?": "Nu, zodra alles groen is". Getypt ja 31 dec 14:26 NL. 1.2.33 weg op Gumroad (kopie op de HP), verborgen op itch en BOOTH.

# Plakkaart Click Joints Pro 1.2.34 (geen crash meer op zware modellen, di 29 dec 2026)
De bundel van eind januari is 1.2.35: `2027-01-click-joints-pro-1235-bundel.md`.
Prijzen en andere teksten niet aanraken. Alleen Pro.

Bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw f43b6cb7aaa9109522a9030c638c2047fb075411 1.2.34 click_joints_pro-1.2.34.zip d7ccbfc3b178e7b11460fbe7f3f08697ca6254aaa8b20131b2a0fe40b669fe6e`. Blendkit: zelfde zip met `id = "click_joints_pro"`.

## Tekst
Overal `1.2.33` wordt `1.2.34` in versieregels en bestandsnamen.
- **Gumroad en itch**, boven de regels van 1.2.33, en **Superhive update log** met `1.2.34 (datum van plaatsen): ` ervoor:
```
- Heavy models: fixed a crash. On some dense meshes Blender could run out of memory during Place joint and close, losing unsaved work. Those cuts now need far less memory. If a cut still would not fit in your computer's memory, Pro stops with a message and leaves your model unchanged.
```
- **BOOTH, Blendkit:** versieregel en zip.

## Waar het op rust
Zelfde plekken voor en na, Blender 5.3.0, computer van 15 GB: trein (497.886 vlakken) en robot (175.438 vlakken) lieten 1.2.33 stoppen; 1.2.34 plaatst daar een gewricht met Good fit, piek 1,8 en 1,3 GB. Alle 121 plekken op robot, trein en draak die 1.2.33 zonder crash afmaakte, geven precies hetzelfde resultaat (32 keer een gewricht, 89 keer dezelfde weigering). Keuring: `producten/blender-gewrichten/keuring/1.2.34/` (ja). Cijfers GEZIEN.

## Niet beweren
Dat Blender nooit meer kan vastlopen, of iets over printen.
