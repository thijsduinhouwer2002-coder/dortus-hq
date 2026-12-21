# PRO-2112-J: klopt "Make watertight fixes that on a copy" in het Bambu-antwoord?

Rol 4 Product, ma 21 dec 13:40 NL. Alleen gelezen: broncode in git, docs en extensiepagina met curl. Geen Blender, niets geplaatst, niet gecommit.

## Zin die getoetst is
Uit `forum-kopers.md`, stap 2 van het conceptantwoord:
> 2. Click Check mesh. These models are often not watertight; Make watertight fixes that on a copy.

## Welke versie de lezer krijgt (GEZIEN)
- De lezer haalt de gratis versie uit Get Extensions. extensions.blender.org/add-ons/click-joints/ (curl 200) toont 0.1.14.
- 0.1.14 is uitgebracht in b88c05bcd4 (15 dec). Daarna is `gesloten.py` alleen in d6b13b70a gewijzigd (de schil). Die commit verandert geen enkele melding (`git diff b88c05bcd4 HEAD -- gesloten.py`, geen regels met report of fout_tekst). De meldingen hieronder gelden dus voor 0.1.14 en voor main.
- Make watertight zit in de gratis versie: knop in `paneel.py:122`, zichtbaar na Check mesh als de mesh niet dicht is, met het veld `Voxel (mm)` erboven (`paneel.py:119-122`).

## Wanneer Make watertight geen kopie maakt (broncode)
Operator `CLICK_JOINTS_OT_maak_gesloten.execute`, `gesloten.py:345-354`. Als `dichte_kopie` niets oplevert, zie je de melding `"Make watertight failed: " + fout_tekst(fout)` en stopt de knop (CANCELLED). Er zijn twee gevallen (`dichte_kopie`, `gesloten.py:252-260`; tekst in `fout_tekst`, r270-277):

| Geval | Voorwaarde in de code | Letterlijke melding |
|---|---|---|
| 1. Kopie nog niet dicht | na de remesh heeft `is_gesloten` randen zonder precies 2 vlakken | `Make watertight failed: <n> bad edges. Try a larger voxel size.` |
| 2. Kopie te klein of leeg | 0 foute randen maar toch niet dicht (leeg of binnenstebuiten), of een zijde kleiner dan 92% (`MIN_MAAT`) min 2 voxels van het origineel | `Make watertight failed: the copy came out much smaller than your model, so part of it was lost. Your model was not changed. Parts thinner than the voxel size get lost: try a smaller voxel size. For large holes: Edit Mode, select all, Mesh > Clean Up > Fill Holes, set Sides to 0, then try again.` |

Verder:
- De knop staat uit als het actieve object geen mesh is (`poll`, r342-343).
- Het origineel verandert in geen van beide gevallen. De kopie wordt in `dichte_kopie` verwijderd voordat er iets verborgen wordt, en het origineel wordt pas verborgen na succes (r364-366). Op succes zegt de melding `Watertight copy <naam> made (<n> faces)`. Bij een groot model komt daar `Voxel raised to <x> mm so this large model fits in memory` bij (r374-379, `MAX_VOXELS = 600`).
- Het veld `Voxel (mm)` loopt van 0,05 tot 10, standaard 0,5 (`eigenschappen.py:54-56`).

Wat de docs zeggen (curl https://dortus.com/click-joints/docs/, 200, 21 dec): "Make watertight works on a copy, so your original mesh is kept as it was", "Small details such as fingers or thin hair strands melt together: use a smaller voxel", "Blender becomes slow: use a larger voxel". De twee foutmeldingen hierboven staan niet in de docs; de herstelstap staat in de melding zelf.

## Oordeel
De zin belooft iets te veel. "Fixes that" klinkt alsof het altijd lukt, terwijl de code in twee gevallen weigert. Het deel "on a copy" klopt wel. Wel toont de maker bij een mislukking een melding met de herstelstap erin, en blijft het origineel heel. Een korte aanvulling is genoeg: het antwoord hoeft niet verder te veranderen.

## Voorstel (Engels, alleen stap 2 vervangen)
```
2. Click Check mesh. These models are often not watertight; Make watertight closes that on a copy, so your original stays as it is. If it can't, it says so, e.g. "Make watertight failed: ... bad edges. Try a larger voxel size.": change Voxel (mm) the way the message says and click it again.
```
Onderbouwing per deel:
- "on a copy, so your original stays as it is": de docs ("your original mesh is kept as it was") en de code (r364-366, het origineel wordt alleen verborgen, niet gewijzigd).
- De melding: letterlijk uit `fout_tekst` (r277), met "..." op de plek van het aantal.
- "change Voxel (mm) the way the message says": beide meldingen noemen zelf de richting (larger of smaller voxel size). Het veld heet in het paneel `Voxel (mm)` en staat direct boven de knop.

Niet getoetst (GOK): of een grotere of kleinere voxel bij een Meshy- of Tripo-model het daadwerkelijk oplost. Dat is het advies van de code zelf, niet gezien in Blender. Daarom staat er "the way the message says" en geen belofte dat het daarna lukt. Geen "snap", "clicks" of printclaim toegevoegd. Lengte: één zin erbij.
