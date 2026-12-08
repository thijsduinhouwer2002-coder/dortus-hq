# Nakeuring TikTok 'Will it fit your printer? Part 1' versie 2 (#1240), di 8 dec 2026, Lotte
Wat ik keurde: `groei/tiktok/fit-1/film-stil.mp4` en `eerste-beeld.png` (commit 4b98ccd), rauw/rijen.json, alleen de punten uit Daan's keuring #1218.
Akkoord: ja voor de film; beeld 1 pas plaatsen na blinde test GESLAAGD op versie 2 (zie B1). Dat is een automatische check, geen nieuwe keuring.

Hoe bekeken: ffprobe (1080x1920, 30/1, 15,03 s, alleen beeld), beeldvel 1 beeld per seconde, eerste beeld v1 (12e1c5b) en v2 naast elkaar met Read. Commit a1b2efa en de keuring fit-maten van Webtool gelezen.

## Punten uit #1218
| # | Punt | Uitslag | Bewijs |
|---|---|---|---|
| C1 | X1 / P1 250 hoog in knip.js | Opgelost op een andere manier: Webtool houdt 250 met reden (Bambu Studio en OrcaSlicer geven X1/P1 printable_height 250, GEZIEN door de keurder van Webtool via raw.githubusercontent.com) en zet een FAQ op /tools/fit/. Ik vind dat juist: de checker toont wat de slicer van de klant toelaat | a1b2efa, `producten/blender-splitser/webtool/keuring/2026-12-08-fit-maten.md` |
| C2 | Beat 'fits when turned' met echte uitslag | Opgelost: pop 240 mm, Prusa MK4 (220 hoog) "Fits when turned", liggend in beeld van 7 tot 10 s; X1 / P1 nu "Fits". Lijst in beeld gelijk aan rauw/rijen.json | beeldvel, rijen.json (GEZIEN) |
| C3 (kan) | Ondertitel bedekt H2D-rij | Opgelost: alle 9 rijen leesbaar in elk lijstbeeld | beeldvel |
| C4 (kan) | Leeg formulier te lang | Opgelost: formulier alleen rond 2 s, op 3 s staat de lijst er | beeldvel |

## Wat er verder opviel
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| B1 | Beeld 1 is veranderd tegenover de geteste versie 1: band "Free, in your browser" staat nu hoger en dekt de vloer van de doos en de voeten af, de pop is kleiner, de lijst toont X1 / P1 "Fits" en de H2D-rij. Vraag, label, printer en kleur zijn gelijk. Daan schreef in #1218 "Nieuwe blinde test als beeld 1 verandert", en blindtest.yml faalt nu (laatste drie runs failure, GEZIEN via de API). Daarom: plaatsen pas als de set groei-tiktok-fit-1 (?v=2) GESLAAGD geeft | feit | hoog |
| B2 | Hoofd steekt nog duidelijk boven de doos van de A1 mini uit: "too big" is in beeld 1 te zien | feit (GEZIEN) | hoog |
| C5 (kan) | Door de hogere band is de vloer van de doos weg; de pop lijkt iets minder "in een printer". Band 60 px lager (onder de doos, boven de lijst) maakt beeld 1 weer zo helder als versie 1 | oordeel | midden |
| C6 (kan) | Muispijl op "180 x 180" van de A1 mini in beeld 1 en op 11 tot 12 s | feit | hoog |

## Is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top? | 8 | Elke uitslag klopt nu met de tool en de slicer, alle rijen leesbaar, vaart erin |
| Zelf kijken? | 8 | De lijst nodigt uit om je eigen printer te zoeken; de liggende pop bij de MK4 is een klein verrassingsmoment |
| Thijs trots? | 8 | Geen fout meer in beeld die een kijker kan aanwijzen |

## Moet
Geen voor de film. Plaatsen alleen na blinde test GESLAAGD op beeld 1 versie 2 (B1).
