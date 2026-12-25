# X46 · Nieuwe beelden voor Click Together: zo start je het
Rendert G en D in de cloud (0 euro, openbare repo). **`touchset.py` heeft nog nooit in Blender gedraaid** (mocht niet op de HP). Houding, uitsnede en samenstellen zijn wel nagespeeld: `kladblad.jpg`.

1. Kopieer `x46-touch-set.yml` en `x46-kijk.yml` naar `.github/workflows/`. Zet beide namen in TOEGESTAAN van `organisatie/controle/opdracht.py`:
   `"x46-touch-set.yml",  # beeldset Click Together, alleen lezen, alleen artefacten` en `"x46-kijk.yml",  # beelden naar de tak schermen, map touch-set`
2. Zet deze map en de workflows op main. Daarna pas de opdracht pushen in `organisatie/opdrachten/`:
   `{"workflow": "x46-touch-set.yml", "invoer": {"soort": "proef"}, "van": "hoofdchat", "waarom": "contactbladen Click Together"}`
3. Klaar? `{"workflow": "x46-kijk.yml", "invoer": {"run": "<runnummer>"}, "van": "hoofdchat", "waarom": "beelden bekijken"}`. Beelden: tak `schermen`, map `touch-set/proef/` (acht bladen `blad-*.jpg`).
4. Kies achtergrond en uitsnede, per beeld aan te passen, en start de grote: `"invoer": {"soort": "groot", "keus": "teal,wijd,highfive-dicht"}`. Dan weer stap 3; nu in `touch-set/groot/` met `site/`, `booth/`, `youtube/` en `keuze/` (zonder rondje of tekst).
5. Zelf kijken, blinde test en keuring van hoofdbeeld, Engelse en Japanse tekst.
6. Site, op 7454b65 getoetst: eerst `site/touch/*` kopieren, dan `git apply 1-touch-en.patch` (kan alleen), dan `2-touch-ja.patch` (hele Japanse pagina, vervangt `x36-touch-ja/links.patch`, die niet ook toepassen). Oude `touch/og.jpg`, `panel-before-after.jpg`, `two-characters-touching.jpg` en `help/og.jpg` daarna weghalen, anders blijven ze op hun oude adres staan.
7. BOOTH: `booth-wijziging.md`. Miniatuur in YouTube Studio vervangen.

**D.glb:** lokaal `C:/Users/thijs/dortus-lokaal/pro-schouder/a/d/AvatarSample_D.vrm`, 16.851.352 bytes (16,1 MiB), sha256 `9adf1b44...`. Verspreiden mag volgens het bestand zelf: `redistribution=allow`, `modification=allow`, `corporate_commercial_use=allow`, `credit=unnecessary` (X40; ik ben geen jurist). Staat in `bron/D.glb` (hoofdchat, 25 dec): OpenGameArt weert AI-agents, dus de workflow haalt daar niets op.
**Tijd (GOK):** proef 15 tot 25 minuten, groot 20 tot 50. Grens per render 75 minuten.
**Nog open:** de film UtrFjU8r1aY toont zelf nog de oude figuren; de makersnamen in die beschrijving laten staan tot de film nieuw is. Winkelbeelden op tak `pt/oo8zqi` ook nog oud. /touch/ en /touch/help/ zeggen zelf "built with help from AI"; niet aangeraakt, het besluit van 23 dec gaat daarover.
