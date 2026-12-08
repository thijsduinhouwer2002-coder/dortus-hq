# Nakeuring scharnierdoos en mailvak, 2026-12-08, Lotte
Wat ik keurde: dortus tak `webtool-scharnierdoos` aa4238a (alleen de tekstfix) en tak `webtool-mailvak` 9e6f596 (alleen de moet- en kanpunten uit mijn eerste keuring). Issue dortus-hq#1173.
Akkoord: ja (beide)

## Scharnierdoos /tools/hinge-box/
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Moet gedaan: zin over printen is nu letterlijk wat we maten ("Apart from the top of the small pin hole, nothing overhangs more than 45 degrees, so the parts are made to print without support."). Geen belofte meer over "most printers". | feit (diff 3bed30c..aa4238a) | hoog |
| 2 | Kan 1 gedaan: "opens to 180 degrees, flat behind the box, without touching it" klopt met mijn eigen draaiproef (overlap nul van 0 tot 180 graden). | feit | hoog |
| 3 | Lokaal in Chromium 390 en 1366: geen consolefouten, scrollbreedte gelijk aan scherm, nieuwe zin staat op de pagina. /tools/ toont kaarten voor gewricht-maker en scharnierdoos, sitemap heeft hinge-box. | feit (GEZIEN) | hoog |
| 4 | Voegt schoon samen met main en met de mailvak-tak (git merge-tree). | feit | hoog |

## Mailvak na download in de knipper
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Moet 1 gedaan: `pagina` komt nu uit `#probuy` en is gelijk aan de koopknop. Gemeten na echte download: /tools/split/ geeft `tools-split`, /tools/split/prusa-mk4/ geeft `tools-split-mk4`; op a1-mini en ender-3 staat `tools-split-a1-mini` en `tools-split-ender-3` op `#probuy`. | feit (GEZIEN) | hoog |
| 2 | Moet 2 gedaan: tekst "One short email when Dortus releases a new tool or a big update. Nothing else..." past bij wat dezelfde Kit-lijst op /click-joints/ belooft. | feit | hoog |
| 3 | Kan gedaan: vak staat direct onder `#pro` (Click Cuts-blok), knop is btn-line. Op 390 breed blijft de betaalde link boven het vak, geen horizontale scroll, geen consolefouten. | feit (GEZIEN, screenshot) | hoog |

## Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top niveau? | 8 | Rustig vak, betaalde laag blijft eerst; scharnierdoospagina eerlijk en duidelijk. |
| Zelf gebruiken? | 8 | Ja. |
| Thijs trots? | 8 | Ja. |

## Kan (mag later)
- Kop mailvak zegt "Hear about the next free tool", tekst zegt "a new tool or a big update". Kleine mismatch; bijvoorbeeld "Hear about the next tool".
- Privacy-pagina noemt de maillijst nog niet (was al zo).
