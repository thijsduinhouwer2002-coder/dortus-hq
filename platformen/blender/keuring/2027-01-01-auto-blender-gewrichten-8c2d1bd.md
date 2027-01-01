# Keuring blender-gewrichten Biped-waarschuwing, 01-01-2027, automatische keurder
Wat ik keurde: commit 8c2d1bd (reeks 4ed6667..8c2d1bd), bestand `producten/blender-gewrichten/gewrichten-check/gewrichten.js`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nieuwe regex `BIPED` herkent uit de tekst namen als "Bip01 L UpperArm", "Bip01 Spine" en "Bip01_L_Thigh", ook met een namespace ervoor (`split(":").pop()`). | Feit (regex gelezen) | hoog | Een run met een echte Biped-FBX: de melding moet verschijnen. |
| 2 | Bij een herkende Biped stopt `meet` met een nette melding in plaats van een schatting. Dat past bij de opdracht (geen beloftes die niet kloppen), want de schatting klopte volgens de commentaar niet (7 voorspeld, 2 echt). | Vermoeden | midden | Een proef met een Biped-figuur en een aanroep van de controle. |
| 3 | Mixamo en andere rigs worden niet geraakt: het patroon begint met `^bip` en niet-Biped-namen raken daar niet aan. | Feit (regex gelezen) | midden | Een proef met een Mixamo-rig: de schatting moet zoals voorheen werken. |
| 4 | Of de aanroeper de `fout(...)` netjes toont, staat niet in deze diff. `fout` en `b.naam` komen uit code die ik niet zie. | Vermoeden | laag | De bovenliggende code lezen, of een run waarin de melding in beeld komt. |
| 5 | De commit noemt "en logboek (#1366)" en de commentaar verwijst naar een regel in `teksten.js`. Geen van beide staat in de gewijzigde bestanden. | Feit (bestandslijst) | hoog | De volledige commit bekijken. Mogelijk zit het in een ander bestand of ging het niet mee in de diff. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test voor de nieuwe tak toegevoegd en er is ook geen test aangepast. | Feit | hoog | Tests: niet aangepast om te slagen (hier niet overtreden, maar de nieuwe tak is ongetest). |
| 2 | De cijfers in de commentaar ("vrouw 7 voorspeld, 2 echt", 30 cm, versie 1.2.34) zijn "nagemeten", maar hebben geen label GEZIEN, DERDEN of GOK. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK. |
| 3 | `architectuur.md` is niet bijgewerkt voor het nieuwe weiger-gedrag. Of de check daar beschreven staat, zie ik niet. | Vermoeden | laag | architectuur.md bijgewerkt. |
| 4 | Of het bestand onder de ±400 regels blijft, is niet te zien (de diff begint bij regel 179). | Vermoeden | laag | Bestanden onder ±400 regels. |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De melding is eerlijk en duidelijk, maar zegt niet wat de gebruiker nu kan doen. Het is een doodlopende weg. | Eén zin erbij, bijvoorbeeld "Retarget to another rig first" of "Follow the update on our page". | klein |
| 2 | De tekst noemt "1.2.34, the version on sale now". Zodra er een nieuwere versie is, klopt dat niet meer. | Het versienummer uit een constante halen, of "this version" zeggen. | klein |
| 3 | Wie een Biped gebruikt, ziet nu helemaal niets meer. Een schatting met een duidelijke waarschuwing zou misschien nuttiger zijn. Dat is een keuze van het team. | De afweging vastleggen in het logboek. | klein |

## Deel C: is het goed genoeg?
Dit is een foutmelding in tekst. Er is geen beeld, spel of winkeltekst om te vergelijken met een concurrent, dus ik geef geen cijfers. Uit tekst kan ik dit niet eerlijk beoordelen. Een mens (Daan of Iris) kijkt naar hoe de melding in beeld staat. De blinde test is hier niet van toepassing, want het is geen beeld dat een klant als eerste ziet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Een test toevoegen met een Biped-figuur (melding) en een niet-Biped-figuur (schatting blijft werken).
- Controleren dat `fout` en `b.naam` bestaan en dat de melding in de interface verschijnt.
- Nakijken waar het "logboek" en de `teksten.js`-regel uit de commit zijn gebleven.
- Bij de cijfers in de commentaar GEZIEN of GOK zetten.
- In de melding een volgende stap noemen en het vaste versienummer vermijden.
- Bij live gaan van Pro 1.2.38 het blok en de regel in `teksten.js` weghalen, zoals de commentaar zelf zegt. Op de lijst zetten.

---
Automatische keurder, model `claude-sonnet-5-5`, 19857 tokens in, 4306 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
