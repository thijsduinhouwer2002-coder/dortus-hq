# Keuring blender-gewrichten Pro 1.2.32 (hap uit de flank bij schuine as), 26-12-2026 19:17 NL, automatische keurder
Wat ik keurde: commits 49405a8..4199b25 (4199b2574), alleen de tekst van de wijziging
Akkoord: ja

Ik zie alleen tekst. Of de hap echt weg is, kan ik niet zien: dat staat in de commit en in architectuur.md, maar er zit geen meting bij.

## Deel A: doet het wat beloofd is?
(toets tegen de bedoeling van de commit: geen hap meer uit de flank, en 74 van 74 plekken blijven geplaatst)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De extra huidpunten gaan er met de hand alleen bij als het figuur zelf geen punten heeft in de verste helft van `diepte`, of tijdens Figure from rig. Dat past bij de oorzaak die de vorige keurder noemde (omhulsel reikt tot in de flank). | feit (code) | hoog | Niets nodig, staat in de diff. |
| 2 | De bewering "4 van 74 plekken, nu 0 extra volume, gelijk aan 1.2.31" staat alleen in architectuur.md en de commitnaam. Er zit geen log of volumemeting bij de wijziging. | vermoeden | midden | Volumes van deel A en B op plekken 6, 13, 26 en 27 van de robot, naast 1.2.31, op 4.2.23 en 5.3.0. |
| 3 | De nieuwe voorwaarde kan huidpunten weglaten die een figuur wel nodig had, bijvoorbeeld om een kom bij een dun lid binnen de huid te houden. De 74 plaatsingen zelf zijn niet opnieuw gemeld. | vermoeden | laag | Opnieuw de 80 proeven op de robot en de 3 plekken bij VRoid A (z 179 mm). |
| 4 | De test `smal` doet nu twee rondes: `kom` en `huid`. Met `huid` in Figure from rig wordt geweigerd, met de hand wordt geplaatst zonder smalle herkansing. Het blok kan in beide gevallen niet ongemerkt slagen, dus de test kan rood worden. | feit (code) | midden | Een run waarin `huid` rood wordt zonder de wijziging. |
| 5 | De test meet de hap zelf niet. Er is geen volumevergelijking van de flank, alleen "ander been heel". De bug van 421 tot 925 mm3 heeft dus geen eigen test. | feit | hoog | Een test met schuine as die het weggesneden volume vergelijkt met 1.2.31. |
| 6 | De code `RIG = [False]` is naar boven verplaatst, boven `bereid_diep`. De vorige plek onder `bereid_diep` is leeg, dus er is geen dubbele definitie. De test pakt hem via de volle modulenaam. | feit | hoog | Niets nodig. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De bestaande `smal`-test is uitgebreid en niet versoepeld: `smal is True` is nu `bool(smal) == (wat == "kom")`, voor `kom` dus gelijk. | feit | hoog | Tests niet aangepast om te slagen |
| 2 | architectuur.md is bijgewerkt en beschrijft de nieuwe voorwaarde en de reden. | feit | hoog | architectuur.md bijgewerkt |
| 3 | De getallen in architectuur.md (74, 62, 925 mm3, 4 van 74) hebben geen GEZIEN, DERDEN of GOK. | feit | hoog | Cijfers met label |
| 4 | `nakeuring.md` in deze commit gaat over 49405a8b en geeft daar akkoord. Voor 4199b25 is er geen eigen keuring, en dit is een gedragswijziging. | feit | hoog | Keuring door een agent voor live zetten |
| 5 | Geen persoonsgegevens of sleutels gezien in de gewijzigde delen. Bestandsgrootte van `een_lid_diep.py` kan ik niet zien. | feit / onbekend | midden | Geen persoonsgegevens, ±400 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een koper ziet geen gat meer onder de arm met een melding "Good fit". Dat is het enige zichtbare effect, en ik kan het niet zien. | Een beeld per plek, links 1.2.31 en rechts 1.2.32, zoals `lijf.png` van de vorige keuring. | klein |
| 2 | Bij een schuine as kan Place joint nog steeds stil een bijna lege plek geven zonder waarschuwing. Er is geen controle op "er is te veel uit het lijf weg". | Een melding of weigering boven een volumegrens, zoals bij `verlies.STRENG`. | midden |

## Deel C: is het goed genoeg?
Er is geen beeld of winkeltekst, en ik kan het spel niet draaien. De blinde test geldt hier niet. Cijfers geef ik niet: een cijfer zonder iets gezien te hebben zou verzonnen zijn. De keuring op beeld en speelplezier blijft bij Daan en Iris.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen tekst. De winkelbeelden van deze versie zijn niet meegestuurd. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Dit is een foutherstel zonder zichtbare winkelwijziging. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Hangt af van de meting op de vier plekken. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
- Geen.

**Kan**
1. Meet de vier plekken (6, 13, 26 en 27) na de fix tegen 1.2.31 en leg de volumes vast. Voor nu is "nu 0" een vermoeden met zekerheid midden.
2. Voeg een test toe die het volume uit de flank meet bij een schuine as. De huidige `huid`-test bewaakt alleen dat het andere been heel blijft.
3. Zet GEZIEN, DERDEN of GOK bij de getallen in architectuur.md.
4. Laat een aparte keuring voor 4199b25 schrijven. De map `keuring/1.2.32/` bevat nu alleen de keuring van de vorige commit.
5. Controleer VRoid A (z 179 mm) en de 80 robotproeven opnieuw, omdat de nieuwe voorwaarde ook huidpunten kan weglaten die een kom soms nodig heeft.

---
Automatische keurder, model `claude-sonnet-5-5`, 26662 tokens in, 4819 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
