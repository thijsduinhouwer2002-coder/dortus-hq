# Flick Maker export: STL en 3MF

Gewoon JavaScript, zonder server en zonder bibliotheken. Alles is eigen code, dus er zit geen licentie van een ander in. Uit de slicers is niets gekopieerd: we lazen alleen hoe ze een bestand openen.

```js
import { naarSTL, naarSTLPerDeel, naar3MF, ExportFout } from './export/index.js';
const { delen } = ontwerp({ naam: 'Emma' });                    // uit de map kern
const stl = naarSTL(delen);                                     // Uint8Array, alles in een bestand
const los = naarSTLPerDeel(delen);                              // [{ naam, bytes }]
const mf  = await naar3MF(delen, { titel: 'Flick Emma', kleuren: ['#1F6FEB', '#F2F2F2'] });
```
Kleur per deel: `kleuren` op volgorde, of `deel.kleur`, altijd `#RRGGBB`. Elke kleur wordt een filament, hooguit 16. Klopt een model niet (gat, omgekeerd of dubbel vlak, geen oppervlak), dan komt er een `ExportFout` met uitleg in `regels` en geen bestand. Platte driehoeken worden eerst zonder gat weggewerkt. Een naam met 18.000 driehoeken kost op de HP ongeveer 1 seconde: roep het aan in de rekenwerker, niet in het scherm.

- `node toets.js`: alle toetsen, ook expres foute modellen. `node maak-voorbeelden.js`: de twee voorbeelden opnieuw maken.
- `python controle.py voorbeelden/flick-emma-3-kleuren.3mf voorbeelden/flick-emma.stl`: zelfde controle met de zip- en xml-lezer van Python.

## Wat is echt geopend (23 dec 2026)
| Programma | STL | 3MF |
|---|---|---|
| Bambu Studio, OrcaSlicer, PrusaSlicer, Cura | **nee** | **nee** |
| Eigen lezer | ja | ja |
| Python (zipfile, xml) | ja | ja |
| trimesh 5.2.2 | ja, dicht | nee, mist hier een hulppakket |
| Browser | nee, alleen Node 26 | nee, alleen Node 26 |

Er is geen slicer gevonden op de HP en er is niets geinstalleerd. **De filamentverdeling komt dus uit het lezen van de broncode, niet uit een proef.** Beloof 3MF pas als een mens of agent het voorbeeld heeft geopend en gesneden: 7 delen, 3 filamenten, 170 mm hoog, 46,2 mm breed.

## Waarom het bestand er zo uitziet
Gelezen in Bambu Studio `v02.09.02.65` en OrcaSlicer `v2.5.4`, de nieuwste uitgaven op 23 dec. "bbs_3mf" is `src/libslic3r/Format/bbs_3mf.cpp`, "Plater" is `src/slic3r/GUI/Plater.cpp`.

| Keuze | Reden | Waar |
|---|---|---|
| Een `m:colorgroup` per kleur | OrcaSlicer bewaart per groep alleen de laatste kleur en kijkt niet naar `pindex` | Orca bbs_3mf regel 3947 en 2308 |
| Voorvoegsel letterlijk `m:` | beide zoeken op de tekst `m:colorgroup` | Bambu bbs_3mf 201, Orca bbs_3mf 258 |
| Ook `Metadata/model_settings.config` met naam en `extruder` per deel | OrcaSlicer kijkt voor kleur alleen naar het geheel, niet naar de onderdelen; dit bestand leest hij wel, ook als het niet van hemzelf komt | Orca bbs_3mf 2088, 5436, 5468; Bambu bbs_3mf 2364, 5887, 5917 |
| Een geheel met onderdelen, niet losse voorwerpen | de schalen moeten in elkaar blijven staan | 3MF Core 4.2 |
| Geen kleur op het geheel zelf | dat verbiedt de norm | [3MF Core](https://github.com/3MFConsortium/spec_core/blob/master/3MF%20Core%20Specification.md) hoofdstuk 4 |
| Dicht, zelfde draairichting, naar buiten, oppervlak groter dan nul | eisen van de norm | 3MF Core 4.1 |
| `Application` is "Flick Maker" | begint die met "BambuStudio-" of "OrcaSlicer-", dan verwachten ze een heel project | Bambu bbs_3mf 4629, Orca bbs_3mf 4175 |

**Wat de koper volgens die code ziet**
- Bambu Studio: een kleurvenster en de melding "The 3mf is not from Bambu Lab, load geometry data and color data only" (Plater 13376 tot 13398).
- OrcaSlicer: elk deel krijgt zijn eigen filamentnummer en ontbrekende filamenten komen erbij, maar **in kleuren die Orca zelf kiest** (Plater 9375 tot 9394). De koper zet de kleur dus zelf goed.
- PrusaSlicer en Cura: niet bekeken. Verwacht daar geen kleuren; geef STL per deel.

## Grenzen
- De naam op de greep zit in de kern vast aan de greep en kan dus geen eigen kleur krijgen.
- STL kent geen eenheid, naam of kleur. De getallen zijn mm.
- De 3MF schuift het geheel naar 10 mm van de hoek, via `transform`. De punten zelf blijven gelijk aan het ontwerp.
- Of delen elkaar raken wordt hier niet getoetst; dat hoort in de kern.
