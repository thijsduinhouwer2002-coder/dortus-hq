# Click Cuts 1.1.21 · technische controle 22 december

De [Gumroad-pagina](https://duinhouwer8.gumroad.com/l/click-cuts) noemt 1.1.21. De winkeldownload zelf kon ik niet uitlezen. Getest met de bestaande lokale uitgave, SHA256 `20c18f1f36815c8767a4ca956557a2c84db7241e10655e18425f03b5a39ed767`. Alle 36 bestanden komen byte voor byte overeen met `92c603c2:producten/blender-splitser/split_joints` uit het uitgaveregister. Niets herbouwd of gewijzigd.

## Bevindingen op volgorde van risico

1. **3MF bevat ongeldige driehoeken in deel 2.** In alle zes bestanden zijn driehoeken zonder oppervlakte gevonden in piece_02. Geteld met exacte coördinaten uit Sword_parts.3mf, in miljoensten mm. Blender 4.2 geeft bij pin, magneet en staaf respectievelijk 37, 34 en 34, waarvan telkens 10 met samenvallende hoekpunten. In 5.3 zijn het 24, 22 en 22, waarvan telkens 4 met samenvallende hoekpunten. De overeenkomstige STL van deel 2 heeft er nul. Gebruik voor dit zwaard voorlopig losse STL's. Oorzaak en gevolgen in de slicer onbekend.
2. **De montagehandleiding verdubbelt de beschreven speling bij staven.** Bij beide exportformaten en Blender-versies zegt README.txt “0.20 mm on every side of each pin”. Voor een staaf van 6 mm rekent de planner met straal 3,10 mm. Dat geeft nominaal 0,20 mm over de diameter en 0,10 mm per kant. Zie leesmij.py regel 23 en verbinders.py regels 54–57. De fout zit in de instructie.

## Herhaalproef

Schone Linux-profielen, Blender 4.2.0 en 5.3.0, Install from Disk. Eigen zwaard uit ontwerp/cuts-prop/bron/zwaard.py van 237,13 × 64 × 1030 mm. Bambu Lab A1, 256 mm per as, PLA 0,20 mm. Splits tot het past, leg plat en exporteer per verbindertype naar STL en 3MF.

- Zes van zes keer vijf delen, verbindingen 1–2–3–4–5. Geen open of niet-manifold randen in de modellen voor export. Alle 34 STL-bestanden doorstaan de randcontrole, liggen op Z=0 en passen binnen het volume. Grootste maat 237,13 mm.
- Tegenoverliggende gaten met straalmetingen gecontroleerd. Drie D-pinnen en twee ronde pinnen van 5 × 12 mm, tien gaten 6,30 mm diep. Acht magneetgaten voor 6 × 2 mm, diepte 2,30 mm. Vier staven van 6 × 40 mm, acht gaten 20,30 mm diep.
- Alleen digitaal gecontroleerd. Geen fysieke passing, sterkte of print getest.
