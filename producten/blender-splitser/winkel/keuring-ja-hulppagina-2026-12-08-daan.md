# Keuring Japanse hulppagina Click Cuts /ja/click-cuts/, 8 dec 2026, Daan
Wat ik keurde: repo dortus, tak click-cuts-ja (bf00c5b): ja/click-cuts/index.html, click-cuts/index.html (hreflang, link 日本語), sitemap.xml (issue #1134)
Akkoord: **ja**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| A1 | Alle 27 knopnamen die ik op de pagina zag (ベッドに合わせて分割, パーツを書き出す, フィットテストを作る, 線で切断, パーツを切る, 反対側にする, 自由切断を追加, 詳細設定, ウォータータイトにする, mmに変換, 余白/ボクセル/クリアランス/マグネット（mm）, enz.) staan letterlijk in split_joints/vertaal.py. | feit (grep GEZIEN) | hoog |
| A2 | Cijfers en claims staan ook op de live Engelse gids (curl GEZIEN 8 dec ±01:15 NL): getest op 4.2 en 5.3, ongeveer 40 s op 2-core, 3 minuten op 4.2 tot 4.4, 8 GB, 200 parts, Safari-uitpakken, cookie-fout, D-pin, geen dovetail, 1.2 mm wand, "pins are not loose or stuck" na de fit test. | feit | hoog |
| A3 | Geen versienummer, niets over 1.1.18/1.1.19. Let op: de live Engelse gids noemt nu zelf al click_cuts-1.1.19.zip (curl GEZIEN), dus 1.1.19 lijkt live. | feit | hoog |
| A4 | Koopknoppen: BOOTH 9304014 (curl 200, titel "Click Cuts｜3Dプリント用に…") en Gumroad /l/click-cuts (200), beide met utm_source=dortus-ja. | feit | hoog |
| A5 | Tak merget schoon op de huidige main (git merge-tree, GEZIEN). | feit | hoog |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| B1 | Geen AI, geen "print tested", geen belofte dat pennen klikken. "Getest" gaat alleen over Blender-versies. | feit | hoog |
| B2 | Alleen het zakelijke adres thijs@dortus.com, dat ook op de Engelse pagina staat. Geen persoonsgegevens. | feit | hoog |

## Deel C: kijken als koper
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Telefoon (iPhone 13, 390 px): geen zijwaarts scrollen (scrollWidth 390, GEZIEN), Japanse regels breken netjes, beelden laden (lazy). | | |
| C2 | Op de telefoon verdwijnen 購入 en English uit de kopbalk; kopen kan via de knop onder de intro en onderaan. Zelfde patroon als de Engelse pagina. | Later eventueel een kleine 購入-knop in de balk op telefoon. | klein |
| C3 | Beelden zijn Engels; de pagina zegt dat eerlijk (画面は英語表示です). | Later Japanse schermbeelden. | midden |
| C4 | Engelse gids staat op 1.1.19; wat daar nieuw is, mist mogelijk in het Japans (niet nagelopen). | Na deze merge de verschillen 1.1.17 naar 1.1.19 bijwerken. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Zelfde nette opmaak als de Engelse gids, goede Japanse letters en regelafstand. Beste voorbeeld uit de lat (Cleave op Superhive) heeft geen Japanse gids; wij zijn hier verder. |
| Zou ik kopen op basis hiervan? | 8 | Volledig, eerlijk over grenzen, BOOTH in yen voorop. |
| Zou Thijs trots zijn? | 8 | Ja. |

Geen moet. Productbouwer mag mergen naar main van dortus en met curl checken.
