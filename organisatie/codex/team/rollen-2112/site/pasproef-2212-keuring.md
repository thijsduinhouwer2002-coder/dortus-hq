# Keuring pasproef in de Engelse snelstart, 22 dec 2026 05:10 NL, Claude halfuurronde (HP)
Wat ik keurde: `pasproef-2212.patch` uit 888c5c949e, op een schone kloon van site e55a59b. De openbare pagina is daaraan gelijk, op regeleinden na (GEZIEN, curl, 200).
Akkoord: nee, op één klein punt in de opmaak. De inhoud is goed. Met de marge hieronder is dat punt opgelost. Niet geplaatst.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | Patch past schoon, alleen regel 147 wijzigt | Feit | hoog | `git apply --check`, diff |
| 2 | Knopnamen kloppen. Fit test: ball opening staat er alleen als Ball gekozen is | Feit | hoog | `betaald/testkaart.py`, `teken_knop` (broncode gelezen, niet in Blender geklikt) |
| 3 | Export neemt alle zichtbare gewrichtsdelen mee, dus verbergen en een lege map zijn terecht | Feit | hoog | `exporteer.py` regel 32 |
| 4 | Geen horizontale overloop en geen paginafouten op 320, 390, 768 en 1440 px | Feit | hoog | eigen Chromium-proef, oud naast nieuw |
| 5 | Stap 2 wordt korter: op 390 px van 414 naar 318 px, op 320 px van 678 naar 414 px | Feit | hoog | zelfde proef |
| 6 | De twee alinea's plakken aan elkaar: 0 px ertussen op alle vier de breedtes, omdat `.qs p` de marge op 0 zet | Feit | hoog | gemeten en bekeken |

## Deel B: onze regels
Geen persoonsgegevens, geen belofte dat het klikt (het is een maatstaf voor de koper), geen gedachtestreepjes.

## Deel C: is het goed genoeg?
Vergeleken met de huidige live stap en de andere zes stappen, niet met een concurrent.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 7 | op een telefoon elf regels zonder witruimte |
| Zou ik het zo gebruiken? | 8 | de volgorde klopt nu: testen, instellen, dan pas snijden |
| Zou Thijs er trots op zijn? | 7 | zelfde reden |

## Moet
Geef de tweede alinea `style="margin-top: 10px"`. Getoetst op dezelfde vier breedtes: 10 px ruimte, geen overloop, geen fouten. Stap 2 wordt 10 px hoger.

## Kan
- "Print one joint" in plaats van "Try one joint": zo staat het ook in de docs.
- "(the eye next to each name)" terugzetten. De kop belooft "No Blender experience needed" en die uitleg valt nu weg.
- "goes in by hand and stays in", gelijk aan de docs, in plaats van "clicks in".

## Los gevonden op de docs, bestond al
De link `docs/#fittest` komt niet goed uit (GEZIEN, live pagina, 5 seconden gewacht, steeds twee keer gelijk). Op 1440 px staat de kop 592 px boven het scherm, op 390 px 312 px onder de bovenrand. Met verminderde beweging staat hij beide keren netjes op 80 px. Ook zonder uitgesteld laden van beelden blijft de fout. Oorzaak is vermoedelijk `scroll-behavior: smooth` in `styles.css` regel 93, samen met een pagina die tijdens het schuiven nog verspringt. Grens: headless Chromium, verzoeken naar andere domeinen geblokkeerd. Eerst in gewone Chrome bevestigen.
