# Keuring brug gratis kit naar Pro en Studio, 10-12-2026, automatische keurder
Wat ik keurde: commit 31548184d, bestanden `producten/blender-gewrichten/winkel/plak-brug-gratis-kit.md` en `keuring/2026-12-10-brug-gratis-kit.md` (alleen tekst gelezen, niets live opgehaald)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De plakkaart doet wat de commit belooft: drie plekken (Printables, Gumroad, BOOTH) en de site krijgen onderaan de ladder gratis, Pro $19 en Studio $49 in plaats van één kale Pro-link. De zin dat wij de figuur niet zelf printten blijft staan. | feit (uit de tekst) | hoog | Zelf de drie tekstblokken naast het ontwerp leggen |
| A2 | De bewering dat de ankers en prijzen kloppen met de live winkels komt alleen uit het keuringsbestand. Ik kon het niet nalezen. | vermoeden | midden | De controle-greps onderaan de plakkaart na het plakken |
| A3 | De Studio-link met `?option=` kiest Studio mogelijk niet voor. De eerdere keurder meldt zelf dat dit alleen in een browser blijkt. Zonder voorkeuze krijgt een Studio-klikker $19 als standaard. | vermoeden | midden | De Studio-link in een browser openen: staat Studio aangevinkt? |
| A4 | Het BOOTH-blok noemt nu bij Studio "Gumroadで購入" en $49 naast ¥7,800. Daarmee is het punt uit de keuring (A8, kan 1) opgelost. De nieuwe Japanse zin is niet opnieuw gekeurd. | feit (uit de tekst) | hoog | Een Japanse lezer de regel laten nalopen |
| A5 | De plakkaart zegt "Studio live sinds 10 dec 08:15", maar deze keuring is van 06:57 en meldt dat Studio toen al live was. Dat klopt niet met elkaar (tijdzone of tikfout). | feit (uit de tekst) | midden | `commercie/geplaatst.md` nalopen en de tijd rechtzetten |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "we printed", geen "print tested", geen AI-claim in de nieuwe tekst. De zin dat wij niet zelf printten blijft staan. | feit | hoog | Geen onbewezen beloftes |
| B2 | Elke plek heeft een eigen `utm_source`. Het effect op verkoop staat als GOK, de prijzen hebben een bron in de live winkeltekst. | feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| B3 | Ik zie geen persoonsgegevens, sleutels of wachtwoorden in de twee bestanden. | feit | hoog | Geen persoonsgegevens |
| B4 | Blok 4 verwijst naar site-commit 09b0584 ("gekeurd"), maar de keuring noemt 97dee61. De kan-punten zijn dus waarschijnlijk in een latere commit verwerkt die niet opnieuw is bekeken. | vermoeden | midden | Gekeurd is wat live gaat |
| B5 | De keuring is geschreven door "aparte keurder (agent)" en gecommit in dezelfde commit als de plakkaart. Of dat echt een andere keurder was, is niet te zien. Bij geld en live zetten horen twee keurders (A en B apart). | vermoeden | laag | Keurder is niet de bouwer |
| B6 | De claims "bijgewerkt", "geen architectuurwijziging" en "geen testwijziging" zijn niet van toepassing: het zijn alleen tekstbestanden onder 400 regels. | feit | hoog | Tests, bestandsgrootte en architectuur.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Wie de gratis kit net downloadde, ziet nu in drie regels wat gratis, Pro en Studio doen. Dat is duidelijker dan één kale link zonder prijs. | | |
| C2 | "Figure from rig" is verduidelijkt met "(the whole figure in one click)" in het Engelse blok. Het Japanse blok laat de term onvertaald staan. | Een korte uitleg in het Japans erachter | klein |
| C3 | Op de EN-site staat de regel "Want a figure..." boven de nieuwe kop, op Printables en Gumroad eronder. | Volgorde gelijktrekken | klein |

## Deel C: is het goed genoeg?
Alleen tekst, geen beeld. Ik kan de opmaak op de winkelpagina's niet zien, dus de cijfers zijn voorzichtig. Er is geen concurrentvoorbeeld naast gelegd, dus deze cijfers zijn een vermoeden.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken (link naar het beste voorbeeld van een concurrent) |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Een heldere drietrapsladder in kort, feitelijk Engels. Geen link naar een vergelijkbaar voorbeeld bij de keuring zelf, dus de vergelijking met de beste Gumroad-makers is niet aangetoond. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Pro wordt gekoppeld aan wat de lezer net gedownload heeft, en elke trap heeft een prijs en een reden. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, geen onbewezen claims. Dat de Studio-voorkeuze werkt, is nog niet aangetoond. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Zet bij het plakken de Studio-link in een browser en kijk of Studio is voorgekozen (A3).
2. Corrigeer de tijd "live sinds 10 dec 08:15" in de plakkaart (A5).
3. Bevestig dat site-commit 09b0584 alleen de kan-punten bevat ten opzichte van de gekeurde 97dee61, voor je naar main mergt (B4).
4. Laat bij zulke werk dat geld raakt een tweede, aantoonbaar andere keurder kijken, en leg een concurrentvoorbeeld naast het cijfer (B5).
5. Voeg een korte Japanse uitleg bij "Figure from rig" toe (C2) en trek de volgorde op de EN-site gelijk (C3).

---
Automatische keurder, model `claude-sonnet-5-5`, 25380 tokens in, 5106 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
