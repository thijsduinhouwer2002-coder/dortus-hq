# Keuring bron itch-devlog-xmas in meters/bronnen.py, ma 21 dec 21:37 NL, aparte keurder (Claude)
Wat ik keurde: niet gecommitte wijziging in `meters/bronnen.py` (`git diff`, 2 regels erbij)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De link uit `n4-kerstposts.md` r40 (`https://dortus.com/click-joints/?utm_source=itch-devlog-xmas&utm_medium=social&utm_campaign=superhive-xmas-30`) geeft met curl 200 en blijft op dortus.com (geen doorverwijzing). De pagina laadt het Amami-script (`analytics.amami.dev/script.js`, data-domains dortus.com) en `utm-door.js` staat in `dortus-site/click-joints/index.html`. Soort "dortus" (bezoek via Amami plus Gumroad-verkopen) past dus. | feit | hoog | curl-uitslag in deze keuring |
| A2 | Naam gelijk aan r28 en r40 van `n4-kerstposts.md` en aan kan-punt 2 van `n4-kerstposts-keuring.md` r80. | feit | hoog | tekstvergelijking |
| A3 | `itch-devlog-xmas` komt 0 keer voor in `meters/bronnen.csv` en `organisatie/meten/verkopen.csv`: geen oude telling die verandert. | feit | hoog | grep -c |
| A4 | Geen botsing met `itch-devlog` (soort "gumroad"): `soort()` kijkt eerst naar de exacte sleutel, en `itch-devlog` staat niet in `VOORVOEGSELS` (alleen `dortus-gids-` en `pers-`). In de droge run staan beide als eigen regel: `itch-devlog` met bezoek n.v.t., `itch-devlog-xmas` met bezoek "onbekend" (geen AMAMI_API_KEY lokaal, zoals verwacht). Ook r166 en r223 tellen op exacte sleutel. | feit | hoog | `python3 meters/bronnen.py --droog`, regels 17 en 47 van de uitvoer |
| A5 | Werkwijze volgt `meters/LEESMIJ.md` r37: nieuwe bron toegevoegd aan `BRONNEN` bovenaan het script, met omschrijving en soort. | feit | hoog | LEESMIJ r37 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Diff is precies 2 regels erbij, 0 eraf (`git diff --numstat`: 2 0). | feit | hoog | opdracht |
| B2 | Regeleinden: HEAD 362 van 362 regels CRLF, werkbestand 364 van 364 CRLF, 0 losse LF. | feit | hoog | opdracht |
| B3 | Alle 7 tests exit 0, niet aangepast: toets_bronretour, toets_deelretour (16 proeven goed), toets_licentiemeting, toets_verkoopdag (14 proeven goed), toets_free_pro, scorebord_codes_test (5 OK), scorebord_herkomst_test (15 OK). `bronnen.py --droog` exit 0. | feit | hoog | tests niet aanpassen |
| B4 | Na alle tests en de droge run: `git status` toont alleen `meters/bronnen.py` gewijzigd; `bronnen.csv` en `bronnen.md` onveranderd. | feit | hoog | opdracht |
| B5 | Geen persoonsgegevens, geen gedachtestreepjes in de nieuwe regels. Bestand 364 regels (onder 400). | feit | hoog | harde regels 2 en 8 |

## Deel C
Niet van toepassing: interne meter.

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Los van deze diff: `curl -sL https://dortus.com/click-joints/ | grep -c 'Get it on Superhive, 30% off'` gaf nu 0. De bannerpatch staat dus nog niet live. Post 1 zegt "30% off on Superhive" en landt hier; plaats hem pas als die telling 2 is (kan 1 uit `n4-kerstposts-keuring.md`).
2. Na de eerste run van de workflow Bronnen na 24 dec in `meters/bronnen.md` nakijken of `itch-devlog-xmas` echt bezoek krijgt (nu "onbekend", alleen lokaal zonder sleutel).
