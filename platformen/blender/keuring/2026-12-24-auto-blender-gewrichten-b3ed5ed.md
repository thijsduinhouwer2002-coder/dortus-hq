# Keuring blender-gewrichten (Click Joints), 24-12-2026, automatische keurder
Wat ik keurde: commit b3ed5ed8b (dc2dfce..b3ed5ed), bestand `producten/blender-gewrichten/click_joints/gewricht.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging zet `KOM[0]` en `KRAAG[0]` na `bereid` altijd terug op None, ook bij een fout (try/finally). Zo erft het Pro-scharnier de kogelmaten niet meer. Dat past bij de commitregel "maten van de kogel gelden niet voor het scharnier". | Feit (uit de diff) | Hoog | Een e2e-run waarin een scharnier na een kogelgewricht gemaakt wordt, met de uitslag van de kom en kraag. |
| 2 | Direct na de `bereid`-aanroep volgt een tak voor `HEEL_VLAK` (melding `MELD_VAST`). Als die tak `bereid` nog eens aanroept met dezelfde kom en kraag, werkt die tweede poging nu zonder kom en kraag. | Vermoeden | Midden | De code onder de diff (na regel 460) en een toets met een figuur dat in die tak komt (haar tegen de rug). Blijft de uitslag gelijk aan vóór de wijziging, dan is het weerlegd. |
| 3 | De commitregel zegt "Click Cuts eruit". In de diff staat daar niets van: alleen `gewricht.py` is veranderd, met één try/finally. | Feit dat het niet in de diff staat; of het elders gebeurde is onbekend | Hoog | `git show b3ed5ed8b --stat` en een zoekopdracht naar "Click Cuts" in de repo. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test meegestuurd of aangepast voor het scharnier-na-kogel geval. Er is dus ook niets aangepast om te slagen. | Feit | Hoog | Tests niet aangepast om te slagen (ok), maar een regressietoets ontbreekt. |
| 2 | `gewricht.py` heeft meer dan 455 regels en wordt met dit commit iets groter. | Feit (regelnummer in de diff) | Hoog | Bestanden onder ±400 regels (kan, het bestand was al te groot). |
| 3 | `architectuur.md` is niet bijgewerkt. Voor een kleine reset-fix is dat te verdedigen, maar de nieuwe regel (kom en kraag worden na `bereid` gewist) staat nergens. | Feit | Midden | architectuur.md bijgewerkt (kan). |
| 4 | Geen persoonsgegevens, sleutels of cijfers zonder label in de diff. | Feit | Hoog | Geen persoonsgegevens (ok). |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Alleen een interne code-fix, niets zichtbaars te beoordelen. Als hij werkt, voorkomt hij een scharnier met kogelmaten. Dat is voor een Pro-koper een merkbare fout minder. | Een korte regel in CHANGELOG.md als dit in Pro bij klanten kon voorkomen (bij de eerstvolgende uitgave). | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: geen beeld, winkeltekst of scherm in deze wijziging, dus geen cijfers en geen blinde test nodig. De volgende klantzichtbare uitgave moet die wel krijgen.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer of de `HEEL_VLAK`-tak onder de diff `bereid` opnieuw aanroept met `een_lid.KOM` of `KRAAG`. Zo ja, zet de reset pas ná die tak, anders verandert het gedrag van kogelgewrichten in dat geval. Dit is mijn grootste zorg, maar alleen een vermoeden. Bevestig of weerleg het met de groene e2e-run op 4.2, 5.2 en 5.3.
2. Leg uit of verwijder "Click Cuts eruit" uit de commitregel. De diff laat dat niet zien.
3. Voeg een toets toe: scharnier (Pro) direct na een kogelgewricht, met een controle dat `KOM[0]` en `KRAAG[0]` daarna None zijn.
4. Werk `architectuur.md` bij met de reset na `bereid`, en splits `gewricht.py` bij een volgende ronde.

---
Automatische keurder, model `claude-sonnet-5-5`, 19515 tokens in, 2866 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
