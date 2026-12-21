# LAAG-2112-N1 · verdwijnt of sluit een gewricht ongemerkt na het slicen? · 21 dec 2026

## Conclusie
**Twee goede gevallen gevonden.** Het probleem bestaat: 2019 (PrusaSlicer) en 2023 (Bambu Studio), ander persoon, ander model, andere draad. Beide makers zagen het pas toen het geprinte deel vastzat, en vonden daarna de oorzaak in het voorbeeld van de slicer.

**Maar het bewijs voor een product is zwak.** In beide gevallen was de samengesmolten plek in het gewone voorbeeld te zien, en de oplossing was gratis: één instelling of één menukeuze. In zes andere bronnen wijst de maker de plek gewoon aan in de slicer. Beide gevallen gaan over een spleet die dichtloopt. Een kogelgewricht of een heel gewricht dat verdwijnt en pas na de print wordt ontdekt, vond ik niet.

Advies aan Codex: geen los product op dit bewijs. Hooguit een kleine Pro-controle, als N2 en N4 dat steunen.

Alle bronnen gelezen met curl op 21 dec. GEZIEN betekent: ik las de tekst zelf. Wat de maker beweert is DERDEN, niet door ons nagemeten. De plaatjes in de draden heb ik niet geopend.

## Geval 1 · Bambu Studio, 13 mei 2023 (sterkst)
Link: https://forum.bambulab.com/t/bambu-studio-addin-a-join-print-in-place-parts/13037
| Vraag | Antwoord |
|---|---|
| Wat ging mis | Print-in-place-deel, gedownload STL, op een X1C. De slicer maakte een verbinding tussen twee losse delen (DERDEN) |
| Hoe ontdekt | Na de print, de dag ervoor: "impossible to get the individual parts to move". Pas daarna keek de maker in Bambu Studio en zag de verbinding (GEZIEN) |
| Handwerk | STL omgezet naar een solid, in Shapr3D gecontroleerd dat de delen los waren, als twee STL's bewaard, in de slicer weer samengezet, opnieuw geprint: werkte. Na een tip bleek Slice gap closing radius naar 0,03 genoeg om zonder verbinding te slicen |
| Kosten | Eén mislukte print en één herprint. Uren en grammen staan er niet bij |

## Geval 2 · PrusaSlicer 2.1, 6 oktober 2019
Link: https://forum.prusa3d.com/forum/prusaslicer/incorrectly-reading-stl-during-slice (zelfde maker, zelfde geval op GitHub, telt niet apart: https://github.com/prusa3d/PrusaSlicer/issues/3043)
| Vraag | Antwoord |
|---|---|
| Wat ging mis | Print-in-place gelede staart van Thingiverse, MK3S, 0,20 mm. De slicer verbond de wanden van twee delen, vanaf laag 17 tot 37 (DERDEN) |
| Hoe ontdekt | Eén gewricht bewoog niet, "resulting in the part breaking every time". De tekst noemt daarna pas het laag voor laag bekijken. Dat dit ook de volgorde was, is mijn lezing (GOK, aannemelijk) |
| Handwerk | Doorsnede in Fusion 360 gemaakt, verschillende instellingen geprobeerd. Oplossing na een tip: Split to objects. Split to parts hielp niet |
| Kosten | Meerdere gebroken prints ("every time"). Aantal, uren en grammen staan er niet bij |
| Kanttekening | Een lid van GitHub verwachtte in 2020 dat de spleet bij het printen toch dicht zou gaan. Of de print na de oplossing bewoog, meldt de maker niet |

## Bijna, telt niet mee
| Datum | Link | Waarom niet |
|---|---|---|
| 8 jul 2026 | https://github.com/Ultimaker/Cura/issues/21703 | Tolerantietest vastgeprint in Cura, oorzaak Horizontal Expansion 0,125. Teststuk, geen gewricht, en onduidelijk of het voorbeeld vóór of na de print bekeken is |
| 5 jul 2022 | https://github.com/prusa3d/PrusaSlicer/issues/8460 | Klem met mechaniek, spleet dicht met Arachne. Niet duidelijk of er al geprint was |
| 24 nov 2024 | https://forum.bambulab.com/t/115650 | Scharnieren van een graafmachine vast na de print. Niet aangetoond dat de slicer het deed; advies was XY-compensatie |
| 1 nov 2023 | https://community.prusa3d.com/t/print-in-place-hinges-dont-swivel/55974 | Meerdere scharnieren vast. Oorzaak te krap ontwerp (rond 0,1 mm), opgelost met 0,2 mm extra. Een voorbeeldcontrole had dit misschien niet getoond |

## Tegenbewijs: de slicer liet het duidelijk zien
Niet elke bron zegt of er al geprint was. Nummer 182 kan ook na een mislukte print zijn ontdekt.

| Datum | Link | Wat |
|---|---|---|
| 24 apr 2026 | https://forum.bambulab.com/t/slicer-fusing-parts-with-small-gaps/251065 | Zag de dichte spleten na het slicen, vond dezelfde dag zelf de instelling (0,049 naar 0,01) |
| 19 dec 2025 | https://github.com/prusa3d/PrusaSlicer/issues/15091 | Beam Interlocking vult scharnierspleten; aan te wijzen door de lagen te bekijken |
| 18 jan 2025 | https://github.com/supermerill/SuperSlicer/issues/4516 | Scharnier weg bij schaal 85%, gezien door het gesliced beeld met 100% te vergelijken |
| 14 mei 2023 | https://github.com/Ultimaker/Cura/issues/15518 | Spleet in een knijper weg na Slice, direct gezien |
| 29 aug 2022 | https://github.com/bambulab/BambuStudio/issues/182 | Scharnier dicht, in het voorbeeld aangewezen. Bambu zegde toe de instelling zichtbaar te maken |
| 21 mrt 2021 | https://github.com/prusa3d/PrusaSlicer/issues/6245 | Scharnier 3 tot 4 lagen vast, gezien in de G-code. Bleek een fout in het eigen ontwerp |

## Wat dit zegt over een controle
- Voor: één draad noemt het zoekwerk zelf. Op 17 dec 2023 vroeg iemand om een röntgenbeeld, omdat steeds opnieuw slicen om de gewrichten te controleren tijd kost ("time is heavily wasted"). In 2025 gaf iemand een gratis omweg: doorzichtig filament kiezen. https://forum.bambulab.com/t/42601
- Tegen: de slicer waarschuwt in geen van deze bronnen uit zichzelf, maar toont het wel aan wie kijkt.
- Grens: dichtslaan door deze instelling speelt bij spleten tot ongeveer 0,1 mm (twee keer 0,049; meting van derden: https://github.com/Maik-0000FF/FinSnap/issues/110). Horizontal Expansion en Beam Interlocking kunnen ook ruimere spleten sluiten. Eerst nagaan of onze eigen speling hier ooit onder komt.

## Grenzen van het zoeken
Reddit en reacties op Printables zijn niet gelezen (geblokkeerd of 403, niet omzeild). Gezocht op GitHub, de fora van Bambu en Prusa, en via WebSearch. Twee gevallen zeggen niets over hoe vaak dit voorkomt. Nog nodig: kruiscontrole door een andere rol.
