# E19: waarom Pro op aangeklede VRoid-figuren gewrichten overslaat (24 dec, 03:50; geen Blender gedraaid, niets samengevoegd)

## Voorstel voor Thijs (een minuut)
**Wat is er mis?** Zes aangeklede VRoid-figuren kregen samen 22 van de 54 gewrichten. De helft van wat mist (16 van 32) zijn knieën en heupen bij vier figuren met een broek of lange jas. Daar zitten beide benen in de stof aan elkaar vast, en dan kan Pro geen los been snijden. Figuren met een korte rok of jurk houden hun knieën en heupen.

**Helpen de twee klaargezette verbeteringen een VRoid-koper?** Er is geen winst aangetoond.

| | PR 1275: heup en schouder hoger | PR 1276: fouten hersteld (Pro-deel) |
|---|---|---|
| Winst VRoid | **0**: de maker schrijft zelf "geen winst bij anime (VRoid)" | **0 gemeten**, er staat geen VRoid-telling bij; ik verwacht 0 (GOK) |
| Winst andere figuren | 118 naar 136 gewrichten op 23 figuren van 200 mm, geen figuur minder | rigs met heel korte botten; geen telling. Wel minder kapotte sneden en bestanden |
| Risico voor kopers | been naar binnen beperkter (X Bot 4, Michelle 2 graden), 9% in plaats van 6% materiaal weg | **kan gewrichten kosten**: hij stopt soms na de eerste mislukte plek (zie onder) |
| Nog te doen | volledige toetsreeks, eigen telling op D en E | die fout herstellen, toets voor `rig.py`, dan de volledige reeks |

**Mijn advies: STOP-PRO nu niet openen voor VRoid.** Eerst twee stappen zonder productcode:
1. Zet de uitleg goed (concept onderaan). Dat kan vandaag, na keuring.
2. Laat het meetscript fase 1 en 2 draaien: 15 runs, 2 tot 6 uur (GOK). Fase 2 zet broekspijpen 2 mm uit elkaar. Komen er bij de twee broekfiguren samen minstens 6 gewrichten bij, dan is dat een kleine reparatie die het openen waard is.

**Wil je Pro toch openen, dan eerst 1275, daarna 1276.** 1275 heeft de grootste gemeten winst en valt terug op de oude plek. Dat is dan voor kopers met Mixamo en gewone mensfiguren, niet voor VRoid.

## Wat gemeten is
- Cloud, 24 dec, Pro 1.2.30, Blender 5.3.0, 30 cm, een klik, niets bijgesteld (dortus.com/click-joints/docs, gelezen met curl; DERDEN). Bron `nachtwerk/pro-metingen/vroid.json` staat op geen enkele tak. **De reden van Pro per gewricht is dus niet te vinden**; alleen welke gewrichten lukten.
- Welke figuur bij welk cijfer hoort leid ik af uit de kleding (GOK; alleen AvatarSample_B noemt de site zelf). Bestanden: github.com/madjin/vrm-samples.
- Zelf gemeten zonder Blender: doorsneden van de VRM-bestanden, geschaald naar 300 mm (GEZIEN).

| Figuur | Gelukt | Stof loopt tot (knie op 92 tot 103) | Halve kier tussen de benen bij de knie |
|---|---|---|---|
| Victoria Rubin, wijde jurk | 8, nek mist | 119 mm | 2,7 mm |
| Sendagaya Shino, korte rok | 6, nek en schouders missen | 137 mm | 3,2 mm |
| Sakurada Fumiriya, broek en vest | 3: ellebogen, nek | 9 mm | **0,3 mm** |
| AvatarSample_C, lange jas | 3: ellebogen, een schouder | 12 mm | **0** |
| AvatarSample_A, trui en wijde broek | 2: ellebogen | 0 mm | **0** |
| AvatarSample_B, lange jas | 0 | 42 mm | **0** |
| D en E (onze 9 van 9) | 9 | 136 en 113 mm | 3,4 mm |
## Oorzaken, samen 32 gemiste gewrichten
1. **Benen vast in broek of jas: 16 (knieën 8, heupen 8).** Bij alle zes klopt de kier met wel of geen knieën en heupen. Pro weigert zoiets met "This limb is joined to another part of the mesh on both sides of the cut" (GEZIEN bij de skelet-krijger, `een_lid.py`; bij deze vier is die tekst GOK).
2. **Schouders: 9.** Wijde mouw, haar op de schouder of korte bovenarm (35 tot 46 mm). Reden pas zeker na fase 1.
3. **Nek: 5.** Kraag of haar (GOK). Bij E en D loste 1.2.30 dit al op. De twee ellebogen van B: onbekend; misschien weigerde Make watertight (GOK).

**Niet de blokjesgrootte.** E kreeg op 17 dec met 1.2.30 al 9 van 9 (`week-1218/A2/bron.md`, geen afwijkend blokje genoemd). Het blokje van 0,62 mm maakte E dus vooral lichter. D kreeg vannacht 9 met 0,5 mm; F is niet gedraaid.
**Een koper kan oorzaak 1 niet met instellingen oplossen (GOK, sterk).** Pro gebruikt hooguit 600 blokjes over de langste zijde (`gesloten.py`, MAX_VOXELS). Op 300 mm is 0,5 mm dus al het fijnste, en op 400 mm worden 0,5 en 0,62 allebei 0,67. Groter schalen maakt de kier niet beter zichtbaar. "Thin clothing: Leave it out" haalt alleen losse vellen weg, geen broek of jas.
## Reparaties per oorzaak (allemaal GOK)
| Reparatie | Werk | Wint | Risico | Toets op andere figuren |
|---|---|---|---|---|
| Broekspijpen 2 mm uit elkaar voor Make watertight | 1 tot 2 dagen | hooguit 8 van 32 (A en Fumiriya) | broek iets smaller; alleen doen als de benen elkaar raken | HairSample_Male (kier 1,7), masc_vroid, Vita, Vivi; D, E, F en G gelijk houden |
| Lange jas opensnijden | een week of meer | hooguit 8 (B en C) | jas zichtbaar kapot | **niet doen**, uitleggen |
| Schouder bij wijde mouw | 3 tot 5 dagen | 2 tot 5 van 9 | schouders die nu lukken | eerst fase 1 |
Rekenproef (GEZIEN, `kier.py`): na 2 mm ruimte zijn de benen van Fumiriya en A los tot 158 en 148 mm hoogte, bijna tot het kruis. Bij de jassen B en C verandert niets. Bij A verschoof een punt 36 mm, dus het beeld moet ook gekeurd. `naden.py`, `toetsen_dun.py` en `grof_net.py` hoeven niet aangeraakt.
## Wat ik in de twee PR's vond
- **1276 kan gewrichten kosten (GEZIEN in de code, niet in een run).** `gewricht.py` 482 tot 501 weigert nu zelf bij een los stuk of een vaste kogel. `plaats_gewricht` geeft dan geen reden terug, en `rig.py` 1418 stopt bij een lege reden (`verder` is onwaar). In 1.2.30 werd die snede teruggedraaid en de volgende plek geprobeerd. Herstel: de reden doorgeven, zodat hij verder zoekt.
- 1276: `kogel_fout` geldt nu ook voor knieën en ellebogen. Terecht tegen "een scheen met beide benen", maar ook dat kan aantallen verlagen. De automatische keurder zei nee (0c2b4a6).
- **Beide PR's nemen ook de schil van 16 dec mee**, die niet in de verkochte 1.2.30 zit. De keuring daarvan was nee: meer open randen in de STL's (72 naar 95) en nek 15 in plaats van 20 graden. Zelf vergeleken met de verkochte zip.
- Ze botsen in `rig.py` (proef met `git merge-tree`). De volledige toetsreeks draaide op geen van beide takken; 1275 draaide wel losse toetsen, 0 fouten.
- **Voor 1.2.31:** besluit over de schil, een PR tegelijk op main, reeks groen op 4.2, 5.2 en 5.3, telling op zes figuren plus D en E niet lager dan 1.2.30, `toets_zips.py`, changelog, meldingen en beeld keuren.
## Zonder code: betere uitleg (concept, nog keuren)
Op /click-joints/vroid/ staat dat een lange rok of jas over de heupen het probleem is. De wijde jurk kreeg juist beide heupen. Beter:
> **Pick clothes that show a gap between the legs.** Short skirts and dresses that end above the knee work best. Long coats and wide trousers join both legs into one piece, so Pro usually skips the knees and hips. Change the outfit in VRoid Studio before you export. A smaller Voxel won't fix this at 30 cm.
## Meetscript
`e19-meet-vroid.py` hiernaast. Eerst `--fase 1`, dan `--fase 2`; `--plan` toont de lijst. Fase 3 (24 runs) zet main, 1276 en 1275 naast 1.2.30. Fase 4 (42 runs) doet 250, 300 en 400 mm met 0,5, 0,62 en 0,8. Figuren staan klaar in `dortus-uitgaven/e19-vroid-2412/vrm`. Slot, hervatten, tijdslimiet en tabel zijn getest met een nep-Blender; **het Blender-deel zelf nog niet**, dus begin met `--fase 1 --alleen D` (hoort 9 te geven). Het wacht op 4,5 GB vrij geheugen; om 03:40 was er 2,6 GB vrij.
