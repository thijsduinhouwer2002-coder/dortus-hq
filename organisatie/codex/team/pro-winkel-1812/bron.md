# PRO-WINKEL-1812: winkelbeelden Click Joints Pro met avatar D (vr 18 dec 2026)

Opdracht: `organisatie/codex/samenwerking/groei/pro-voorwerk-1812.md`, sectie "Winkel · avatar D". Ontwerp, geen vrijgave voor de winkel, niets geplaatst.

## Bestanden
| Bestand | Wat |
|---|---|
| `hoofdbeeld-390.png` (en `hoofdbeeld-780x976.png` voor scherpe schermen) | hoofdbeeld: "Click Joints Pro · Blender add-on" (17 px vet op 390), kop "Turn your VRoid avatar into jointed STL parts", één D uit elkaar (losse armen naast de romp, gouden gewrichten zichtbaar), pil "Digital preview". De 780-versie is iets vergroot uit de bron (517 px hoog) en dus zachter |
| `miniatuur-120.png` (en `miniatuur-480.png`) | alleen "Click Joints Pro" (15 px) en het bovenlijf van de uiteengetrokken D: haar, kraag, nekkogel, losse bovenarmen |
| `slicer-390.png` (en `slicer-780x976.png`) | tweede beeld "See the parts in the slicer": bouwvlak vergroot, D klein als referentie |
| `proef-telefoon.png` | mobiele proef: beide beelden op 390 px in een telefoonkader |
| `proef-miniatuur.png` | miniatuur op ware grootte en 4x vergroot (naaste buur) |
| `maak.py` | maakt alles opnieuw met PIL: `python organisatie/codex/team/pro-winkel-1812/maak.py` |

## Bronnen (GEZIEN)
- Hoofdbeeld en miniatuur (na keuring ronde 1): de uiteengetrokken D uit `ontwerp/pro-avatar-kit-d/beelden/kit-d-1920x1080.jpg` (Exploded view van de add-on, Blender-render van 6 dec, gegevens in `kit-d.json`). Uitgesneden (800,395 tot 1320,915); de paarse achtergrond is per rij geschat uit twee lege kolommen en weggehaald, verder geen bewerking.
- Slicerbeeld, kleine referentie: `ontwerp/pro-avatar-kit-d/beelden/proef/kit-d-figuur-r4.png` (Blender-render van 7 dec, commit 705da1959a, gegevens in `kit-d-r4.json`: Pro van main, 30 cm, 10 delen, 9 gewrichten, pose binnen het bereik van de add-on). Alleen bijgesneden en geschaald.
- Slicer: `ontwerp/pro-avatar-kit-d/beelden/kit-d-slicer.png`, onbewerkte schermafbeelding van de PrusaSlicer 2.7.2 G-code Viewer (commit e92b485712, verslag `producten/blender-gewrichten/proeven/kit-d-slicer.md`). Alleen bijgesneden (560,400 tot 1290,930) en vergroot. Onderschrift "PrusaSlicer 2.7.2 · MK4 · PLA · 0.2 mm layers" is letterlijk de zin die dat verslag eerlijk noemt.
- Avatar: AvatarSample_D, CC0. Op 18 dec met curl nagekeken: https://opengameart.org/content/vroid-studio-cc0-models noemt CC0 en de zip `avatarsample_d_0.zip`. Vastgelegd in `ontwerp/pro-avatar-kit-d/LEESMIJ.md` en in de workflows `printkit-d.yml` en `pro-avatar-figuur.yml`.
- Letters: Segoe UI (Windows), zoals in `organisatie/codex/team/pro-beeld/maak_omslag.py`. Geen AI-beeld, geen nieuwe render, geen Blender.

## Waarom geen "10 parts" op het slicerbeeld
Weggelaten. (1) In de opname staan de delen deels achter elkaar (romp, kop en bovenarmen overlappen; de tweede onderarm ligt achter de romp), dus niet alle 10 los herkenbaar. (2) De slicer-STL's komen uit release `printkit-d-30cm` van 6 dec; de figuur r4 komt uit een nieuwe kit van 7 dec, en Pro is sindsdien veranderd (open raakrand bij de kop, `organisatie/codex/team/pro-raakranden/oordeel.md`). Dat de huidige export precies overeenkomt is dus niet aangetoond.

## Keuring
Ronde 1 (`keuring.md`): nee, moet 1 geen delen of gewrichten zichtbaar, moet 2 heupvlek en lege linkerhelft, moet 3 blinde test. Opgelost: 1 en 2 door de uiteengetrokken D (vult de breedte, geen heupvlek van de pose). Moet 3 blijft open: blinde test pas voor de winkel, niet in deze opdracht. Nakeuring: `nakeuring.md`.

## Eerlijkheid
- "Digital preview" op beide beelden. Geen claim over printen, klikken of stevigheid. Het slicerbeeld zegt alleen dat de delen in een slicer staan.
- "The same avatar, posed in Blender": dezelfde AvatarSample_D, beide door Click Joints Pro gesneden (GEZIEN in de twee commits). Niet dezelfde export (zie boven); daarom geen "same parts".
