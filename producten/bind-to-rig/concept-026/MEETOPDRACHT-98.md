# Meetopdracht voor het cloudproject: Click Bind 0.2.6 op de 98, daarna op 40 nieuwe (E47, 24 dec 2026)
Lees eerst `GRENS.md`. De code en de grens staan vast. Een ronde; alleen een kapot meetscript mag over, de code van `click_bind/` niet aanpassen.
**Nodig:** deze map, `organisatie/codex/team/rollen-2112/m27-bindmeting-2312`, de map `producten/bind-to-rig/proef` van tak `ct-7f0jvz` met `/tmp/w/m`, `/tmp/w/m2` en de andere modelmappen op hun oude plek, Blender 5.3.0, en de map waar `shd` (Surface Heat) in staat. Niets downloaden wat er al was.

## Deel A: de 98
1. Zonder Blender, 1 minuut: `python3 -B -X utf8 proef/test_draai.py <proefmap>`. Moet eindigen op DRAAI GOED en 57, (31, 62, 5) en (59, 5, 34) tonen.
2. Een proefrit: `python3 -B draai_026.py --wolk <proefmap> --blender <blender> --modellen <map van akj-lead> --shd <map met shd> --alleen kaykit-knight`
3. Alles: zelfde opdracht zonder `--alleen` en met `--tegelijk 3`. Stopt hij, start hem opnieuw; hij gaat verder.
4. Uitvoer in `uit-98/`: per figuur een json, een log en `<id>-gewichten.npz` met de gewichten van elke manier en elke gratis weg, plus kop, staart en ouder van de botten. **Bewaar de npz-bestanden buiten de repo** (groot, en sommige figuren mogen niet openbaar); zet alleen de json en `oordeel.txt` op de tak.
5. Opnieuw tellen zonder meten: zelfde opdracht met `--oordeel > uit-98/oordeel.txt`.

"TELT NIET MEE" uitzoeken voor je iets concludeert. "Click Bind zelf geeft iets anders dan toen" betekent dat de eigen manier niet gelijk is aan 0.2.4: dan is er iets stuk, geen uitslag.

Blijft een figuur na een herhaling van het meetscript niet meetellen, draai dan `--oordeel --streng`: het telt als niet bruikbaar en niet dichterbij, zoals in `GRENS.md` staat.

## Deel B: 40 nieuwe figuren (alleen als deel A gehaald is)
- 40 figuren van minstens 25 makers die **niet** bij de 69 makers van de 98 zitten. Zelfde soort mix: ongeveer 13% glad, 17% kleding in lagen, 24% losse stijve delen, 22% robot, 13% anime, 9% wezen. Licentie eerst lezen.
- Lijst `figuren5.json` in dezelfde vorm als `figuren4.json`, met de botnamen van de meethouding. **De lijst eerst vastleggen op de tak, dan pas meten.** Een figuur vervangen mag alleen als de meting zelf ONGELDIG zegt, niet om de uitslag. Zet er vooraf 6 reserves bij in een eigen lijst.
- `python3 -B draai_026.py --nieuw figuren5.json --bron <proefmap>/surface-heat-2312 --blender <blender> --modellen <map> --shd <map met shd> --tegelijk 3`

## Terugmelden
Ook de regels ELLEBOOGPROEF en gewichtscontrole: die tellen niet mee voor de grens, maar we willen ze weten.
De hele uitvoer vanaf "figuren. Gekozen:", het besluit per eis, de figuren die niet meetellen met reden, en hoe vaak de kleinste rek in de keuzehoudingen de betere aanwees. Niets mooier maken: niet gehaald is ook een uitslag.
