# D22 · Lange VRoid-film: punten uit de keuring verwerkt · wo 23 dec 2026 · niets geplaatst
**Uitslag:** script klaar, droogloop goed, film nog te maken. 5:05 wordt 4:58. GEZIEN: van alle 68 stukken het eerste en het laatste beeld met de nieuwe tekst erop. **Niet gezien:** de film in beweging; `maak` is niet gedraaid.
**Maken:** `bash C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/lang-vroid/lang_vroid_zonder_stem_d22.sh maak`
Uitvoer in `commercie/filmpjes/yt-lang/zonderstem/d22/`; D10 en D18 blijven staan. 24 stukken komen klaar uit D10 en D18, 194 s film wordt nieuw gemaakt. Eerst nakijken: `proef` (alles uitrekenen) of `kijk` (contactbladen).
## Zelf uitgezocht
- **STL's zonder opgeslagen bestand: ja, tijdelijke map.** `exporteer.py`: zonder .blend en zonder Folder wordt het `<tijdelijke map>/click_joints`. Met opgeslagen .blend: map `click_joints` naast het bestand. De opname was opgeslagen en toont dus "Saves next to the .blend".
- **View, Frame Selected: ja.** Zo heet het in de menucode van Blender 4.2.23 en 5.3.0. Het werkt op beide momenten: Load sample character selecteert het voorbeeld (`voorbeeld.py`), de glTF-import selecteert alleen wat hij binnenhaalt. Niet zelf in Blender geklikt.
## Keuring, punt voor punt
1. Kubus, laden en zoomen zijn drie losse teksten (0:26, 0:30, 0:32), met het menu View van dichtbij.
2. 1:23 nieuw bestand, kubus weg; daarna Import.
3. 1:51 Press S, 1:55 menu van Ctrl+A van dichtbij en 3 s stil, 1:59 zoom.
4. 2:32 en 4:17 opslaan voor Export STL; 4:20 zegt waar de bestanden staan; kader om de knop.
5. Thin clothing staat nu op 2:14, als de keuze echt in beeld is. De zin op 3:08 is weg.
6. 3:49 stopt vlak voor het been rood wordt; rood komt pas bij "Go past the stop".
7. Betaald staat op 0:10, 1:07 en 4:31. Geen prijs of korting.
8. Opening: render met "3D render", op 1,7 s los in delen, vanaf 3,4 s de buigende knie zonder panelen. Deel 1 op 0:15.
De uitsnede op 3:00 is nu zonder de naam "Body_gesloten" linksboven.
## Controles: script stopt met code 4 (elke fout een keer expres gemaakt, elke keer gestopt)
Meer dan 17 tekens per seconde of korter dan 1,5 s · overlap · stuk buiten de bron, plaatje of plaat weg · prijs of korting · hoofdstuk onder 10 s. Nu: 62 ondertitels, snelste 16,8 per seconde, kortste 2,0 s.
## Beschrijving: die van D18, met deze hoofdstukken
0:00 Your avatar as a poseable figure · 0:15 Free add-on: your first ball joint · 1:07 Import your VRoid avatar (VRM) · 1:45 Scale to about 30 cm · 2:11 Fit test for your printer · 2:46 Make it watertight · 3:10 Figure from rig · 3:41 How far each joint bends · 4:17 Export STL, free and Pro download
Los op regels in `d22/hoofdstukken.txt` na het maken. CC0 staat alleen nog in de beschrijving: laten staan.
