# LAAG-2112-N4 · Is een eigen laagcontrole overbodig naast de slicers? · 21 dec 2026, 22:39 NL

Rol N4 Concurrentie, tegenspreker (Claude-agent). Broncode en issues gelezen met curl. Geen slicer gestart, dus niets in de praktijk getest. Kruiscontrole staat open.

## Conclusie
1. **Stopadvies: niet bouwen als product en niet als verkooppunt van Pro.** Het verschil bestaat, maar ik vond niemand die ervoor betaalt en voor onze eigen export is het klein.
2. **Technisch is de controle niet overbodig.** Geen van de drie slicers wijst aan welke verbinding weg of dicht is. Dat moet de gebruiker zelf in de lagen zien.
3. **De spleethelft valt voor ons grotendeels weg.** Slicers vullen standaard alleen kieren onder circa 0,1 mm. Onze standaard is 0,20 mm en elk deel is een eigen bestand.

## Bronversies
| Slicer | Versie en datum (GEZIEN, GitHub-releases) |
|---|---|
| PrusaSlicer | 2.9.8, 10 dec 2026; ook 3.0.0-beta1, 16 dec 2026 |
| OrcaSlicer | 2.5.4, 14 dec 2026 |
| Bambu Studio | 02.09.02.65, 8 dec 2026 |

## Tabel (GEZIEN in de broncode van die versies, tenzij anders vermeld)
| Slicer | Dun onderdeel verdwijnt | Spleet loopt dicht | Wijst hij het zelf aan? |
|---|---|---|---|
| PrusaSlicer | Dunner dan [Minimum feature size](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.8/src/libslic3r/PrintConfig.cpp#L4042) (25% van de spuitmond) wordt niet geprint | [Kieren onder 2 x 0,049 mm](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.8/src/libslic3r/PrintConfig.cpp#L3275) worden gevuld | Alleen een [helemaal lege laag](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.8/src/libslic3r/GCode.cpp#L388), met hoogte en objectnaam. Ook [stabiliteit](https://github.com/prusa3d/PrusaSlicer/blob/version_2.9.8/src/libslic3r/Print.cpp#L1247): "Floating object part", "Thin fragile part". Spleet: nee |
| OrcaSlicer | [Zelfde grens](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.4/src/libslic3r/PrintConfig.cpp#L8710) | [Zelfde waarde](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.4/src/libslic3r/PrintConfig.cpp#L7303) | [Lege laag](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.4/src/libslic3r/GCode.cpp#L2479), met "may be too thin". Ook ["floating regions"](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.4/src/libslic3r/PrintObject.cpp#L982). Spleet: nee |
| Bambu Studio | [Zelfde grens](https://github.com/bambulab/BambuStudio/blob/v02.09.02.65/src/libslic3r/PrintConfig.cpp#L7755) | [Zelfde waarde](https://github.com/bambulab/BambuStudio/blob/v02.09.02.65/src/libslic3r/PrintConfig.cpp#L6508) | [Lege laag](https://github.com/bambulab/BambuStudio/blob/v02.09.02.65/src/libslic3r/GCode.cpp#L1764) en ["floating regions"](https://github.com/bambulab/BambuStudio/blob/v02.09.02.65/src/libslic3r/PrintObject.cpp#L1350). Spleet: nee |

- **De grens van 25%** hoort bij wandgenerator Arachne, in alle drie de standaard in de broncode (GEZIEN). Een printerprofiel kan anders staan (GOK).
- **Het gat:** de lege-laagmelding kijkt per object. Print er op die hoogte nog iets anders van hetzelfde object, dan blijft hij stil over een verdwenen pen (GEZIEN in de code). Is de pen een los deel, dan slaat hij wel aan als er daarboven weer geprint wordt.
- **Zwevende delen** worden alleen gemeld als ondersteuning uit staat, met de objectnaam en zonder plek of verbinding (GEZIEN). Een pen die halverwege wegvalt kan die melding geven, maar gewone overhang ook (GOK).
- **"Nee" bij spleet** betekent: niet gevonden in de slice-, G-code- en objectcode van deze versies en in de release notes die ik doorzocht. Geen bewijs dat het nergens staat.
- **Voorvertoning:** toont de banen per laag, dus een verdwenen of samengevoegd deel is te zien. Uitvloeiend plastic toont hij niet. Onze controle rekent met dezelfde banen en ziet dat dus ook niet (GOK).

## Sterkste bewijs tegen bouwen
- **[BambuStudio #182](https://github.com/bambulab/BambuStudio/issues/182), 29 aug 2022 (GEZIEN):** precies ons geval, een scharnierspleet die dichtging. De melder zag het in de voorvertoning. De oplossing werd een gratis instelling, geen waarschuwing.
- **Onze export:** "One 3MF file per part" en standaard 0,20 mm speling ([eigenschappen.py](../../../../producten/blender-gewrichten/click_joints/eigenschappen.py), GEZIEN). Losse delen worden niet door het vullen van kieren samengevoegd (GOK, niet getest).
- **Onze eigen passing** geeft al rood bij een wand onder 0,8 mm ([passing.py](../../../../producten/blender-gewrichten/click_joints/passing.py), GEZIEN). Veel dunne gevallen vallen dus al vóór de export op (GOK).
- **Orca kan dit gratis krijgen:** sinds [2.5.0-alpha](https://github.com/OrcaSlicer/OrcaSlicer/releases/tag/v2.5.0-alpha) (16 okt 2026) lezen Python-plug-ins de lagen en wanden (GEZIEN, [koppeling](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.4/src/slic3r/plugin/host/PluginHostSlicing.cpp#L299)). Een plug-in die gewrichten controleert vond ik niet.
- **Buren in Blender (DERDEN, via zoekresultaten):** [Gap Infill Inspector](https://superhivemarket.com/products/gap-infill-inspector) $15 draait Orca of Bambu op de achtergrond en tekent alleen gap infill op het model, dus dezelfde techniek. [Wall Thickness Checker](https://superhivemarket.com/products/wall-thickness-checker) $12 of $15 meet wanden. Van beide geen verkoopcijfer gevonden.

## Bewijs vóór, eerlijk erbij
- [Prusa-forum, 28 aug 2021](https://forum.prusa3d.com/forum/original-prusa-i3-mk3s-mk3-how-do-i-print-this-printing-help/part-of-the-print-disappeared-during-slicing) (GEZIEN): middendelen weg, pas na de print gemerkt. "Omission without warning is a bug IMHO." Antwoord: zet dunne wanden aan.
- [BambuStudio #5232](https://github.com/bambulab/BambuStudio/issues/5232), 13 nov 2024 (GEZIEN): lagen weg in dunne tanden, een gebruiker oppert een waarschuwing. Gesloten 15 dec 2026 wegens oude versie, zonder toezegging.

## Wat overblijft
- **Concreet verschil:** "linkerelleboog, laag 84 tot 91: pen ontbreekt" in plaats van zelf door honderden lagen schuiven. Alleen wij weten waar elk gewricht zit.
- **toets_slicer.py doet dit nog niet.** Hij vergelijkt twee versies in CuraEngine 4.13 en telt lagen met extrusie. Hij kent geen gewrichten en geen spleten, en draait niet op een van deze drie slicers (GEZIEN).
- **Wel houden:** als interne keuring van onze eigen kits. Dat kost niets extra.
- **Wat het advies omdraait:** kopers die uit zichzelf een verdwenen gewricht melden, of een betaalde slicecontrole met gedateerde reviews.

## Grenzen
Superhive blokkeert curl (Cloudflare); niet omzeild, dus prijzen daar niet zelf gezien. Issues doorzocht met acht zoekopdrachten, niet volledig. PrusaSlicer 3.0.0-beta1 alleen op de lege laag en stabiliteit nagekeken: beide bestaan nog.
