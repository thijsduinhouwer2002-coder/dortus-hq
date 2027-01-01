# Keuring blender-gewrichten gratis 0.1.16 (tekst en uitgavescript), 31-12-2026, automatische keurder
Wat ik keurde: commit 11606812d (CHANGELOG.md, keuring/gratis-0.1.16/keuring.md, uitgave/wissel_0116.py), alleen als tekst gelezen
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De nieuwe zin "Make watertight no longer closes an open shape, such as a cup, where its rim is split, and keeps the shape of tilted parts under a stretched parent" komt overeen met wat de keuring mat: beker 28,1 naar 12,4 cm3 en een deel van 58 naar 35,5 mm. De te brede belofte van de vorige tekst is weg. | feit (volgens de keuring) | midden | Dezelfde proef op 0.1.15 en 0.1.16 draaien. Ik heb die cijfers alleen uit het keuringsbestand. |
| A2 | De zin "Place joint now needs far less memory on a dense mesh, where it could crash Blender before" is niet onderbouwd. A12 in dezelfde keuring meldt voor het voorbeeldfiguur van 225.058 vlakken een piek van 1,7 GB in beide versies. Een voor-en-nameting op het model waar 0.1.15 crashte ontbreekt. De keuring steunt voor de crash op "keuring 1.2.34". | vermoeden | midden | Piekgeheugen van 0.1.15 en 0.1.16 op een mesh waar 0.1.15 vastliep. Zijn die gelijk, dan is "far less" onwaar. |
| A3 | De regels in het CHANGELOG-blok blijven op 5 staan. De lengte is ongeveer 650 tot 700 tekens, tegen een grens van 1024. De keuring noemde eerder 606 tekens. | vermoeden | midden | Tekens van het blok tellen. |
| A4 | `wissel_0116.py` splitst het perskit af in een apart commando `pers`, met vaste telling (twee controledatums) en stop bij een afwijking. Het vervangt ook Pro 1.2.33 door 1.2.34 en past de sitemap aan. De logica ziet er goed uit. De afhandeling van het nieuwe commando in het deel dat niet in de diff staat (inlezen van `wat`, wegschrijven van `klaar`) kan ik niet zien. | vermoeden | midden | `python3 wissel_0116.py pers MAP` op een kopie draaien. De keuring zegt dat dit gedaan is, maar ik kan het niet nagaan. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er zijn geen tests aangepast. Er is geen code van de add-on gewijzigd, alleen tekst, het keuringsbestand en het uitgavescript. | feit | hoog | tests niet aangepast om te slagen |
| B2 | `keuring.md` heeft 97 regels en de wijziging aan het script is klein. Het is onwaarschijnlijk dat een bestand boven 400 regels komt. | vermoeden | midden | bestanden onder ±400 regels |
| B3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | feit | hoog | geen persoonsgegevens |
| B4 | De CHANGELOG noemt geen Pro of prijzen en past bij Extensions. De keuring noemt "verkochte 1.2.30" in Nederlands commentaar (K4), dat staat niet in de zip-tekst. | feit | midden | Extensions noemt Pro niet |
| B5 | `keuring.md` heeft twee "Akkoord"-regels (kop met "ja", daarna "Eerste keuring, akkoord: nee" en weer "Akkoord: ja"). Het is leesbaar, maar het volgt het vaste formulier niet strak. De keurder is een agent die los staat van de bouwer, dat is goed. | feit | hoog | vast formulier |
| B6 | De nakeuring beweert dat de winkeltekst is aangepast en dat het script op een verse kopie getest is. Die winkeltekst en dat resultaat zitten niet in deze diff. | vermoeden | midden | Regel uit de plakkaart en de scriptuitvoer zien |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen, alleen tekst.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | De release notes zijn per regel helder en vanuit de gebruiker geschreven. De zin over geheugen belooft veel zonder cijfer. | Noem wat concreet verandert, bijvoorbeeld dat het eerst het geheugen schat en dan stopt met een melding. | klein |
| C2 | De nakeuring zegt zelf dat de telling "1,545 downloads" op het perskit met de hand moet worden bijgewerkt. | Zet dit als vaste stap in de plakkaart. | klein |

## Deel C: is het goed genoeg?
Er is geen nieuw beeld, dus geen blinde test nodig. Ik legde niets naast een concurrent, want ik zie alleen tekst.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst, geen vergelijking met een concurrent mogelijk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 (vermoeden) | De nieuwe fixes zijn begrijpelijk, maar "far less memory" is niet onderbouwd. |
| Zou Thijs er trots op zijn? | 7 (vermoeden) | Eerlijke, smallere beloftes, behalve die ene geheugenzin. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De zin "Place joint now needs far less memory on a dense mesh, where it could crash Blender before" is nergens onderbouwd. De eigen meting (A12) geeft 1,7 GB in beide versies. Meet het piekgeheugen op 0.1.15 en 0.1.16 op een mesh waar 0.1.15 vastliep en zet het cijfer in de keuring. Lukt dat niet, schrijf dan alleen wat vaststaat, bijvoorbeeld "If a cut would not fit in your computer's memory, it now stops with a message and leaves your model unchanged."

**Kan**
1. Maak van `keuring.md` één Akkoord-regel met een kort verslag van de eerste ronde eronder.
2. Zet in de keuring welke regel in de winkeltekst is aangepast, en de uitvoer van `pers` op een kopie.
3. Haal "verkochte 1.2.30" uit het commentaar (K4 uit de keuring).
4. `wissel_0116.py kijk` controleert het perskit niet. Zet een controle na de uitgave in de plakkaart.

---
Automatische keurder, model `claude-sonnet-5-5`, 26496 tokens in, 4972 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
