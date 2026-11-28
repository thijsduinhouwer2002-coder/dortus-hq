# Keuring blender-gewrichten Pro 1.2.11 (issue 419), 29-11-2026, automatische keurder
Wat ik keurde: commits cd8d22d..cdfc28a (cdfc28a10), vijf bestanden, alleen de tekst van de wijziging
Akkoord: ja

## Deel A: doet het wat beloofd is?
Beloofd (commit en architectuur.md): een preset Shoulder, Hip of Neck met de cursor midden in het lid en een vooraanzicht snijdt het figuur niet meer in een voor- en achterhelft.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `_binnen_lid` zet bij een preset met de cursor binnen het figuur de as langs het lid (kijk x smalste richting), gericht van het kaderMidden naar het punt. Het punt blijft staan. | Feit (uit de code) | Hoog | n.v.t. |
| 2 | De vlag `kogel_huid.PRESET` staat alleen aan binnen `plaats_preset.execute` en gaat in een `finally` weer uit. Place joint en Figure from rig merken niets. | Feit | Hoog | n.v.t. |
| 3 | De test (c) voor de preset binnen een staaf in vooraanzicht controleert as binnen 3 graden van +X, punt blijft en geen voor-achterverschil in de afmetingen. Dat past bij de belofte. | Feit (tekst van de test) | Hoog | Een groene e2e-run van `test_betaald.py` in 4.2, 5.2 en 5.3. Die uitslag staat niet in de aangeleverde tekst. |
| 4 | Bij een rond of kort lid (breedste doorsnede minder dan 1,5 keer de smalste) blijft de as de kijkrichting. Dan kan het voor-achter-snijden bij een preset met de cursor binnen nog voorkomen, bijvoorbeeld bij een korte arm of een nek in vooraanzicht. De toets (d) voor Neck zet de cursor op de huid, niet erbinnen. | Vermoeden | Midden | Een toets met Neck of een korte arm, cursor binnen, vooraanzicht, en dan de afmetingen van beide delen. |
| 5 | Het voor-achter-snijden met de cursor binnen bij Place joint blijft bestaan. Dat staat openlijk als "apart issue" in de documentatie. | Feit | Hoog | Een eigen issue; hoort niet bij deze belofte. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De oude toets (c) is vervangen, maar de eis is niet versoepeld. Hij is behouden als (c2) voor Place joint, en voor de preset is het gedrag bewust veranderd met nieuwe toetsen. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | `architectuur.md` heeft een nieuwe regel voor `_binnen_lid`, die ook de bewuste beperkingen noemt. | Feit | Hoog | architectuur.md bijgewerkt: ok |
| 3 | De gratis code is niet aangeraakt. Alleen de betaalde bestanden en `cursor_lid.py` zijn gewijzigd. | Feit | Hoog | Twee builds uit één bron, toets_zips: ok |
| 4 | In de diff staat geen versieverhoging naar 1.2.11 (manifest) of changelogregel voor Pro. Die kan eerder zijn gedaan of staat niet in deze selectie. | Vermoeden | Laag | Weerlegd als `blender_manifest.toml` van de betaalde build al 1.2.11 zegt. |
| 5 | Geen bestand komt in de buurt van 400 regels. `cursor_lid.py` is ongeveer 220 regels. Over `figuur.py` en `toetsen_kogel_huid.py` kan ik niets zeggen zonder het hele bestand. | Vermoeden | Midden | Regelaantal van die twee bestanden |
| 6 | Persoonsgegevens, sleutels en wachtwoorden zie ik niet in de wijziging. Er staan geen cijfers voor een winkelpagina in. | Feit | Hoog | Regels: ok |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De melding "Axis turned along the limb (you look at it from the side)." legt uit wat er gebeurde, maar niet wat de gebruiker kan doen als het toch verkeerd staat. | Voeg een korte hint toe, zoals "Look along the limb to keep the view direction". | Klein |
| 2 | De 1,5-regel (breedste doorsnede ten opzichte van de smalste) is een vaste drempel. Bij korte of dikke ledematen valt de preset terug op het oude gedrag zonder uitleg. | Toon een melding als de preset de as niet kon bepalen. | Klein |
| 3 | Beeld of speelgedrag zie ik niet. Of de as in Blender goed uitkomt op een echt figuur, zoals de Yeti of army_man, kan ik niet beoordelen. | Een schermafbeelding van Shoulder met de cursor binnen in een vooraanzicht op een echt figuur, voor Iris of Daan. | Klein |

## Deel C: is het goed genoeg?
Dit is een gedragsfix zonder beeld dat een klant als eerste ziet, en er is geen blinde test. Cijfers geef ik niet, omdat ik niets kan zien of spelen en ik anders cijfers zou verzinnen. Of de Pro 1.2.11 uitgebracht mag worden, blijft aan Daan en Iris (beeld en plezier) en aan de keuring door een agent bij het live zetten.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de e2e-run in 4.2, 5.2 en 5.3 groen zijn voor het uitbrengen. Die uitslag zit niet in de aangeleverde tekst (deel A, 3).
- Voeg een toets toe voor een rond of kort lid met de cursor binnen (deel A, 4).
- Controleer de versie en changelog van Pro 1.2.11 (deel B, 4).
- Maak voor het voor-achter-snijden bij Place joint met de cursor binnen een eigen issue.
- Maak de melding bij terugval op de kijkrichting duidelijker (deel C, 1 en 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 27433 tokens in, 4087 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
