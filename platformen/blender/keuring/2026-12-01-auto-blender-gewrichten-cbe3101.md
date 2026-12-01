# Keuring blender-gewrichten Pro-link met Personal voorgekozen, 01-12-2026, automatische keurder
Wat ik keurde: commit cbe310126 (cf4bd6a..cbe3101), 4 bestanden onder `producten/blender-gewrichten/winkel/`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De Pro-link in de Extensions-tekst en in de gratis Gumroad-tekst krijgt `option=...` (Personal voorgekozen). In de diff staat dezelfde optie-id op beide plekken en `utm_source` blijft per plek eigen (`blender-extensions`, `gumroad-free`). | Feit | Hoog | Niets nodig, het staat zo in de diff. |
| 2 | De claim "2 tikken in plaats van 3, $19, 'I want this!'" staat als GEZIEN (Playwright, 390 px). Ik kan dat niet zelf zien. | Vermoeden | Midden | Een schermopname of de uitvoer van die Playwright-run. Ook of de link nog werkt mét `utm_source` erachter. |
| 3 | Het nieuwe controleblok in `controle-na-sale.sh` zoekt op de gratis Gumroad-pagina naar Pro-links zonder `option=`. Hij slaat de CYBER25-link en de eigen "meer van deze maker"-kaart van Gumroad over. De logica klopt op papier. | Feit (code), vermoeden (live gedrag) | Midden | Eén echte run na het plakken van 2 december: "GOED Gumroad gratis Pro-link". |
| 4 | De controle op de Extensions-tekst zoekt naar `&amp;` in de live HTML. Of Extensions de `&` zo teruggeeft, staat nergens in de tekst. | Vermoeden | Midden | De uitvoer van `controle-beschrijving-584.sh` na het plakken. Een FOUT daar betekent een verkeerde zoekreeks, niet een kapotte link. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De controlescripts zijn aangepast aan de nieuwe, bedoelde link. De controle wordt strenger (de kale link geeft nu FOUT) en niet losser. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | Het gaat om winkeltekst en shellscripts. Er is geen code in de add-on veranderd en geen groot bestand toegevoegd, dus `architectuur.md` hoeft niet bij. | Feit | Hoog | Bestandsgrootte en architectuur: ok |
| 3 | De cijfers ($19, 2 tikken in plaats van 3) hebben het label GEZIEN met datum en methode. Geen persoonsgegevens of sleutels. De optie-id in de link is een publieke productoptie en het supportadres staat al in de winkeltekst. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK, geen persoonsgegevens: ok |
| 4 | `ontwerp.md` noemt nog "$12, lanceerprijs $9" en "geen verwijzing naar de betaalde versie" in de gratis versie. De Extensions-tekst heeft sinds 22 nov al een steunzin met Pro-link en deze wijziging maakt die link alleen directer. Of de reviewers van extensions.blender.org dat nog goed vinden (regels 3.3, 3.10, 6.1), staat niet in de wijziging. | Vermoeden | Laag | Ontwerp.md bijwerken, en bij de volgende review van Extensions op deze regels letten. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een koper die op Pro landt en meteen "I want this!" ziet, heeft minder gedoe. Dat is een winst voor de koper en niet alleen voor ons (op papier, nog niet gezien). | Na het plakken één keer zelf op een telefoon doorklikken tot de kassa. | Klein |
| 2 | De Pro-link staat nu in de gratis Gumroad-tekst direct naast een sale-link. Na 2 december moet die oude saleregel echt weg, anders blijft een verlopen aanbod staan. | De controle na de sale blijft daarop wachten. | Klein |

## Deel C: is het goed genoeg?
Dit is tekst en een link, zonder nieuw beeld. De blinde test geldt hier niet. Ik kan de winkelpagina's niet zien, dus ik geef geen cijfers 1 tot 10 en vergelijk niet met een concurrent. Daan of Iris kijken de pagina's na het plakken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Na het plakken beide controlescripts draaien en de uitvoer bewaren (punten A3 en A4).
- Het bewijs van "2 tikken in plaats van 3" erbij leggen, bijvoorbeeld een schermopname.
- `ontwerp.md` bijwerken: prijs ($19 Personal) en de afspraak over de steunzin in de gratis tekst.
- Bij de volgende review op Extensions letten op de regels over verwijzen naar betaalde versies.

---
Automatische keurder, model `claude-sonnet-5-5`, 21477 tokens in, 3728 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
