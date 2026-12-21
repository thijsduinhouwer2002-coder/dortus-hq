# METING-2112-R: herstel van de Gumroad-meting (V4, 21 dec 2026)

Patch: `meting-2112-r.patch` (3 bestanden, tegen origin/main a78505b5e9). Extra proef: `meting-2112-r-proef.py`. Keuring: `meting-2112-r-keuring.md`. Niets toegepast, niets gecommit, in de proeven alleen fictieve orders.

## Kort
- **Twee van de drie fouten zijn echt en hersteld:** dubbele orders en de verkeerde dag.
- **De derde, euro's onder dollars, is geen fout.** Gumroad geeft `price` al in dollarcenten; `currency` is alleen de munt waarin het product geprijsd staat. De gevraagde wijziging zou een goed bedrag fout maken en zit daarom niet in de patch.
- Daardoor slagen vier van de vijf gevallen van Codex. Geval 5 ("verschillende valuta") faalt bewust: de verwachting daarin klopt niet. **Codex moet die verwachting herzien**; ik heb de test niet aangepast.
- De gepubliceerde aantallen en bedragen zijn niet door deze fouten geraakt. Alleen de dag van een order kan verkeerd staan.

## Oorzaak per fout
| Fout | Plek (origin/main) | Oorzaak | Herstel |
|---|---|---|---|
| Dubbele order | `organisatie/controle/scorebord_bronnen.py` `gumroad_verkopen`, `meters/meet.py` `gumroad_verkopen` | elke pagina werd achter de lijst geplakt; na het anonimiseren is er geen order-ID meer om op te vergelijken | per order-ID één rij, vóór het anonimiseren; de laatst gelezen stand telt. De ID komt niet in de rij. Een order zonder ID blijft apart meetellen |
| Verkeerde dag | `scorebord_bronnen.py` `verkoop_rij` | de eerste 10 tekens van `created_at` (UTC) | `verkoopdag()` rekent om naar Europe/Amsterdam, zomertijd inbegrepen |
| Euro's bij dollars | geen fout | bron (DERDEN): [purchase.rb](https://github.com/antiwork/gumroad/blob/main/app/models/purchase.rb), `as_json` geeft `price: price_cents`, en `price_cents` is met `get_usd_cents` omgerekend | geen. Nog te bevestigen bij de eerste betaalde euro-order: leg `price` naast `formatted_display_price` |

Nodig door het herstel van de dag: `main` in `bronnen.py` bewaart oude regels. Een order die van 21 naar 22 dec schuift, bleef anders ook op 21 dec staan en telde dubbel. Na een verse, volledige lezing gaat zo'n oude Gumroad-regel op 0. Een lege of afgekapte lijst telt niet als volledige lezing en wist niets.

## Tests
| Test | Voor | Na |
|---|---|---|
| Vijf gevallen van Codex | 2 van 5 | 4 van 5 (geval 5: zie boven) |
| Extra proef (zomertijd, meet.py, tweede run, lege en afgekapte lijst) | 11 van 27 | 27 van 27 |
| scorebord_herkomst_test.py | 15 van 15 | 15 van 15 |
| scorebord_codes_test.py | 5 van 5 | 5 van 5 |
| toets_verkoopdag.py | 14 goed, 4 afwijkende exportdagen | 14 goed, 0 afwijkend |
| toets_deelretour, toets_bronretour, toets_orderid, toets_licentiemeting, toets_free_pro | slagen | slagen |

Vóór de patch faalden er drie van de vijf gevallen, niet alle vijf. Geen bestaande test aangepast. `meters/bronnen.py --droog` op het openbare register geeft voor en na dezelfde tabel. Niet getest: een echte lezing met sleutel, dat kan alleen in de workflow.

## Gepubliceerde cijfers
Nagerekend op het openbare, geanonimiseerde register `organisatie/meten/verkopen.csv`, alleen totalen: 15 orders, 7 betaald, samen 136,15 (GEZIEN).

| Bestand en regel | Oordeel |
|---|---|
| `meters/stand.md` r7, r8, r22 tot r27, r34, r35 (9 verkopen, $154.98) | niet geraakt. Geen identieke regels in het register, en Gumroad geeft tot 100 orders per pagina (DERDEN, [API-docs](https://github.com/antiwork/gumroad/blob/main/app/javascript/components/ApiDocumentation/Endpoints/Sales.tsx)), dus met 15 orders is er één pagina |
| `meters/bronnen.md` en `bronnen.csv`, verkopen en omzet per bron | niet geraakt: overal 0, want geen betaalde order heeft een utm_source |
| `organisatie/meten/verkopen.csv` r2 tot r16, kolom datum | mogelijk een dag te vroeg, alleen voor een order tussen 00:00 en 01:00 NL (wintertijd) |
| `organisatie/scorebord.md`, tabel vanaf r55, kolom Datum | zelfde datums, zelfde twijfel |
| `organisatie/meten/dag.csv` r941, r1082, r1083, r1233 | dag klopt: die run schreef de order al vóór 23:00 UTC op de dag zelf weg (tijd van de commit) |

**Nazien:** draai na het toepassen de workflow Scorebord en bekijk `git diff` op `organisatie/meten/verkopen.csv`. Elke regel waarvan alleen de datum een dag opschuift, stond fout. Vooraf kan het ook met de tijd in Gumroad onder Customers (die staat in PST, plus 9 uur is NL).

## Nog een fout, niet in deze patch
`organisatie/meten/dag.csv` telt te weinig Gumroad-verkopen. `scorebord.py` schrijft alleen de lopende dag en draait vast rond 07:00 UTC; wat na de laatste run van die dag verkocht wordt, komt er nooit meer in. Het register heeft betaalde orders op 13 dec (1) en 16 dec (2), dag.csv heeft voor die dagen geen verkoopregel per herkomst (via ...). Gebruik dag.csv dus niet voor verkopen; gebruik `verkopen.csv` of `meters/stand.md`.

## Verkopen per bron: grotere zorg dan deze patch
Alle 7 betaalde orders staan zonder utm_source. Een mogelijke oorzaak: volgens de openbare broncode legt Gumroad een bezoek alleen vast als `utm_source`, `utm_medium` en `utm_campaign` alle drie gevuld zijn (DERDEN, [utm_link_tracking.rb](https://github.com/antiwork/gumroad/blob/main/app/controllers/concerns/utm_link_tracking.rb)). Een "0 verkopen" bij een bron betekent dus niet zeker dat die bron niets verkocht.
- Acht pagina's van dortus.com nagekeken met curl (21 dec 23:58 NL): van de 33 Gumroad-links met een utm_source is er één onvolledig, op `/click-joints/press/` (`?utm_source=press-kit`).
- Niet nagekeken: de o2212-links in de outreach (staan bij de hoofdchat) en de links in winkels en op YouTube.

## Toepassen
`git apply organisatie/codex/team/rollen-2112/meting-2112-r.patch`, daarna de tests hierboven. In het register staat achter een bedrag de prijsmunt van het product (kolom munt), terwijl het bedrag dollars is; tel dus niet per munt op. `meters/bronnen.py` heeft Windows-regeleinden; laat `core.autocrlf` op false staan, anders past de patch niet.

## Keuring
Eerste ronde nee (valutadeel), na herziening akkoord zonder moet-punten. Open kan-punten: een lege lijst in `scorebord.py` maakt `verkopen.csv` leeg, en `meet.py` stopt na 40 pagina's zonder melding. Beide bestonden al.
