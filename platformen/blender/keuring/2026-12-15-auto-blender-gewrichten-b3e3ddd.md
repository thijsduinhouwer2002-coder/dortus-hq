# Keuring glad.py (Make watertight, gezicht apart remeshen), 15-12-2026, automatische keurder
Wat ik keurde: commit bfd0a4cee (`betaald/glad.py`, `proeven/vroid-glad/proef_glad.py`, `architectuur.md`)
Akkoord: ja

Dit ja geldt alleen voor samenvoegen. De code staat niet in `betaald/__init__.py`, dus voor de gebruiker verandert niets. Registreren en uitbrengen in Pro 1.2.31 kan pas na de punten onder "Kan" hieronder.

## Deel A: doet het wat beloofd is?
De opdracht is hier de taak "ringen om de ogen weg, haar en strik niet slechter", zoals in `architectuur.md` en de commitregel beschreven. Er staat niets over in `ontwerp.md`.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit noemt voor/na-beelden, maar die zitten niet in deze wijziging ("niets meegestuurd"). Of de ringen weg zijn en haar, strik en kraag gelijk blijven aan de oude weg is dus uit de tekst niet te zien. | Feit (beelden ontbreken), vermoeden (resultaat) | Hoog | Voor/na-renders met de Read-tool bekijken, naast de keuring van 15 dec (poging 1, nee). |
| 2 | De opzet past bij de gemelde fouten van poging 1. Alleen kleine en dikke eilanden (gemiddelde dikte 2V/A minstens 4 voxels) gaan apart, de rest gaat mee in de oude remesh, en er is lijm (1,5 voxel naar binnen). | Vermoeden | Midden | Een nieuwe run op AvatarSample_D: weinig losse stukken, geen gat in het haar, geen schilfers op kraag en strik. |
| 3 | Bij een fout, bij foute randen of zonder Manifold of SDF valt de code terug op de oude remesh, met een regel in de console. Zo kan de gebruiker niet met een kapot figuur achterblijven. | Feit (uit de code) | Hoog | Een test die de terugval echt afdwingt. |
| 4 | De drempels `KLEIN = 0,25` en `DIK_VOXELS = 4` zijn op één figuur afgesteld (D). Of ze op andere VRoid- en Mixamo-figuren dezelfde keuze geven, is niet getoond. | Vermoeden | Midden | Een run op de andere proeffiguren (Mixamo, een koperfiguur). |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `glad.py` is 210 regels en het proefscript 243, dus beide blijven onder ±400. | Feit | Hoog | Bestandsgrootte |
| 2 | `architectuur.md` is bijgewerkt en zegt eerlijk: niet geregistreerd, nakeuring nodig, poging 1 afgekeurd. | Feit | Hoog | Architectuur bijwerken |
| 3 | Er is geen test voor `glad.py` in de e2e, alleen een handmatig proefscript. Geen test is aangepast om te slagen. | Feit | Hoog | Tests |
| 4 | De cijfers in de docstring (GEZIEN 15 dec, 0,3 mm, 91% rok, 429 stukjes) kan ik uit de tekst niet narekenen. Ze verwijzen naar `proeven/vroid-glad/`, dat ik niet zie. | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Het proefscript is Windows-only (ctypes `kernel32`) en heeft een dode regel (`n = len(... ) if False else 0`). Voor een proef is dat acceptabel. | Feit | Hoog | Netheid (kan) |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. | Feit | Hoog | Persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Dit kan ik niet zien: ik heb geen beelden.
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Make watertight doet nu bij zo'n figuur drie of meer remeshes (rest, alles, lijm, plus één per eiland). Dat kan de wachttijd en het geheugengebruik flink verhogen. Pro 0.1.9 loste eerder een tekort aan geheugen op. | Tijd en piek-RAM meten op D, en een melding bij lang werk. | Midden |
| 2 | `eilanden()` loopt in pure Python over alle randen en punten. Op een figuur van 300K driehoeken of meer kan dat merkbaar traag zijn. | Een scipy- of bmesh-variant, of eerst meten. | Klein |

## Deel C: is het goed genoeg?
Er is een blinde test nodig voor beelden die een klant als eerste ziet. Deze wijziging is geen winkelbeeld. Ik geef geen cijfers, omdat ik niets heb om naast een concurrent te leggen.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Geen beelden in de wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Niet te beoordelen uit tekst. |
| Zou Thijs er trots op zijn? | geen cijfer | Niet te beoordelen uit tekst. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** niets voor deze wijziging, want de code is niet geregistreerd en het gratis deel is ongewijzigd.

**Kan, maar hoort erbij vóór registreren in Pro 1.2.31 (dan is het een moet):**
- Voor/na-beelden naast poging 1 bekijken, bij voorkeur ook van haar, strik, kraag en de ogen van dichtbij.
- Een e2e-test of vaste proef die vastlegt dat het resultaat gesloten is en de terugval werkt.
- Tijd en piek-RAM meten op een groot figuur.
- Een tweede en derde figuur proberen (Mixamo, koperfiguur).
- Daan keurt het uiterlijk. Zonder dat is akkoord voor uitbrengen nee.

**Kan, klein:**
- De dode regel in `eilanden_tel` en de Windows-only ctypes in het proefscript opruimen.

---
Automatische keurder, model `claude-sonnet-5-5`, 30757 tokens in, 4621 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
