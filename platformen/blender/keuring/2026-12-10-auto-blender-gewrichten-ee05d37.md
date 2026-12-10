# Keuring blender-gewrichten stap 2 punten 1, 2, 5 (Mixamo-proef), 10-12-2026, automatische keurder
Wat ik keurde: commit ee05d37af (9855bcd..ee05d37), alleen als tekst gelezen
Akkoord: nee

## Deel A: doet het wat beloofd is?
Opdracht: de commit zelf (punten 1, 2 en 5 uit de Mixamo-proef). Het bevindingenbestand zelf kreeg ik niet mee.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Punt 1: na Figure from rig telt `los_stukken` losse stukken van minstens 15% van het deel en voegt een melding toe aan `overgeslagen`. | Feit (code) | hoog | Een e2e-run op het Mixamo-figuur met het losse onderbeen, waarin de melding zichtbaar is. |
| 2 | Punt 2: het paneel toont vooraf "Ball centre lands N mm past the cursor", en de melding na Place joint noemt de afstand ook. | Feit (code) | hoog | Een scherm van het paneel met kogelsoort. |
| 3 | In de melding is de afstand gemeten vanaf de cursor van vóór `cursor_naar_lid`, maar de tekst zegt "along the axis". Als de cursor naar het midden van het lid schuift, klopt dat niet precies en wijkt het af van de paneeltekst. | Vermoeden | midden | Een toets met een cursor op de huid: komt melding en paneeltekst op hetzelfde getal uit? |
| 4 | Met Auto zegt het paneel "0.7 x the diameter". De eigen docstring zegt dat het bij kleine kogels "iets meer" is, dus de tekst is niet overal juist. | Feit (docstring) | midden | Place joint met Auto op een kleine kogel: vergelijk het gemeten getal met 0,7 keer de diameter. |
| 5 | Punt 5: `voortgang` toont een getal op de muiswijzer. Genest telt alleen de buitenste, en bij een fout sluit hij af. De proef in `toetsen_mixamo_stap2.py` dekt dat met een nep-wm. | Feit (code en toets) | hoog | De groene run: het regelverloop uit de toets staat dan in het log. |
| 6 | Een echt figuur laat de losse-stukmelding en de grote-modelregel niet in één toets zien. De toets doet alleen blokjes en een nep-wm. | Feit | midden | Een e2e-stap met Figure from rig op een figuur met een los lid. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet bijgewerkt. Er zijn drie nieuwe onderdelen: `voortgang`, `los_stukken` en `kogel_plek_tekst`. | Feit (lijst gewijzigde bestanden) | hoog | architectuur.md bijgewerkt |
| 2 | De wijziging aan `e2e/test_betaald.py` kreeg ik niet te zien (22003 tekens). Ik kan niet nagaan of er toetsen zijn aangepast om te slagen. | Vermoeden, niet te weerleggen met deze tekst | laag | tests niet aangepast om te slagen |
| 3 | `rig.py` is ruim 1300 regels (de diff toont regel 1296) en groeit met nog ±40. `paneel.py` en `gewricht.py` blijven redelijk. | Feit | hoog | bestanden onder ±400 regels |
| 4 | De CHANGELOG van 0.1.9 heeft nu 6 puntregels. De regel in het bestand zegt maximaal 5 per versie, en de uitgave-workflow neemt maximaal 1024 tekens. Mijn schatting is dat het daar net boven zit. | Feit (regels), vermoeden (tekens) | midden | CHANGELOG: hooguit 5 regels en 1024 tekens |
| 5 | CHANGELOG.md en paneel.py staan in de diff als volledig herschreven. De inhoud lijkt gelijk, dus het zijn waarschijnlijk regeleindes. Zo is de echte wijziging lastig te keuren. | Vermoeden | midden | nette diff |
| 6 | Geen persoonsgegevens of sleutels gezien. | Feit | hoog | geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De zin "Ball centre lands past the cursor (0.7 x the diameter)" is lang voor het smalle zijpaneel. Blender kapt zulke labels af (de code zegt dat zelf). "Large model (234,567 faces): a joint can take minutes" heeft hetzelfde risico. Vermoeden, want ik zie geen scherm. | Korter maken, of over twee regels zetten. Een scherm van 4.2 en 5.2 zou het bevestigen. | klein |
| 2 | Voortgang als getal op de muiswijzer is makkelijk te missen. Bij 745 s Figure from rig kan een koper denken dat Blender vastzit. | Een tekst in de statusbalk erbij, zoals "Joint 3 of 12". | klein |
| 3 | De losse-stukmelding staat tussen de "overgeslagen" delen. Een koper leest dat als "overgeslagen", terwijl het om een los stuk gaat dat mogelijk fout is. | Een eigen regel of een waarschuwing apart. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Alleen tekst gezien, geen beeld. Het is paneeltekst en geen hoofdbeeld, dus de blinde test is niet van toepassing. Daan of Iris moeten het paneel zien. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Niet te beoordelen uit tekst. |
| Zou Thijs er trots op zijn? | geen cijfer | Niet te beoordelen uit tekst. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met `voortgang` in gewricht.py, `los_stukken` in betaald/rig.py en `kogel_plek_tekst` in paneel.py (Deel B 1).

**Kan**
1. Breng de CHANGELOG van 0.1.9 terug tot 5 regels en onder 1024 tekens, voor het uitbrengen (Deel B 4).
2. Zet de regeleindes terug, zodat CHANGELOG.md en paneel.py geen volledige herschrijving meer zijn (Deel B 5).
3. Zet de afstandsmelding in Place joint gelijk met de paneeltekst, of haal "along the axis" weg (Deel A 3).
4. Maak de Auto-tekst juist voor kleine kogels (Deel A 4).
5. Splits `rig.py`, nu ruim 1300 regels (Deel B 3).
6. Voeg een e2e-stap toe met een echt figuur dat een los lid heeft (Deel A 6).
7. Laat Daan of Iris het paneel op schermen bekijken voor de lange teksten en de voortgang (Deel C 1 en 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 37436 tokens in, 6305 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
