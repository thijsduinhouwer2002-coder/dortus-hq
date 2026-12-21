# Keuring PRO-2112-K, 21 dec 2026, keurder (Claude, los van de maker)
Wat ik keurde: de Engelse correctiezin in organisatie/codex/team/verkoop-2112/fit-test.md (sectie 4), bedoeld voor het Bambu-antwoord in forum-kopers.md.
Niets gedownload. Gelezen: fit-test.md, fit_meet.py, producten/blender-gewrichten/CHANGELOG.md, click_joints/eigenschappen.py, de lokale strip in commercie/blender-click-joints/testprint/.
Akkoord: nee

## Deel A: kloppen de cijfers?

| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | 98% klopt | feit | hoog | eigenschappen.py r30 tot 33: `opening` default 0.98, beschrijving "0.98 = 98%". CHANGELOG 0.1.13 (15 dec): "the rim of the socket now opens to 98% of the ball instead of 85%". |
| 2 | 85% klopt | feit | hoog | Zelfde changelogregel noemt 85% als oude waarde. fit-test.md meet in de STL een mond van 10,19 tot 10,20 mm bij een kogel van 12 mm, dus 0,849 tot 0,850. fit_meet.py rekent dat zo uit (r57, r58: `mond/12`). Het script zelf kon ik hier niet draaien (trimesh mist een graph-engine); de meting is dus niet door mij herhaald, maar valt samen met de changelog. |
| 3 | De strip is van voor 0.1.13 | feit | hoog | Lokale strip heeft sha256 5c196e43174b6d6f..., gelijk aan wat fit-test.md voor de live strip noemt; bron b3d85df5a2 en 6aeb0ea zijn van 22 en 25 nov, 0.1.13 is van 15 dec. |
| 4 | 0.10 tot 0.30 mm, vijf kogelgewrichten | feit | hoog | docs-tekst en meting in fit-test.md punt 2. |

## Deel B: eerlijk en begrijpelijk?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen print- of klikclaim, geen AI, geen persoonsgegevens | feit | hoog | regel 2 en 5 |
| 2 | De zin is waar, maar het advies houdt geen stand. De enige echte klantprint faalde juist op deze rand: "the ball would not go into the socket" (CHANGELOG 0.1.13, commit 316fdc8ec7 volgens fit-test.md). Gaat de kogel niet in de kom, dan kan de maker ook niet zien welke speling "turns without wobble". "Use it to pick the clearance" werkt dan niet; de maker print 10 delen voor niets en geeft Click Joints de schuld. | vermoeden | midden | Eerlijk: beloof niet meer dan getest is. Wij hebben de strip nooit geprint (fit-test.md punt 3.4), dus of hij met 85% wel ingedrukt kan worden is GOK. |
| 3 | Voor een maker begrijpelijk: "socket rim is tighter (85% of the ball, now 98%)" leest helder voor wie print. Wel vraagt het de lezer om een onderscheid (draaispeling tegen indrukkracht) dat wij zelf niet hebben gemeten. | feit | midden | |
| 4 | De docs bieden dezelfde oude strip aan zonder enig voorbehoud ("Every printer is different", plus een gratis Pro-code voor een foto). Wie onze forumzin volgt, landt daar en ziet het voorbehoud niet. | feit | hoog | |

## Noemen of weglaten?
Weglaten zolang de strip oud is. Een gratis download aanraden met de mededeling dat hij van een oudere, te strakke versie is, maakt Click Joints in een forum minder sterk, niet sterker, en de kans dat hij niet in elkaar gaat is reëel. Beter: in het Bambu-antwoord de strip niet noemen en volstaan met clearance in mm (0.1 tot 0.3 mm is typical, staat al op de itch-pagina), en de strip opnieuw laten maken met de huidige code (opening 0.98, steel en kraagspleet van 0.1.14), zoals fit-test.md zelf adviseert. Na een nieuwe, gekeurde strip kan de oorspronkelijke zin zonder voorbehoud terug.

## Cijfers
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 7 | Helder voor makers, maar één zin met drie lagen (wat, waarom oud, hoe gebruiken). |
| Eerlijkheid | 7 | Cijfers kloppen; het gebruiksadvies rust op een ongeteste aanname. |
| Verkoopkracht | 4 | Zegt in een openbaar forum dat onze gratis proef van een oudere, te strakke versie is. |

## Moet (blokkeert akkoord)
1. Noem de oude strip niet in het Bambu-antwoord. Laat de laatste alinea over de strip weg of vervang hem door alleen de clearance-uitleg, zonder downloadverwijzing.

## Mag
1. Strip opnieuw maken met 0.1.14-instellingen, keuren en de STL op dortus.com vervangen; dan de oorspronkelijke zin terug.
2. Tot dan bij de strip in de docs een regel zetten dat hij van voor 0.1.13 is (eigenaar docs, aparte keuring).

## Eindoordeel
NIET AKKOORD.

## Nakeuring, 21 dec 2026, zelfde keurder (Codex ef3784cbd8)

### Item 1: organisatie/codex/samenwerking/groei/pasproef-waarschuwing.patch
Getest op verse curl-kopieën van https://dortus.com/click-joints/ en /click-joints/docs/ (beide 200; de product-pagina bevat al de claims-hero-zin "Results vary by model"):

| Toets | Oordeel | Bewijs |
|---|---|---|
| Patch past exact | JA | `patch -p1 --fuzz=0 --dry-run` en daarna echt: beide bestanden zonder fuzz of offset-fout. |
| Terugdraaien bytegelijk | JA | `patch -R --fuzz=0`, daarna `cmp` met het origineel: beide gelijk. |
| Links en ankers gelijk | JA | Lijst van alle `href` voor en na: gelijk op beide pagina's. `id="fit-test"` en `id="fittest-print"` blijven, `fit-test-strip.stl` 1 keer per pagina, voor en na. |
| Voorbehoud vóór beide downloads | JA | Product-pagina: voorbehoud r267, knop r270. Docs: voorbehoud r545, downloadlink r546. |
| 85% en 98% kloppen | JA | CHANGELOG 0.1.13 ("98% of the ball instead of 85%"), eigenschappen.py `opening` default 0.98; 0.1.14 verandert de opening niet. Meting STL 0,849 tot 0,850 (fit-test.md). |
| Past bij mijn eerste keuring (mag 2) | JA | Strip heet nu "Older", zegt "Check rotation only", "If a pair resists, do not force it", en raadt aan eerst één gewricht van je eigen model te testen. |
| Geen verboden woorden | NEE | Het voorbehoud staat twee keer (docs en product-pagina) met "how easily a new joint will **snap** in". Claimlijst C3 verbiedt "snap" overal, en de zin veronderstelt dat nieuwe gewrichten inklikken; dat is niet getest (harde regel 5). De changelog zelf zegt "push in". |

Moet:
1. Vervang op beide plekken "snap in" door "push in" ("...how easily a new joint will push in or how strong it will be.").

Mag:
1. Inspringing van het nieuwe `<p>` op de product-pagina is 12 spaties, de rest 10; alleen bron, niet zichtbaar.
2. Beide pagina's houden "Printed it? Email a photo ... for a free Pro code" bij de oude strip; dat beloont het printen van een strip waarvan we zeggen dat hij afwijkt. Overweeg die beloning pas terug te zetten bij de nieuwe strip.
3. De sleeplink op de product-pagina installeert 0.1.11 (rand 85%) tot de update; "the current default is 98%" klopt pas na bijwerken. Buiten deze patch.

Oordeel item 1: NIET AKKOORD. Na moet 1 alleen dat woord nakeuren.

### Item 2: slotalinea Bambu-antwoord, forum-kopers.md, blok DEFINITIEF
Tekst: "How tight it holds depends on your printer and filament, so print one joint at your clearance first and adjust before you print the whole figure. Happy to look at a screenshot if a limb comes out too thin."

| Toets | Oordeel | Bewijs |
|---|---|---|
| Strip weg | JA | Geen strip, geen download, geen link in het blok DEFINITIEF. |
| Eerlijk | JA | Eerste helft is de toegestane zin van claimlijst C2. Geen "snap", "clicks", "holds a pose" of printclaim. Het advies (één gewricht proefprinten, dan bijstellen) belooft niets en past bij de docs ("stuck or fused: more clearance; loose: less clearance"). |
| Begrijpelijk voor een maker | JA | Kort, gewone woorden, één handeling. |

Oordeel item 2: AKKOORD.

Woordnakeuring live, 21 dec 2026: AKKOORD. curl /click-joints/ en /click-joints/docs/ (beide 200): "snap" 0 keer op beide pagina's, "will push in or how strong" 1 keer per pagina; live is bytegelijk aan mijn eerder geteste patch-uitkomst met alleen "snap in" vervangen door "push in", en rollen-2112/pasproef-waarschuwing.patch verschilt van de geteste patch alleen in die twee regels.
