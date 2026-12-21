# PRO-2112-L toegepast: controle na toepassen (ma 21 dec 2026)

Gecontroleerd: commit 9c257367b9 "Meter: VRChat-kaart telt als Gumroad-bron (PRO-2112-L, gekeurd)" op main, ook op origin/main. Keurder: onafhankelijke keurder (Claude). Ik heb niets gewijzigd behalve dit bestand en niets gedownload. Oud (9c257367b9~1) en nieuw (9c257367b9) heb ik met `git archive` naar een kladmap buiten de repo gehaald en daar getoetst.

| # | Vraag | Oordeel | Bewijs |
|---|---|---|---|
| 1 | Commit bytegelijk aan het gekeurde blok? | JA | De hunkregels van `git diff 9c257367b9~1 9c257367b9 -- meters/bronnen.py` zijn bytegelijk aan het blok uit vrchat-bron.md (8 regels, met CR). `meters/bronnen.py` in de commit is bytegelijk aan de kopie die ik bij de keuring zelf toepaste, en de oudercommit is bytegelijk aan de HEAD-kopie van toen. De commit raakt verder alleen `organisatie/codex/van-claude.md` (één logregel). |
| 2 | 353/353 CRLF? | JA | Met python geteld: oud 351 regels, alle 351 CRLF; nieuw 353 regels, alle 353 CRLF. |
| 3 | Proef met twee fictieve verkopen, oud en nieuw gelijk in totalen? | JA | Eén verkoop via elke VRChat-knop van 19.00. Oud en nieuw: 2 verkopen, omzet 38.0, 0 bezoekregels. Zonder verkopen: 0 en 0.0, 0 bezoekregels; nieuw heeft 2 nulrijen per dag voor de nieuwe bron (bedoeld). |
| 4 | Per bron alleen de bedoelde regel? | JA | maak_md met de echte bronnen.csv, oud tegen nieuw. Met verkopen gaat alleen de regel van dortus-vrchat-figure van "andere bron, onbekend" naar "dortus.com gids VRChat-figuur, Pro-kaart (7 dec)", met "n.v.t." voor bezoek en dezelfde 1 verkoop en 19.00. Zonder verkopen komt alleen die regel erbij, met 0 en "n.v.t.". |
| 5 | Toetsen gelijk? | JA | Oud en nieuw gelijk: herkomst 15 OK, codes 5 OK, licentiemeting 12 gevallen geslaagd, deelretour 16 goed, free_pro geslaagd (zip uit de kladmap, niet opnieuw gedownload), verkoopdag 14 goed met dezelfde 4 bestaande afwijkingen. bronretour gaat van 56 naar 58 metingen, zoals bedoeld; de rest van de uitvoer is gelijk. |

## Eindoordeel
AKKOORD. De toegepaste wijziging is precies het gekeurde blok, met de originele CRLF-regeleinden, en gedraagt zich zoals bij de keuring.
