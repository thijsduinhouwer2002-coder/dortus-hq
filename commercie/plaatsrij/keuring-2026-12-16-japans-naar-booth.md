# Keuring Japans verkeer naar BOOTH, wo 16 dec 2026, Lotte
Wat ik keurde: commercie/plaatsrij/2026-12-16-japans-naar-booth.md (diff voor dortus-site op basis 6ab0cdc, vijf Japanse pagina's), toegepast bekeken in de worktree site-ja
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | `git apply --check` van de diff uit het md-bestand op dortus-site 6ab0cdc slaagt. De worktree staat op 6ab0cdc met precies de vijf pagina's gewijzigd. | Feit (GEZIEN) | hoog | - |
| A2 | De live pagina's zijn gelijk aan de basis 6ab0cdc (curl op alle vijf, 0 regels verschil), dus de diff landt op wat nu live staat. | Feit (GEZIEN) | hoog | - |
| A3 | De gratis knoppen wijzen naar BOOTH 9296940 (gratis Click Joints, ¥0) of 9318023 (gratis kit, ¥0), de Pro-knoppen naar 9296907 (¥3,000). Prijs en naam per item gelezen uit booth.pm/ja/items/<id>.json. Alle BOOTH-links, de zip en Extensions geven 200. | Feit (GEZIEN) | hoog | - |
| A4 | Een BOOTH-download vraagt echt een account: de knop 無料ダウンロード op 9296940 gaat naar /downloadables/..., en die stuurt zonder login door naar booth.pm/users/sign_in (302). BOOTH-inlog gaat via een pixiv-account (BOOTH-voorwaarden noemen de pixivアカウント). De zip en Extensions als tweede optie zijn dus terecht. | Feit (GEZIEN) | hoog | - |
| A5 | utm_source per plek: alle BOOTH- en Extensions-links op de vijf pagina's hebben een eigen naam; over de hele ja/-map komt geen BOOTH/Extensions-bron dubbel voor, behalve `gids-ja-cosplay` (3x, Click Cuts in de vriezer, niet aangeraakt) en `merch_page` (2x op ja/click-joints/merch, andere items, niet aangeraakt). Gumroad-links houden bewust hun oude bron (`dortus-ja` 2x op ja/avatar, wel verschillende utm_campaign hero/onder). | Feit (GEZIEN) | hoog | - |
| A6 | Elke pagina heeft de スキ-zin precies één keer, direct onder de belangrijkste BOOTH-knop. Op ja/avatar staat hij onder de koopknop van Pro (¥3,000): daar vraagt hij een ♡ van iemand die nog niet kocht. Dat is niet fout (een ♡ op BOOTH werkt ook als verlanglijst), maar wel een andere situatie dan bij de gratis items. | Feit | hoog | - |
| A7 | Video-beschrijvingen staan alleen als voorstel in het bestand, niet in de diff. Dat is in orde; die zet de hoofdchat. | Feit | hoog | - |

## Japanse controle
| # | Zin | Oordeel |
|---|---|---|
| J1 | 気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。 | Natuurlijk, vriendelijk en niet opdringerig; past bij de toon op BOOTH. Iets minder beleefd dan wat al op de BOOTH-pagina's van 9296940 en 9296907 staat (気に入っていただけたら、…押していただけると励みになります), maar op een eigen site is dit goed. |
| J2 | Noemt BOOTH het hartje スキ? | Ja (GEZIEN in de BOOTH-code asset.booth.pm: knop 「スキ！」, 「スキした商品」, sortering 「スキ順」, 「スキリスト」). De knop zelf heet 「スキ！」 met uitroepteken; 「♡（スキ）」 is goed te begrijpen. Item 9318023 schrijft zelf 「♡（スキ!）」: kleine ongelijkheid, geen fout. |
| J3 | BOOTHで無料キットを受け取る（¥0） | Goed. Stond al live op de pixivFACTORY-gids. |
| J4 | 無料版を試す（BOOTH、¥0） | Goed. |
| J5 | BOOTHのアカウントがない方は、ZIPを直接ダウンロード（18 MB）できます。 | Goed. Strikt genomen is het een pixiv-account, maar 「BOOTHのアカウント」 begrijpt elke bezoeker. |
| J6 | BOOTHのアカウントがない方は、Blender Extensions からも無料版を入手できます (VRoid-start en vroid-figure-gids) | Begrijpelijk; 「からも」 is iets vreemd na 「アカウントがない方は」 (het "ook" past beter zonder die bijzin). Natuurlijker: 「…から無料版を入手できます」. Kan-punt. |
| J7 | BOOTHのアカウントがない方は、Blender Extensionsから無料版を、無料キットはZIP（18 MB）で直接ダウンロードできます。 (pixivFACTORY-gids) | Te begrijpen, maar de zin mengt を en は en loopt stroef. Natuurlijker: 「無料版はBlender Extensionsから、無料キットはZIP（18 MB）で直接ダウンロードできます。」 Kan-punt. |
| J8 | BOOTH-regels over スキ vragen | In de BOOTH-gebruiksvoorwaarden (booth.pm/terms) en richtlijnen (booth.pm/guidelines) staat niets over vragen om スキ (gezocht op スキ, ランキング, 不正, 水増し). Vragen zonder beloning is op BOOTH gewoon; onze eigen BOOTH-pagina's doen het al. Niets wordt teruggegeven: in orde. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `check.py` op het plaatsrij-bestand: OK. De diff voegt geen persoonsgegevens toe (Gumroad- en GitHub-namen stonden er al). | Feit | hoog | 2 |
| B2 | Cijfers in het bestand hebben GEZIEN/DERDEN/GOK (bestelling van een ¥0-item telt mee voor 人気順 = GOK, netjes zo genoemd). Niets beloofd wat niet klopt: ¥0, ¥3,000 en de accountplicht kloppen. | Feit | hoog | 5 |
| B3 | Vriezer gerespecteerd: Click Cuts-pagina's niet aangeraakt; merch-pagina bewust niet. Geen Pro-knop op extensions.blender.org toegevoegd (alleen een link naar Extensions vanaf onze eigen site). | Feit | hoog | 6.1/6.3 masterplan |
| B4 | Status bovenaan "NIET GEKEURD" moet na deze keuring worden bijgewerkt door de bouwer. | Feit | hoog | werkwijze |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Free-kit (bekeken op 1280 breed): één duidelijke donkere knop naar BOOTH, daaronder klein de ♡-zin en dan de zip voor wie geen account heeft. Rustig en eerlijk. | - | - |
| C2 | ja/avatar: de ♡-zin staat tussen de koopknoppen en de prijsregel en duwt de prijs iets omlaag. Op mobiel (390 breed) wordt hij twee regels. Stoort niet. | Eventueel de ♡-zin onder de prijsregel zetten | klein |
| C3 | Bezoekers zonder pixiv-account krijgen nu bij de grootste knop een inlogscherm. De tweede optie vangt dat op, maar is klein gedrukt. | Meten met de nieuwe utm: als zip/Extensions veel kliks krijgt t.o.v. BOOTH, de tweede optie groter maken | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde stijl als de bestaande pagina's; de ♡-vraag is zoals BOOTH-makers het zelf in hun beschrijving zetten (bijv. onze eigen 9296940). Twee Japanse bijzinnen (J6, J7) lopen nog niet helemaal soepel. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Japanse bezoeker komt nu in de eigen winkelomgeving (BOOTH, yen, ♡) in plaats van op GitHub of een Engelse site; de zip blijft voor wie geen account heeft. |
| Zou Thijs er trots op zijn? | 8 | Doet wat stap 3 vraagt, elke plek meetbaar, niets beloofd wat niet klopt, alles met curl nagelopen. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. J7: pixivFACTORY-gids, zin omzetten naar 「無料版はBlender Extensionsから、無料キットはZIP（18 MB）で直接ダウンロードできます。」
2. J6: op VRoid-start en vroid-figure-gids 「からも」 vervangen door 「から」.
3. Gumroad-links op ja/avatar (`dortus-ja` 2x) en ja/click-joints/merch (`merch_page`) ooit ook een eigen utm_source per plek geven.
4. C2: ♡-zin op ja/avatar eventueel onder de prijsregel.
5. Statusregel bovenaan het plaatsrij-bestand bijwerken naar gekeurd.
