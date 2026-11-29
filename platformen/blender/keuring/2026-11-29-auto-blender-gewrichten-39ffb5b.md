# Keuring blender-gewrichten plakkaart bovenkant (#418), 29-11-2026, automatische keurder
Wat ik keurde: commits e00eb73..39ffb5b (39ffb5b64): `KAART.md` en `winkel/plak-bovenkant-418.md`
Akkoord: ja

Ik keurde alleen tekst: een plakkaart en een kaartnotitie. Er is niets geplakt en niets live gezet, en de plakkaart zegt zelf dat Daan eerst moet keuren. Het akkoord geldt dus alleen voor het klaarzetten van deze kaart, niet voor het plakken.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart kiest B ("Rigged? One button. Just an STL? Click the knee.") en zet de tekst letterlijk uit, zoals #418 vraagt. | Feit | Hoog | Staat in de diff. |
| 2 | De uitslag (A 2,0, B 1,0, C 1,0, run 46246094245) staat alleen als bewering in de diff. Het uitslagbestand zat niet in de meegestuurde wijziging. | Vermoeden | Midden | Het bestand `organisatie/blindtest/uitslag/click-joints-pro-bovenkant-2026-11-29-1011.md` openen: staat er GESLAAGD, en zijn de cijfers gelijk? |
| 3 | De getallen kloppen onderling: A plek 1 en plek 3 geeft gemiddeld 2,0, en B en C staan beide op plek 1. Het oordeel komt van één model (Gemini) in twee rondes. | Feit (rekenen), vermoeden (kracht van het bewijs) | Midden | Een tweede beoordelaar of meer rondes. |
| 4 | De pagina belooft op de huid alleen de knie. Dat past bij de kaart: schouder en heup op de huid komen pas met 1.2.10. | Feit | Hoog | Geen actie. |
| 5 | De Try-free-regel wijkt af van de geteste B-tekst: de link naar Blender Extensions staat er in plaats van "$0 in the licence list". De kaart noemt dit zelf en geeft een reden (#417). | Feit | Hoog | Geen actie. |
| 6 | Of de rest van de plaktekst (alinea "Click Joints Pro turns your character...") letterlijk uit de geteste B komt, is niet te zien. | Vermoeden | Midden | De set `click-joints-pro-bovenkant.json` naast de plaktekst leggen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code veranderd, dus geen tests of architectuur.md om bij te werken. De bestanden zijn klein. Er staan geen persoonsgegevens of sleutels in. | Feit | Hoog | Tests, ±400 regels, architectuur.md, persoonsgegevens |
| 2 | De nieuwe cijfers en beweringen hebben een bron: de uitslag, "GEZIEN door de hoofdchat" voor de $49/$199-regel, en een lijst "Elke bewering naast de add-on". | Feit | Hoog | GEZIEN/DERDEN/GOK |
| 3 | De regel "Every update for 12 months ... yours to keep" staat nu ook in de Gumroad-tekst. De kaart onderbouwt hem alleen met "staat al op de pagina (licentie Superhive)". | Vermoeden | Midden | Beweringen moeten kloppen per winkel |
| 4 | De kaartnotitie voegt "#505 dicht (Daan ja #508)" toe aan de alinea over de bovenkant. De alinea hieronder zegt voor #505 nog "Nakeuring #508". | Feit | Hoog | Kaart moet consistent zijn |
| 5 | Geen AI-beeld of -geluid. De kaart zegt expliciet "Geen print tested, geen AI". | Feit | Hoog | Geen AI op Steam/winkel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De opening is kort en noemt twee routes (met rig en zonder). Dat is een duidelijke verbetering ten opzichte van "Rig in. Joints out." Dit is een vermoeden uit de tekst, ik zag de pagina niet. | Na het plakken op Superhive controleren of de eerste zin boven de vouw staat. | Klein |
| 2 | De film is een kale URL onderaan, na de alinea en de gratis link. Cleave opent met een film. | De filmlink direct onder de openingszin zetten, of de video als embed gebruiken als Superhive dat toelaat. | Klein |
| 3 | De alinea na de openingszin is nog ±60 woorden, met veel gewrichtstermen achter elkaar. | Inkorten tot twee zinnen, of een lijstje van drie. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Ik zie alleen tekst. Zonder de live pagina naast Cleave (https://superhivemarket.com/products/cleave) is een cijfer verzonnen. Dit is een vermoeden, geen cijfer. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | De tekst is duidelijker dan de oude. Of het genoeg is, laat zich alleen op de pagina beoordelen. |
| Zou Thijs er trots op zijn? | Niet te geven | Dat bepaalt Daan bij de keuring, en daarna de curl-controle na het plakken. |

De blinde test staat volgens de kaart op GESLAAGD, maar ik kon die uitslag niet inzien (Deel A, 2). Dat moet bevestigd zijn voor er geplakt wordt.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Openen en nakijken van het uitslagbestand (GESLAAGD, cijfers) voor Daan zijn ja geeft.
- Controleren of de plaktekst letterlijk de geteste B is, op de ene bewuste regel na.
- Controleren of "Every update for 12 months" ook op de Gumroad-pagina waar is, anders die zin daar schrappen.
- De #505-zin uit de bovenkant-alinea halen of de oude alinea bijwerken ("Nakeuring #508" is nu "Daan ja #508").
- De filmlink hoger zetten en de middenalinea inkorten (Deel C, 2 en 3).
- Na het plakken de vier curl-controles draaien en de cijfers voor Deel C op de echte pagina geven.

---
Automatische keurder, model `claude-sonnet-5-5`, 22672 tokens in, 6103 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
