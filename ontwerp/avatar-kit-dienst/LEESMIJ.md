# Productbeeld proef A "No Blender? Your VRoid avatar as a poseable print kit" (#944, Beeldmaker, za 5 dec 2026)

Voor het Gumroad-product van proef A (`commercie/kansen/avatar-kit-dienst.md`).

| Bestand | Wat |
|---|---|
| `beelden/kit-1280x720.jpg` | hoofdbeeld Gumroad |
| `beelden/kit-600x600.jpg` | vierkant Gumroad (thumbnail) |
| `beelden/kit.json` | wat de add-on meldde: 10 delen, 9 gewrichten (ellebogen, knieën, heupen, schouders, nek), niets overgeslagen (GEZIEN) |

Kop "No Blender? We make your print kit." met: Send us your VRoid avatar. You get every part as an STL file, with joints built in. Pillen: Ball joints and hinges, Fit test strip included, Files within 5 days (alle drie uit de gekeurde winkeltekst van #931).

## Hoe gemaakt (alles echt)
- Avatar: AvatarSample_D van VRoid, CC0, https://opengameart.org/sites/default/files/avatarsample_d_0.zip. Geen AI-beeld.
- Kit: het leverscript van Bram zelf (`producten/blender-gewrichten/levering/maak_kit.py`, Pro uit main via `e2e/maak_zip.sh betaald`), 30 cm, lokaal met Blender 5.3.0 (pip bpy): KLAAR, 10 delen, 9 gewrichten, 20 fit-test-delen, 239 s (GEZIEN in het log). Daarna alleen de Exploded view van de add-on aangezet en het .blend bewaard.
- Render: `bron/kit_render.py` (kopie van `pro-avatar-hoofdbeeld/bron/avatar_render.py` met textuurkleur sRGB naar lineair en een doorzichtige achtergrond), Cycles 128 samples, `AV_HOEK=205 AV_KEER=1.0 AV_SCHARNIER='{}' AV_KOGEL='{"Neck": [8, [1, 0, 0]]}'`. De kit krijgt per punt de kleur van de avatar (alleen verf, de vorm is die van Pro); vlakken die de add-on bij een gewricht maakte zijn goud. Na de keuring van Daan (#949) is het gezicht schoon: de kleur wordt genomen op de echte plek van elk deel (niet de uit elkaar geschoven plek, daardoor kreeg de kop eerst de kleur van het haar erboven), en het gezicht gaat in lagen zoals VRoid het tekent (huid, oogwit, iris, glans, lijnen, wimpers, wenkbrauw), elk met de doorzichtigheid van zijn eigen textuur. Alleen verf, de vorm en de kit zijn dezelfde (10 delen, 9 gewrichten, GEZIEN).
- Opmaak: `python3 bron/kit_opmaak.py <avatar.png> beelden/kit.json <fontmap> beelden` (Bricolage Grotesque en Inter, OFL). Op het beeld: "Rendered in Blender, not a photo of a print."

Blinde test: `organisatie/blindtest/sets/avatar-kit-dienst.json` tegen Ghost Cabbit (Gumroad) en twee aanbieders op Coconala.
