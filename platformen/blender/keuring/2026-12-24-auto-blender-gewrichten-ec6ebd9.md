# Keuring eerste knie met twee klikken (concept na 0.1.15), 24-12-2026, automatische keurder
Wat ik keurde: commit ec6ebd95d (map `producten/blender-gewrichten/concept-0116-eerste-knie/`)
Akkoord: ja

Dit ja geldt alleen voor het opbergen als concept. Voor uitbrengen is een nieuwe keuring nodig, met de beelden bekeken en een ja van Thijs. De 5.3-afbeelding is niet meegestuurd.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De patch zet de cursor op een knie en rekent van voren. Volgens de LEESMIJ geeft dat 2 delen met Good fit in 4.2.23 en 5.3.0. De 0.1.15-situatie is "nagemaakt", niet de echte uitgave. | Vermoeden (cijfers uit de tekst van de maker) | midden | `toets_eerste_knie.py` draaien met "goed" op de patch en met "fout" op de echte 0.1.15-zip. |
| 2 | De herkansing levert 79 naar 80 goed op 80 plekken. De maker noemt dit zelf een kleine winst. | Feit (volgens het stuk), conclusie is eerlijk | midden | Dezelfde meting op eigen modellen, niet alleen op het voorbeeldfiguur. |
| 3 | De herkansing schuift het gewricht stil 0,4 mm op en meldt dat niet. Dat geldt ook voor eigen modellen. | Feit (uit de diff) | hoog | Een geslaagde tweede of derde poging controleren op een melding of tekst in het paneel. |
| 4 | De toets bewijst de herkansing niet. Alleen `meet_herkansing.py` raakt die, en dat is een meting en geen toets met eis. | Feit | midden | Een toets die een bekende mislukkende plek forceert en eist dat poging 2 slaagt. |
| 5 | Er staat dat een aparte keurder eerst nee (6) en daarna ja (8,5) gaf. Er is geen bestand of link genoemd. | Vermoeden | laag | Het keuringsbestand van die keurder. |
| 6 | Met de patch falen nog 4 toetsen uit `test_achtergrond.py`, omdat ze de oude meldingen verwachten. Dat is openlijk gemeld en de toetsen zijn niet aangepast. | Feit (volgens het stuk) | midden | De volledige toets draaien en kijken of precies die 4 falen. |
| 7 | Pro is niet gedraaid, terwijl de patch `paneel.py` en `gewricht.py` raakt. Pro hangt via de lege lijsten en `EXPORT_NODIG` aan datzelfde paneel. | Vermoeden | midden | De Pro-toetsen draaien op de gepatchte bron. |
| 8 | In `waarom-gratis-niet-koopt.md` staat "bijna niemand komt van gratis bij Pro uit", met als bewijs 0 verkopen via een meetlink. De gratis build bevat bewust geen Pro-link (voorwaarden 6.1 en 6.3), dus 0 meetlinks is te verwachten. | Feit (redenering uit het eigen architectuurbestand) | midden | Een andere meting, bijvoorbeeld koperenquête of de directe zip met utm. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De 4 falende toetsen zijn niet aangepast om te slagen, en dat staat er open bij. | Feit | midden | Tests niet aangepast om te slagen |
| 2 | `toets_eerste_knie.py` heeft 186 regels en `meet_herkansing.py` 75. De totale lengte van `gewricht.py` en `paneel.py` na de patch is onbekend. | Vermoeden | laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt voor `EERSTE_HULP`, de herkansing en de nieuwe functies in `voorbeeld.py`. Voor een concept is dat acceptabel, bij uitgave hoort het erbij. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de zichtbare bestanden. | Feit | midden | Geen persoonsgegevens |
| 5 | LEESMIJ gebruikt GEZIEN en GOK. `waarom-gratis-niet-koopt.md` gebruikt "gemeten" en "gok" zonder GEZIEN of DERDEN. Daar staat ook ±$170 bij 9 verkopen, terwijl `ontwerp.md` Pro op $12 zet (9 × $12 = $108). | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De patch voegt geen reclame voor Pro toe aan de gratis build. De tekst in het paneel is Engels. | Feit | midden | extensions.blender.org 6.1 en 6.3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De nieuwe gebruiker hoeft niet meer te zoeken naar Shift + rechtsklik voor zijn eerste gewricht. Dit is een vermoeden uit de tekst: de tip en stap 5 zijn niet gezien. | Een beeld van het paneel na laden bekijken door Daan of Iris. | klein |
| 2 | Stap 8 van First steps vraagt daarna alsnog Shift + rechtsklik op de andere knie. De gebruiker leert die handeling nu pas bij gewricht twee. | Een korte uitleg in de tip bij de tweede knie, zodat de overgang niet schokt. | klein |
| 3 | De herkansing verschuift het gewricht zonder dat de gebruiker het weet. Hij kan zich afvragen waarom het niet op zijn cursor zit. | Een melding als "Moved 0.4 mm along the limb to make the cut work". | klein |
| 4 | Zonder werkende snede komt de bestaande foutmelding pas na twee extra pogingen. Dat kan tot 15 s langer duren, en op een zwaar model is dat een lange stilte. | Voortgangstelling aanpassen of de herkansing alleen op het voorbeeldfiguur laten lopen. | midden |
| 5 | Elke nieuwe gebruiker belandt op dezelfde knie van hetzelfde figuur, met dezelfde uitkomst. Dat is voorspelbaar, maar voor een eerste kennismaking juist rustig. | Eventueel een korte zin dat hij daarna zelf een eigen model kan kiezen. | klein |

Cijfers (hoofdbeeld-test): niet gegeven. Dit is geen beeld dat een klant als eerste ziet, en er is niets te zien of te spelen in de tekst.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Meld een herkansing aan de gebruiker, en verschuif eigen modellen niet stil (A3, C3).
- Voeg een toets toe die poging 2 dwingt, en meet de herkansing ook op eigen modellen (A2, A4).
- Draai de Pro-toetsen op de gepatchte bron voor het samenvoegen (A7).
- Werk de 4 toetsen en `architectuur.md` bij bij de uitgave van 0.1.16 (A6, B3).
- Corrigeer in `waarom-gratis-niet-koopt.md` de conclusie "bijna niemand komt van gratis bij Pro uit" (A8). Zet er GEZIEN/DERDEN/GOK bij en controleer de prijs achter de $170 (B5).
- Laat Daan of Iris het paneel en de tip bekijken voor uitbrengen. Vraag Thijs om een ja.

---
Automatische keurder, model `claude-sonnet-5-5`, 31655 tokens in, 8433 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
