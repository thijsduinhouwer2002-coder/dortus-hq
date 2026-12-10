# Keuring blender-gewrichten (Click Joints gratis 0.1.9), 10-12-2026, automatische keurder
Wat ik keurde: commits 02d0688..9855bcd (f6bf5db39 en 9855bcd98), alleen de diff en de tekst, niets gedraaid
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | "Load sample character" staat nu bovenaan het paneel, met een tip "Next: Shift + right click on a knee, then click Place joint". De tip hangt af van `ob.get("cj_voorbeeld")`, dat in deze diff niet gezet wordt. | Feit voor de plek van de knop. Vermoeden dat de tip echt verschijnt. | midden | Een schermafbeelding van het paneel na het laden, of een test die de tip aantoont. |
| 2 | De extensions-build toont geen knop meer (`BEOORDEEL_GRATIS = ()`). Na de eerste export komt er één tekstregel: "Enjoying Click Joints? A rating on Blender Extensions helps others find it." Dat komt overeen met de changelog ("no pop-up, no button"). | Feit (code en test) | hoog | Een groene e2e-run van `toetsen_paneel.py`. |
| 3 | De direct-build heeft nu "Get Pro", per functie een eigen `utm_content` en `utm_source=free-addon`. De tests kloppen met de nieuwe teksten. | Feit | hoog | Een groene run van `test_direct.py` en `toets_direct_zip.py`. |
| 4 | De uitleg in het Pro-venster belooft "end stop at 90, 115 or 135 degrees" en "a knee never bends backwards". Het ontwerp noemt alleen 0 tot 115°. | Vermoeden | laag | De scharnierhoeken in `betaald/` en `ontwerp.md`. |
| 5 | De kogelcode voor Shift + rechtsklik staat nu in `betaald/kogel_lid.py`. `cursor_lid.py` is weer de gratis basis zonder Pro-logica (ontwerp: de gratis zip bevat geen betaalde modules). | Feit | hoog | De zip-toets `toets_zips.py` die controleert dat de gratis zip geen `kogel_bijstellen` bevat. |
| 6 | In de aanlevering staat geen testuitslag of runnummer. Alleen de teksten van de tests zijn aangepast. | Feit | hoog | Een run in Blender 4.2, 5.2 en 5.3 voor gratis en Pro, met de uitkomst erbij. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet gewijzigd en klopt niet meer. Het beschrijft nog de gratis knop "Rate Click Joints" (0.1.6), `utm_source=blender-free-addon` en de voorbeeldknop in stap 1. Nieuw zijn `TEKST_GRATIS`, `vraag_tekst`, `betaald/kogel_lid.py`, het utm-schema en de knop bovenaan. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | De tests zijn niet verzwakt. De bestaande controles zijn aangepast aan de nieuwe tekst en gedrag, en er zijn er nieuwe bij (geen prijs in Blender, geen Pro of Gumroad in de gratis tekst, laden onder 20 s). | Feit | hoog | tests niet aangepast om te slagen |
| 3 | De gratis rating-regel noemt geen Pro, prijs of winkel om te kopen, en dat is getest. Dat past bij de extensions-regels 6.1 en 6.3. | Feit | hoog | Extensions-voorwaarden (ontwerp) |
| 4 | `kogel_lid.py` heeft 99 regels. De regelaantallen van `meld.py`, `paneel.py` en `figuur.py` zijn uit de diff niet te zien. | Vermoeden | laag | bestanden onder ±400 regels |
| 5 | Geen sleutels of persoonsgegevens gezien in de wijziging. De changelog heeft 5 regels voor 0.1.9, binnen de grens. | Feit | hoog | geen persoonsgegevens, changelog max 5 regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De rating-regel komt na elke export en blijft daarna altijd staan. Hij heeft geen kruisje en kijkt niet naar het resultaat, dus ook na een rode passing. | Alleen tonen na een Good fit en laten verdwijnen na een sessie of een kruisje. | klein |
| 2 | De voorbeeldknop staat vast bovenaan, ook voor wie een eigen model heeft. Dat drukt de echte stappen naar beneden. | Kleiner of ingeklapt maken zodra er een eigen mesh gekozen is. | klein |
| 3 | De tip "Shift + right click on a knee" is een goed idee voor nieuwe gebruikers. Of hij verdwijnt als je iets anders kiest, is uit de code niet te zien. | Controleren op een schermafbeelding. | klein |
| 4 | Het Pro-venster legt nu per droom uit wat je krijgt, in gewone woorden. Dat is duidelijker dan de oude functienamen. | Niets. De prijs ontbreekt bewust, dus zorg dat de Gumroad-pagina hem meteen toont. | klein |

## Deel C: is het goed genoeg?
Ik zie geen beeld, alleen tekst. Daarom geef ik geen cijfers: een cijfer zonder het scherm te zien zou verzonnen zijn. Daan en Iris keuren paneel, tip en venster op schermafbeeldingen. Er is geen vergelijking met een concurrent gemaakt.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Niet te zien uit tekst. Vergelijk het paneel met Cleave en Cut Flex naast elkaar. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Hangt af van het scherm met de voorbeeldknop en de tip. |
| Zou Thijs er trots op zijn? | geen cijfer | Beslist Thijs zelf na de schermen. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met de rating-regel zonder knop in gratis (`TEKST_GRATIS`, `vraag_tekst`), de knop in de direct-build, het nieuwe utm-schema, de voorbeeldknop bovenaan en `betaald/kogel_lid.py`.

**Kan**
1. Toon een groene e2e-run voor gratis en Pro in 4.2, 5.2 en 5.3. Zonder uitslag is het onbewezen dat Pro nog laadt.
2. Controleer alle `cursor_lid.`-aanroepen in `betaald/` (grep). `kogel_lid.py` geeft maar een deel van de oude namen door en `bijstellen` staat daar niet bij. Gebruikt `scharnier_buig.py` of `kogel_huid.py` zo'n naam, dan faalt Pro pas tijdens het gebruik (vermoeden, zekerheid midden).
3. Voeg een toets toe dat de gratis zip `kogel_bijstellen` en `kogel_lid` niet bevat.
4. Controleer de claim "90, 115 or 135 degrees" en "never bends backwards" tegen de echte scharnierhoeken, en pas de tekst aan als hij te ruim is.
5. Maak de rating-regel rustiger (zie Deel C, rij 1) en zet de voorbeeldknop kleiner voor wie al een model heeft.
6. De test `test_direct.py` roept nog `functie="Figure from rig"` aan met de oude naam. Dat is onschadelijk, maar werk het bij.

---
Automatische keurder, model `claude-sonnet-5-5`, 34084 tokens in, 10445 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
