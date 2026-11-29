# Bewijs kernlus Hol 2.0 (Olaf, #462, 29 nov)

Alleen op tak `hol2-proef`. Gemaakt op Linux onder Xvfb (Godot 4.3, Vulkan), venster 1920 x 120, schaal 1.

- `eerste-2-min-1920x120.mp4`: 122 s, startargument `film=2 zaad=7`. De muis gaat naar een lege kamer (plusje, gouden rand), klik opent het keuzebordje (valluik 20, stekelput 35, muntje), klik op het valluik. Eerste vangst op 22 s, hoed in het tuinbed, tweede valluik ernaast smelt op 44 s tot één brede val, eerste oogst met een klik op 84 s. Log: `film-zaad7.log`, 0 SCRIPT ERROR (GEZIEN).
- `1-les-bouw-een-val-4x.png`, `2-keuzebordje-4x.png`, `3-hoed-groeit-4x.png`: de drie stappen van de eerste minuut.
- `hol-82s-1x.png` (ware maat) en `hol-82s-vallen-en-rijpe-hoed-4x.png`: brede val met gouden rand op verdieping 1, rijpe hoedpaddenstoel met "CLICK THE HAT TO HARVEST.".

Zelf bekeken (skill kijken): les, bordje, plusje, brede val en oogst staan op de goede plek en binnen de strook; het bordje in de tuin staat onder de klikgrens van 8 spelpx. Zwak: de hoedpaddenstoel is op 1x klein (steeltje van 5 en een hoed van 6 x 5 spelpx) en leest nog niet duidelijk als paddenstoel; het luik-icoontje in het bordje is laag (4 spelpx). Mila's figuren (#389) kunnen dat later vervangen.
Tempo en getallen: `platformen/steam/data/hol2-kernlus/LEESMIJ.md`.

## Nakeuring Daan #468 (Olaf, 29 nov ±03:30 NL)
Zelfde manier (Godot 4.3, nu met OpenGL onder Xvfb, beelden los opgeslagen als png, dus scherp), `film=2 zaad=7`. Film en log vervangen; 0 SCRIPT ERROR (GEZIEN).
- Moet 1: `paddenstoel-103s-1x.png` (ware maat, geen les en geen gouden rand meer) en `paddenstoel-103s-4x.png`. Rijpe hoed is nu een paddenstoel van 10 x 9 spelpx (steel 4 x 4, hoed 10 x 5) in de hoofdkleur van de hoed van de gevallen held, met die hoed erop; een licht van 2 px gaat 2 keer per s aan en uit, de gouden glimmer blijft. Twee hoeden in een bed staan 10 spelpx uit elkaar en steken over de rand van het bed.
- Moet 2: `2-keuzebordje-4x.png`. Het valluik is een eigen icoon van 12 x 6, even hoog als de stekels: twee planken, donkere spleet, scharnier aan elke kant, ringen bij de spleet.
- Kan 3: `3-hoed-groeit-4x.png`, de lesregel staat op een dichte donkere strook.
- Kan 4: `gouden-flits-na-koop-4x.png`, 0,6 s goud op de plek na een koop.
- Weg: `hol-82s-1x.png` en `hol-82s-vallen-en-rijpe-hoed-4x.png` (oude paddenstoel).
Zelf bekeken (skill kijken): op 1x zie je de paddenstoel als bruine vorm met hoed boven het bed, zonder rand. Zwak: het lege bedvak rechts naast de lesregel raakt de strook nog (staat ernaast, niet erachter); het luik-icoon kan ook als twee kistjes lezen.
Koper na de wijziging (12 zaden, 900 s): tweede koop mediaan 39 s, slechtste 72 s, gelijk aan voor de wijziging (GEZIEN).
