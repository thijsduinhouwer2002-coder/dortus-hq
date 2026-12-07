# Plakkaart: Click Cuts 1.1.19 op Gumroad, itch.io, BOOTH en de hulppagina (Productbouwer, ma 7 dec 2026, issue #1114)

Waarom (geld): elke gedeelde of verkochte set onderdelen krijgt nu een README.txt mee met uitleg en de naam Click Cuts plus link (utm_source=readme). Live staat nog 1.1.17 (GEZIEN met curl 22:40: itch.io, BOOTH, dortus.com/click-cuts/), dus deze uitgave brengt 1.1.18 (web tool settings laden) en 1.1.19 (README) samen.
Gekeurd: 1.1.19 Daan #1116 ja 8/8/8, beide kan-punten daarna verwerkt (eigen README.txt van de klant blijft staan; geen lijmvolgorde-zin na een eigen snede). 1.1.18 Daan (keuring/2026-12-07-web-instellingen-1118-daan.md) ja.
e2e run 47923433332 op f11304b (tak claude/click-cuts-1.1.19b) groen in 4.2.23 en 5.3.0, met README-toets naast STL en 3MF op 7 modellen (GEZIEN).

**WACHT met plaatsen tot dit klopt** (voorwaarde keuring 1.1.18): de gratis knipper op dortus.com/tools/split moet `click_cuts_settings.json` in zijn zip zetten, anders belooft "What's new in 1.1.18" iets wat de knipper niet doet. Nu nog niet: `curl -s https://dortus.com/tools/split/app.js | grep -c click_cuts_settings` geeft 0 (GEZIEN 22:45). Dat zit op tak `webtool-cuts-instellingen` in dortus (ec45026), nog niet in main; Webtool voegt hem samen met Split Pro (gevraagd onder #1100). Geeft die curl 1 of meer: plaatsen.

## 1. Zip bouwen (in een kloon van dortus-hq)
```
bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw f11304b gumroad click_cuts-1.1.19.zip 26f4b359f810392fc3d4098ea78793f76a218302008daa9a7de89c05757f86d5
```
Laatste regel moet `GELIJK aan de geteste zip` zijn (35 bestanden, `version = "1.1.19"`). GEZIEN ma 7 dec 22:40: uit f11304b gebouwd, GELIJK, ±118 kB. Superhive (later): soort `superhive`, hash `958c330d487a16a690c7f636485534534af6add1a6cf52c5f90d72ad52505d6d` (GELIJK, GEZIEN).

## 2. Gumroad (Click Cuts, tab Content)
1. Oude `click_cuts-1.1.17.zip` eruit, `click_cuts-1.1.19.zip` erop.
2. Installatiezin: `click_cuts-1.1.17.zip` wordt `click_cuts-1.1.19.zip`.
3. Bovenaan, boven "What's new in 1.1.17", dit blok (letterlijk uit `CHANGELOG.md`):

> **What's new in 1.1.19**
> - New: Export now writes a README.txt next to your parts. It lists every part file with its size and the parts it joins (after Split to fit in glue order), the pins (or magnet holes) and their size, the clearance and the printer you split for. Share or sell the parts and the person who prints them knows which file is which. Switch it off under More settings > Write README.txt. Already have your own README.txt in that folder? It stays as it is, and Click Cuts writes README_Click_Cuts.txt instead.
>
> **What's new in 1.1.18**
> - New: Load web tool settings (More settings, step 1). Split a model with the free split tool on dortus.com first? Pick the zip it gave you (or the click_cuts_settings.json inside it) and Click Cuts fills in the same printer, bed, margin, clearance and pin size, and scales your model to the size you used there. Then press Split to fit and go on with engraved numbers, magnets and your own cuts. The file only holds those numbers, never the name of your model.
> - Good to know: the part count can differ from the web tool. Click Cuts plans one grid of straight cuts through the whole model, the web tool cuts part by part. Our example sword (1030 mm) gives 5 parts in both on a Bambu Lab A1. On an A1 mini the cross guard (237 mm) needs a cut along its width; in the grid that cut also runs down the blade, so Click Cuts makes 12 parts where the web tool makes 7.

## 3. itch.io (https://thijs-dortus.itch.io/click-cuts)
Zip erbij, `click_cuts-1.1.17.zip` verbergen (niet wissen), tekst `Version 1.1.17` wordt `Version 1.1.19`.

## 4. BOOTH (items/9304014)
Zip `click_cuts-1.1.19.zip` erop, 1.1.17 uitvinken (niet verwijderen). 更新情報: `Version 1.1.19`. Onderaan de beschrijving: `Version 1.1.17。` wordt `Version 1.1.19。`.

## 5. Hulppagina dortus.com/click-cuts/
Tak `claude/click-cuts-hulp-1.1.19` in de repo dortus (6525edd) samenvoegen: alleen de zipnaam (twee keer) en `softwareVersion` naar 1.1.19. `controleer_hulppagina.py` mist daarna alleen de 5 Meshy/Tripo-zinnen uit faq.md, die ook op main al ontbreken (niet door deze tak).

## Bron per zin
| Zin | Bron |
|---|---|
| What's new 1.1.19 | `CHANGELOG.md`, gekeurd #1116; zin over eigen README en "after Split to fit in glue order" na de kan-punten, getest in `e2e/test_logica.py` (K1, K2) |
| What's new 1.1.18 | `CHANGELOG.md` 1.1.18 (014738b), keuring Daan 7 dec; 5/5 en 7/12 uit de e2e |
| zipnaam en versie | `blender_manifest.toml` r. 3 in f11304b: `version = "1.1.19"` |

## Controle (hoofdchat, met curl)
1. itch.io en dortus.com/click-cuts/: `click_cuts-1.1.19` staat er, `1.1.17` niet meer.
2. BOOTH `items/9304014.json`: `Version 1.1.19`.
