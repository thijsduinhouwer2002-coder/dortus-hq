# Plakkaart gratis Click Joints 0.1.4 (concept, Bram, 30 nov 2026)

**Nog niet plakken.** Eerst moet 0.1.3 vanavond live (plakkaart `plak-gratis-0.1.3.md`) en moet een moderator van extensions.blender.org 0.1.3 goedkeuren. Daarna zet ik 0.1.4 in elkaar op één tak, bouw de zips, laat Daan keuren en vul deze kaart aan met sha256 en releasenotes.

## Wat er in 0.1.4 komt (tot nu toe)

| Issue | Wat | Tak | Stand |
|---|---|---|---|
| #593 | Place joint met de cursor op de huid schuift het punt naar het midden van het lid en kantelt de as mee bij schuin kijken | `claude/blender-593` (96ba44e) | Daan ja (8, #646), e2e 46407734379 groen in 4.2.23, 5.2.3, 5.3.0 (GEZIEN) |
| #639 | Website in het manifest: `https://dortus.com/click-joints/?utm_source=blender&utm_medium=addon-prefs` | `claude/blender-639` (4cd0922, bovenop 0.1.3 = 6084c38) | toets_zips en toets_direct_zip lokaal 0 FOUT; stap "Extensie-zip valideren" groen in 4.2.23, 5.2.3, 5.3.0 (e2e 46470966140, GEZIEN); keuring Daan volgt |

**Let op bij samenvoegen:** `claude/blender-593` en `claude/blender-306` (de bron van 0.1.3) botsen (git merge-tree, 30 nov, GEZIEN). 0.1.4 begint dus op `claude/blender-639` (= 0.1.3 plus de link) en neemt #593 er met de hand bij. Versie naar 0.1.4 in het manifest en de sha van `blender_manifest.toml` in `e2e/toets_zips.py` opnieuw zetten.

## De nieuwe link (#639)

- Waar je hem ziet: in Blender, Preferences, Get Extensions of Add-ons, kaart Click Joints, knop "Website". En op extensions.blender.org bij de add-on (daar leest de site de website uit het manifest).
- Waarom: nu komt die klik binnen als "direct" en weten we niet hoeveel van de 473 gratis gebruikers (GEZIEN, Extensions 30 nov) naar dortus.com doorklikken. Met de utm ziet de Meter `utm_source=blender`.
- Mag dat: extensions.blender.org eist voor `website` een geldige URL van hooguit 200 tekens (DERDEN: `URLFieldValidator` in https://projects.blender.org/infrastructure/extensions-website/raw/branch/main/files/validators.py); deze is 74 tekens en slaagt in Django `URLValidator` (GEZIEN). Blender zelf eist alleen een niet-lege tekst zonder spaties eromheen (DERDEN: `blender_ext.py` in https://github.com/blender/blender, regel `("website", ...)`). In de add-on staat geen woord over Pro (regels 6.1 en 6.3).
- Na het plakken: de controle van 0.1.4 kijkt of de API van extensions.blender.org `utm_source=blender` in de website noemt, en een week later of de Meter bezoeken met `utm_source=blender` telt.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
