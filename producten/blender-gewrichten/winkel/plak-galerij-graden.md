# Galerijbeeld Pro: "Every joint and how far it bends, in one view" (#1074, Beeldmaker ma 7 dec 2026)

**Bestanden:** `pro-galerij-graden-1280x720.png` (Gumroad), `pro-galerij-graden-1920x1080.png` (groter), `pro-galerij-graden-1920x960.png` (Superhive, eist 2:1; #1148).
**Plek:** Click Joints Pro op Gumroad en Superhive, galerij plek 2 of 3 (niet het eerste beeld; dus geen blinde test, wel keuring Daan).
**Alt-tekst:** "Blender screenshot: Click Joints Pro lists 9 joints of a VRoid avatar with their bend ranges, and shows the hip and knee ranges as arcs on the legs."

**Hoe gemaakt (alles GEZIEN):** workflow `.github/workflows/pro-galerij-graden.yml`, run 47873002107. Blender 5.3.0 onder Xvfb (3840x2160, UI-schaal 1.6), Pro 1.2.16 (code 8facd57), `e2e/toetsen_vroid_haar.py` van 8facd57 op AvatarSample_D (CC0, https://opengameart.org/content/vroid-studio-cc0-models), 300 mm: 9 van 9, 10 delen, KLAAR 0 FOUT. Daarna `ontwerp/pro-galerij-graden/bron/scherm_graden.py`: Labels All (schakelaar van Pro), hoofdpaneel ingeklapt, kijkhoek c-120-72. Kale schermbeelden en `graden.json` in release `pro-galerij-graden`. `bron/maak.py` zet twee uitsneden van hetzelfde schermbeeld (figuur, lijst) alleen geschaald op het vlak.

**Graden:** precies wat Pro toonde: ellebogen en knieën 0 tot 135, heupen 0 tot 60, nek en schouders ±20 (lijst in `graden.json`, gelijk aan het log van de toets).

**Eerlijk / bekend:** op de figuur staan 8 van de 9 getallen los leesbaar; het label van de tweede knie valt in deze hoek achter de heupboog. De lijst links toont alle 9. Andere hoeken gaven meer overlap of geen ellebogen (bogen op hun kant). Bereiken komen hier uit de presets, niet uit de rig (lijst zegt "preset"), daarom staat er nergens "ranges from your rig".

**Nakeuring #1086 (Beeldmaker ma 7 dec ±18:50):**
- M1, route a: de figuur is nu een uitsnede van heupen en knieën uit hetzelfde schermbeeld c-120-72 (vak 1280,880 tot 1950,1490 op 3840x2160). Geen zwevende armlabels meer: elk getal staat bij zijn eigen boog (twee heupen 60°, een knie 135°). De lijst links draagt "every joint".
- M2: figuurvenster 1000 px breed op 1920 (was 680), geen lege strook meer. Labels op de figuur op 1280 ±30 px hoog, lijsttekst ±13 px (GEZIEN, zelf gemeten op het beeld).
- K1: regel onder de lijst "VRoid rigs carry no bend limits, so Pro uses its presets here."
- K2: niet vanzelf weg. Het label van de tweede knie zit nog half achter de heupboog (donker vlakje onder de 60°). Eerlijk zo, het is de echte schermafdruk.
- Pixels van Blender alleen bijgesneden en geschaald (`bron/maak.py`, nu met vaste vakken, zelfde fonts als de heldenbeelden).

**2:1 voor Superhive (#1148, Beeldmaker di 8 dec 02:40):** `pro-galerij-graden-1920x960.png`, `HOOGTE=960 python3 bron/maak.py ...` op hetzelfde schermbeeld c-120-72 uit release pro-galerij-graden. Zelfde uitsneden, zelfde teksten, inclusief "Real Blender 5.3 screenshot ... Not a photo of a print." Alleen de opmaak is compacter: kop 76 px (was 84), lijst geschaald 0,92 (was 1,10), figuur 1,38 (was 1,49). Controle: maak.py zonder HOOGTE geeft pixel voor pixel het gekeurde 1920x1080 terug (GEZIEN, verschil leeg).
