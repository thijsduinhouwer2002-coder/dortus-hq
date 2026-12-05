# Keuring blender-gewrichten (Figure from rig meldt weggelaten snippers), 05-12-2026 14:28 NL, automatische keurder
Wat ik keurde: commit 52eb52a88 (74a89ce..52eb52a): `betaald/rig.py`, `e2e/toetsen_vroid_haar.py`, `architectuur.md`, `KAART.md`, `CHANGELOG.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Toets: Daan #921 "kan": de rok van AvatarSample_D viel zonder melding weg.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `snipper_tekst(n)` geeft een Engelse zin bij n>0 en leeg bij 0. De zin wordt achter de eindmelding van Figure from rig gezet, ook in de variant met "Skipped". | Feit (uit de diff) | Hoog | Niets nodig, de code is eenvoudig. |
| 2 | De teller `cj_snippers_weg` wordt in deze diff nergens gezet. `betaald/naden.py` staat niet bij de gewijzigde bestanden. Architectuur en KAART zeggen dat Make watertight hem zet. | Vermoeden | Midden | Een regel in `naden.py` of `gesloten.py` die `cj_snippers_weg` zet. Of de groene e2e van 47519926793 op precies deze commit. |
| 3 | De toets roept alleen `snipper_tekst` aan en leest het maximum van `cj_snippers_weg` over alle objecten. Hij controleert niet of de echte eindmelding van de operator de zin bevat. De zin kan dus in de operator ontbreken terwijl de toets groen blijft. | Feit | Midden | Een check op de tekst die `self.report` meegeeft. |
| 4 | De KAART noemt e2e 47519926793 groen op 4.2, 5.2 en 5.3 met geheugen en tijden (GEZIEN). Of die run bij 52eb52a hoort, kan ik uit de tekst niet halen. | Vermoeden | Laag | Het commitnummer bij die run. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast om te slagen. Er is een check bijgekomen. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | `architectuur.md` en `KAART.md` zijn bijgewerkt met de nieuwe zin en `cj_snippers_weg`. De KAART-cijfers hebben GEZIEN-labels. | Feit | Hoog | architectuur.md bijgewerkt, cijfers met label: ok |
| 3 | `rig.py` heeft meer dan 1300 regels en groeit met 13 regels. Dat is een oud probleem, maar het wordt niet kleiner. | Feit | Hoog | Bestanden onder ±400 regels: niet gehaald (kan) |
| 4 | De CHANGELOG is die van de gratis versie, en de "Next"-regels beschrijven Pro-functies (Figure from rig, Make watertight op het hele personage). Samen zijn ze ruim boven 1024 tekens. De zin over de rok komt erbij. Als dit in de gratis release notes belandt, schendt dat ToS 6.2 en de limiet van 1024 tekens. | Vermoeden | Midden | Beschrijving op extensions.blender.org alleen gratis functies. Controleer de tekst vóór uitbrengen. |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. | Feit | Hoog | Geen persoonsgegevens: ok |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De melding is eerlijk en geeft een uitweg ("give it thickness or lower the voxel"). Dat is beter dan stil weglaten. | Niets nodig. | klein |
| 2 | De zin is lang en staat achter de rest van de melding. In de statusbalk van Blender wordt hij waarschijnlijk afgekapt. Dat kan ik uit de tekst niet zien. | Zet het in een aparte, kortere waarschuwing of in het paneel. Kijk eerst op een scherm. | klein |
| 3 | Het advies "lower the voxel" kost op deze avatar mogelijk te veel geheugen (piek al ±3,4 tot 3,9 GB). Dat kan ik niet bevestigen. | Noem een veilige ondergrens of waarschuw voor het geheugen. | midden |

## Deel C: is het goed genoeg?
Dit is geen beeld of winkeltekst die een klant als eerste ziet. De blinde test is niet van toepassing. Cijfers geef ik niet: ik kan niets zien of spelen, dus elk cijfer zou verzonnen zijn. Daan keurt de uitstraling.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Laat de toets de echte eindmelding van Figure from rig controleren, niet alleen `snipper_tekst` (A3).
- Bevestig vóór uitbrengen waar `cj_snippers_weg` gezet wordt, en dat e2e 47519926793 bij deze commit hoort (A2, A4).
- Haal Pro-regels uit de gratis CHANGELOG, en houd de gratis sectie onder 1024 tekens (B4).
- Splits `rig.py` op (B3).
- Controleer op een scherm of de lange melding leesbaar blijft (C2).

---
Automatische keurder, model `claude-sonnet-5-5`, 26074 tokens in, 4403 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
