# Keuring blender-gewrichten (beoordelingsvraag gratis Click Joints, issue 660), 30-11-2026, automatische keurder
Wat ik keurde: commits 0407412..407f2da (407f2da2a), alleen de tekst van de diff en de meegestuurde documenten
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In `meld.py` staat `EXPORT_NODIG = [False]`. De gratis versie vraagt dus om een beoordeling zodra er een Good fit is, zonder export. Dat is wat de commit belooft. | Feit | hoog | Staat in de diff. |
| 2 | Pro zet in `register` de vlag op True en in `unregister` weer op False. Pro houdt daarmee de eis van issue 100 (pas na een export). | Feit | hoog | Staat in de diff. Een draai in Blender met Pro aan en uit zou het bevestigen. |
| 3 | Bij Tight (geel) of Too thin (rood) komt de vraag niet, want `goed_resultaat` eist groen. De nieuwe test dekt geel. | Feit | hoog | Staat in de diff. De test moet groen draaien in e2e. |
| 4 | De test zet de vlag met de hand op False om de gratis build na te bootsen. Dat de echte gratis zip standaard False heeft en dus werkt, wordt niet getoetst, behalve via de hash in `toets_zips`. | Vermoeden | midden | Een test in de gratis e2e-run die de beoordelingsregel toont na Good fit zonder export, zonder de vlag aan te raken. |
| 5 | Het akkoord van Daan van 25 nov geldt voor Pro 1.2.8 (278f40c). `betaald/__init__.py` is nu veranderd, dus een nieuwe Pro-zip valt buiten dat akkoord. | Feit | hoog | Een nieuw zip-hash en een nieuwe keuring voor het uitbrengen van Pro. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet meegewijzigd. Daar staat nog dat de regel pas na een export komt (issue 100) en dat `vraag_beoordeling` eerst de exportvoorwaarde afloopt. Voor de gratis versie klopt dat niet meer, en `EXPORT_NODIG` staat nergens beschreven. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | In `toets_zips.py` is alleen de hash van `meld.py` vervangen. De opmerking noemt Bram en issue 660, maar geen keuring van die versie. Eerdere regels verwezen naar een gekeurde tak. | Feit | midden | Tests niet aangepast om te slagen. De aanpassing zelf lijkt legitiem, want het bestand is echt veranderd. |
| 3 | Of de nieuwe hash `24fc29a0...` echt bij de nieuwe `meld.py` hoort, kan ik uit de tekst niet nagaan. | Vermoeden | midden | Een groene run van `toets_zips.py` in e2e bevestigt het. |
| 4 | De codecommentaar bij `EXPORT_NODIG` noemt "Pro" en "0 reviews op 496 downloads". Dat staat in de gratis zip. Het cijfer heeft geen label (GEZIEN, DERDEN of GOK). | Feit | hoog | Geen verwijzing naar betaald in de gratis zip (extensions-regels 3.3, 6.1) en cijfers met label. Een commentaar is niet zichtbaar voor de gebruiker, dus dit is een kan. |
| 5 | Bestandsgrootte, persoonsgegevens en AI-beeld of -geluid: in deze diff niets gezien. | Feit | hoog | Overige regels in deel B |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De vraag komt al na het eerste gewricht met Good fit, ook als de gebruiker nog niets heeft geprint of geëxporteerd. Voor wie net begint kan dat te vroeg en opdringerig voelen, ook al is het één regel met een kruisje. | Pas vragen na het tweede Good fit-gewricht of bij het sluiten, of de regel pas tonen als het gewricht een beweegproef heeft doorstaan. Daarna meten of er reviews bijkomen. | klein |
| 2 | Het gratis paneel toont de vraag nu bijna altijd, want Good fit is het gewone resultaat. Dat kan na 30 seconden herhalend aanvoelen. | Eén keer per sessie en het kruisje goed zichtbaar houden. | klein |

## Deel C: is het goed genoeg?
Dit is een gedragswijziging in een paneelregel en geen beeld dat een klant als eerste ziet. Ik kan het uit tekst niet zien of spelen, dus geef ik geen cijfers. Daan of Iris moeten het in Blender bekijken: de plek van de regel, de leesbaarheid en of het opdringerig voelt.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Geen beeld in de wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Het gaat niet om een koopbeslissing. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dat hangt af van hoe de regel in het paneel overkomt (zie deel C punt 1). |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij: in de gratis versie vraagt `meld.py` na een Good fit zonder export, en Pro houdt de exporteis via `EXPORT_NODIG`.

**Kan**
1. Pas vóór het uitbrengen `CHANGELOG.md` aan: de 0.1.2-regel zegt "After a Good fit and an export", en dat klopt niet meer voor de gratis versie. Zet de versie in het manifest mee goed als dit een nieuwe uitgave wordt.
2. Voeg een test toe in de gratis e2e-run die zonder de vlag aan te raken laat zien dat de regel na Good fit zonder export verschijnt.
3. Haal "Pro" en het cijfer uit de codecommentaar in de gratis zip, of label het cijfer (bijvoorbeeld GEZIEN met de bron).
4. Laat de nieuwe Pro-zip keuren door Daan voor het uitbrengen, want het akkoord van 25 nov geldt voor een andere build.
5. Laat Daan of Iris bekijken of de vraag na het eerste gewricht niet te vroeg komt (deel C).

---
Automatische keurder, model `claude-sonnet-5-5`, 21272 tokens in, 5780 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
