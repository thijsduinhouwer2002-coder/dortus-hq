# Regisseur 70: Short knip-webtool "Model too big for your printer?" (#1060)

Staand 1080x1920, 30 bps, stem Max (ElevenLabs, via de hoofdchat). Stand ma 7 dec 2026. Echte schermopname van de live webtool https://dortus.com/tools/split/ in Chromium met gewone browserbalk (Xvfb 1920x1080, paginaschaal 1,25). Lokale proef: opname 1180 beelden, 1 herhaald; montage met Kokoro als proefstem 36,9 s, 1106 beelden op 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED (GEZIEN). Met Max verwacht 28 tot 34 s (GOK). 20 beelden zelf bekeken.

## Wat er is
- `webtool_opname.py`: playwright opent alleen de pagina en leest waar de knoppen staan; muis en kliks zijn echte X-invoer (XTest), scherm met mss op een vaste klok van 30 per seconde. Volgorde: voorbeeldzwaard laden, printerlijst open, langs de namen, Bambu Lab A1, Split to fit, draaien, kantelen en inzoomen op de snede tussen rood en groen (pengat zichtbaar), omlaag naar uitslag en bestanden, Download all parts (.zip). De open lijst wordt op het scherm gemeten (blauwe regel), zodat het ook met andere lettertypen klopt.
- Gemeten in de opname (GEZIEN, film.json): "Model: 237 x 64 x 1030 mm.", "5 parts, all fit the bed", "5 pins, 0.20 mm clearance, bed 256 x 256 x 256 mm.", bestanden piece_01 tot piece_05, pins_5mm_x2.stl, dpins_5mm_x3.stl, README.txt.
- `voorlees.md`: 8 zinnen voor Max met bron per zin. Ook onderaan `berichten/hoofdchat.md`.
- `tijden.py`, `monteer_short.py`: kopie van regisseur-68. `maak_plan.py`: stukken per zin, 9:16 uitsneden, hook "MODEL TOO BIG / FOR YOUR PRINTER?" vanaf het eerste beeld, eindbeeld "FREE, NO BLENDER / DORTUS.COM/TOOLS/SPLIT" (dortus.com/tools zelf geeft 404).
- Workflow `.github/workflows/regisseur-70.yml`: neemt in Actions opnieuw op en monteert. Loopt vanzelf zodra `webtool-short-elevenlabs.mp3` in deze map komt (release `regisseur-70`); bij een push van de workflow een proef met Kokoro (release `regisseur-70-proef`, NIET voor keuring).
- `eerste-beeld.jpg` naar de blinde test (`organisatie/blindtest/sets/webtool-short-eerste.json`).
- Let op: de downloadmelding van Chromium (rechtsboven) toont een vreemde bestandsnaam (playwright beheert de download); die valt buiten elke uitsnede.

## Titel en beschrijving (concept)
Titel: `Model too big for your printer? Split it free in your browser #shorts`

Beschrijving:
```
A 1030 mm sword split into 5 parts that each fit a 256 mm bed, with pin holes on every cut and the pins as their own files. Free, in your browser, no Blender needed. Your file never leaves your computer.
Print a small test first: every printer is different.

Free split tool: dortus.com/tools/split/?utm_source=youtube-webtool
Want part numbers, magnets and your own cut lines? Click Cuts for Blender: https://dortus.com/click-cuts/?utm_source=youtube-webtool

Example sword by Dortus, CC BY 4.0.
#3dprinting #cosplay #3dprint #stl
```
TikTok: zelfde tekst, `utm_source=tiktok-webtool`.

## 8 dec
De run met de stem van Max (06:21) liep vast: sinds het vak "Split Pro" op de pagina staat, valt de knop Split onder het scherm en de klik deed niets (GEZIEN, lokaal nagespeeld). Nu scrollt de opname met het echte muiswiel naar de knop en na de uitslag terug (gesloten lus: wielstap eerst gemeten). De uitslag staat nu onder de weergave: de opname scrollt tot de kop van de uitslag bovenin staat, zodat zipknop en bestanden de uitsnede vullen; inzoomen op de snede strakker (schaal 0,48). Workflow zet de zingrenzen nu uit woordtijden (faster-whisper), les van #1021.

## 8 dec middag (keuring Daan #1210)
- Moet 1: in de zwaardshots (zin 4, 7 en nu ook 8) loopt de uitsnede tot de onderrand van het scherm, het zwaard staat onderin met deel 1 vrij, de ondertitel bovenin erboven. Eerste beeld (zin 1) ongewijzigd.
- Moet 2: pengat scherp en rond laten zien lukt niet in de webtool-weergave (proeven met echte muis: bij 45 graden is het gat een vlekje op een dun, glad belicht snijvlak; steiler liggen de nummerbordjes over de snede). Daarom zin 5 eruit (tijden.py SCHRAP), de mp3 blijft heel. Film nu ±30 s.
- Kan 4: eindbeeld is het genummerde zwaard stil met het adres groot bovenin. Kan 3 (alle 7 bestanden in beeld) past niet: de lijst is 810 px breed, een staande uitsnede hooguit 607.
- Workflow HERGEBRUIK=1: monteert de opname uit de release opnieuw, neemt niet opnieuw op.

## Nog te doen
1. Proef in Actions nakijken (release regisseur-70-proef).
2. Mp3 van Max: workflow draait vanzelf. Dan 10 beelden bekijken, "Keur: Short knip-webtool" voor Daan.
