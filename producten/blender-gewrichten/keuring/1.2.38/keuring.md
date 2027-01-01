# Keuring Click Joints Pro 1.2.38 (testversie, 1 jan 2027)

Aanleiding: een proef met nieuwe figuren. Bij mensen met een 3ds Max-skelet (Biped) liep de neksnede schuin door de borst, ook in 1.2.34. En "Bip001" en "Bip02" werden niet herkend.

Aparte keurder op 7be109e6: **akkoord als testversie, mits de GitHub-run groen wordt. Nog niet uitbrengen.** Op 17 figuren weigert de nieuwe controle alleen de foute snede.

Antwoord van de bouwer op de twee punten die vóór uitbrengen moeten:
- Biped met Sketchfab-nummers: `_lid_kinderen` kijkt nu met de kenmerken van het hele skelet (`_rollen`). Toets in `sleutelbeen_aan_nek`, op 7be109e6 FOUT, nu goed.
- `_door_romp` heeft een vaste toets: twee sneden die hij moet weigeren en twee die hij moet doorlaten.
- Ook meegenomen uit "kan": namen met `ValveBiped.` ervoor.

Open uit "kan": een wortelbot in het hoofd telt mee als romp, de melding zegt niet waar de cursor dan wel heen moet, een schuine snede zonder botkop erin wordt niet gezien, rig.py opdelen.

Niet gecontroleerd: een echte print, Windows, Mac, een echte Sketchfab-Biped.

## Uitslag GitHub-run 53176193267 (1 jan, GEZIEN)
5.3.0 groen, 5.2.3 groen, **4.2.23 rood**: `knight_yellow_watertight`, een deel van de rechterknie had 4 open randen, daarna vielen beide heupen af. In de run van 1.2.37 werd die knie daar overgeslagen. Dus **niet klaar voor uitgave**. De rode taak is opnieuw gestart. 1.2.39 draait zo'n snede terug.

Herhaling van alleen de rode taak (4.2.23, zelfde code, klaar op 2 jan rond 00:45 NL, GEZIEN): **groen**. De fout is dus toeval en niet weg: de ene keer snijdt 4.2 de knie met 4 open randen, de andere keer niet. Advies: 1.2.38 niet uitbrengen, 1.2.39 heeft er een controle voor.
