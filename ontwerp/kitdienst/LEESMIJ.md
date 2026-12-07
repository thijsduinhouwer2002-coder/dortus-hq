# Hoofdbeeld kitdienst "No Blender? We make the kit." (#1022, Beeldmaker, ma 7 dec 2026)

Voor het Gumroad-product kitdienst ($29, https://duinhouwer8.gumroad.com/l/yttrsb). Vervangt het eerste beeld van #944 (`ontwerp/avatar-kit-dienst/`) als de blinde test en Daan ja zeggen.

| Bestand | Wat |
|---|---|
| `beelden/kitdienst-1920x1080.jpg` | hoofdbeeld Gumroad |
| `beelden/kitdienst-1200x1200.jpg` | vierkant Gumroad (thumbnail) |
| `beelden/kit.json` (1920), `beelden/kit-vierkant.json` (1200), `beelden/avatar.json` | wat de add-on meldde en waar elk deel in beeld staat (GEZIEN) |

Op het beeld: kop "No Blender? We make the kit.", regel "Send your .vrm, get printable STL parts and a fit test.", links YOU SEND (de avatar, your .vrm), een pijl, rechts WE SEND: de 10 delen van de kit plat op tafel met hun bestandsnaam, en de 20 kleine Fit test-delen ("print these first"). Pillen alleen uit de live pagina (curl yttrsb, ma 7 dec 11:38): Ball joints and hinges, Parts in millimetres, Files within 5 days. Voetregel (op beide, op het vierkant korter, na keuring #1030): "Example: free VRoid sample avatar (CC0) through our add-on Click Joints Pro. Rendered in Blender, not a photo of a print."

## Hoe gemaakt (alles echt, GEZIEN)
- Avatar: AvatarSample_D, CC0 volgens [opengameart](https://opengameart.org/content/vroid-studio-cc0-models) (`avatarsample_d_0.zip`). Geen AI-beeld.
- Kit: Pro uit main (`bash producten/blender-gewrichten/e2e/maak_zip.sh betaald`), Blender 5.3.0 (pip bpy), `ontwerp/pro-avatar-kit-d/bron/kit_blend.py` (precies `levering/maak_kit.py`, 30 cm): 9 gewrichten (ellebogen en knieën scharnier 0 tot 135, heupen 0 tot 60, nek en schouders kogel ±20), 10 delen, open geen.
- Fit test: de echte STL's uit release `printkit-d-30cm` (`AvatarSample_D_fit_test.zip`, 20 stuks, kogel en scharnier, A en B).
- Render: `bron/kitdienst_render.py`, Cycles 64 samples. Kleur en goud letterlijk uit `ontwerp/avatar-kit-dienst/bron/kit_render.py` (gezicht in lagen na Daan #949). Elk deel is alleen verplaatst en ruggelings neergelegd (voorkant boven), de vorm is die van Pro.
  Vierkant (na keuring #1030, delen groter): de kit met `KD_GAP=8` (minder lucht tussen de delen), 1920 met de gewone `KD_GAP=14`. Fit test heet "fit test strip" zoals de pagina.
  `KD_ALLEEN=kit python3 bron/kitdienst_render.py -- <pro-zip> kit_d.blend <uit> <map met fit-STL's> 64 100` en daarna hetzelfde met `KD_ALLEEN=avatar`.
- Opmaak: `python3 bron/kitdienst_opmaak.py <uit> BricolageGrotesque-Bold.ttf /usr/share/fonts/opentype/inter beelden` (Bricolage Grotesque en Inter, OFL). Render, geen foto van een print.

Blinde test: `organisatie/blindtest/sets/kitdienst-hoofdbeeld.json`, tegen dezelfde drie aanbieders als #944 (Ghost Cabbit op Gumroad, twee op Coconala), met het huidige eerste beeld van yttrsb als derde kandidaat ter vergelijking.
