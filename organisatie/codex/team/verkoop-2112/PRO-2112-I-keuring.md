# PRO-2112-I keuring: houdt de meting de twee demo-links uit elkaar? (ma 21 dec 2026)

Gekeurd: `organisatie/codex/team/verkoop-2112/demo-meting.md`. Keurder: onafhankelijke keurder (Claude), niets gebouwd, niets aan de meter veranderd. Proeven gedraaid op kopieën in een kladmap buiten de repo, met fictieve orders.

## Per punt

| # | Vraag | Oordeel | Bewijs |
|---|---|---|---|
| 1 | Klopt de claim dat `verkoop_rij` (scorebord_bronnen.py r285) en `gumroad_dagen` (meters/bronnen.py r204) de twee demo-links niet uit elkaar houden? | JA | `verkoop_rij` bewaart alleen utm_source, utm_medium, utm_campaign (r300 tot r302); `VERKOOP_KOLOMMEN` (r309) heeft geen utm_content en geen optie. Kolomkop van `organisatie/meten/verkopen.csv` gelezen: geen utm_content, geen licentie. `gumroad_dagen` telt per `utm_source` alleen (r213). |
| 2 | Proef en tegenproef zelf nagedaan? | JA, uitkomst gelijk aan het stuk | Twee fictieve orders van 19.00, `utm_source=pro-demo`. Oude code: proef en tegenproef geven allebei alleen `pro-demo = 2`, utm_content en licentie leeg. Met de diff: proef `pro-demo|demo-personal = 1`, `pro-demo|demo-studio = 1`, `pro-demo|personal = 2`; tegenproef `pro-demo|onbekend = 2`, licentie 1 Personal en 1 Studio. Totaal `pro-demo = 2` en omzet 38.00 blijven gelijk. |
| 3 | Laat de diff bestaande uitvoer en tests ongemoeid? | NEE | (a) `scorebord_herkomst_test.py` en `scorebord_codes_test.py` slagen op de kopie, voor en na (OK). (b) `organisatie/codex/samenwerking/groei/toets_licentiemeting.py` slaagt voor de diff en faalt erna: `ValueError: Export gewijzigd, controleer het onderscheid opnieuw`. Die toets is bewust zo gebouwd als wachter; het stuk noemt hem niet. (c) `meters/bronnen.md` verandert wel: `maak_md` neemt elke nieuwe sleutel op in de tabel "Per bron (utm_source)", als `andere bron (niet door ons gezet of ouder)` met overal `onbekend` (zelf gedraaid). Dat is misleidend. (d) De `|` in `pro-demo|demo-personal` breekt de markdowntabellen "Per bron" en "Per dag" (extra kolom). (e) `toets_deelretour.py` slaagt voor en na; `toets_verkoopdag.py` faalt al voor de diff (tijdzone ontbreekt op deze machine), dus geen oordeel. |
| 4 | Is het meetgat over utm_content in Gumroad /v2/sales terecht? | DEELS | Het stuk zegt dat de API-docs geen utm_content noemen. Dat klopt niet meer: de openbare docs (curl `https://gumroad.com/api`, bundel `Api-CLcL1W1H.js`) noemen bij het sale-object `utm_source`, `utm_medium`, `utm_campaign`, `utm_term` en `utm_content`, elk met "omitted when the purchase was not driven by a UTM link"; ook `variants` en `variants_and_quantity` staan erin (GEZIEN). Terecht blijft: of het in onze verkopen echt terugkomt, is niet gezien. In `verkopen.csv` heeft maar 1 van de 15 verkopen een utm (5 dec, `mail/avatar/elexy6`). Verkopen die via een link met utm kwamen (12 dec code CJT, link met `utm_source=outreach-mail&utm_content=ampmultimedia`; 15 dec code CJH, link met `utm_content=kirigamihakua`) hebben lege utm-velden. utm komt dus vaak niet mee, ongeacht welk veld. |
| 5 | Testkoop met een 100%-code: mag niet. Is een eigen `utm_campaign` per link een goede uitweg? | Testkoop: NEE, schrappen. Uitweg: JA als aanvulling, niet als bewijs | Een testkoop is in dit bedrijf verboden; het stuk moet hem weghalen. Eigen `utm_campaign` (`demo-personal`, `demo-studio`) werkt met de huidige code zonder wijziging: `verkoop_rij` bewaart hem (zelf gedraaid) en scorebord.md toont hem in Herkomst (`scorebord.py` r251). Maar de zin "die komt wel terug" is niet bewezen: volgens de docs geldt voor utm_campaign dezelfde voorwaarde als voor utm_content, en punt 4 laat zien dat utm vaak helemaal ontbreekt. De uitweg is dus goedkoop en zonder risico, maar geen garantie. De licentie via `variants` hangt niet van utm af en is het sterkere deel van het voorstel. |

## Moet (voor het voorstel wordt toegepast)
1. De testkoop met een 100%-code uit het stuk halen. Bewijs komt alleen uit een echte verkoop.
2. De zin over de docs verbeteren: de docs noemen utm_content wel (curl gumroad.com/api); het gat is dat het in onze eigen data nooit gezien is en utm vaak leeg blijft (12 dec en 15 dec).
3. "die komt wel terug" bij utm_campaign vervangen door: zelfde voorwaarde als utm_content, niet gezien in onze data.
4. De diff mag `meters/bronnen.md` niet ongemerkt veranderen: de nieuwe tellingen niet in de tabel "Per bron" laten vallen (bijvoorbeeld de bronnen-lijst in `maak_md` beperken tot maat "verkopen Gumroad" of "bezoek dortus.com"), en een scheidingsteken gebruiken dat geen `|` is (bijvoorbeeld `/` of `:`).
5. `toets_licentiemeting.py` noemen en bewust bijwerken in dezelfde wijziging (de wachter slaat nu terecht aan), niet versoepelen zonder reden.

## Mag
- De bestaande, strengere `licentie()` uit `toets_licentiemeting.py` gebruiken (alleen bekende labels, alleen het Pro-product, precies één optie, anders `onbekend`) in plaats van alle waarden aan elkaar plakken en afkappen op 40 tekens. Het Studio-label (43 tekens) past nu toevallig net na het weghalen van haakjes en komma's.
- De licentietelling beperken tot Click Joints Pro; nu telt elk betaald product met een optie mee onder zijn utm_source.
- Beide doen: eigen `utm_campaign` per link in demo.md (wijziging aan de mailtekst, apart te keuren) en utm_content in de meter, zodat elk veld dat Gumroad teruggeeft gezien wordt.

## Eindoordeel
NIET AKKOORD. De analyse (punt 1 en 2) klopt en is goed nagedaan. Het stuk zegt ten onrechte dat bestaande uitvoer gelijk blijft (bronnen.md krijgt misleidende rijen en kapotte tabellen, een bestaande toets faalt), het noemt een verboden testkoop, en het leest de Gumroad-docs verkeerd. Na de vijf moet-punten kan het in één nakeuring door.

## Nakeuring (ma 21 dec 2026, herziene demo-meting.md van 13:21)

Zelf getoetst op twee nieuwe kopieën buiten de repo (oud en nieuw). De diff is met `git apply` letterlijk uit het stuk gehaald en schoon toegepast op alle drie de bestanden.

| Moet-punt | Verwerkt? | Bewijs |
|---|---|---|
| 1 Testkoop weg | JA | Komt niet meer voor; "bewijs komt alleen uit een echte verkoop". |
| 2 Docs-zin | JA | Zegt nu dat de docs utm_content noemen en dat het gat in onze eigen data zit (1 van 15 verkopen met utm). |
| 3 utm_campaign | JA | "zelfde voorwaarde, niet gezien in onze data, geen bewijs en geen garantie". |
| 4 bronnen.md | JA | maak_md met de echte bronnen.csv plus een fictieve dag, oud tegen nieuw: de tabel "Per bron" is gelijk in proef, tegenproef en bij een ander product (zelf vergeleken). Het enige verschil is een paar regels in "Per dag", met bron `pro-demo` en maat `verkopen Gumroad licentie personal` of `studio`. Er staat geen `|` in de bronnaam en geen nieuwe "andere bron". |
| 5 Wachter toets_licentiemeting.py | JA, en strenger | De oude wachter eiste alleen dat de export geen licentie onderscheidt. De nieuwe eist voor alle 12 gevallen dat de export dezelfde licentie geeft als de strenge `licentie()` van de toets, en dat de drie varianten alleen in `licentie` verschillen. Mutatieproef: `licentie_van` laten antwoorden met altijd "personal" geeft `ValueError: Export geeft een andere licentie dan de toets`. De wachter vangt dus een fout die de oude niet zou zien. De toets haalt de product-id live op en slaagt, dus de vaste `PRO_ID` klopt met de openbare productdata. |

Toetsen, oud en nieuw (zelf gedraaid):
- `scorebord_herkomst_test.py` en `scorebord_codes_test.py`: OK en OK.
- `toets_deelretour.py`: 16 goed en 16 goed.
- `toets_bronretour.py`: gelijke uitvoer.
- `toets_free_pro.py` met click-joints-free.zip (curl van dortus.com, SHA-256 begint met a40d40675d08): slaagt oud en nieuw.
- `toets_licentiemeting.py`: slaagt oud (oude wachter) en nieuw (nieuwe wachter).
- `toets_verkoopdag.py`: oud en nieuw gelijk, 14 goed met 4 afwijkende exportdagen. Die afwijking bestond al.

Proef en tegenproef, nieuw (zelf gedraaid):
- Proef: 2 verkopen `pro-demo`, licentie personal = 2, utm_content demo-personal en demo-studio per exportrij.
- Tegenproef: licentie personal = 1 en studio = 1, utm_content leeg.
- Ander product: licentie leeg en geen extra maat.
- In alle gevallen blijven het totaal en de omzet gelijk aan de oude code.

Kanttekening (mag, geen moet): de licentie wordt in bronnen.py alleen geteld bij verkopen met een utm_source, want de telling hangt aan de bestaande lus. Een Pro-verkoop zonder utm heeft zijn licentie wel in verkopen.csv, maar niet in bronnen.md. Het stuk zegt dat eerlijk ("per betaalde Pro-verkoop met utm_source").

**Eindoordeel nakeuring: AKKOORD.** De diff mag zo worden toegepast, samen met de bijgewerkte wachter. De utm_campaign-aanvulling in demo.md is een tekstwijziging en gaat apart langs de keuring.

## Nakeuring correctie Codex (ma 21 dec 2026, link_van in plaats van _schoon voor utm_content)

Zelf getoetst op kopieën buiten de repo. Er is niets gedownload: de zip voor `toets_free_pro.py` staat sinds de vorige nakeuring in de kladmap (SHA-256 begint met a40d40675d08).

**Toepassen met de originele regeleinden.** Bestanden uit HEAD gehaald via `git archive`, het diff-blok als bytes uit demo-meting.md geknipt (bevat 9 CR's), en toegepast met `git -c core.autocrlf=false apply`. Zowel de check als het toepassen gaan schoon voor alle vier de bestanden. `meters/bronnen.py` heeft in HEAD 348 regels, allemaal CRLF; na toepassen 351, allemaal CRLF. Er zijn geen gemengde regeleinden. De andere drie bestanden blijven LF.

**Toetsen, oud (HEAD) en nieuw (zelf gedraaid):**

| Toets | Oud | Nieuw |
|---|---|---|
| scorebord_herkomst_test.py | 14 OK | 15 OK (DemoLink erbij) |
| scorebord_codes_test.py | 5 OK | 5 OK |
| toets_licentiemeting.py | geslaagd (oude wachter) | geslaagd (nieuwe wachter, 12 gevallen) |
| toets_free_pro.py | geslaagd | geslaagd |
| toets_bronretour.py | 56 metingen, gelijke uitvoer | 56 metingen, gelijke uitvoer |
| toets_deelretour.py | 16 goed | 16 goed |
| toets_verkoopdag.py | 14 goed, 4 afwijkende exportdagen | gelijk; de afwijking bestond al |

**Mutatieproef DemoLink.** Ik heb `link_van(s)` teruggezet naar `_schoon(s.get("utm_content"))`. DemoLink faalt dan. De nieuwe toets bewaakt dus precies de correctie.

**maak_md met de echte bronnen.csv, oud tegen nieuw.** De tabel "Per bron" is gelijk bij de proef, de tegenproef en bij een ander product. De enige extra regels staan in "Per dag":
- proef: `pro-demo | verkopen Gumroad licentie personal | 2`;
- tegenproef: `personal 1` en `studio 1`;
- ander product: geen extra regels.

Totaal en omzet zijn overal gelijk aan HEAD.

**Proef en tegenproef.**
- Proef: utm_content `demo-personal` en `demo-studio`, beide licentie personal.
- Tegenproef: utm_content leeg, licentie personal en studio.
- Ander product: link `demo-studio`, licentie leeg.

**Extra randgevallen voor link_van (zelf bedacht).** Alleen `pro-demo` met exact `demo-personal` of `demo-studio` geeft een waarde. Al het andere geeft leeg, ook via `verkoop_rij`:
- lege string, en een lege bron met lege code;
- unicode-streepjes `demo\u2011studio` en `demo\u2013personal`, de volle-breedte d (`\uff44emo-studio`) en een onzichtbare spatie op het eind (`\u200b`);
- `demo-personal` gevolgd door een tab, een spatie of een newline;
- hoofdletters (`DEMO-STUDIO`, `Pro-Demo`) en een spatie voor de bron;
- dict, tuple, bytes en lijst als code;
- dict of None als bron;
- `demo-personal|x`, de bron `superhive-pro-demo`, en `demo` als deel van een geldige code. Omdat LINKCODES een tuple is, is dat geen substring-treffer.

**Mag (geen moet).**
- Een str-subklasse met de juiste tekst komt erdoor als subklasse. Dat is onschadelijk, want de csv schrijft gewone tekst.
- `gumroad_dagen` maakt utm_source klein, `link_van` niet. Een verkoop met `Pro-Demo` telt dus wel onder pro-demo, maar krijgt geen link. Dat is streng en geeft nooit een verkeerde link, alleen een lege. Wie dat anders wil, kan de bron ook klein maken in link_van.

**Eindoordeel nakeuring correctie Codex: AKKOORD.** De correctie doet wat Codex vroeg: alleen exacte codes voor pro-demo, anders leeg. De diff past met de originele regeleinden, de bestaande uitvoer en toetsen blijven gelijk, en de nieuwe toets vangt een terugval naar _schoon.
