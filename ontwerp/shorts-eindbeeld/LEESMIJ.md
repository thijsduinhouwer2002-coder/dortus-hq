# Eindbeelden voor Shorts (issue #513, Beeldmaker, 29 nov 2026)

Waarom: Shorts geven 0 kliks naar de winkel (zvXOQ5GpgF4: 979 weergaven, 0 bezoeken op dortus.com/yt, GEZIEN in stand.md 29 nov). Het laatste beeld zegt nu hoe het product heet en waar de link staat.

**Beelden (1080x1920, ronde 1 van hooguit 2):**
- `beelden/eindbeeld-pro-r1-1080x1920.jpg`: BLENDER ADD-ON, CLICK JOINTS PRO, "Posable joints for 3D printing", het held-figuur uit het hoofdbeeld (echte Cycles-render, Blender Human Base Meshes CC0 1.0, gewrichten door de echte knop Figure from rig, bron en licentie in `ontwerp/pro-hoofdbeeld-held/`), knop LINK IN RELATED VIDEO met pijl omlaag.
- `beelden/eindbeeld-cuts-r1-1080x1920.jpg`: BLENDER ADD-ON, CLICK CUTS, "Split big models for 3D printing", het paard in het bouwvolume en de 12 stukken uit de render van het hoofdbeeld (`ontwerp/cuts-hoofdbeeld/`), zelfde knop.
- `-270.jpg`: dezelfde beelden op telefoonmaat om de leesbaarheid te zien.
- `beelden/vergelijking-r1.jpg`: onze twee naast een laat beeld van 3 Cleave-Shorts (hQtmbKngWog 1.556, NE-ifJFzZ3U 1.052, Mtr-2wrUgYw 912 weergaven, GEZIEN RSS 29 nov). Het echte laatste beeld kan vanuit de cloud niet (YouTube geeft "Sign in to confirm"), dus het automatische beeld `hq3.jpg` van YouTube (rond 75% van de video, GOK), staand deel uit de 4:3-balken gesneden. Cleave sluit zo af: naam groot bovenaan, "Save for your next print", LINK IN BIO, één figuur groot (GEZIEN). Wij doen hetzelfde met "link in related video", zoals het issue vraagt.

**Veilige zone:** onderaan ±380 px en rechts ±140 px bedekt YouTube met titel, kanaal en knoppen (GOK uit de gewone Shorts-opmaak); naam en product staan daarboven.

Geen AI-beeld, geen foto van een print. Letters Poppins ExtraBold (OFL 1.1). Opnieuw maken:
```
python3 ontwerp/shorts-eindbeeld/bron/eindbeeld.py pro ontwerp/shorts-eindbeeld/beelden/eindbeeld-pro-r1-1080x1920.jpg
(cuts r1 kwam uit de vorige versie van het script; het script maakt nu r2, zie hieronder)
```
**Ronde 2 (alleen Click Cuts, Daan #514 moet 1):** `beelden/eindbeeld-cuts-r2-1080x1920.jpg`: render 10% kleiner (972 px breed) en naar links, stukken eindigen nu op x 887 (GEZIEN, gemeten op verzadigde pixels), dus buiten de knoppenkolom van YouTube (rechts ±140 px). Render 65 px lager, minder leeg vlak boven de knop. Pijl kort en schuin naar linksonder (waar de link staat), eindigt op y ±1585. Pro blijft r1 (Daan ja 8), pixel voor pixel gelijk opnieuw te maken.
```
python3 ontwerp/shorts-eindbeeld/bron/eindbeeld.py cuts ontwerp/shorts-eindbeeld/beelden/eindbeeld-cuts-r2-1080x1920.jpg
```

Blinde test niet nodig (geen eerste beeld, issue #513); keuring bij Daan.
