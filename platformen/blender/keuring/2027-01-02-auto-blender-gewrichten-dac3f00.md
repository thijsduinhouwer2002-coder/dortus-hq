# Keuring blender-gewrichten Pro 1.2.41 (testversie), 02-01-2027, automatische keurder
Wat ik keurde: commits 2f41575..dac3f00 (dac3f00ff en c26574ca2), alleen de tekst van de diff. `rig.py` is niet meegestuurd (te groot).
Akkoord: nee

Het nee geldt voor uitbrengen. Doorbouwen als testversie kan gewoon.

## Deel A: doet het wat beloofd is?
(Toets tegen de opdracht: de commitberichten en de kop van elk nieuw bestand. Er is geen ontwerp voor 1.2.41 en geen akkoord van Daan voor deze versie. Het laatste akkoord in `ontwerp.md` is 1.2.8.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Er staat geen uitslag van een draaiende test bij deze commits. De keuring van 1.2.40 zegt zelf: 4 van 10 figuren lukten, doel 7, en twee figuren kwamen kapot uit de nek. Dat 1.2.41 dit oplost is nergens te zien. | Feit (geen uitslag), vermoeden (dat het werkt) | hoog | Een groene e2e-run met de drie nieuwe toetsen, en een nieuwe score op dezelfde 10 figuren. |
| 2 | `nek_taille.py`: de kogel komt in de smalste taille onder de kin, de kegel stopt bij de hals. De toets (bol van 110 mm) eist dat minstens 96% van het hoofd boven de taille blijft. Dat past bij de belofte "mond en kin blijven". | Vermoeden | midden | Beeld van de nek op Kringle, Rogue en Possum (met Read bekijken), plus de run van punt 1. |
| 3 | `heup_schuin.py`: een schuin vlak door de lies met een draaiproef van minstens 20 graden. De logica is consistent. De toets gebruikt alleen twee cilinderbenen en een bol. | Vermoeden | midden | De run, en een echte figuurtest met een kort, dik been. |
| 4 | `los_vast.py`: losse lokjes (samen hooguit 0,25% van het figuur) gaan terug naar het deel waar ze aan hangen. Een groot los stuk blijft een weigering. De toets dwingt dat pad af door `een_lid.bereid` te vervangen. Alleen onderdeel 4 van de toets gaat langs de echte route. | Feit (toets), vermoeden (echte figuren) | midden | Een run op Rogue of Kringle waarin de nek slaagt zonder die vervanging. |
| 5 | `geheugen.py`: een mislukte plek wordt niet nog eens gesneden. Het risico is een stille valse mislukking: een plek die nu wel zou lukken, wordt overgeslagen omdat de sleutel iets mist. De sleutel hasht en sorteert elke proef alle punten van alle delen, ook bij 200K+ driehoeken. Dat kost mogelijk zelf tijd. | Vermoeden | laag tot midden | Meting van de tijd per sleutel op een groot figuur, en een run met en zonder geheugen die dezelfde gewrichten geeft. |
| 6 | De drie nieuwe toetsen draaien hun echte controles alleen bij de Manifold-solver. Op 4.2 (Exact) eindigt het script met "0 FOUT" zonder iets te toetsen. | Feit | hoog | Bij `nek_taille` in `rig.py` zien of 4.2 wordt geweigerd, of een toets die op 4.2 ook iets eist. |
| 7 | `scharnier_zwaai.stukken` gebruikt nu `np` en `los_stuk._labels`. In de diff staat geen import van numpy bij dat bestand. | Vermoeden | laag | De bovenkant van het bestand. Een NameError breekt elk scharnier. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Nieuwe bestanden zijn 128 tot 290 regels, dus onder 400. `rig.py` kreeg een wijziging van 26.492 tekens. Het bestand was vermoedelijk al groot en wordt groter. | Vermoeden | midden | Bestanden onder ±400 regels |
| 2 | `architectuur.md` noemt alle vier de nieuwe modules en `korte_arm`. Niet genoemd: de nieuwe `buren_heel`, de `waar`-parameter en de splitsing `plaats_gewricht`/`_plaats`, en de wijziging in `scharnier_zwaai`. | Feit | hoog | architectuur.md bijgewerkt (kan) |
| 3 | Geen bestaande toets is aangepast. Er zijn drie nieuwe toetsen. | Feit | hoog | Tests niet aangepast om te slagen |
| 4 | Persoonsgegevens, sleutels of wachtwoorden: niet gezien in deze diff. | Feit | hoog | Geen persoonsgegevens |
| 5 | De twee keuringsbestanden (1.2.39, 1.2.40) staan niet in het vaste formulier en hebben geen "Akkoord"-regel. De cijfers staan "niet in deze openbare map", dus ze zijn hier niet na te rekenen. Dat de keurder onafhankelijk was, valt niet uit de tekst te halen. | Feit | hoog | Vast formulier, keurder is niet de bouwer |
| 6 | Veel nieuwe drempels (`HOEK`, `KOGEL`, `MAX_DEEL`, `DRAAI`, `BOTS_MM3`) hebben geen GEZIEN, DERDEN of GOK. Een deel heeft het wel (bijvoorbeeld "GOK" bij `KORT_MM`). | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK (kan) |
| 7 | `blender_manifest.toml` en `CHANGELOG.md` staan niet in de gewijzigde bestanden, terwijl de commit "1.2.41" noemt. | Feit | midden | Versie klopt (kan, mogelijk zet het bouwscript die) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Bij 1.2.40 kwam een kapot figuur zonder melding uit de knop. De nieuwe code meldt veel alleen in de console, in het Engels ("slanted: the legs are joined down to the knees"). | Toon per overgeslagen gewricht één regel in het paneel met de reden en wat de gebruiker zelf kan doen. | midden |
| 2 | Een schuine heup is zichtbaar anders dan de andere gewrichten. Of het er bij een printer leesbaar en geloofwaardig uitziet, kan ik uit tekst niet zien. | Beeld van een geprinte of gerenderde heup naast een actiefiguur. Daan kijkt. | klein |
| 3 | De knop kan bij een groot hoofd lang rekenen. Het geheugen helpt bij herhaalde pogingen, maar de voortgang wordt niet getoond. | Een teller of tekst "neck, try 3 of 8" in het paneel. | klein |

## Deel C: is het goed genoeg?
Beeld of spel is niet te zien, en er is geen blinde-testuitslag. Ik geef daarom geen cijfers en verzin ze niet. Deze versie is nog niet klantklaar, dus voor uitbrengen is dit onderdeel open.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Geen beelden in de wijziging. Eerst de nek, heup en lok op de echte figuren bekijken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Geen winkeltekst of beeld. |
| Zou Thijs er trots op zijn? | niet te geven | Geen uitslag van 10 figuren. De vorige stand was 4 van 10. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Bewijs ontbreekt voor uitbrengen: er is geen groene e2e-uitslag en geen nieuwe score op de 10 figuren voor 1.2.41. De aansluiting in `rig.py` (nek, heup, begin en einde van het geheugen) is niet meegestuurd, dus niet te keuren. Stuur `rig.py` (per deel) mee, laat de run draaien en laat Daan daarna op beeld keuren voordat dit een uitgebrachte versie wordt.

**Kan**
1. Kijk of `scharnier_zwaai.py` `numpy` importeert (punt A7).
2. Laat de toetsen op 4.2 iets eisen of weigeren, in plaats van stil slagen.
3. Meet de tijd van `geheugen.sleutel` op een groot figuur en controleer dat het geen gewricht ten onrechte overslaat.
4. Toon de reden van elk overgeslagen gewricht in het paneel.
5. Vul `architectuur.md` aan met `buren_heel`, `waar` en de `scharnier_zwaai`-wijziging. Zet GEZIEN, DERDEN of GOK bij de nieuwe drempels.
6. Schrijf de keuringen 1.2.39 en 1.2.40 in het vaste formulier, met een Akkoord-regel.

---
Automatische keurder, model `claude-sonnet-5-5`, 59071 tokens in, 14124 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
