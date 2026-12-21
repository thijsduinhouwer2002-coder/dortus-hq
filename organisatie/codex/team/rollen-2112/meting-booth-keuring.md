# Keuring meting-booth, 22 dec 2026, onafhankelijke keurder
Wat ik keurde: `meting-booth.patch` (alleen `meters/meet.py`) en `meting-booth-proef.py`, op een verse uitpak van origin/main 0a7cc1d635.
Akkoord: ja

## Zelf gedraaid (python3, PYTHONUTF8=1, zonder GUMROAD_ACCESS_TOKEN)
| Toets | Voor de patch | Na de patch |
|---|---|---|
| `git apply --check` | schoon | n.v.t. |
| `meting-booth-proef.py` (14 toetsen) | 5 goed, 9 fout (rc 1) | 14 goed, 0 fout (rc 0) |
| `scorebord_herkomst_test.py` | 15 van 15 | 15 van 15 |
| `scorebord_codes_test.py` | 5 van 5 | 5 van 5 |

De proef faalt dus echt zonder de patch.

## Narekening op de echte registers (alleen totalen)
| | Losse registers opgeteld | `meet.verkoop()` na de patch | Voor de patch |
|---|---|---|---|
| Gumroad betaald | 7, $136.15 | 7, $136.15 | 7, $136.15 |
| Superhive | 4, $35.63 | 4, $35.63 | 4, $35.63 |
| BOOTH Pro | 1, 3000 yen | 1, 3000 yen | onbekend |
| Betaald totaal ooit | 12 | 12 | 11 |
| Omzet USD | $171.78 | $171.78 | $171.78 |
| Omzet yen, eigen regel | 3000 | 3000 | geen regel |

Geen rij in de echte registers valt op "overig" of heeft een kolom te veel.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle vijf de eisen kloppen: aantal plus yen, meegeteld in het totaal, dollars ongemoeid, zichtbare yenregel (ook in de bovenste tabel), en "onbekend" zonder bestand. | feit | hoog | tabellen hierboven |
| A2 | Vorige dag "onbekend": geen crash, verschil toont "-", yenregel "nieuw". De dag erna klopt het verschil (+1 en +7800 in mijn nepgeval). | feit | hoog | volledige gang door `main()` met eigen nepgeschiedenis |
| A3 | Een bedrag `3,000` zonder aanhalingstekens telt stil als 3 yen; het aantal blijft goed. Het huidige bestand heeft dit niet. | feit | hoog | rij `2026-12-04,10:00,Click Joints Pro,Personal,3,000,nep,ja` geeft 1 verkoop, 3 yen |
| A4 | Een leeg bedrag of een te korte rij telt als 1 verkoop met 0 yen, zonder melding. Superhive doet hetzelfde. | feit | hoog | rij `2026-12-04,10:00,Click Joints Pro` |
| A5 | `"3,000"`, `3.000`, `3000.0`, `¥3000`, een ontbrekende kolom of puntkomma's: de stap verkoop stopt met een zichtbare foutregel. Dan ontbreken ook het totaal en de dollaromzet. Voor de patch raakte een fout in het BOOTH-bestand die niet. Een fout in het Superhive-bestand doet dit nu al. | feit | hoog | bedrag `3.000`: ValueError, geen `verkoop\|totaal\|...` |
| A6 | Een onbekende productnaam (bijvoorbeeld in het Japans) of Split Pro telt stil niet mee. Superhive doet hetzelfde. | feit | hoog | product `クリックジョイント` geeft BOOTH 0 |
| A7 | De eerste stand na de patch toont "+3" bij betaalde verkopen tegenover 21 dec. Dat zijn 1 BOOTH en 2 Superhive die later zijn ingevoerd, niet 3 verkopen van die dag. | feit | hoog | `schrijf(True)` met de echte geschiedenis |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De patch raakt alleen `meters/meet.py`; geen bestaande test aangepast. | feit | hoog | tests niet aanpassen |
| B2 | Geen persoonsgegevens; de uitvoer toont alleen aantallen en totalen. | feit | hoog | openbare repo |
| B3 | `meters/LEESMIJ.md` regel 11 zegt nog dat BOOTH onbekend is. Dat klopt na de patch niet meer. | feit | hoog | uitleg bijwerken |
| B4 | `meet.py` was al 530 regels, boven de richtlijn van 400. Niet door deze patch ontstaan. | feit | hoog | ±400 regels |

Deel C geldt niet: een klant ziet dit niet.

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. LEESMIJ regel 11 bijwerken, liefst in dezelfde commit (B3).
2. In het dagrapport de "+3" uitleggen als inhaalslag (A7).
3. Een rij met een kolom te veel of een leeg bedrag laten opvallen (A3, A4).
4. Een fout in het BOOTH-bestand de dollartotalen niet laten meenemen (A5).
