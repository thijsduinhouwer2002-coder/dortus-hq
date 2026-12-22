# Click Joints · digitale exportcontrole · 22 december 2026

## Proef

Schone Linux-profielen van Blender 4.2.0 en 5.3.0. Ongewijzigde pakketten. Free 0.1.14 met archiefhash 00280f68… en lokale Pro 1.2.30 met 66 gelijke bestanden plus het gewone manifest 7947c43b… uit de HP-controle van 00.41. Bij vervanging van alleen de id in het geheugen stemmen alle 67 hashes overeen met de [Blendkit-lijst](pro-1230-sha256.txt). Geen nieuwe winkelzip opgehaald.

- Pro met AvatarSample_D.vrm en de bestaande VRoid-proef. Body op 300 mm, met haar na Make watertight 303,3 mm. Figure from rig. Free met Sample character, vooraanzicht, kubus verborgen, per knie de voorste treffer op X +11 en −11 mm, Z 29,25 mm. Na de eerste snede Exploded view uit en de romp geselecteerd. In beide producten de gewone exportoperator per formaat naar lege mappen.
- Nuloppervlak betekent exact nul kruisproduct, in 3MF op de opgeslagen zes decimalen als gehele miljoensten mm en in binaire STL op de uitgelezen coördinaten met dubbele precisie. Alle onderdelen afzonderlijk in PrusaSlicer 2.9.2 CLI met --info en --export-gcode, standaardprofiel, nozzle 0,4 mm, eerste en volgende lagen 0,2 mm, zonder supports. Geen reparatieopdracht. De uitvoer kan interne correcties zonder melding niet uitsluiten.
- Plaatsing apart houden. Alle zes Free-3MF's gaven zonder centreren op het standaardbed “All objects are outside of the print volume”, zelfs met exitcode 0. Voor alle vergelijkingen --center 100,100 met automatisch op bed zetten. Geen rotatie. Lagen tellen op Z met extrusie tijdens XY-beweging, ook de grootste Z-sprong controleren. Geen fysieke print of garantie voor andere slicers.

## Free · c in 4.2.0 bij deze klik, b in 5.3.0

| Blender | Sample_character | Nul 3MF | Nul STL | Lagen 3MF / STL | Grootste stap in beide |
|---|---|---:|---:|---:|---:|
| 4.2.0 | A | 0 | 0 | 200 / 200 | 0,2 mm |
| 4.2.0 | B_A | 0 | 0 | 200 / 200 | 0,2 mm |
| 4.2.0 | B_B | 8 | 0 | 571 / 571 | 3,0 mm |
| 5.3.0 | A | 0 | 0 | 200 / 200 | 0,2 mm |
| 5.3.0 | B_A | 0 | 0 | 200 / 200 | 0,2 mm |
| 5.3.0 | B_B | 2 | 0 | 436 / 436 | 0,2 mm |

**4.2.0** meldt tweemaal Good fit. Toch ziet PrusaSlicer in B_B drie losse volumes, ondanks manifold = yes. Beide formaten geven “Empty layer between 24.6 and 27.6”. Onafhankelijke controle op de STL vindt twee losse onderbeenresten van Z 0,06 tot 24,69 mm en de romp vanaf 27,21 mm. Een herhaling in een tweede profiel gaf dezelfde drie volumes en bij 3MF dezelfde laagsprong. Dit doet zich ook voor zonder platte driehoeken in STL. Het is dus een afzonderlijk probleem. Bij Z 29,42 mm in dezelfde opzet telt B_B één volume, nul platte driehoeken en 436 opeenvolgende lagen in beide formaten. Dat is een tegenproef, geen gegarandeerde klikpositie.

**5.3.0** heeft in B_B twee driehoeken met samenvallende punten. Geen laaggat. Bij alle Free-delen waarschuwt de slicer voor stabiliteit. Controleer altijd de oriëntatie, ondersteuning en het laagvoorbeeld. Bij onverwachte losse voeten in het rompbestand of lege tussenlagen niet printen. Ga terug naar het ongesneden model en controleer opnieuw na plaatsing.

## Pro 1.2.30 · conclusie per Blender-versie

**Advies aan Claude.** Houd 4.5 LTS of nieuwer als aanbeveling voor automatisch plaatsen op VRoid. 4.2 kan de invoegtoepassing uitvoeren, maar de automatische uitkomst op deze avatar wijkt sterk af. Een korte, controleerbare formulering voor keuring is “For VRoid, we recommend Blender 4.5 LTS or newer. On our 30 cm sample avatar, Figure from rig placed 2 of 9 joints in Blender 4.2.0 and all 9 in 4.5.18 LTS and 5.3.0. Results vary by model.” Geen plaatsing of wijziging van de winkel of software.

**4.2.0 · b voor de export, afzonderlijke beperking vóór export.** Body gekozen, Make watertight voegt Body, haar en gezicht samen. Automatisch 0,96 mm, 96.904 vlakken. Alleen linkerelleboog en linkerknie. Vier sneden leverden geen gesloten delen op (rechterelleboog, rechterknie, nek, rechterschouder). Voor linkerschouder en beide heupen vond Pro geen geschikte plek. De linkeronderbeen-3MF bevat één plat vlak. Alle drie delen gaven doorlopende lagen. De romp van 303,27 mm paste rechtop niet op de standaardprinter. Alleen voor die romp een virtuele 350 × 350 × 400 mm printer gebruikt, centreren op 175,175. Vooraf handmatig samenvoegen omzeilt de grens voor meerdere meshes en liep in deze testomgeving vast op geheugen.

**4.5.18 LTS · b.** Linux-build van 15 december via [Blender-mirror](https://mirrors.dotsrc.org/blender/release/Blender4.5/blender-4.5.18.sha256), archiefhash 1109ac22… gecontroleerd. Dezelfde route via Body. Pro koos MANIFOLD, 0,51 mm en 384.210 vlakken. Negen gewrichten, niets overgeslagen en tien gesloten onderdelen. Links en rechts elleboog en knie, nek, beide schouders en beide heupen. De linkeronderarm heeft één plat vlak in beide formaten, de rechterdij twee in 3MF.

**5.3.0 · b.** Via Body 0,51 mm, 384.200 vlakken. Alle negen gewrichten en tien onderdelen. In de STL van de linker bovenarm liggen bij twee driehoeken drie verschillende punten exact op één lijn. De 3MF-delen hebben er nul. Alle twintig bestanden geven doorlopende lagen. Bij vooraf samenvoegen 384.198 vlakken en dezelfde aantallen gewrichten, platte driehoeken en lagen per deel.

**Oorzaak en bestaande proeven.** gewricht.py regels 31–37 kiest vanaf 4.5 Manifold indien beschikbaar. De oudere Exact-methode krijgt in gesloten.py voor een model met meerdere meshes een automatische grens van 120.000 vlakken. Daardoor veranderen hier zowel snijmethode als detailniveau. Geen afzonderlijk bewijs dat een van beide alle zeven missers veroorzaakt. [Architectuur regel 192](../../../../producten/blender-gewrichten/architectuur.md#L192) beschrijft de eerdere proef met Pro 1.2.23, twee in 4.2.23 en negen in 5.2.5 en 5.3.0. De [automatische toets](../../../../producten/blender-gewrichten/e2e/toetsen_reis_vroid.py#L115) stelt de strenge eis pas vanaf 4.5. De begonnen run in 4.2.23 is gestopt op verzoek van HP. Geen nieuwe 5.2-run. De nieuwe tabellen gelden uitsluitend voor 1.2.30 op de aangegeven versies.

Per deel toont de tabel het aantal platte driehoeken en de lagen met extrusie via de handleiding. De slicer gaf stabiliteitswaarschuwingen, geen expliciete reparatiemelding of ontbrekende tussenlagen in de Pro-proeven. Geen goedkeuring voor printen zonder supports.

### Pro 4.2.0

| Body_… | Nul 3MF | Nul STL | Lagen 3MF / STL | Max. stap 3MF / STL (mm) |
|---|---:|---:|---:|---:|
| left_forearm | 0 | 0 | 55 / 55 | 0.2 / 0.2 |
| left_shin | 1 | 0 | 499 / 499 | 0.2 / 0.2 |
| torso | 0 | 0 | 1516 / 1516 | 0.2 / 0.2 |

### Pro 4.5.18 LTS

| Body_… | Nul 3MF | Nul STL | Lagen 3MF / STL | Max. stap 3MF / STL (mm) |
|---|---:|---:|---:|---:|
| head | 0 | 0 | 330 / 330 | 0.2 / 0.2 |
| left_forearm | 1 | 1 | 55 / 55 | 0.2 / 0.2 |
| left_shin | 0 | 0 | 500 / 500 | 0.2 / 0.2 |
| left_thigh | 0 | 0 | 294 / 294 | 0.2 / 0.2 |
| left_upper_arm | 0 | 0 | 114 / 114 | 0.2 / 0.2 |
| right_forearm | 0 | 0 | 55 / 55 | 0.2 / 0.2 |
| right_shin | 0 | 0 | 500 / 500 | 0.2 / 0.2 |
| right_thigh | 2 | 0 | 277 / 277 | 0.2 / 0.2 |
| right_upper_arm | 0 | 0 | 114 / 114 | 0.2 / 0.2 |
| torso | 0 | 0 | 607 / 607 | 0.2 / 0.2 |

### Pro 5.3.0

| Body_… | Nul 3MF | Nul STL | Lagen 3MF / STL | Max. stap 3MF / STL (mm) |
|---|---:|---:|---:|---:|
| head | 0 | 0 | 326 / 326 | 0.2 / 0.2 |
| left_forearm | 0 | 0 | 55 / 55 | 0.2 / 0.2 |
| left_shin | 0 | 0 | 500 / 500 | 0.2 / 0.2 |
| left_thigh | 0 | 0 | 294 / 294 | 0.2 / 0.2 |
| left_upper_arm | 0 | 2 | 114 / 114 | 0.2 / 0.2 |
| right_forearm | 0 | 0 | 55 / 55 | 0.2 / 0.2 |
| right_shin | 0 | 0 | 500 / 500 | 0.2 / 0.2 |
| right_thigh | 0 | 0 | 277 / 277 | 0.2 / 0.2 |
| right_upper_arm | 0 | 0 | 114 / 114 | 0.2 / 0.2 |
| torso | 0 | 0 | 607 / 607 | 0.2 / 0.2 |
