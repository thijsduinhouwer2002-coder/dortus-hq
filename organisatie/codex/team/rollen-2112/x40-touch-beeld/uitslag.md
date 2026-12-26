# X40 · Nieuwe beelden voor /touch/ met G en D · vr 25 dec 2026
**Uitslag: handen vasthouden lukt met G en D (4 van 4 pogingen "They touch"). Renderscript, houding en proefbeelden staan hier. Alleen snel in EEVEE bekeken; het Cycles-pad van `beeld.py` is nog niet gedraaid** (slot afgestaan aan X45).

**Licentie, letterlijk uit de bestanden (GEZIEN):** in het JSON-blok voorin elk bestand, `extensions.VRM.meta`, G en D gelijk op de titel na:
`"author": "VRoidプロジェクト", "title": "ヴィクトリア・ルービン" (G) / "千駄ヶ谷渋" (D), "allowedUserName": "Everyone", "violentUssageName": "Allow", "sexualUssageName": "Allow", "commercialUssageName": "Allow", "licenseName": "Other", "otherLicenseUrl" en "otherPermissionUrl": "https://hub.vroid.com/license?allowed_to_use_user=everyone&characterization_allowed_user=everyone&corporate_commercial_use=allow&credit=unnecessary&modification=allow&personal_commercial_use=profit&redistribution=allow&sexual_expression=allow&version=1&violent_expression=allow"`
Er staat dus geen "CC0" in het bestand zelf, wel zakelijk gebruik, bewerken en verspreiden ja, naam noemen niet nodig. CC0 staat op opengameart.org/content/vroid-studio-cc0-models (DERDEN, `besluiten.md` 6 dec, `pro-winkel-1812/keuring.md`). sha256: G `ad5750ce...` (gelijk aan `x31-film/bron/avatar.glb`), D `9adf1b44...` (gelijk aan de .vrm in onze notities).

**1. Waar de oude figuren staan.** Paar 1: man in jas en paars haar. Paar 2: man in zwart pak en roze kattenoren.
- dortus.com: `touch/og.jpg` (1; ook in x36 /ja/touch/), `touch/panel-before-after.jpg` (1; ook in x36), `touch/two-characters-touching.jpg` (1 en 2), `touch/help/og.jpg` (1). Map `avatar/`: geen van deze vier beelden wordt daar gebruikt (gezocht op bestandsnaam).
- Winkel, tak `pt/oo8zqi`, `producten/click-together/winkel/`: 2 tot en met 6 (1). `1-icon-256.png` is schoon.
- Video https://youtu.be/UtrFjU8r1aY (3:42) en `commercie/filmpjes/touch-lang/miniatuur.jpg` (1). Beschrijving in `video.md` noemt twee makers. De film zelf niet bekeken.

**2. Click Together 0.1.4 echt gedraaid** (zip van de site, Blender 5.3.0, HP met i7-13620H; alles in `metingen.jsonl`, beeld in `proef-houdingen.jpg`)
| Houding | Eerste, variatie | Melding | Diepste overlap volgens add-on |
|---|---|---|---|
| Handen vasthouden | G, 0 / G, 1 / D, 0 / D, 2 | raakt, 44 / 35 / 67 / 65 s | 1,3 / 1,2 / 1,7 / 1,6% van de lengte |
| Handdruk | G, 0 | raakt, 58 s | 1,2% |
| High five | G, 0 | raakt, 66 s | 1,3% |
| Vuist vangen | G, 0 | raakt, 63 s | 0,8% |
| Knuffel | G, 0 | raakt, **300 s** | 1,8% (1.819 snijdende vlakparen, kleding en armen) |
| Arm op schouder | D, 0 | **mislukt**, "still overlap", 145 s | 5,2% |
- 1% is ongeveer 16 mm op een figuur van 1,6 m; de add-on keurt tot 2% goed. "Raakt" is dus niet "nergens doorheen": bij handen vasthouden steken kleine randjes van vingers door elkaar, alleen dichtbij te zien.
- **Tijd klopt niet met de pagina:** /touch/ zegt 10 tot 20 s (patch X37: 10 tot 30 s). Hier 35 tot 67 s, knuffel 5 minuten. Voorstel: "about a minute per pose, hugs take longer" of de tijd weglaten.

**3. Beelden maken in de cloud** (Blender 5.3.0, geen scherm nodig; per houding maar één of twee variaties geprobeerd)
`blender -b --factory-startup --python-exit-code 1 --python beeld.py -- held,vierkant,heel,raken,zweven G.glb D.glb hand-in-hand.json uit 1 256` geeft 1280x720, 1200x1200, 1200x630 en twee van 800x800. Map `uit` eerst maken. Achtste argument (bv. `scene.blend`) bewaart de scène. Daarna `python3 samen.py uit/zweven.jpg uit/raken.jpg <lettertype.ttf> uit/voor-en-na.jpg`.
G staat in de repo; D: de .vrm uit `avatarsample_d_0.zip` (OpenGameArt) hernoemen naar D.glb. Draai eerst met `0.5 32` om Cycles te keuren.
- Zelf toegevoegd voor het beeld: glimlach (gezichtsstand "Fun"), licht en achtergrond. "Zweven" is nagemaakt: tweede figuur 7,5 cm opzij, geen uitkomst van de add-on. Zet er dus niet "without Click Together" bij.
- Nog zwak: de glimlach is klein en de handen vallen wat weg tegen het roze. Probeer `DOEK=.10,.20,.24` (blauwgroen; deze knop is nieuw en niet gedraaid). De blinde test en keuring moeten nog.
- Niet gemaakt: voor-en-na met het paneel, en nieuwe opnames voor de video. Scènes per houding (.blend): lokaal in `dortus-lokaal/x40-touch/`.
