# X53 · Keuring van de film zelf (run 5, 6:05) · vr 25 dec 2026, 19:00
**UITSLAG: NEE zoals hij nu is (7,5). JA na één run met alleen montage (verwacht 8,5, GOK).** Geen nieuwe opnames of renders, stem en tijden blijven gelijk, dus `upload/` blijft geldig. Niemand loopt vast door de fouten: de bordjes noemen elk menu in woorden.
Bekeken: 183 beelden (elke 2 s) plus ruim 200 extra rond de klikken. **Niet geluisterd, dat kan ik niet.** Iemand moet de stem nog één keer horen.

**Moet over, in `x31-film/maak_film.py`:**
1. **1:42 tot 1:44, scène `vast`:** het bordje "Merge > By Distance" ligt precies op de regel By Distance, de klik die de stem noemt is niet te zien. Bij dat bordje: `plek=[64, 150]`.
2. **2:10 tot 2:15, scène `maat`:** in beeld staat 1.74 mm, de stem zegt 1.737. Regel onder "Measure the whole avatar" wordt: `Dimensions > Z. Blender rounds 1.737 to 1.74`.
3. **0:12, 0:43 en 1:22:** 0,2 tot 0,3 s zonder avatar of kubus ("Compiling EEVEE engine shaders"). `vanaf=.6` bij `ui("A1", "voor")`, `ui("A2", "kubus")` en `ui("A4", "terug")`. Daarna nakijken of het genoeg is.
4. **1:10 tot 1:18, scène `pose`:** botten te klein voor een telefoon. `van=[330, 270, 1040], naar=[330, 270, 1040]` bij `arm1`, `arm2` en `elleboog`.

**Mag mee in dezelfde run:** 1:31 en 4:00, bordje over het onderste deel van het menu Convert (Mesh blijft net zichtbaar): `plek=[900, 905]`.
De voorstellen zijn op de code en de beelden nagerekend, niet gedraaid.

**Goed bevonden:** geen zwarte stukken, geen "BEELD KOMT NOG", geen tekst buiten beeld, geen echte naam (pad is `/home/maker/Documents/Characters/`). Velden bij Units, Solidify, Remesh, Smooth en STL zijn ingezoomd en leesbaar. Klein op een telefoon: menu's op 0:48, 1:32, 2:32, 2:37 en 4:54, en achterhaar 3:46 tot 3:50; het bordje vangt dat op. De gemiste klik op Smooth (4:43) valt niet op: menu en regel Smooth zijn te zien.
**Klein, laten staan:** 2:42 het gezicht staat al in Edit Mode terwijl de stem Tab pas op 2:46 zegt; 3:06 heel even Face gekozen vóór Body.

**Film naast de live gids:** alle stappen en getallen kloppen (jurk 1,5 mm Simple, haar 1 mm Offset 1, Volume uit, Voxel 0,5, Repeat 10). Verschillen:
- Film 173, gids 172,7: allebei goed (300,5 mm). Opslaan: film Ctrl+S, gids "Save As" met nieuwe naam. **Gids heeft gelijk**, anders overschrijf je je terugweg; staat nu in de beschrijving.
- Losse rok (Complex) zit niet in de film, wel in gids en beschrijving. Film opent via .glb, gids noemt eerst de VRM-add-on: beide goed.

**Geluid (gemeten):** -15,0 LUFS, piek -1,6 dB: goed. Volledig stil, zonder muziek: 0:51 tot 0:58 (6,9 s, Bone Dir staat alleen op het bordje), 4:14 tot 4:18 (4,1 s) en 5:58 tot 6:05 (eindscherm). Geen afgebroken zinnen: elk zinseinde valt in een stilte.
**Eerste 15 s:** ja. Figuur op 0:00, kapotte jurk op 4,6 s, hele jurk op 9 s. **Miniatuur:** SHREDDED en SOLID leesbaar op 168 breed, "3D render" niet. Zwak: geen gezicht, grijs, en de kijker kijkt onder een jurk. Bruikbaar; beter is versie B (figuur op bureau, "VRM → STL"). Blinde test niet gevonden.
**Upload:** `upload/` vervangt `teksten.md` (daar stond haar nog op 1,5 mm). Zes links geven 200. ja.srt: 107 regels, zelfde tijden, hooguit 6,9 tekens per seconde, niet door een Japanstalige gelezen. **Vóór plaatsen:** de zes bronnen `yt-vrm-stl-*` staan nog niet in `meters/bronnen.py`. YouTube vraagt naar gewijzigde inhoud: computerstem, eerlijk **ja**.
