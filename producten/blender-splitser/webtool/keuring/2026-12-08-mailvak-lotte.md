# Keuring mailvak na download in de knipper, 2026-12-08, Lotte
Wat ik keurde: dortus, tak webtool-mailvak, commit 96b4eb7 (5 bestanden in tools/split/), issue #1144 voor #1143
Akkoord: nee (twee kleine moet-punten, samen een paar minuten werk)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Vak staat er niet voor de download, wel na zip, en blijft één vak ook na zip plus 3MF (GEZIEN, Chromium lokaal, /tools/split/ op 1366 en /tools/split/prusa-mk4/ op 390, doos van 400 mm) | feit | hoog | |
| 2 | Verzenden doet een POST naar app.kit.com/forms/10210621/subscriptions in een nieuw tabblad (onderschept, niets naar Kit); geen fouten in de console | feit | hoog | |
| 3 | Meetlabel `pagina` wordt `tools-split-prusa-mk4`, `tools-split-bambu-lab-a1-mini`, `tools-split-creality-ender-3`. Alle bestaande labels op dezelfde pagina's heten `tools-split-mk4`, `tools-split-a1-mini`, `tools-split-ender-3`. In umami tel je aanmeldingen en koopkliks per pagina dan niet onder dezelfde naam | feit | hoog | grep data-umami-event-pagina in tools/split |
| 4 | Tekst belooft "a new free print tool or improve this one. Nothing else". Dezelfde Kit-lijst belooft op /click-joints/ "when Click Joints gets a new version". Wie hier inschrijft krijgt dus ook Click Joints-updates: "Nothing else" klopt dan niet | feit (zelfde formulier-id), wat Kit echt verstuurt kon ik niet zien | hoog voor de tegenstrijdigheid | het verzendoverzicht in Kit, staat bij Thijs |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, geen AI, geen printclaim, CSP alleen met app.kit.com verruimd | feit | hoog | harde regels 2 en 5 |
| 2 | Bestanden klein, app.js +21 regels | feit | hoog | |
| 3 | privacy.html noemt alleen de Atlassian-apps, niets over de maillijst op de site. Dat was bij /click-joints/ al zo, niet nieuw | feit | hoog | kan, apart issue |

## Deel C: klant
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het vak komt tussen de downloadknoppen en de bestandenlijst plus het Click Cuts-blok. Op 390 breed duwt het de betaalde Click Cuts-links ongeveer 340 px omlaag, precies op het moment dat iemand blij is met zijn delen. Twee donkere hoofdknoppen vlak onder elkaar concurreren | Zet het vak onder het Click Cuts-blok (`#pro` in plaats van `.st-dl`), of maak de knop "Keep me posted" een btn-line. Geld gaat voor een maillijst | klein |
| 2 | Verder netjes: rustig vak, duidelijke kop, eerlijke regel over Kit, opent in nieuw tabblad zodat de delen blijven staan | | |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | strak en in de huisstijl, zelfde als /click-joints/; geen concurrent (3D Splitter, Meshmixer) heeft na de download iets beters |
| Zou ik me inschrijven? | 8 | ja, vraag op het goede moment, kort |
| Trots? | 8 | na de twee moet-punten ja |

## Moet
1. Meetlabel gelijk aan de bestaande namen: `tools-split-mk4`, `tools-split-a1-mini`, `tools-split-ender-3` (bijvoorbeeld een kleine vertaaltabel, of lees het label van `#probuy`).
2. Belofte gelijk aan wat de lijst stuurt. Voorstel: "One short email when Dortus releases a new tool or a big update. Nothing else, and you can unsubscribe in one click."

## Kan
1. Vak onder het Click Cuts-blok, of een lichtere knop (Deel C 1). Sterk aangeraden.
2. Privacy-pagina aanvullen met de maillijst (Kit), los issue.
