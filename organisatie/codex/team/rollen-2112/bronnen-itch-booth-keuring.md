# Keuring meters/bronnen.py, 8 nieuwe bronnen itch en BOOTH, 21 dec 2026 21:27 NL, keurder (aparte Claude)
Wat ik keurde: niet-gecommitte wijziging in `meters/bronnen.py` (9 regels in BRONNEN: itch, itch-docs-gids, itch-free, itchio, itch-pro-free, itch-pro-vergelijk, booth-ja-pro, booth-free-cj)
Akkoord: nee

Kort: de landingssoort klopt voor alle 8 namen en niets breekt (alle toetsen groen, `--droog` schrijft niets). Maar twee van de namen, `itch` en `itchio`, staan ook live op andere itch-pagina's van Dortus (STL splitter en Click Cuts). Wat de meter onder die twee namen telt, hoort dus niet alleen bij Click Joints, terwijl de omschrijving dat wel zegt. Dat is een kleine tekstfix in dezelfde twee regels.

## Deel A: doet het wat beloofd is?
Bron: zelf gelezen met curl op 21 dec 2026, tussen 21:10 en 21:25 NL. itch gaf eerst 522, 525 en 429; na opnieuw proberen gaf het 200. BOOTH gaf meteen 200.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | `itch` op itch click-joints (gratis): `dortus.com/click-joints/docs/?utm_source=itch&utm_medium=store-page&utm_campaign=free-to-pro#from-rig`. Landt op dortus.com, dus "dortus" klopt. | feit (curl) | hoog | |
| A2 | `itch-docs-gids` op itch click-joints-pro: `dortus.com/click-joints/docs/?utm_source=itch-docs-gids&utm_medium=winkel#first-figure`. "dortus" klopt. | feit | hoog | |
| A3 | `itch-free` op itch click-joints: alleen `duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=itch-free`. "gumroad" klopt. | feit | hoog | |
| A4 | `itchio` op itch click-joints-pro: Studio-link (`click-joints-pro?option=...&utm_source=itchio`) en `gumroad.com/l/free-vroid-figure?utm_source=itchio`. Voor Click Joints klopt "gumroad". | feit | hoog | |
| A5 | `itch-pro-free` en `itch-pro-vergelijk` op itch click-joints-pro: beide naar `thijs-dortus.itch.io/click-joints?...`. "elders" klopt. | feit | hoog | |
| A6 | `booth-ja-pro` op BOOTH 9296907 (titel: Click Joints Pro): 2 keer naar `dortus.com/ja/click-joints/vroid/`, 2 keer naar Gumroad Pro, 5 keer naar BOOTH 9296940 (gratis). "dortus" is de juiste keus: het bezoek aan dortus.com/ja telt Amami, en Gumroad-verkopen tellen bij "dortus" ook (gumroad_dagen telt elke soort behalve "elders"). Het deel naar BOOTH gratis is niet te meten, maar dat geldt bij elke keus. | feit | hoog | |
| A7 | `booth-free-cj` op BOOTH 9296940 (titel: 【無料】Click Joints): 3 keer naar Gumroad Pro, 9 keer naar BOOTH 9296907 (Pro). Geen dortus.com. "gumroad" klopt. | feit | hoog | |
| A8 | **Botsing `itch`:** dezelfde naam staat ook live op `thijs-dortus.itch.io/stl-splitter`: `dortus.com/tools/split/?utm_source=itch` en `gumroad.com/l/split-pro?utm_source=itch`. Bezoek aan /tools/split en Split Pro-verkopen met deze bron komen dus onder de regel "itch gratis, link naar de docs (#from-rig)" te staan, alsof Click Joints ze bracht. | feit (curl), gevolg in de meter afgeleid uit de code | hoog | amami_dagen telt elke utm_source op heel dortus.com; gumroad_dagen telt verkopen van elk product. |
| A9 | **Botsing `itchio`:** dezelfde naam staat ook live op `thijs-dortus.itch.io/click-cuts`: `dortus.com/ja/click-cuts/?utm_source=itchio...` en BOOTH 9304014. Een Click Cuts-verkoop op Gumroad die via die pagina komt (utm gaat via utm-door.js mee) telt onder "itch Pro, Studio-link en gratis-kitlink naar Gumroad". Ook staat `itchio` in oude plakteksten van Split/Click Cuts (`producten/blender-splitser/winkel/plak-japans-gumroad-itchio.md`). | feit (curl op click-cuts), verkoopgevolg is vermoeden | hoog voor de link, midden voor echte verkopen | Een verkoop van Click Cuts met utm_source itchio in verkopen.csv. |
| A10 | De ankers in de omschrijvingen (#from-rig, #first-figure) kloppen met de live hrefs. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Toetsen, alle 7 exit 0, niet aangepast: toets_bronretour, toets_deelretour (16 proeven goed), toets_licentiemeting, toets_verkoopdag (14 proeven goed), toets_free_pro (met de zip en bronnen.py), scorebord_codes_test (5 tests OK), scorebord_herkomst_test (15 tests OK). | feit | hoog | tests niet aanpassen |
| B2 | `python3 meters/bronnen.py --droog`: exit 0. Daarna `git status --short meters/` toont alleen ` M meters/bronnen.py`; bronnen.csv en bronnen.md zijn niet veranderd. In de droge uitvoer staan de 8 nieuwe rijen (itch, itch-docs-gids, booth-ja-pro met bezoek "onbekend" want geen sleutel; itch-free, itchio, booth-free-cj met bezoek "n.v.t."; itch-pro-free en itch-pro-vergelijk "niet meetbaar"). | feit | hoog | |
| B3 | Geen eerdere data onder deze 8 namen: 0 keer in meters/bronnen.csv, 0 rijen in meters/bronnen.md, 0 in de utm_source-kolom van organisatie/meten/verkopen.csv (15 verkopen: 14 leeg, 1 "mail"). Geen oude regel verandert dus van betekenis; de nieuwe rijen schuiven alleen `free-addon-feedback` een plek omlaag in bronnen.md. | feit | hoog | |
| B4 | Zonder deze wijziging zou een gezien `itch-free`, `itchio` of `booth-free-cj` als "andere bron" met soort "dortus" verschijnen; nu als "gumroad" (bezoek n.v.t. als Amami niets zag). Dat is juister. | feit (soort()) | hoog | |
| B5 | `utm_source` komt alleen uit de echte parameter (scorebord_bronnen.verkoop_rij, scorebord_amami.utm_uit_query), niet uit de referrer. De korte naam `itch` botst dus niet met referrer-data; de botsing zit alleen in A8 en A9. | feit | hoog | |
| B6 | bronnen.py is 362 regels (onder ±400). Geen persoonsgegevens in de diff. | feit | hoog | |
| B7 | Omschrijvingen van `itch` en `itchio` beweren één herkomst (Click Joints) terwijl de cijfers ook van Split Pro en Click Cuts kunnen komen. Dat maakt een GEZIEN-cijfer in bronnen.md misleidend. | feit | hoog | regel 5, eerlijk; cijfers exact met bron |

## Deel C: beeld en gebruiker
n.v.t., interne meter.

## Moet (blokkeert akkoord)
1. **Omschrijving `itch` aanpassen** zodat zichtbaar is dat de bron gedeeld is, bijvoorbeeld: `"itch gratis Click Joints (docs #from-rig) EN itch STL splitter (tools/split, Gumroad Split Pro): gedeeld"`. Soort blijft "dortus". (A8, B7)
2. **Omschrijving `itchio` aanpassen** op dezelfde manier: `"itch Click Joints Pro (Studio, gratis kit) EN itch Click Cuts (dortus.com/ja/click-cuts, BOOTH): gedeeld"`. Soort blijft "gumroad". (A9, B7)

Daarna alleen deze twee regels nakeuren.

## Kan (mag later)
1. Voor een zuivere Click Joints-telling: bij de volgende tekstwijziging op itch click-joints de link `utm_source=itch` vervangen door een eigen naam (bijv. `itch-free-docs`), en op click-joints-pro `itchio` door `itch-pro-studio` en `itch-pro-kit`. Dat is werk in de winkel (hoofdchat plaatst), geen meetcode.
2. Omschrijving `booth-ja-pro` kan erbij zeggen dat het deel naar BOOTH gratis niet te meten is.
3. `itch-docs` (al in de meter) staat ook nog live op click-joints-pro naast `itch-docs-gids`; prima, alleen ter info.
4. Dat `free-vroid-figure` (gratis kit) onder `itchio` valt, telt alleen betaalde verkopen; een gratis kitdownload komt nooit in de meter. Ter info.

## Nakeuring, 21 dec 2026 21:30 NL, zelfde keurder (alleen moet 1 en 2)
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 opgelost: `itch` heet nu "gedeeld: itch gratis Click Joints (docs #from-rig) en itch STL splitter (tools/split, Gumroad Split Pro)", soort blijft "dortus". | feit (git diff) | hoog |
| N2 | Moet 2 opgelost: `itchio` heet nu "gedeeld: itch Click Joints Pro (Studio-link, gratis kit) en itch Click Cuts (dortus.com/ja/click-cuts, BOOTH)", soort blijft "gumroad". | feit | hoog |
| N3 | Diff is 9 regels (9 erbij, 0 weg); bestand houdt CRLF zoals in HEAD. Andere 6 regels ongewijzigd. | feit | hoog |
| N4 | 7 toetsen opnieuw zelf gedraaid: alle exit 0. `--droog` exit 0, toont beide nieuwe omschrijvingen; git status in meters/ alleen bronnen.py gewijzigd. Geen `|` in de omschrijvingen, dus de tabel in bronnen.md blijft heel. | feit | hoog |

Kan-punten uit de eerste keuring blijven staan (eigen utm-namen op de Click Joints-pagina's op itch is winkelwerk voor de hoofdchat).
