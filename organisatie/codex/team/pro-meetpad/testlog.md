# Testlog PRO-MEETPAD-1812

Gedraaid: 2026-12-18 12:44 UTC met `python3 meetpad.py`. Alleen fictieve gegevens uit fictief/, niets uit meters/ of productie.

## Verloop
1. Eerste run: 29 van 30. Toets 28 faalde omdat de verwachting fout geteld was (3 onbekende behouden orders, de set had er 4: o10, o11, o13, o14). Alleen het getal in de verwachting aangepast, code niet. Daarna 30 van 30.
2. Keuring (keuring.md): Akkoord nee, drie moet-punten. Code aangepast:
   - A2: utm_content gaat nu voor bron en campagne. Een bezoeker die zelf utm_source dortus-vroid-figure meebrengt en op menu klikt, telde eerst stil als hero; nu menu (toets o16).
   - A4: aparte bak "pagina-onbekend" (klik zonder pagina, order zonder bron, externe bron zonder knopspoor, vreemde utm_content). Die telt niet bij VRoid. "onbekend" betekent nu alleen: VRoid-pagina, plek onbekend.
   - A5: leeg of onleesbaar bedrag wordt onbekend, niet gratis, en het script valt niet om (o17).
   - Erbij uit de kan-punten: gedeeltelijke korting telt als behouden betaald (o18), hoofdletters worden niet gelijkgemaakt maar blijven pagina-onbekend (o19), utm_content van een andere eigen pagina is niet VRoid (o21).
   Toetsen 15, 23, 24 en de totalen 33 tot 35 hebben nu de nieuwe bak als verwachting; dat is de gevraagde wijziging van de keurder, geen versoepeling.
3. Run na de fixes: 35 van 36. Totaal "onder" verwacht 1, gekregen 2: mijn verwachting vergat o18 (korting, knop onder). Getal aangepast, code niet.
4. Laatste run hieronder.

## Laatste run
| # | geval | verwacht | gekregen | uitslag |
|---|---|---|---|---|
| 1 | klik e01 plek menu | menu | menu | GOED |
| 2 | klik e02 plek hero | hero | hero | GOED |
| 3 | klik e03 plek ways | ways | ways | GOED |
| 4 | klik e04 plek onder | onder | onder | GOED |
| 5 | order o01 campagne menu -> plek | menu | menu | GOED |
| 6 | order o02 campagne hero -> plek | hero | hero | GOED |
| 7 | order o03 campagne ways-pro -> plek | ways | ways | GOED |
| 8 | order o04 campagne onder -> plek | onder | onder | GOED |
| 9 | ways -> ways-pro: plek ways linkt naar campagne | ways-pro | ways-pro | GOED |
| 10 | ways -> ways-pro: doorgegeven bron, knop in utm_content (o05) | ways | ways | GOED |
| 11 | campagne 'ways' zonder -pro is geen plek (o11) | onbekend | onbekend | GOED |
| 12 | klik met plek 'ways-pro' (campagnenaam) is geen plek (e10) | onbekend | onbekend | GOED |
| 13 | klik koop-gumroad-pro op click-joints telt niet voor VRoid (e06) | None | None | GOED |
| 14 | order bron dortus-click-joints campagne hero telt niet voor VRoid (o06) | None | None | GOED |
| 15 | klik zonder pagina: pagina onbekend, niet VRoid-hero (e08) | pagina-onbekend | pagina-onbekend | GOED |
| 16 | Studio-knop op VRoid-hero telt niet als Pro-klik (e09) | None | None | GOED |
| 17 | dubbele order o07 telt één keer | 1 | 1 | GOED |
| 18 | zelfde id met andere inhoud: conflict, telt niet | (0, ['o07']) | (0, ['o07']) | GOED |
| 19 | gratis code o08: status gratis | gratis | gratis | GOED |
| 20 | gratis code o08: plek wel bekend, verkoop niet | onder | onder | GOED |
| 21 | refund o09: status terug | terug | terug | GOED |
| 22 | refundstatus leeg o15: onbekend, niet behouden | onbekend | onbekend | GOED |
| 23 | order zonder bron o10: pagina onbekend | pagina-onbekend | pagina-onbekend | GOED |
| 24 | externe bron zonder utm_content o13: pagina onbekend | pagina-onbekend | pagina-onbekend | GOED |
| 25 | VRoid-bron zonder campagne o14: onbekend | onbekend | onbekend | GOED |
| 26 | Studio-order o12 is geen Pro | geen-pro | geen-pro | GOED |
| 27 | meegebrachte bron dortus-vroid-figure/hero, knop menu in utm_content (o16) | menu | menu | GOED |
| 28 | bedrag leeg o17: onbekend, niet gratis | onbekend | onbekend | GOED |
| 29 | gedeeltelijke korting o18: behouden betaald | behouden | behouden | GOED |
| 30 | hoofdletters in bron o19: geen gok, pagina onbekend | pagina-onbekend | pagina-onbekend | GOED |
| 31 | utm_content niet van onze knop o20: pagina onbekend | pagina-onbekend | pagina-onbekend | GOED |
| 32 | utm_content van andere eigen pagina o21: niet VRoid | None | None | GOED |
| 33 | totaal kliks per plek | {'menu': 1, 'hero': 2, 'ways': 1, 'onder': 1, 'onbekend': 2, 'pagina-onbekend': 1} | {'menu': 1, 'hero': 2, 'ways': 1, 'onder': 1, 'onbekend': 2, 'pagina-onbekend': 1} | GOED |
| 34 | totaal behouden betaalde Pro per plek | {'menu': 2, 'hero': 2, 'ways': 2, 'onder': 2, 'onbekend': 2, 'pagina-onbekend': 4} | {'menu': 2, 'hero': 2, 'ways': 2, 'onder': 2, 'onbekend': 2, 'pagina-onbekend': 4} | GOED |
| 35 | niet geteld als verkoop | {'gratis': 1, 'terug': 1, 'status-onbekend': 2} | {'gratis': 1, 'terug': 1, 'status-onbekend': 2} | GOED |
| 36 | geen conflicten in de fictieve set | [] | [] | GOED |

36 van 36 toetsen goed

Telling fictieve gegevens: {'klik': {'menu': 1, 'hero': 2, 'ways': 1, 'onder': 1, 'onbekend': 2, 'pagina-onbekend': 1}, 'behouden_pro': {'menu': 2, 'hero': 2, 'ways': 2, 'onder': 2, 'onbekend': 2, 'pagina-onbekend': 4}, 'niet_geteld_vroid': {'gratis': 1, 'terug': 1, 'status-onbekend': 2}, 'conflict_ids': []}

Uitslag code van het script: 0
