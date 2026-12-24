# Keuring blender-gewrichten (heupspleet tot door de huid), 24-12-2026, automatische keurder
Wat ik keurde: commits d45eda1..0d0e5ef (0d0e5ef6f), vier bestanden in `producten/blender-gewrichten/` (alleen de tekst van de diff)
Akkoord: nee

## Deel A: doet het wat beloofd is?
De opdracht is de commitbelofte: geen scherpe punten meer bij de heup. `ontwerp.md` bevat voor deze wijziging nog geen akkoord. Het laatste akkoord gaat over Pro 1.2.8.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De code laat het omhulsel (`BOL`) ook de spleet aan de rompkant bevatten. `spleet_straal` meet de straal van de kegel tot de huid, en `wijd=True` geldt alleen voor `HIP`. Dat past bij de belofte. | Feit (uit de diff) | hoog | n.v.t. |
| 2 | Of de punten echt weg zijn, staat nergens bewezen. De commentaren zeggen "GEZIEN" voor MakeHuman en Mixamo X Bot, maar er is geen runnummer of uitslag. | Vermoeden | midden | Een groene e2e-run met `toetsen_kogel_schuin.py` in 4.2, 5.2 en 5.3, met de regel "spleet overal open, 0 van 72". |
| 3 | `BOL[0]` wordt pas in `zet_naad` gevuld. `bereid_diep` leest het later. Gaat de volgorde anders, of keert `zet_naad` vroeg terug (de `return maat` bij het eerste `if`), dan blijft `BOL` leeg of oud en doet de fix niets. | Vermoeden | midden | Een run waarin `BOL[0]` bij de heup gevuld blijkt vóór `bereid_diep`. |
| 4 | `_spleet_punten` geeft punten in het lokale frame, en `bereid_diep` telt ze bij `midden` op zonder te roteren. Dat klopt alleen als de werkmesh in dat frame staat. De tekens `-1 if andere_kant == "A" else 1` zijn niet na te rekenen. | Vermoeden | laag | Een beeld of meting van het omhulsel bij een schuine heup, links en rechts. |
| 5 | `gewricht.kraag_profielen` wordt vervangen op de module. Heeft een andere module de functie al met `from ... import` binnengehaald, dan raakt de patch die niet. De signatuur `(maat, groot, *a)` is niet te zien. | Vermoeden | midden | Een zoekopdracht naar andere importeurs van `kraag_profielen`, plus de groene run. |
| 6 | De cap `SPLEET_MAX = 1.8` kan bij een zeer brede romp nog punten laten staan. | Vermoeden | laag | Een proef op een figuur met een bredere heup dan MakeHuman. |
| 7 | De Mixamo X Bot die in het commentaar staat, heeft geen eigen toets in deze wijziging. Alleen MakeHuman wordt getoetst. | Feit | hoog | Een toets of run op de X Bot. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` staat niet in de gewijzigde bestanden. Nieuw zijn `BOL`, `spleet_straal`, de parameters `bol` en `wijd`, en de patch op `kraag_profielen`. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | De toets is alleen strenger gemaakt, niet versoepeld om te slagen. | Feit | hoog | Tests niet aangepast om te slagen (goed) |
| 3 | `rig.py` heeft regels boven 1280, dus ver boven de ±400 regels. De wijziging maakt het bestand niet kleiner. Het probleem bestond al. | Feit | hoog | Bestanden onder ±400 regels (kan) |
| 4 | Er zijn geen persoonsgegevens of sleutels in de diff gezien. | Feit | midden (alleen de diff gezien) | Geen persoonsgegevens |
| 5 | "GEZIEN" in de commentaren heeft geen bron (geen run of bestand), anders dan elders in het project. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Er is geen versiebump of changelogregel voor deze zichtbare verandering in Pro. Ik zag alleen de gratis changelog, dus dit is niet zeker. | Vermoeden | laag | Release-hygiëne (kan) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik kan niets zien of spelen. Dit zijn vermoedens uit de code.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een bredere spleet kan er bij de heup anders uitzien en meer buigbereik kosten. Het gevolg voor de buighoek staat nergens. | Een voor/na-beeld van de heup met de gemeten graden in het paneel, bekeken door Daan of Iris. | klein |
| 2 | De schouder blijft bewust zoals hij was. Een gebruiker kan dus nog steeds punten zien bij de schouder. | Zeg het in de notities, of meet de schouder ook. | midden |

## Deel C: is het goed genoeg?
Niet te keuren uit tekst. Er zijn geen beelden en geen vergelijking met een concurrent. Het is ook geen eerste klantbeeld, dus de blindtest geldt hier niet. Cijfers geef ik niet zonder gezien te hebben.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Geen beeld ontvangen. Daan of Iris moet de heup bekijken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Alleen een code-wijziging. |
| Zou Thijs er trots op zijn? | geen cijfer | Zie hierboven. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met `BOL`, `spleet_straal`, `wijd` en de patch op `kraag_profielen` (Deel B 1).
2. Lever een groene e2e-uitslag voor de nieuwe toets in 4.2, 5.2 en 5.3, met de regel "0 van 72" voor beide heupen (Deel A 2). Zonder die uitslag is het "GEZIEN" in de commentaren niet te geloven.

**Kan**
- Controleer de volgorde van `BOL` en `bereid_diep`, en het frame en de tekens van `_spleet_punten` (Deel A 3 en 4).
- Controleer of andere modules `kraag_profielen` al hebben geïmporteerd (Deel A 5).
- Voeg een toets of beeld voor de Mixamo X Bot toe (Deel A 7).
- Splits `rig.py` op (al ver boven 400 regels).
- Laat Daan of Iris de heup bekijken, met het buigbereik ernaast (Deel C).
- Noteer in de changelog dat de heup is veranderd, en wijs de schouder bewust uit.

---
Automatische keurder, model `claude-sonnet-5-5`, 25544 tokens in, 5717 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
