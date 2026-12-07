# Galerijbeeld Pro: "Every joint and how far it bends, in one view" (#1074, Beeldmaker ma 7 dec 2026)

**Bestanden:** `pro-galerij-graden-1280x720.png` (Gumroad), `pro-galerij-graden-1920x1080.png` (Superhive en groter).
**Plek:** Click Joints Pro op Gumroad en Superhive, galerij plek 2 of 3 (niet het eerste beeld; dus geen blinde test, wel keuring Daan).
**Alt-tekst:** "Blender screenshot: Click Joints Pro lists 9 joints of a VRoid avatar with their bend ranges, and shows the ranges as arcs on the figure."

**Hoe gemaakt (alles GEZIEN):** workflow `.github/workflows/pro-galerij-graden.yml`, run 47873002107. Blender 5.3.0 onder Xvfb (3840x2160, UI-schaal 1.6), Pro 1.2.16 (code 8facd57), `e2e/toetsen_vroid_haar.py` van 8facd57 op AvatarSample_D (CC0, https://opengameart.org/content/vroid-studio-cc0-models), 300 mm: 9 van 9, 10 delen, KLAAR 0 FOUT. Daarna `ontwerp/pro-galerij-graden/bron/scherm_graden.py`: Labels All (schakelaar van Pro), hoofdpaneel ingeklapt, kijkhoek c-120-72. Kale schermbeelden en `graden.json` in release `pro-galerij-graden`. `bron/maak.py` zet twee uitsneden van hetzelfde schermbeeld (figuur, lijst) alleen geschaald op het vlak.

**Graden:** precies wat Pro toonde: ellebogen en knieën 0 tot 135, heupen 0 tot 60, nek en schouders ±20 (lijst in `graden.json`, gelijk aan het log van de toets).

**Eerlijk / bekend:** op de figuur staan 8 van de 9 getallen los leesbaar; het label van de tweede knie valt in deze hoek achter de heupboog. De lijst links toont alle 9. Andere hoeken gaven meer overlap of geen ellebogen (bogen op hun kant). Bereiken komen hier uit de presets, niet uit de rig (lijst zegt "preset"), daarom staat er nergens "ranges from your rig".
