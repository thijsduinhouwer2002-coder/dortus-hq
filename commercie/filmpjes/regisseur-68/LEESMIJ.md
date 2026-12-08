# Regisseur 68: Click Cuts-Short voor cosplay, prop van 1 meter in delen (#1012)

Staand 1080x1920, 30 bps, doel 30 tot 40 s, stem Max (ElevenLabs, via de hoofdchat). Stand ma 7 dec 2026 ±12:35 NL. Lokale opname 2: 1995 beelden (66,5 s), vangnet leeg, snijvlak dichtbij met 2 pengaten en nummer (film-opname2.json, GEZIEN). Proefmontage lokaal met geschatte tijden: 34,6 s, 1039 beelden op 30/1, 0 tijdstempels buiten 1/30 s (GEZIEN); 13 beelden zelf bekeken. Eerste beeld `eerste-beeld.jpg` naar de blinde test.

## Wat er is
- `cuts_prop.py`: echte opname, gebouwd op `regisseur-32/cuts_lang.py` (zelfde klok van 1/30 s per beeld, echte X-muis en kliks, OCR op de knoppen). Blender 5.3.0 met de gewone interface onder Xvfb 1920x1080, Click Cuts van main, **Ornate War Hammer** (Poly Haven, CC0; model Ulan Cabanilla, textuur James Ray Cock) op 1000 mm hoog naast een kader van 256 mm (Bambu Lab A1). Volgorde: draaien om de hamer, N, printer A1, hamer klikken, Split to fit, uitslagvak, draaien, snijvlak met pengat en nummer in Local View, pennen, More settings, Make fit test, fit test dichtbij, Exploded view, Export parts (STL), draaien. Elke stap heeft een naam in `film.json["delen"]`.
- `voorlees.md`: 8 zinnen voor Max, met bron per zin. Staat ook onderaan `berichten/hoofdchat.md`.
- `tijden.py`: knipt de mp3 van Max per zin (`stem/splits.py`) en legt de zinnen met 0,3 s pauze achter elkaar (stem begint op 0,1 s). Uit `stem-short.wav` en `tijden.json`. Zonder mp3: Kokoro als proef, nooit voor keuring.
- `maak_plan.py`: per zin de stukken uit de opname (op naam van het deel), 9:16 uitsneden (midden van de weergave of rond de echte muis bij een klik), grote ondertitels per paar woorden, hook "PROP TOO BIG / FOR YOUR PRINTER?" vanaf het eerste beeld.
- `monteer_short.py`: kopie van regisseur-32 (alleen uitsnijden en schalen, echte muispijl uit muis.txt, alleen de stem, loudnorm -14 LUFS).
- Workflow `.github/workflows/regisseur-68.yml`: hele keten in Actions. Loopt vanzelf zodra `prop-short-elevenlabs.mp3` in deze map komt (release `regisseur-68`); bij een push van de workflow zelf een proef met Kokoro (release `regisseur-68-proef`, NIET voor keuring).

## Gemeten (lokale opname 1, ma 7 dec, GEZIEN in film.json en beeld)
Hamer 202,7 x 49,0 x 1000 mm, Split to fit: 4 delen, alle 4 groen, 3 pennen, uitslag in het paneel "4 parts, all fit the bed / 3 pins, 0.20 mm clearance", export 4 delen plus 2 penbestanden. Delen 41x25x250, 49x29x250, 58x32x250 en 203x49x250 mm.
Waarom geen zwaard: proef met Antique Katana 01 (Poly Haven, CC0) op 1000 mm gaf 4 groene delen, maar het lemmet is 5 mm dik en 2 van de 3 snedes kregen geen pen (GEZIEN). Dan klopt "pins at every cut" niet. De hamer heeft bij elke snede een pen.

## Titel en beschrijving (concept, YouTube)
Titel: `Prop too big for your printer? Split it in Blender #shorts`

Beschrijving:
```
A 1 meter cosplay war hammer, split into 4 parts that each fit a 256 mm bed, with pins, pin holes and part numbers. Recorded in Blender with Click Cuts.
Print the fit test first: every printer is different.

Click Cuts: https://dortus.com/click-cuts/?utm_source=youtube-cuts-prop

Model: Ornate War Hammer by Ulan Cabanilla and James Ray Cock, Poly Haven, CC0 (https://polyhaven.com/a/ornate_war_hammer)
#cosplay #3dprinting #blender #props
```

## Nog te doen
1. Opname 2 nakijken (snijvlak dichtbij moet er nu in zitten, Exploded view zonder vangnet).
2. Proef in Actions nagekeken (ma 7 dec 12:25): 31,4 s, 30/1, 943 beelden, 0 tijdstempels buiten 1/30 s, geluid_check GOED (GEZIEN). Twee plekken verbeterd in `maak_plan.py` en lokaal op die opname getoetst: zin 4 zoomt nu in op het snijvlak (pengat en nummer zichtbaar), zin 5 kleinere uitsnede zodat het vinkje Exploded view niet meer achter de ondertitel valt.
3. Di 8 dec 08:40: eerste film met Max (release van 06:30 UTC) was 29,7 s, net onder de 30 s (GEZIEN, ffprobe). `tijden.py` heeft nu MIN_LENGTE (31 s): de staart op het eindbeeld wordt langer, zinnen en ondertitels blijven op dezelfde tijd. Lokaal op dezelfde opname getoetst: 31,0 s, 930 beelden op 30/1, 0 tijdstempels buiten 1/30 s, geluid_check GOED, eerste beeld gelijk aan het geteste (GEZIEN). Releases schrijven mag deze sessie niet, dus de workflow draait opnieuw (push van de workflow).
4. Mp3 van Max: workflow draait vanzelf. Dan 10 beelden bekijken, eerste beeld naar de blinde test (`organisatie/blindtest/sets/cuts-short-prop-eerste.json`), "Keur: Cuts-Short prop" voor Daan.
