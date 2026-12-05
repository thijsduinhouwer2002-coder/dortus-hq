# Keuring Nooit twee dijen in één deel (#953 stap 1), 05-12-2026, automatische keurder
Wat ik keurde: commit 31f5cd44f (a3c608f..31f5cd4), `heup_lijm.py`, `rig.py`, `maak_kit.py`, de toets `e2e/toetsen_vroid_heup.py` en de vier uitslag.json in `proeven/953-kit/`. De vier exploded.jpg kreeg ik niet mee.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Doel was dat geen deel beide dijen bevat. In alle vier de uitslagen staat `dijen_samen: null`, `open: []` en `fouten: []`. | Feit (uit het json) | hoog | Alleen de rekenregel zelf gecontroleerd, niet de beelden. |
| 2 | Shino is nu 7 van 9 met 8 gesloten delen en beide heupen als scharnier (0 tot 60). Dat past bij het json. Het beweerde "elk been eigen delen" op exploded.jpg kon ik niet zien. | Feit voor het json, vermoeden voor het beeld | midden | Een blik op `sendagaya_shino_30cm_exploded.jpg`. |
| 3 | De derde laag (`heup_lijm`, vlakke lijmnaad) is in geen enkele kit gebruikt: `gelijmd` is overal leeg. Alleen een los proefje op Shino zonder knieën is genoemd. | Feit | hoog | Een kit of e2e waarin de lijmnaad echt voorkomt, met een gesloten deel en een eigen dij. |
| 4 | De hele-avatar-tegenproef maakt de toets overtuigender: hij laat zien dat de controle samengegroeide benen echt herkent. | Feit (uit de diff) | hoog | De toets draaien en de tegenproef zien slagen. |
| 5 | Shino mist nog nek én linkerschouder. Volgens de leverregel (Daan #942) is dat niet leverbaar, ook al zijn de dijen nu goed. Het KAART-blok beweert niet anders. | Feit | hoog | Stap 2 en een besluit van Daan over leveren. |
| 6 | Er staat geen e2e-run in het KAART-blok, alleen een lokale run op 5.2.3. De dijentoets is streng in elke versie. Op 4.2 vielen eerder heupen af, dus daar kan hij rood worden. | Vermoeden | midden | Een groene e2e op 4.2, 5.2 en 5.3, of juist een rode die de zwakte laat zien. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen test is versoepeld. Er zijn er twee bijgekomen, de strenge dijencheck en de tegenproef. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` en `KAART.md` zijn bijgewerkt en beschrijven de drie lagen. De nieuwe code staat in een eigen bestand van 189 regels. | Feit | hoog | architectuur.md bijgewerkt, bestanden onder ±400 regels |
| 3 | `rig.py` is ver boven de 400 regels (de wijzigingen zitten rond regel 566 tot 1308) en is weer gegroeid. Dat was al zo, maar het wordt niet kleiner. | Feit | hoog | Bestanden onder ±400 regels |
| 4 | Cijfers staan met GEZIEN en een bron. Architectuur noemt voor Shino 452 s, KAART en json 349 s. Waarschijnlijk zijn dat twee verschillende runs, maar dat staat er niet bij. | Feit | midden | Cijfers met GEZIEN, DERDEN of GOK |
| 5 | De docstring van `heup_lijm.py` noemt `e2e/toetsen_vroid_dijen.py`, maar de toets staat in `toetsen_vroid_heup.py`. | Feit | hoog | Documentatie klopt |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. De CC0-avatars en de VRoid Hub-licentie (redistribution allow) zijn genoemd. Er is geen AI-beeld of -geluid voor Steam. | Feit | hoog | Geen persoonsgegevens, geen AI-beeld op Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een gelijmde heup is voor de koper een stap terug ten opzichte van een bewegend scharnier. In README.txt staat de uitleg ("glue this joint") wel duidelijk. | Zet een klein uitlijnpennetje of kerf in de lijmnaad, zodat lijmen niet scheef kan. | midden |
| 2 | Een kit duurt 349 tot 610 s en moet daarna met de hand bekeken worden. De koper merkt dat niet, maar bij meer bestellingen wordt het handwerk een bottleneck. | Laat het script exploded.jpg automatisch toetsen, bijvoorbeeld met een deelteller per been. | midden |
| 3 | Shino krijgt beide heupen, maar de koper mist nog nek en linkerschouder. Dat is een zwakker product dan avatar D. | Stap 2 (schouders en nek) afmaken. | groot |

## Deel C: is het goed genoeg?
Dit is geen beeld dat een klant als eerste ziet (geen hoofdbeeld, omslag of thumbnail), dus de blinde test is niet nodig. De exploded.jpg kreeg ik niet mee en ik kan geen beeld naast een concurrent leggen. Cijfers geef ik daarom niet. Dat blokkeert dit akkoord niet, omdat het om een tussenstap in de bouw gaat en niets live gaat. Voor uitbrengen moet iemand de vier exploded.jpg bekijken en de drie vragen beantwoorden.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Draai de e2e op 4.2, 5.2 en 5.3 en zet het run-id in het KAART-blok voor je uitbrengt (A6).
- Laat de lijmnaad één keer in een echte kit voorkomen, zodat `heup_lijm` ook end-to-end bewezen is (A3).
- Splits `rig.py` verder op (B3).
- Corrigeer de verkeerde toetsnaam in de docstring van `heup_lijm.py` (B5).
- Zet bij 349 s en 452 s voor Shino erbij welke run welke is (B4).
- Besluit met Daan wat Shino nog nodig heeft voor het levert (nek en linkerschouder, A5).
- In `heup_lijm` ruimt een fout in `modifier_apply` het tijdelijke dij-object en de gekopieerde mesh niet op. Het bestaande pad is `finally` (alleen de doos). Dit is een vermoeden uit de code, getoetst is het niet.

---
Automatische keurder, model `claude-sonnet-5-5`, 36893 tokens in, 6515 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
