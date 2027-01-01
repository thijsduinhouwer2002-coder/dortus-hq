STATUS: NIET LIVE. De bundel van eind januari (besluit Thijs 29 dec 2026, `commercie/geplaatst.md`, regel van 29 dec 10:57). Tekst en zip volgen.

# Bundel Click Joints Pro 1.2.35: lees dit voor je uitbrengt
**Het nummer is 1.2.35, niet 1.2.34.** 1.2.34 is de crashfix voor zware modellen. Die staat al op main (PR 1347, plakkaart `2026-12-29-click-joints-pro-1234.md`).

- **Waar het werk staat:** tak `claude/project-thread-9505l8-1234` (meer figuren bruikbaar uit Figure from rig), nog niet samengevoegd. Gemaakt door de Dortus-taak "Bereik gebruikers van gratis versie".
- **Eerst doen, in deze volgorde:**
  1. Main in de tak samenvoegen. Proef van 29 dec: geen tekstconflicten.
  2. Nummer overal naar 1.2.35, ook `PRO_VERSIE` in `blender-gewrichten-e2e.yml` en de map `keuring/1.2.34/afspraak-vooraf.md` van die tak naar `keuring/1.2.35/`. Main heeft `keuring/1.2.34/` al voor de crashfix.
  3. `betaald/terugval.py` nakijken: die tak heeft een eigen, kleinere rem (`MAX_VLAKKEN_ZELF_SNIJDEND`) voor hetzelfde geheugenprobleem dat `zwaar.py` en `omhulsel.py` op main al oplossen. Samen zijn ze NIET getest.
  4. Alle toetsen opnieuw in 4.2, 5.2 en 5.3, met `toetsen_zwaar.py` en `toetsen_meer_figuren.py`. De groene run van die tak was zonder de crashfix.
- **BlendKit:** de tekst daar zegt nog Version 1.2.31, neem dat mee.
- **Is 1.2.34 eind januari nog niet uitgebracht**, dan gaat de crashfix met deze bundel mee. Neem dan de tekst van de plakkaart van 1.2.34 over.

## Stand van de tak (29 dec, 22:00 NL)
Main met de crashfix zit erin, het nummer is overal 1.2.35. Beide geheugenremmen samen nagemeten (5.3.0, 300 mm): `terugval.py` maakt een zware snede lichter, `zwaar.py` stopt wat dan nog niet past. Dark Astronaut 9, AvatarSample_D 9, Draconic Sorceress 7 en HairSample_Male 6 gewrichten, gelijk aan de tak zonder crashfix. `toetsen_zwaar.py` 0 FOUT in 4.2.23, 5.2.3 en 5.3.0. De volledige e2e is GROEN in 4.2.23, 5.2.3 en 5.3.0 (run 52609755811, commit 2d3eeaf9).

Voor het uitbrengen nog een losse keuring: de laatste twee reparaties (alles terug na een fout, en "touches another part") zijn getest, niet meer apart gekeurd.

## Meldingen uit de videotaak (1.2.33, Blender 5.3, niet geprint)
- **Zit in 1.2.35:** botnamen als `L_knee_2_03`, `L_leg_2_02` en `R_elbow_2_40` (ridder van DJMaesen op Sketchfab). Zelfde naamvorm als Overlord: daar vindt Figure from rig nu 9 botten en plaatst 5 gewrichten. De ridder zelf is niet getest.
- **Voor later, niet begonnen:**
  1. Kogel in het middel van een figuur met harnas: een dunne reep pantser hangt onder de snede, buiten de kraag.
  2. Korte nek: de spleet om de kogel schaaft stukken van borst en schouder weg. 12 mm langere nek loste het op. Zelfde fout als bij Mech Suit gezien.
  3. (31 dec: grotendeels opgelost, zie hieronder) Make watertight laat dunne open delen verdwijnen (nekflap, hoorns van een helm). Eerst dikker maken helpt.
  4. Dubbele punten eerst samenvoegen voorkomt een dun vlies tussen helm en schouder. Nakijken of `naden.vliezen_naaien` (1.2.35) dit al oplost.

## Bijgekomen op 31 dec (tak `claude/project-thread-cldrv6`, nog te keuren)
- Dubbele punten uit glTF worden nu altijd samengevoegd in de werkkopie, na het dikker maken van losse kleding. Het origineel van de koper verandert niet.
- Samoerai uit de videoreeks (ruw model): geen spriet meer aan het zwaard, de helm blijft heel.
- De kopie heet `_watertight` in plaats van `_gesloten`.
- Het getal bij de buighoek staat op een donker vlakje.
- Proef met tien mensfiguren met een skelet: `/mnt/project-files/pro-1235/proef-tien-figuren/`.
- **Moet in de uitgavetekst: bij figuren met een harnas los van het lijf kunnen er minder gewrichten uitkomen dan in 1.2.34.** Cyber Hunter: 4 wordt 2, de heupen vallen weg. 1.2.34 vulde de lucht tussen harnas en dij op, 1.2.35 volgt het model en meldt dat je de heup zelf plaatst. Voorlopig besluit van Dortus (coördinator, 31 dec), alleen als de winst bij andere figuren blijft staan; Thijs beslist op 2 jan. Staat hier omdat `organisatie/besluiten.md` vol is.
- Gerepareerd, zit ook in de live 1.2.34: bij Make watertight kon een rok verdwijnen terwijl de melding "Thin clothing kept" zei.
- Een schoudersnede dwars door de romp wordt nu geweigerd (Ready Player Me-avatar).
- Kan de knie niet en krijgt de heup een lijmnaad, dan gaat nu het hele been mee. Het onderbeen bleef anders los zweven in het deel van de romp (Mech Suit).
- Een jurk of jas met een vrije zoom krijgt dikte, maar de mouwen en de kraag die eraan vastzitten blijven gevuld. Anders vielen de ellebogen af (VRoid B: 2, net als in 1.2.34).

## Moet Thijs weten voor het uitbrengen (nakeuring 31 dec: akkoord als testversie)
- **De afspraak vooraf (`keuring/1.2.35/afspraak-vooraf.md`) is niet gehaald.** Gevraagd: 5 van de 7 slechte figuren met 5 of meer gewrichten. Gemeten: 3 van de 7: Draconic Sorceress 7, HairSample_Male 7, Overlord 5, VRoid A 4, Mech Suit 3, VRoid B 2, UE4 2. Ook niet gehaald: geen figuur gaat achteruit (Cyber Hunter 4 naar 2).
- Beloof in de uitgavetekst dus niet dat de meeste figuren nu lukken.
- Bekende fout die ook in de live 1.2.34 zit: bij de Soldier van three.js haalt een snede de voorkant van borst en buik weg (4 gewrichten, maar kapot; GEZIEN 1 jan). 1.2.36 weigert zo'n snede.
- De grote toets op GitHub is groen in 4.2.23, 5.2.3 en 5.3.0 (run 53041149294, commit 2bde8906, GEZIEN 1 jan). Verandert er nog iets aan de code, dan opnieuw.
