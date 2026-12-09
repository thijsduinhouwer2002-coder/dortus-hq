# Keuring blender-gewrichten architectuur knie-as in het midden, 09-12-2026, automatische keurder
Wat ik keurde: commit bec274f56 (cb543ac..bec274f), alleen `producten/blender-gewrichten/architectuur.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging voegt één zin toe aan de bestaande alinea over Pro 1.2.21. Als de snede van een knie met de as in het midden weigert, probeert `figuur.plaats_gewricht` dezelfde plek nog eens met de oude as. | Feit (diff) | Hoog | Niet van toepassing, dit staat letterlijk in de diff. |
| 2 | De zin noemt een meting op de studio-robot in 4.2.23 (`toetsen_knie_midden`): eerst geweigerd, daarna met de oude as geplaatst, toets weer groen. De code en de toets zitten niet in deze wijziging. | Vermoeden | Midden | De code in `figuur.py` en de toets `e2e/toetsen_knie_midden.py` in een eerdere commit, plus een groene run. |
| 3 | De opdracht (`ontwerp.md`) vraagt hier niets over. De tekst is een bijwerking van de architectuurbeschrijving. | Feit | Hoog | Niet van toepassing. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is bijgewerkt voor de nieuwe terugval. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | Er is geen test aangepast. Alleen een tekstbestand is gewijzigd. | Feit | Hoog | tests niet aangepast om te slagen |
| 3 | In de nieuwe zin staat "toets weer groen" zonder run-nummer. Andere zinnen in dezelfde alinea noemen wel een run of het label GEZIEN. | Feit | Hoog | cijfers met GEZIEN/DERDEN/GOK |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | geen persoonsgegevens |
| 5 | Of het bestand onder de ±400 regels blijft, kan ik niet zien. De hele alinea staat op één zeer lange regel. | Vermoeden | Laag | Het regelaantal van `architectuur.md`. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen, want het is alleen documentatie. Voor de gebruiker is de terugval wel prettig: een knie wordt geplaatst in plaats van geweigerd. Of de melding dan duidelijk is, kan ik uit tekst niet zien. | Kijk bij de volgende keuring op beeld of de gebruiker merkt dat de oude as is gebruikt. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, video, winkeltekst, spel of site van een klant gewijzigd, dus geen blinde test en geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet een run-nummer bij "toets weer groen" voor `toetsen_knie_midden`, zoals bij de andere metingen.
- Controleer dat de code en de toets uit de nieuwe zin in een eerdere commit staan. Deze wijziging bewijst dat niet.
- Splits de lange alinea van Pro 1.2.21 in een paar korte regels. Nu is ze moeilijk na te lezen en loopt het bestand risico op de regelgrens.
- Beschrijf de twee terugvallen apart: die in `scharnier.py` (zwaai-uitsparing) en die in `figuur.plaats_gewricht` (snede weigert). Nu lopen ze in elkaar over.

---
Automatische keurder, model `claude-sonnet-5-5`, 23659 tokens in, 2242 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
