# Keuring blender-gewrichten schermproef 0.1.15, 24-12-2026, automatische keurder
Wat ik keurde: commits 422bcf1..faa7955 (faa79554c), bestanden `e2e/nabouw-0115.patch` en `e2e/scherm_0115.py`
Akkoord: ja

Dit akkoord geldt alleen voor deze tijdelijke proefbestanden. Het is geen akkoord om 0.1.15 uit te brengen: daarvoor is er in de tekst geen keuring door Daan of Iris, en de add-on-code zit nog in een patch die niet is toegepast.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit doet wat hij zegt: een script dat voor (0.1.14) en na (0.1.15) beelden maakt met echte muisklikken onder Xvfb, plus de patch waaruit 0.1.15 wordt nagebouwd. De add-on zelf wijzigt niet. | Feit | hoog | De diff bevat alleen deze twee nieuwe bestanden. |
| 2 | Het script loopt de negen stappen van de hulptekst na en eist onderweg met `eis()` dat het lukt: 2 delen na de eerste knie, 3 zichtbare delen na de tweede, 3 STL's. Dat past bij de opdracht. | Feit | midden | Een groen logboek met "WEGWIJS KLAAR" in een echte run. |
| 3 | De patch zet het manifest op versie 0.1.15 en de website op `https://dortus.com/click-joints/free/`. In het ontwerp staat dat de website sinds 0.1.6 bewust kaal is (keuring A6). Het is niet te zien of die nieuwe pagina bestaat en geen Pro-verwijzing bevat, die extensions.blender.org niet toestaat (6.1 en 6.3). | Vermoeden | midden | De live pagina met `curl` ophalen en nakijken op Pro-links, voor 0.1.15 de winkel in gaat. |
| 4 | De CHANGELOG-kop die ik zie heeft 0.1.16 (unreleased) en 0.1.14, maar geen 0.1.15. De patch zet de versie wel op 0.1.15. | Vermoeden | laag | De volledige CHANGELOG en de uitgavetak bekijken. |
| 5 | Het script heeft vaste schermhoogtes (128 en 153) voor de klikken op de knoppen. Verandert de paneelindeling, dan klikt het ernaast. De `eis()` vangt dat vaak op, maar niet altijd. | Feit | hoog | Een run na een paneelwijziging. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande test aangepast. Het script is nieuw. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Beide bestanden zijn kleiner dan 400 regels (script 207, patch 140). De patch laat `paneel.py` aanzienlijk groeien (+66 regels). Hoe groot dat bestand nu is, is niet te zien. | Vermoeden | laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt voor de nieuwe functies `eerste_paar`, `wacht_op_voorbeeld` en `oefenhulp`. Dat hoeft nu niet, want de patch is nog niet toegepast. Het moet wel gebeuren als de code landt. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden in beide bestanden. | Feit | hoog | Geen persoonsgegevens |
| 5 | Het script meldt een fout alleen in het log en sluit Blender dan netjes af. Een mislukte proef geeft dus waarschijnlijk toch exitcode 0. Of de workflow zelf op "WEGWIJS KLAAR" controleert, staat niet in deze wijziging. | Vermoeden | midden | Tests moeten echt kunnen falen |
| 6 | De patch is een kopie van productcode in `e2e/`. De commit zegt zelf dat hij weer weggaat. Zonder opruimen blijven er twee versies van `paneel.py` rondslingeren. | Feit | hoog | Geen losse kopieën achterlaten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er zijn geen beelden meegestuurd. Dit gaat alleen over de paneeltekst uit de patch, en dat is lezen, geen zien.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Het hulppaneel "First steps" is negen regels tekst, dicht bij het opstarten. Daan vroeg juist geen muur van tekst. Het staat standaard dicht, dus een beginner ziet het mogelijk niet. | Een korte regel bovenaan die verwijst naar de hulp, of een plaatje per stap. | midden |
| 2 | De tekst "Is this blocking the sample? Press H only if it is." leest onduidelijk. | Eén duidelijke zin: "The start cube is in the way. Press H to hide it." | klein |
| 3 | De hulp- en tiptekst zijn met vaste regels van 22 tot 28 tekens afgebroken. Het is niet te zien of dat in een smalle of brede zijbalk netjes blijft. | Een schermafbeelding in beide breedtes, of dezelfde `textwrap`-aanpak als bij de hulp. | klein |
| 4 | De tips verschillen per situatie: kubus, kiezen, verbergen. Voor een beginner is dat veel toestanden. | Houd het bij de kleinste set die de blokkade echt wegneemt. | midden |

## Deel C: is het goed genoeg?
Deze wijziging bevat geen beeld, spel of winkeltekst die een klant ziet, en ik kan niets zien. Ik geef dus geen cijfers. Voor het uitbrengen van 0.1.15 zijn die wel nodig: de beelden uit het script (`1-kubus-ervoor`, `2-voorbeeld-in-beeld`, `3-na-eerste-knie`, `5-na-tweede-knie`) moeten dan naast het beste voorbeeld van een concurrent met Read worden bekeken.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Geen beeld in de wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Geen beeld in de wijziging. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Geen beeld in de wijziging. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Haal `nabouw-0115.patch` en `scherm_0115.py` weg zodra de proef klaar is, zoals de commit zegt.
- Controleer dat de workflow op "WEGWIJS KLAAR" test, of laat het script bij een fout met een niet-nul exitcode stoppen.
- Controleer `https://dortus.com/click-joints/free/` met `curl`, voor 0.1.15 uitkomt, op bestaan en op Pro-verwijzingen.
- Controleer of 0.1.15 in de CHANGELOG hoort, of dat de versie in de patch anders moet.
- Werk `architectuur.md` bij als de nieuwe paneelfuncties echt in `paneel.py` komen.
- Laat Daan of Iris de beelden en de hulptekst keuren voor 0.1.15 uitkomt.

---
Automatische keurder, model `claude-sonnet-5-5`, 25615 tokens in, 5720 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
