# Keuring blender-gewrichten (Click Joints gratis 0.1.15), 29-12-2026, automatische keurder
Wat ik keurde: commit 372553a95 (bd9bc8d..e50024f): alleen de tekst van `CHANGELOG.md`. De zip `uitgave/click_joints-0.1.15.zip` kreeg ik niet te zien.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging bestaat uit een changelogtekst en een zip. Er staat geen broncode in het verschil. Of de add-on echt de "tweede gewricht"-fix en het paneel "First steps: two knees" bevat, kan ik niet nagaan. | Feit | Hoog | De inhoud van de zip, of een groene e2e-run op precies deze zip. |
| 2 | De changelog beschrijft de fix duidelijk, vanuit de gebruiker: Exploded view of Bend hoeft niet meer gereset. Dat past bij de beschrijving van "Exploded view, standaard aan" in `architectuur.md`. | Vermoeden | Midden | Een test die twee gewrichten achter elkaar plaatst met Exploded view aan en met Bend actief. |
| 3 | De regel "De vorm van de gewrichten, de passing en de export zijn gelijk aan 0.1.14" is een claim zonder bewijs. | Vermoeden | Laag | Een vergelijking van de geometrie tegen 0.1.14, of de bestaande speling- en gesloten-proeven groen op deze zip. |
| 4 | De versie in `blender_manifest.toml` en de datum "29 Dec 2026" kon ik niet naast elkaar leggen. Alleen de datum klopt met vandaag. | Vermoeden | Laag | `toets_zips` groen, en een manifest met versie 0.1.15 in de zip. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen run-id, sha256 of toetsuitslag bij de zip. Een release voor extensions.blender.org heeft een keuring van het echte bestand nodig. | Feit | Hoog | Bewijs vóór live zetten (groene e2e en `toets_zips`) |
| 2 | In `ontwerp.md` staat geen "Akkoord: ja" voor 0.1.15. De laatste akkoorden gaan over 0.1.1, Pro 1.2.6 en Pro 1.2.8. | Feit | Midden | Uiterlijk wordt gekeurd door Daan (ja bovenaan `ontwerp.md`) |
| 3 | Het nieuwe paneelstuk "First steps" is niet in `architectuur.md` bijgewerkt. Dat bestand zit niet in de wijziging. | Vermoeden | Midden | `architectuur.md` bijgewerkt |
| 4 | De changelog heeft 4 punten en blijft naar schatting onder de 1024 tekens. De zinnen zijn vanuit de gebruiker geschreven. | Vermoeden | Midden | Maximaal 5 regels per versie, maximaal 1024 tekens |
| 5 | Ik zie geen persoonsgegevens, sleutels, cijfers zonder bron, Hats-tekst of AI-beeld in het verschil. | Feit | Hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK, geen AI-beeld |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik kan het paneel niet zien of spelen. De opzet (negen stappen, standaard ingeklapt, tips op het moment dat je ze nodig hebt) klinkt als een goede hulp voor een nieuwe gebruiker. Of het fijn voelt, is onbekend. | Een schermafbeelding van het ingeklapte en uitgeklapte paneel, voor Daan | Klein |
| 2 | Het kopje "Changed" zegt alleen dat er niets veranderd is. Dat is ruis voor de lezer. | Dat kopje weglaten of de zin in "Fixed" of "New" opnemen | Klein |
| 3 | Het eerste punt onder "Fixed" is lang (drie zinnen) voor een lijst met releasenotes. | Inkorten tot één zin plus de handeling | Klein |

## Deel C: is het goed genoeg?
Ik heb geen beeld, spel of winkelpagina gezien, dus ik geef geen cijfers. Ik wil niet doen alsof ik het paneel heb gezien. Daarom is dit deel open en blijft het akkoord nee tot Daan of Iris het paneel heeft bekeken.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Geen beeld of scherm gezien |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Alleen changelogtekst gezien |
| Zou Thijs er trots op zijn? | niet te beoordelen | Wacht op het oordeel van Daan over het paneel |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De zip kan niet gekeurd worden. Noem de groene e2e-run (4.2, 5.2 en 5.3) en de sha256 van precies dit bestand. Laat `toets_zips` groen zijn, met het manifest op 0.1.15. Zonder dat mag de zip niet naar extensions.blender.org.
2. Er is geen akkoord voor 0.1.15. Daan moet het nieuwe paneelstuk "First steps" op een echt scherm bekijken en "Akkoord: ja" zetten in `ontwerp.md`, en een keurder moet de uiteindelijke zip nakijken vóór live zetten.

**Kan**
1. Werk `architectuur.md` bij met het nieuwe paneelstuk en de tips.
2. Haal het kopje "Changed" weg of vul het met iets echts.
3. Kort het eerste punt onder "Fixed" in.
4. Controleer dat de releasenotes onder 1024 tekens blijven bij het uitbrengen.

---
Automatische keurder, model `claude-sonnet-5-5`, 19376 tokens in, 4476 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
