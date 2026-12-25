# X46 · Beelden Click Together, ronde 2: zo start je het
Proef 51813765535 is gelukt. Run 51818315982 stopte op mijn eigen controle: de gezichtsstanden heten in Blender target_0, target_1 enzovoort. Hersteld en op de HP gedraaid in Blender 5.3.0, klein: proef2 helemaal (beide houdingen) en groot helemaal (alle zes de houdingen, 15 beelden), daarna samengesteld. Kijkblad: `kladblad.jpg`.

1. Kopieer `x46-touch-set.yml` en `x46-kijk.yml` opnieuw naar `.github/workflows/` (allebei gewijzigd) en zet deze map op main. De namen staan al op de lijst in `opdracht.py`; controleer dat.
2. **Kleine tweede proef** (alleen highfive in drie maten, held en mini; teal; twee belichtingen). Precieze opdracht in `organisatie/opdrachten/`:
   `{"workflow": "x46-touch-set.yml", "invoer": {"soort": "proef2"}, "van": "hoofdchat", "waarom": "tweede proef Click Together, twee belichtingen"}`
3. Kijken: `{"workflow": "x46-kijk.yml", "invoer": {"run": "<runnummer>"}, "van": "hoofdchat", "waarom": "tweede proef bekijken"}`. Tak `schermen`, map `touch-set/proef2/`: vijf bladen (links helder, rechts rustig) en `meting.txt` (boven 1% staat er TE LICHT). Is de render gestopt, dan zet dezelfde opdracht de foutregels en logs in `touch-set/fout/` (`fout-<houding>.txt`).
4. **Groot:** `"invoer": {"soort": "groot"}`. Leeg laten van `keus` = het besluit (teal, helder, high five, held, mini, raken en zweven dicht, de rest wijd). Donkerder licht: `"keus": "rustig"`. Andere uitsnede: `"keus": "rustig,held-wijd"`. Daarna stap 3; map `touch-set/groot/` met `site/`, `booth/`, `youtube/`, `keuze/` en `meting.txt`.
5. Zelf kijken, blinde test, keuring van hoofdbeeld en van de Engelse en Japanse tekst.
6. Site, getoetst op 7454b65: eerst `site/touch/*` kopieren, dan `git apply 1-touch-en.patch` (kan alleen), dan `2-touch-ja.patch` (hele Japanse pagina; vervangt `x36-touch-ja/links.patch`, die niet ook toepassen). Daarna oude `touch/og.jpg`, `panel-before-after.jpg`, `two-characters-touching.jpg` en `help/og.jpg` weghalen, anders blijven ze op hun oude adres staan.
7. BOOTH: `booth-wijziging.md`. Miniatuur in YouTube Studio vervangen.

**Figuren:** D staat in `bron/D.glb`, G in `x31-film/bron/avatar.glb`; verspreiden mag volgens de bestanden zelf (`redistribution=allow`, X40). De workflow haalt niets van buiten behalve Blender en pakketten.
**Tijd (GOK):** proef2 10 tot 15 minuten, groot 20 tot 50.
**Zelf een uitsnede proberen zonder Blender:** `python voorkijk.py G.glb D.glb houdingen <uitmap> .5 highfive-dicht-helder` (ongeveer een minuut per beeld).
**Nog open:** de film UtrFjU8r1aY toont zelf nog de oude figuren; makersnamen in die beschrijving laten staan tot de film nieuw is. Winkelbeelden op tak `pt/oo8zqi` ook nog oud. /touch/ en /touch/help/ zeggen zelf "built with help from AI"; niet aangeraakt, het besluit van 23 dec gaat daarover.
