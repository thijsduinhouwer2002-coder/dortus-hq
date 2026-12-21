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
