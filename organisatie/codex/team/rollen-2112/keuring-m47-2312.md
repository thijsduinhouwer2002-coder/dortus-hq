# Keuring M47 · Click Cuts: 3MF wordt STL · wo 23 dec 2026, 08:59 NL, aparte keurder
**Uitslag: GOEDGEKEURD met `keuring-m47.patch` en de zinnen hieronder.** Die patch is compleet en vervangt `m47-3mf-2312.patch`; niet allebei toepassen. M47 miste twee winkelbeelden en één beeld op de site die ook 3MF noemen. Alles GEZIEN op 23 dec, tenzij anders vermeld.

## Bewijs
- Zelf nageteld met exacte breuken: `testblok/fit_test_block.3mf` heeft **66 platte driehoeken op 1.724**, de STL van hetzelfde blok 0. Alle randen sluiten. `fit_test_pins.3mf` heeft er 0. Dit bestand komt uit een oudere versie; de tellingen van 1.1.21 (zwaard en helm) zijn van Codex en heb ik niet herhaald.
- In de code van 1.1.21 toetst `drie_mf.py` alleen het aantal driehoeken en de diagonalen, geen oppervlak. STL is de beginstand (`eigenschappen.py` regel 100).
- Niet bewezen is dat een slicer erover struikelt. Schrijf dus nergens "kapot".

## Wat ik verbeterde in de patch
| Plek | Was in m47 | Nu | Waarom |
|---|---|---|---|
| /click-cuts/ | waarschuwing over platte driehoeken op 3 plekken | 1 keer, in de uitleg van de instellingen | eerlijk op de plek waar je kiest, niet onnodig ongerust |
| /click-cuts/, "Where are my files?" | alleen een waarschuwing | "Exported as 3MF before? Export again as STL and load all the parts into your slicer together." | wie al kocht weet wat hij moet doen |
| en + ja, specificaties | lange waarschuwing | "one file per part, plus the pins" / "ピンも STL" | een lijst met feiten |
| en + ja, privacy | "as STL or 3MF" vergeten | formaat weg, zin blijft waar | paste niet bij de rest |
| ja, 4 zinnen | stroef ("面積のない平らな三角形", "STLでmm単位に") | "面積がゼロの三角形", "mm単位のSTLで" | gewoner Japans; niet door een moedertaalspreker gelezen |
| `sitemap.xml` | niet aangepast | /click-cuts/ en /ja/click-cuts/ op 2026-12-23 | de 5 gidsen stonden al op vandaag |

**Past:** ja, op 29c395e, de nieuwste lokale HEAD. Daar zit de aanpassing van M42 al in, dus `m42-bezoek-2312.patch` niet meer toepassen. 8 bestanden, 20 regels, LF; JSON en sitemap lezen goed. Niet in een browser bekeken.

## Winkelteksten (vervang alleen deze regel)
**Gumroad**, stap Export (het woord Export blijft vet):
<<<GUMROAD
Export one STL per part, plus the pins. Keep the format on STL (the default). Print, then glue in number order.
GUMROAD>>>
**itch**, regel "Export all parts and pins as STL or 3MF":
<<<ITCH
Export all parts and pins as STL in millimeters. Wrong unit is caught at once, with Convert to mm.
ITCH>>>
**BOOTH** (9304014), punt Export:
<<<BOOTH
・Export（書き出し）：パーツごとに1つのSTLファイルを書き出します。ピンもSTLです。形式はSTL（初期値）のままにしてください。単位は常にmmです。単位が違うときはすぐにわかり、「Convert to mm」で直せます。
BOOTH>>>

## Beelden die M47 miste
- **BOOTH en itch: beeld "Every part fits your bed" weghalen**, in dezelfde ronde als de tekst. Er staat "writes one 3MF, ready for your slicer". itch: tweede bestand (`.../original/C21Vn9.jpg`). BOOTH: `a2d0b5a2-700d-4c70-8b45-bf309d538180.jpg`. Er blijven genoeg beelden over; geen nieuw beeld nodig.
- **dortus.com `click-cuts/panel.jpg`** zegt bij stap 3 "STL or 3MF, in millimeters". Dat is waar (de keuze bestaat) en houdt niets tegen; bij een volgende beeldronde "STL, in millimeters" van maken.
- Gumroad: geen 3MF in de beelden. Video's niet bekeken.

## Wie al kocht
Die mist één beloofd gemak: één bestand met alles al op het bed gelegd. De knop zit er nog, maar we raden hem nu af. Alle delen en pinnen komen wel als STL mee, en wie niets veranderde kreeg al STL. Geen rondmail; alleen bij een vraag:
<<<ANTWOORD
Please use STL for now. The 3MF export in Click Cuts can write triangles with no area, and we have not confirmed how every slicer handles them. Set Format to STL in More settings, step 4, export again, then load all the STL files into your slicer together and use its arrange function. You do lose the ready-made bed layout that the 3MF gave you, and I am sorry about that.
ANTWOORD>>>
Noemt iemand dat ene 3MF-bestand als reden van de koop, bied dan zijn geld terug aan (beslist de hoofdchat). Beloof geen datum voor een reparatie.

## Niet gekeken
Superhive, Jinxxy, ArtStation en CGTrader, en de handleiding in de zip.
