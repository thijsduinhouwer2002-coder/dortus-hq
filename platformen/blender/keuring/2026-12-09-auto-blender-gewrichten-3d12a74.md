# Keuring blender-gewrichten knie met as in het midden (Pro 1.2.21), 09-12-2026, automatische keurder
Wat ik keurde: commits bec274f..3d12a74 (3d12a7454 en 685b78543): architectuur.md, figuur.py, scharnier.py, scharnier_vorm.py, e2e/toetsen_knie_achter.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
Er is geen aparte opdracht voor deze ronde. Ik toets tegen de beschrijving in architectuur.md en tegen de commitberichten. De keuring bec274f5 (M1, K2, K3) kan ik niet zien.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | M1 lijkt opgelost. Terugval op de oude as gebeurt nu alleen bij een `RuntimeError` met "no watertight parts" en alleen als `scharnier.py` de oude as nog niet probeerde (`TERUG`). Bij "overlap" of Tight kiest Figure from rig zelf de volgende plek, nog met de as in het midden. | Feit (uit de diff) | Hoog | Een run op MakeHuman waarin een knie na "overlap" op de volgende plek e = 0 houdt. |
| 2 | K2 lijkt opgelost. De schuine knie (`soort_over`) krijgt geen `ACHTER_KNIE` meer en houdt de oude as. | Feit (uit de diff) | Hoog | De vlagtoets "KNEE schuin" geeft `[None]`. |
| 3 | `TERUG` wordt in `figuur.py` aan het begin en in `finally` gereset. Alleen `scharnier.py` zet hem op True. | Feit | Hoog | n.v.t. |
| 4 | Een geweigerde knie die geen `RuntimeError` gooit maar `{"CANCELLED"}` teruggeeft, krijgt geen terugval meer. De oude voorwaarde dekte dat wel. Het commentaar zegt dat een ERROR-melding als fout binnenkomt. | Vermoeden | Midden | Een run waarin een knie via een CANCELLED zonder fout wordt geweigerd. |
| 5 | K3 kan ik niet toetsen, want de keuring zelf staat niet in de aangeleverde tekst. | Vermoeden | Laag | De tekst van keuring bec274f5. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De test is aangescherpt en niet versoepeld: vijf gevallen (open, overlap, schuin, ELBOW, ANKLE) tegen drie eerder, met een verwachte uitkomst per geval. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | architectuur.md is in dezelfde ronde bijgewerkt. | Feit | Hoog | Architectuur bijgewerkt: ok |
| 3 | In architectuur.md staat nog "toets weer groen" en "gezien in 4.2.23 op de studio-robot". Dat gaat over de oude voorwaarde. Nergens staat dat de nieuwe logica en de aangepaste toets in Blender zijn gedraaid. | Vermoeden | Midden | GEZIEN/GOK eerlijk: zet erbij dat deze versie nog niet is gedraaid, tot de CI groen is |
| 4 | Persoonsgegevens, sleutels en wachtwoorden: geen gezien. | Feit | Hoog | ok |
| 5 | Bestandsgroottes (±400 regels) kan ik uit een diff niet zien. | Vermoeden | Laag | Regelaantal van figuur.py en scharnier.py |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen in deze wijziging, dus ik kan hier niets over zeggen. | Een beeld van een knie met de as in het midden, naast de oude as, op MakeHuman of VRoid. Dat helpt Daan en Iris. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing: er is geen beeld, winkeltekst of ander klantzichtbaar werk, dus ook geen blinde test of cijfers. Het oordeel op beeld en gevoel blijft bij Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet in architectuur.md dat de nieuwe terugvalvoorwaarde en `toetsen_knie_achter.py` nog niet in Blender zijn gedraaid, of noem het run-nummer van de CI zodra die groen is. De zin "toets weer groen" gaat nu over de oude code.
- `scharnier.py` zet `TERUG` op True en reset hem niet. Via de gewone knop Place hinge blijft hij True tot de volgende `plaats_gewricht`. Dat is nu onschuldig, maar reset hem in dezelfde `finally` als `ACHTER_NU`.
- Controleer dat een geweigerde knie altijd een `RuntimeError` geeft en niet een stille CANCELLED (bevinding 4 in deel A).
- Het vinkje van de CI voor 4.2.23, 5.2.3 en 5.3.0 moet groen zijn voor uitbrengen. Dat kan ik uit tekst niet bevestigen.

---
Automatische keurder, model `claude-sonnet-5-5`, 28314 tokens in, 4762 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
