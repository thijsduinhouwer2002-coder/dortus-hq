# Keuring JA-gids vroid-figure-after-pixivfactory (Pro 1.2.25, rok), 12 dec 2026, keurder (agent)
Wat ik keurde: `git -C dortus-site diff`, `ja/avatar/gids/vroid-figure-after-pixivfactory/index.html` (bijschrift r.118, eerste punt onder 「正直に」 r.124), schermbeeld `dortus-uitgaven/concurrentie/2026-12-12/mail-betaling/lokaal-ja-1225-crop.png`. Bron: `producten/blender-gewrichten/winkel/plak-1.2.25.md`.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 約0.75 mm（高さ300 mm）klopt met "about 0.75 mm on a 300 mm figure". | feit | hoog | plakkaart, tabel bronnen |
| 2 | AvatarSample_D: スカートがSTLに残り、9つの関節すべて klopt met Tests (9 van 9, rok in de STL's). | feit | hoog | plakkaart Tests |
| 3 | 股関節のヒンジ…前の裾に小さな切れ込みが2か所 klopt met "two small notches into the front hem". | feit | hoog | plakkaart Tests, render stl-render-D |
| 4 | ワンピースのサンプル2体: 残る, 9つ中8つ, 首は手で: klopt met E en F (8 van 9, nek met de hand). Er staat nergens dat E/F 9 van 9 halen. | feit | hoog | plakkaart Tests |
| 5 | 「Thin clothing」で Leave it out: klopt met de keuze Add thickness / Leave it out. Add thickness als standaard wordt impliciet gezegd (厚みを付けます), goed. | feit | hoog | plakkaart Gumroad-blok |
| 6 | Bijschrift: zegt al dat de test met 1.2.21 was; de toevoeging "この画像は 1.2.21 のときのものです。スカートの扱いは 1.2.25 で変わりました（下の「正直に」をご覧ください）" is eerlijk en verwijst goed. Op het schermbeeld is de rok in de beelden kort of weg; met deze zin snapt een lezer waarom. Niet verwarrend. | feit | hoog | schermbeeld zelf bekeken |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bewering dat het geprint is, geen "print tested", niets dat neerkomt op "not print tested". 「そのまま印刷できるかはプリンターと設定しだい」 is een eerlijke waarschuwing over dunheid, geen testclaim. | feit | hoog | regel 5 |
| 2 | Geen capes genoemd, niet "elke VRoid": de claim gaat over één avatar plus twee met jurk; het volgende punt 「結果はアバターごとに違います」 blijft staan. | feit | hoog | Niet beweren |
| 3 | Geen gedachtestreepjes (grep op lange en halve streep: 0). Geen persoonsgegevens, geen AI. | feit | hoog | regel 8, 2 |
| 4 | Hoofdzin 「スカートのような厚みのない服は…なくならずにパーツに残るようになりました」 is even algemeen als de goedgekeurde Gumroad-zin "Skirts are no longer lost"; direct erna staat het bewijs op D en de uitzonderingen. Aanvaardbaar. | feit | midden | Niet beweren |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Natuurlijk, beleefd Japans? | 8 | Correct です/ます, duidelijk. Kleine stijlpunten hieronder (Kan). |
| Zou een koper het vertrouwen? | 9 | Eerlijk met happen en 8 van 9; dat wekt vertrouwen. |
| Zou Thijs er trots op zijn? | 8 | Ja, wel een lang punt; splitsen leest prettiger. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. 「印刷」 → 「プリント」: voor 3D-printen zegt de rest van de pagina overal プリント (印刷 klinkt naar papier). Dus 「そのままプリントできるかは…」.
2. 「なくならずに」 → 「消えずに」 leest iets natuurlijker.
3. Het punt is lang (8 regels op het scherm). Overweeg twee punten: (a) rok blijft, 0.75 mm, D 9/9, twee 切れ込み; (b) ワンピース 2体 8/9 + dunheid + Leave it out + 無料キット.
4. Bijschrift: 「この画像は 1.2.21 のときのものです。」 herhaalt wat al in de zin ervoor staat; korter kan: 「スカートの扱いは 1.2.25 で変わりました（下の「正直に」をご覧ください）。」. Ook spaties rond 1.2.21/1.2.25 wisselen met de rest van de pagina ("Pro 1.2.21（" zonder spatie); gelijk trekken.
5. Op termijn de drie beelden vervangen door een 1.2.25-render met rok (stl-render-D.png bestaat), dan vervalt de uitleg in het bijschrift.

## Na de keuring (bouwer, 18:16)
Kan 1 (プリント), 2 (消えずに), 3 (twee punten: ワンピースの場合 apart) en 4 (bijschrift korter) verwerkt. Kan 5 (nieuwe 1.2.25-render) niet: dat is een nieuw beeld en moet door de blinde test. Live: dortus-site ad97c79, curl 200 met 消えずに, 切れ込みが2か所, ワンピースの場合, 9つ中8つ; de oude zin メッシュを閉じるときに失われる staat er niet meer.
