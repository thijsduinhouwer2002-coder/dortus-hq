# M41: speling en gatmaten op dortus.com, wo 23 dec 2026

**Uitslag:** één echte maatfout (Radius 2,6 moet 2,7 zijn) en zes gidsen waar de lezer de maat verkeerd kon opvatten. Patch: `m41-speling-2312.patch`, 7 bestanden, 15 regels. `git apply --check` goed op site d25dcd6. Niets geplaatst; tekst is concept tot de keuring. Alles GEZIEN.

## Bewijs uit de code
| Product | Regel | Gat bij speling 0,20 |
|---|---|---|
| Click Cuts 1.1.21, pennen | `split_joints/verbinders.py`: `r_gat = d / 2.0 + opties["speling"]`; uitleg in `eigenschappen.py`: "on every side" | pen 5 krijgt 5,4 |
| Click Cuts Lite 1.1.0 | `verbind_3d.py:150` zelfde regel; "per side" | 5,4 |
| Gratis knipper (live `knip.js` is gelijk aan de kopie) | `rh = d / 2 + o.clearance` | 5,4 |
| Pennenmaker `pins.js` | `circle(d / 2 + grow)`, zelf gedraaid in node: straal 2,7 | 5,4 |
| Click Joints, bol en pen | `gewricht.py:133` en `:138`: `maat["r"] + s` | 0,4 breder |
| Click Cuts, magneten | `magneet_opties`: `speling / 2.0` | magneet 6 krijgt 6,2 |

De startwaarden op de site (hars 0,10, PLA 0,20, TPU 0,30) zijn per kant, gelijk aan `STARTSPELING` in `passing.py`. Die cijfers blijven dus staan.

## Gewijzigd
| Pagina | Oud | Nieuw |
|---|---|---|
| `/click-cuts/gids/3d-print-connectors-blender/` | "here counted on the diameter" (**fout**) | on every side, 0.2 mm all round means the hole is 0.4 mm wider than the pin, 5 mm pin gets 5.4 mm hole |
| zelfde, stap 2 | Radius 2.6 mm (**fout**) | Radius 2.7 mm |
| zelfde, magneten (2x) | on the diameter; "plus 0.2 mm clearance" | on the diameter, half on each side; 0.1 mm on each side |
| `/click-cuts/gids/cosplay-prop-3d-print-blender/` | gap between pin and hole | on every side, plus de uitleg; magneet: half on each side |
| `/click-cuts/gids/split-model-3d-print-blender/` | zelfde | zelfde |
| `/click-cuts/gids/model-too-big-for-3d-printer/` | small clearance | on every side, plus de uitleg; magneet: half on each side |
| `/click-joints/gids/make-model-poseable-3d-print/` | pin "a little thinner than the hole, by your clearance" (leest als 0,2 totaal) | on every side, 5 mm hole gets a 4.6 mm pin |
| `/click-joints/gids/ball-joint-3d-print-blender/` | start at 0.20 mm | gap all round, socket 0.4 mm wider than the ball |
| `/ja/click-cuts/gids/cosplay-prop-3d-print/` | ピンと穴のすき間 | per kant, gat 0,4 mm breder; magneet: per kant de helft |

## Nagekeken, klopt al
Click Cuts-gids Engels en Japans (magneet 6,2), `/tools/pins/` ("on each side"), `/tools/split/` met 7 printerpagina's (het gereedschap maakt het gat zelf), `/tools/joint/`, `/tools/hinge-box/` (gat 2,1 voor draad van 1,75), print-in-place-gids ("twice the gap" op de maat), scharniergids, docs, gratis kit, avatargidsen, Click Joints in de, es, fr, pt, id en ja. In ko, zh-hans en zh-hant vond de zoekopdracht geen speling of gatmaat.

## Open
- Magneetgaten verschillen per product: Click Cuts 6,2 mm, Split Pro (`knip.js`) en de Figurine-knop van Click Joints Pro (`beeldje.py:267`) 6,4 mm. De site noemt geen foute maat, dus niet aangeraakt.
- De uitleg is niet in Blender nagemaakt of geprint. Het Japans is niet door een moedertaalspreker gelezen.
- `lastmod` in `sitemap.xml` van deze 7 pagina's staat nog op 8 dec; bijwerken bij plaatsing.
