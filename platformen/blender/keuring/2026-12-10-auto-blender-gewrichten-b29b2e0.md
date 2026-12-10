# Keuring blender-gewrichten (gratis 0.1.8 en Pro-samenvoeging), 10-12-2026, automatische keurder
Wat ik keurde: commits 4d73db3..b29b2e0 (tekst van de diff; de zips en architectuur.md kreeg ik niet te zien)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | "Load sample character" (voorbeeld.py) bouwt het figuur in code. Er is geen modelbestand, het is geregistreerd in `__init__.py` en de knop staat in stap 1 van het paneel. Zo klopt het met de changelog. | Feit (uit de code) | hoog | n.v.t. |
| 2 | De maten in de tekst kloppen met de code: 117 mm hoog (hoofd 104 + 13) en 136 mm breed (hand 62 + 6, twee kanten). De toets eist 100 tot 140 mm en gesloten. | Feit (rekenwerk) | hoog | n.v.t. |
| 3 | Of Place joint op de dunne armen (11 mm breed) bij de eerste klik een Good fit geeft, is uit tekst niet te zien. De toets eist "geen rode passing", maar Tight (oranje) mag nog. Een eerste indruk van Tight is zwak. | Vermoeden | midden | De e2e-log van `VOORBEELD mm elleboog` met passing en wand in mm. |
| 4 | De knop "Rate Click Joints" is één knop, zonder venster, met een kruisje. Dat past bij de commitbeschrijving. De tooltip noemt de reviews op Blender Extensions. | Feit | hoog | n.v.t. |
| 5 | De reviews-URL `/add-ons/click-joints/reviews/` staat in de gratis build. Ik zie nergens dat die is nagelopen (de curl-opmerking in de code gaat over 25 nov en de oude link). | Vermoeden | midden | `curl -I` op die URL geeft 200. |
| 6 | De changelog van 0.1.7 belooft de fix van Convert to mm voor Mixamo (schaal.py). De sha256 van schaal.py in `toets_zips.py` is gelijk gebleven aan de oude stand en schaal.py staat niet in de gewijzigde bestanden. | Vermoeden | laag | Controleer dat schaal.py in de 0.1.8-zip de fix bevat. Eis tegelijk dat toets_zips groen is. |
| 7 | De samenvoeging zet cursor_lid.py in de gratis kern en laat Pro die importeren. Daardoor krijgt Pro nu `kantel` in `bijstellen` (de as wordt bij schuin kijken gekanteld). Dat verandert het gedrag van het Pro-scharnier. | Vermoeden | midden | Een groene Pro-e2e (4.2, 5.2, 5.3) op b29b2e0. |
| 8 | In de commitlijst staat geen run-id voor de samengevoegde stand. Alleen commit c7acfd1a7 noemt "lokaal toetsen_huid 0 FOUT". | Feit | hoog | De groene e2e-run op b29b2e0. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is één test weggehaald: "gratis build nooit een regel". Dat is bewust, want het gedrag is omgedraaid (zie meld.py-commentaar). Er is wel een nieuwe test voor "Good fit zonder export", maar geen test voor `knoptekst_beoordeel` ("Rate Click Joints"). | Feit | hoog | Tests niet aangepast om te slagen. Dit is een kan, geen moet. |
| 2 | De sha256-lijst in toets_zips is bijgewerkt voor de gewijzigde bestanden, en er zijn controles voor tagline (63 tekens) en kale website bijgekomen. Dat is normaal bij een gepinde lijst. | Feit | hoog | Tests |
| 3 | De gedeelde `cursor_lid.py` in de gratis zip bevat dode code die presets en Figure from rig noemt (`kogel_bijstellen`, `_binnen_lid`, commentaar over Shoulder/Hip/Neck). Het staat alleen in docstrings, niet in de UI. Het conflicteert wel met de lijn "gratis noemt de betaalde versie niet" (extensions-voorwaarden 3.3, 3.10 en 6.1). | Vermoeden | midden | Gratis build zonder verwijzing naar betaald |
| 4 | architectuur.md kreeg ik niet te zien. In het getoonde stuk staat de meld.py-alinea dubbel. De eerste alinea zegt nog "gratis toont nooit de regel" (issue 981), wat sinds 0.1.6 niet meer klopt. | Feit (voor het zichtbare deel) | hoog | architectuur.md bijgewerkt |
| 5 | CHANGELOG.md heeft twee kopjes "0.1.4" met verschillende datums. In het eerste staat de zin "The rating line from 0.1.4 is gone" onder "Added". Er ontbreekt een lege regel boven "## 0.1.8". Het blok "Next" noemt Figure from rig (een betaalde functie) in een gratis changelog. | Feit | hoog | Release-notes uit de changelog, 5 regels per versie |
| 6 | `meld.py` zet bij de herinvoering van de beoordelingsknop een bron neer met GOK-label ("nieuwe versies gaan mogelijk zonder handmatige keuring online"). Dat is netjes gemarkeerd. Het risico van de afwijzing van Click Cuts Lite blijft bestaan. | Feit | midden | GEZIEN, DERDEN of GOK bij cijfers en beweringen |
| 7 | Bestandsgrootte: cursor_lid.py is 271 regels en toetsen_huid.py is 199 regels. Geen persoonsgegevens gezien in de gewijzigde tekst. | Feit | hoog | ±400 regels, geen persoonsgegevens |
| 8 | De toetsen_huid-robot leest `commercie/filmpjes/studio` buiten het product. Dat werkt alleen als die map in de CI-checkout zit. | Vermoeden | laag | Een groene e2e-run. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het voorbeeldfiguur laat een nieuwe gebruiker direct proberen zonder eigen model. Dat is goed voor de eerste 30 seconden. Of het figuur er aantrekkelijk uitziet, zie ik niet. | Een schermafbeelding door Daan of Iris keuren (aan het figuur zelf, aan de eerste Place joint en aan de passingkleur). | klein |
| 2 | De melding na het laden zegt "Shift + right click on an arm or leg, then click Place joint". Dat is duidelijk, maar het staat alleen in de statusbalk en verdwijnt snel. | Dezelfde hint als vaste regel onder de knop in stap 1. | klein |
| 3 | Het figuur is één vaste pose en één vaste figuur. Wie meerdere keren klikt, krijgt steeds hetzelfde, en dat is saai. | Optioneel een tweede figuur of een variatie. | midden |
| 4 | Op 11 mm brede armen zit de kogel er snel dicht tegenaan (Tight of Too thin). Dat voelt dan stroef. | Armen iets dikker maken (bijvoorbeeld 6,5 mm straal) zodat de eerste klik zeker Good fit geeft. | klein |
| 5 | De knop "Rate Click Joints" is rustig en zonder popup. Dat is niet opdringerig. | Eventueel pas na de tweede Good fit tonen, om de afwijzing van Click Cuts Lite te mijden. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Ik zie alleen tekst en geen beeld. Het figuur en het paneel moeten door Daan of Iris naast de beste concurrent gelegd worden. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Zelfde reden. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Zelfde reden. |

Dit akkoord geldt alleen voor wat uit tekst te halen is. Het is geen oordeel over uiterlijk of speelplezier. Voor uitbrengen zijn een beeldkeuring door Daan of Iris en een keuring door een agent nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voor uitbrengen: de groene e2e-run op b29b2e0 (4.2, 5.2, 5.3) ophalen, inclusief Pro, en toets_zips groen (Deel A 6, 7 en 8).
2. De reviews-URL controleren met `curl -I` (Deel A 5).
3. Dode Pro-code (`kogel_bijstellen`, `_binnen_lid`, commentaar over presets) uit de gratis kopie halen, of de verwijzingen weghalen (Deel B 3).
4. architectuur.md: de dubbele meld.py-alinea samenvoegen en de zin "gratis toont nooit de regel" corrigeren. Voeg voorbeeld.py en de verplaatste cursor_lid.py toe (Deel B 4).
5. CHANGELOG.md opruimen: dubbele "0.1.4", de zin "rating line from 0.1.4 is gone" in het verkeerde kopje, de lege regel boven 0.1.8 en het blok "Next" met Figure from rig (Deel B 5).
6. Een test voor `knoptekst_beoordeel` toevoegen ("Rate Click Joints" bij één winkel en de winkelnaam bij meer).
7. De voorbeeldarmen dikker maken zodat de eerste Place joint Good fit geeft (Deel C 4).

---
Automatische keurder, model `claude-sonnet-5-5`, 60526 tokens in, 17162 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
