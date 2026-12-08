# Nakeuring gewricht-maker tools/joint/, 8 dec 2026, Lotte
Wat ik keurde: dortus commit 9153325 (tak webtool-gewricht), issue #1155 en #1154. Eerste keuring: `2026-12-07-webtool-kogelgewricht.md` (#1050). Alleen de moet-punten.
Akkoord: ja

## Deel A: de moet-punten
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Het gewricht kantelt nu. Eigen zwaaiproef (`producten/blender-gewrichten/webtool/zwaaiproef-lotte-16-richtingen.mjs`, manifold-3d 3.5.4, gewricht.js uit 9153325): kogeldeel om het kogelmidden gedraaid, 16 richtingen, elke 2 graden tot de stand. Overlap 0,0000 mm³ bij stand 20 en 30 voor: voorbeeldarm +Z en -Z, cilinder r9 x 80 +Z en -Z, kegel r12 naar r6 +Z en -Z, balk 60 x 20 x 14 overdwars (+X). Eindstop werkt: voorbij de stand +4 graden 0,2 tot 3,1 mm³, +10 graden 3,5 tot 40 mm³. Draaien om de as (90 graden): overlap 0. | Feit (GEZIEN) | hoog |
| 1b | Kogel blijft vast: kogeldeel 0,2 mm uit de kom trekken overlap 0, 0,4 mm al 0,09 mm³, 0,6 mm 2,3 mm³ (cilinder, stand 30). Zijwaarts 0,4 mm: 8,4 mm³. | Feit (GEZIEN) | hoog |
| 1c | STL's voorbeeldarm stand 30: beide waterdicht, winding klopt, 1 lichaam (trimesh). Genus 0 en 1 deel in alle gevallen hierboven. | Feit (GEZIEN) | hoog |
| 2 | Teksten kloppen nu met de proef: menu "30°/25°/20° each way", uitslag "Room to tilt 30 degrees in every direction before the parts meet (that is the stop)", kaart op /tools/ "room to tilt up to 30 degrees". Geen klik-, print- of AI-claim. | Feit (GEZIEN, pagina lokaal in Chromium) | hoog |

## Deel B: regels
Geen persoonsgegevens. Meetscript (umami op analytics.amami.dev) is hetzelfde als op de rest van dortus.com. Gumroad-link met utm_source=jointtool.

## Deel C: goed genoeg?
390 en 1366 bekeken (Playwright, voorbeeldarm): geen consolefouten, geen horizontale scroll, beeld boven het formulier op smal scherm.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Rustige pagina, 3D-beeld van de twee delen, uitleg in gewone woorden. |
| Zou ik het gebruiken? | 8 | Doet nu wat het belooft, met eindstop; gratis, niets geüpload. Eerst was dit 4 omdat het niet boog. |
| Trots? | 8 | Zelfde kantelbereik als de MakerWorld-generator en Pro (20 tot 30 graden). |

## Kan (mag later)
1. Op 390: na "Make joint" blijft het scherm bij de knop staan ("Done"), de downloadlinks staan nu boven het formulier en dus buiten beeld. Scroll na afloop naar de uitslag, of zet de links ook onder de knop.
2. Titel "add a ball joint to any STL": niet elk STL lukt (te dun, te dicht bij het eind). "to your STL" zoals de kop is eerlijker.
3. Nog geen print van dit gewricht gezien; de pagina beweert dat ook nergens. Eerste printfoto zou de pagina sterker maken.
