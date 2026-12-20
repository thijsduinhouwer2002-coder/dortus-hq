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

## Vervolg B: order_id aan de invoer en negatief bedrag (2026-12-20 01:10 NL)

Gewijzigd: ontdubbel() stript order_id, legt lege of witruimte-id apart (niet geteld); tel() geeft leeg_id; order_status() maakt negatief bedrag onbekend, of terug als terug=ja. 14 toetsen erbij (37 tot 50).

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
| 37 | randspatie ' A' na 'A': één order | (1, 0, 0) | (1, 0, 0) | GOED |
| 38 | randspatie ' A' voor 'A': één order | (1, 0, 0) | (1, 0, 0) | GOED |
| 39 | randspatie 'A ' met andere inhoud: conflict, telt niet | (0, 1, 0) | (0, 1, 0) | GOED |
| 40 | lege id: telt niet, apart zichtbaar | (0, 0, 1) | (0, 0, 1) | GOED |
| 41 | id met alleen witruimte: telt niet, apart zichtbaar | (0, 0, 1) | (0, 0, 1) | GOED |
| 42 | lege id naast geldige: alleen geldige telt | (1, 0, 1) | (1, 0, 1) | GOED |
| 43 | hoofdletters verschillend: 'A' en 'a' zijn twee orders | (2, 0, 0) | (2, 0, 0) | GOED |
| 44 | interne spatie verschillend: 'A B' en 'AB' zijn twee orders | (2, 0, 0) | (2, 0, 0) | GOED |
| 45 | ontdubbel geeft order_id zonder randspaties terug | ['A'] | ['A'] | GOED |
| 46 | negatief bedrag zonder terugbetaling: onbekend | onbekend | onbekend | GOED |
| 47 | negatief bedrag, terugstatus leeg: onbekend | onbekend | onbekend | GOED |
| 48 | negatief bedrag met vastgestelde terugbetaling: terug | terug | terug | GOED |
| 49 | bedrag 0 blijft gratis | gratis | gratis | GOED |
| 50 | geen lege id in de fictieve set | 0 | 0 | GOED |

50 van 50 toetsen goed

Telling fictieve gegevens: {'klik': {'menu': 1, 'hero': 2, 'ways': 1, 'onder': 1, 'onbekend': 2, 'pagina-onbekend': 1}, 'behouden_pro': {'menu': 2, 'hero': 2, 'ways': 2, 'onder': 2, 'onbekend': 2, 'pagina-onbekend': 4}, 'niet_geteld_vroid': {'gratis': 1, 'terug': 1, 'status-onbekend': 2}, 'conflict_ids': [], 'leeg_id': 0}

Uitslag code van het script: 0

Onafhankelijke proef organisatie/codex/samenwerking/groei/toets_orderid.py:

```
kopie direct (1, 0, 0) voorstel (1, 0, 0)
spatie direct (1, 0, 0) voorstel (1, 0, 0)
terug direct (0, 1, 0) voorstel (0, 1, 0)
leeg direct (0, 0, 0) voorstel (0, 0, 1)
witruimte direct (0, 0, 0) voorstel (0, 0, 1)
hoofdletters direct (2, 0, 0) voorstel (2, 0, 0)
intern direct (2, 0, 0) voorstel (2, 0, 0)
50 bestaande toetsen goed, telling onveranderd
Uitslag code: 0
```

Direct gelijk aan voorstel voor kopie, spatie, terug, hoofdletters, intern. Bij leeg en witruimte telt direct nu ook 0 behouden en 0 conflict; het derde getal is 0 omdat de proef bij direct een lege lijst meegeeft en leeg_id niet uitleest (tel() geeft daar leeg_id 1, zie toets 40 en 41).
