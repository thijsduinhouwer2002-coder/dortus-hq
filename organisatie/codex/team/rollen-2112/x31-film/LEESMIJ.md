# X31 · Film VRM naar STL: klaar om in de cloud te maken · vr 25 dec 2026
**Hoe touch-lang gemaakt is (GEZIEN):** in een Claude-cloudsessie, niet met een workflow. Bewijs: PR 1280 komt van tak `claude/project-thread-r55f50` met "Requested by thijs, project thread"; `opnamehulp/gen.py` schrijft naar `/home/user/dortus-hq` en `/tmp/film`; geen workflow noemt touch-lang. De film (76 MB) kwam niet in de repo. Hoe hij bij Thijs kwam, staat nergens: niet gevonden.
**Daarom een eigen workflow:** `x31-film.yml` (concept, hier). Geen geheimen, geen release, geen push; alleen lezen en artefacten (14 dagen).

## Starten (hoofdchat)
1. Kopieer `dortus-uitgaven/recept-video/avatars/avatar_g.glb` naar `x31-film/bron/avatar.glb`. 14,6 MB (grens GitHub 100 MB, `check.py` heeft geen grens voor .glb). CC0, dus openbaar mag. Bron: AvatarSample_G uit "VRoid Studio CC0 models", opengameart.org/content/vroid-studio-cc0-models. De workflow controleert de sha256 (`ad5750ce...`).
2. Kopieer `x31-film.yml` naar `.github/workflows/`. Zet in `TOEGESTAAN` van `organisatie/controle/opdracht.py`: `"x31-film.yml",  # film VRM naar STL: opname, render en montage, alleen artefacten, geen geld`.
3. Commit die drie dingen plus de map `x31-film/` met paden en push. Daarna in een tweede push `organisatie/opdrachten/2026-12-25-hoofdchat-x31-film-1.json`:
   `{"workflow": "x31-film.yml", "invoer": {}, "van": "hoofdchat", "waarom": "film VRM naar STL"}`
4. Volg met `python3 organisatie/controle/actions.py <dat bestand>`. Download artefact **film** onder aan de runpagina (ingelogd in Chrome; zonder login geeft GitHub geen artefacten).
5. Lees `nakijken.txt` en bekijk `contactblad.png`. Eén deel over: nieuw opdrachtbestand met `"invoer": {"alleen": "A5,R1", "vorige": "<run_id>"}`. Alleen tekst of montage: `"alleen": "montage"`.

## Tijd en kosten
Openbare repo: 0 euro. GOK: 1 tot 2 uur wachten, samen 5 tot 9 uur rekentijd over 17 jobs. Grenzen per job: standen 45, opname 120, render 90, montage 100 minuten. Film: 5:47 (GOK, met nagebootste stemtijden; het script zei 5:35).

## Wat er in zit
`standen.py` (s1 tot s7 plus `getallen.json`, stopt als een stand niet klopt) · `maak_stappen.py` (A1 tot A9) · `opname.py`, `neem_op.sh`, `knip.py` · `renders.py` (R1 tot R4) · `joint_check.py` (B1, telt niet mee in de meter) · `maak_film.py` (tekst en bordjes, getallen uit de run) · `stem.py`, `montage.py`, `miniatuur.py`, `nakijken.py` · `bron/lus.mp4` (bestaande lus; twee grijze beelden eruit, heen en terug).

## Wat mis kan gaan
- Run 51791449428 stopte op een eigen controle (jurk onderkant fout gemeten; de jurk is wel open). Hersteld en op de HP nagespeeld in Blender 5.3.0 zonder scherm: alle standen, alle eis- en noodstappen van A1 tot A9 (0 mis) en de opstelling van R1, R3 en R4. Jurk en haar staan nu allebei op Simple: 31 stukken (30 kruimels), zonder dikte 2.204.
- **De muisklikken zelf zijn nog nooit gedraaid.** Mist de muis een knop, dan doet python die stap en staat er `LET OP` in `nakijken.txt` met `nood-*.png` in artefact `ui-A..`. Die shots zelf bekijken: de klik kan ontbreken. Reken op een tweede run.
- Ontbreekt een deel of klopt een zin niet met de meting, dan heet de film `CONCEPT-niet-plaatsen.mp4` en is de run rood.
- A8 en A9 (rond 600.000 vlakken zonder videokaart) zijn het traagst; bij de tijdgrens blijven alleen de shots die af zijn.
- R1 bepaalt de film: naast een echte figuurfoto leggen. Eerst goedkoop kijken kan met `"proef": true`.
- "Vijf van de zes modellen" en "negen tot geen" komen uit X23 en de gids, niet uit deze run. Hoofdstuktijden in `teksten.md` overnemen uit `vrm-naar-stl-hoofdstukken.txt`.

## Na run 3 (51809406012), hersteld 25 dec 17:20 tot 17:45
Opnieuw draaien (eerst `x31-film.yml` opnieuw naar `.github/workflows/` kopiëren en alles pushen):
`{"workflow": "x31-film.yml", "invoer": {"alleen": "A1,A3,A5,A6,A7,A8,A9,R1,R2,R3", "vorige": "51809406012", "proef": false}, "van": "hoofdchat", "waarom": "film VRM naar STL, gemiste kliks en grote renders"}`
A2 en A4 komen uit run 3. `proef: false` maakt R1, R2 en R3 groot (2560 breed); R4 zit niet meer in de film. Alleen kijken: laat R1,R2,R3 weg, dan blijven de kleine renders van run 3 staan.
- joint-check: de pagina verbiedt losse scripttekst (CSP), daardoor stopte het wachten. Nu met locators; op de HP echt gelukt. Reden van een fout staat voortaan in `nakijken.txt`.
- Kliks: Outliner-regels worden vooraf buiten beeld opgezocht; "Vertices" en "Scale" worden niet meer verward met "Dissolve Vertices" en "Rotation & Scale"; Properties staat in A7 hoger, zodat het Data-pictogram en Voxel Remesh in beeld passen.
- Edit Mode na de remesh: lijnen lichtgrijs en camera dichterbij, met in beeld "Edge lines drawn lighter here".
- De stem is op drie plekken veranderd (import, meten, laatste controle): Engelse en Japanse ondertitels opnieuw maken uit `vrm-naar-stl.srt`.
