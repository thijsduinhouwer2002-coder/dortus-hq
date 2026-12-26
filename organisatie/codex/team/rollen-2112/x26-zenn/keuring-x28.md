# Keuring X28: Zenn-artikel Blender-booleans, 25 dec 2026
**JA, 8,5. Mag geplaatst worden** zodra de twee beelden zijn geüpload. De poort uit LEESMIJ.md is gehaald.
Alles hieronder GEZIEN, zelf gedraaid in Blender 5.3.0 en 4.2.23 LTS, zonder scherm, 13:28 tot 13:36.

## Code
- Blok 1, letterlijk uit artikel.md geplakt: 134 bij 0 graden, 0 bij 1 graad. Voor omzetten 20, 25, 27 en 60 False; erna 20 en 25 False, 27 en 60 True. Uitvoer in beide versies gelijk en nu in het artikel gezet.
- Blok 2 (Solidify), 6 VRoid-modellen: Simple nergens pieken, Complex bij 5 van 6. AvatarSample_G: 68 naar 69 (Simple), 650 in 5.3 en 1.224 in 4.2 (Complex).

## Hersteld
1. Blok 2 leunde op `evaluated()` uit blok 1. Wie daarvoor blok 1 draait, wist zijn hele scène. Blok 2 staat nu los en toont altijd een uitslag.
2. "Een veelvoud van 5,625 graden helpt niet" was niet gemeten. Nu wel: 0,5 tot 5 graden geeft 0; 5,625 geeft 6; 11,25 geeft 6 (5.3) en 262 (4.2). Tabel toegevoegd.
3. 1.218 mm (X23) werd bij mij 1.224: de pieklengte hangt af van de voorbereiding. Er staat nu "約 650" en "約 1,220".
4. 20 mm: het deel is binnenstebuiten met 0 foute randen; soms is ook de bal weg (wisselt per keer). Tekst aangepast.
5. Botsingstabel had lege vakken; alle acht zijn nu gemeten.
6. Toegevoegd, want lezers vragen ernaar: solver Manifold in 5.3 (12 van 12 bij X23, 4 van 4 bij mij; ontbreekt in 4.2) en Thickness Mode 「固定」 (geen pieken bij 6 van 6, X23-logs).
7. Bijschriften: de beelden komen uit onze add-on en tonen een ander model. Dat staat er nu bij. "Rok" is "ワンピース" geworden, want dat is gemeten.
8. Japans gladder gemaakt. Menunamen nagekeken in de Japanse Blender. `boolean_check.py` gelijk gemaakt aan het artikel.

## Overig
- Titel 52 tekens, klopt. De vijf onderwerpen bestaan op Zenn (API). De gids geeft 200. Reclame: één regel onderaan plus één link.
- Uit X23 overgenomen, niet zelf herhaald: 12 van 12 met drie maten kom, en eerste botsing bij 26,0 graden.
- Niet gedaan: klikken in een echt scherm, slicer, printen, voorbeeld in de Zenn-editor. Mijn Japans is geen oordeel van een moedertaalspreker.
