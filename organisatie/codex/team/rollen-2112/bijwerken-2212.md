# Bijwerken van Click Joints Pro 1.2.8 naar 1.2.30

22 december. **Geslaagd in Blender 5.3.0 op Linux.** Beide pakketten als extensie met dezelfde id click_joints in dezelfde lokale bibliotheek user_default. Eén actieve installatie na bijwerken. Geen verwijdering of herstart nodig in deze proef. Geen test van andere bibliotheken, handmatige installaties, andere systemen of gelijktijdige installatie van Free.

## Kort voor de mail

Save a copy of your .blend first. In Blender, go to Edit > Preferences > Get Extensions, open the top-right menu and choose Install from Disk. Select the Pro 1.2.30 ZIP in the same local repository as before. Reopen the copy, select the part you want to cut and export to an empty folder.

## Herkomst en stappen

- De [uitgiftenotitie](https://github.com/thijsduinhouwer2002-coder/dortus-hq/commit/239b0632) verwijst naar [run 45526260663](https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/45526260663). Het oorspronkelijke Pro-artefact was daar niet meer beschikbaar. Pro 1.2.8 lokaal opgebouwd uit [dezelfde bronrevisie](https://github.com/thijsduinhouwer2002-coder/dortus-hq/tree/95a72a47/producten/blender-gewrichten) met PRO_VERSIE=1.2.8 en e2e/maak_zip.sh betaald, alleen uitvoerpad aangepast. Voor 1.2.30 komen 66 van 67 bestanden overeen met de [winkelcontrole](pro-1230-sha256.txt), inclusief alle Python-code. Alleen blender_manifest.toml verschilt. Geen van beide originele winkelzips als geheel geverifieerd.
- Twee afzonderlijke lege Blender-profielen. Via de operator achter Install from Disk, bpy.ops.extensions.package_install_files, inschakelen aan, standaardinstellingen. Achtergrondproef, geen muisbediening. Per proef in 1.2.8 een gesloten T-figuur van 300 mm gebruikt. Alleen de mesh uit het voorbeeldscript van de latere versie gegenereerd. Alle oude sneden en de eerste export met 1.2.8.
- Opslaan als old.blend. Exporteren in lege map. Zonder afsluiten 1.2.30 installeren. Blender meldt Reinstalled "click_joints". Eén manifest met versie 1.2.30 en één actieve module bl_ext.user_default.click_joints. De eigenschap Opening en de operator voorbeeld kwamen direct beschikbaar. Het oude bestand weer openen, exporteren, Exploded view uit, de romp selecteren, nek toevoegen met Ball en Auto, opnieuw exporteren in aparte map.
- Na volledige herstart met hetzelfde profiel en zonder herinstallatie het ongewijzigde 1.2.8-bestand opnieuw openen en dezelfde stappen herhalen.

| Opgeslagen in 1.2.8 | STL vóór | Na update | Met nieuwe nek | Na herstart oud / met nek |
|---|---:|---:|---:|---:|
| Twee kogelgewrichten bij de knieën | 3 | 3 | 4 | 3 / 4 |
| Eén kniescharnier van 135° | 2 | 2 | 3 | 2 / 3 |

Alle oorspronkelijke STL’s waren na openen bytegelijk via SHA256, zowel vóór als na herstart. Na de neksnede bleven de losse onderbenen bytegelijk en werd de romp in tweeën verdeeld. Bij herhaling van de nieuwe snede verschilden bestandsbytes, maar de coördinaten en driehoeken per deel waren gelijk, onafhankelijk van volgorde.

**Valkuil bij selectie.** Het actieve object na het laden kan een onderbeen zijn. Bij de cursor op de nek gaf dat Too thin. Eerst de romp selecteren. In de tweede proef weigerde 1.2.8 al vóór de update een extra nabijgelegen kogel met Too close. Er was dus één oud scharnier in dat bestand. Geen bewijs voor fysieke passing of het automatisch vernieuwen van bestaande geometrie.
