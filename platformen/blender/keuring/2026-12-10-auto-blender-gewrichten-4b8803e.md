# Keuring blender-gewrichten (kortere paneelteksten), 10-12-2026, automatische keurder
Wat ik keurde: commits 477c48f..4b8803e (4b8803eb4: paneel.py, toets_zips.py, toetsen_mixamo_stap2.py, keuring/2026-12-10-stap2.md)
Akkoord: ja

Dit akkoord geldt alleen voor deze tekstwijziging. Het is geen akkoord om uit te brengen: M5 (groene run) en M6 voor het direct-paneel staan volgens het keuringsbestand nog open.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De teksten zijn korter: "Ball centre N mm past cursor", "Ball centre 0.7 x size past cursor" en "Large model: N faces" met een tweede regel "Each joint can take minutes". De inhoud is gelijk gebleven, de berekening is niet aangeraakt. | Feit | Hoog | Het diff laat alleen de strings en de tweede label-regel veranderen. |
| 2 | Of de teksten in een zijbalk van ±35 tekens op één regel passen. Het keuringsbestand zegt dat dit op drie lokale schermbeelden is gezien. Die beelden zie ik niet. | Vermoeden | Midden | De beelden `gratis-a-tip.png` en `uitsnede-c-groot.png`, of een CI-schermbeeld op de tak `schermen`. |
| 3 | "size" in de Auto-tekst is vager dan het veld "Diameter (mm)" ernaast. De keurder noteerde dit al als kan. | Feit | Hoog | Een beeld met Auto aan. Dat is niet gezien. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De toets is alleen aangepast aan de nieuwe letterlijke tekst en niet versoepeld. De Auto-toets zoekt nu "0.7 x size", dat is even streng. | Feit | Hoog | Tests niet aangepast om te slagen: ok. |
| 2 | De nieuwe hash van paneel.py (b5f58a4f...) is in `GEKEURD` gezet en komt overeen met het keuringsbestand. Of hij klopt met de gecommitte inhoud kan ik niet narekenen. | Vermoeden | Midden | De run van `toets_zips.py` in CI. Een foute hash laat die rood worden. |
| 3 | De keuring noemt zichzelf "zelfde keurder" als de eerdere ronde. Of dat een andere partij is dan de bouwer, zie ik niet. | Vermoeden | Laag | De bouwer mag niet zijn eigen keurder zijn. De kop van het keuringsbestand zou dat laten zien. |
| 4 | De tekst "Large model" heeft geen eigen toets. Alleen de kogelplek-tekst wordt getoetst. | Feit | Midden | Een toets op `paneel.py` voor de twee labels. |
| 5 | `architectuur.md` is niet aangeraakt. In het zichtbare deel staat geen kogelplek-tekst, dus waarschijnlijk is dat niet nodig. | Vermoeden | Midden | Zoeken naar "Ball centre lands" in `architectuur.md`. |
| 6 | Persoonsgegevens, sleutels of wachtwoorden: geen gezien in de wijziging. | Feit | Hoog | Geen. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De kortere regels voorkomen afgekapte tekst in een smalle zijbalk. Dat is een duidelijke verbetering voor de koper. | Niets nodig. | klein |
| 2 | "Ball centre 6 mm past cursor" is minder zacht dan "lands". De betekenis blijft duidelijk. | Niets nodig. | klein |
| 3 | "size" is minder helder dan "diameter". | "Ball centre 0.7 x diameter past cursor", als het past. | klein |
| 4 | Op de schermbeelden hangt een tooltip over Export STL. | Niet als winkelbeeld gebruiken. De keurder noemde dit zelf al. | klein |

## Deel C: is het goed genoeg?
Ik kan geen beeld zien. Daarom geef ik geen cijfers. Dit is een kleine tekstwijziging in een bestaand paneel en geen hoofdbeeld, dus de blinde test is niet nodig. Het speelplezier en het uiterlijk blijven aan Daan en Iris. Dit komt niet in aanmerking voor "klaar voor de winkel" zonder hun oordeel.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voor het uitbrengen: de groene run (M5) en M6 voor het direct-paneel afwachten.
2. Controleer in CI dat de hash in `GEKEURD` klopt. Dat bevestigt vermoeden B2.
3. Overweeg "size" te vervangen door "diameter" in de Auto-tekst.
4. Voeg een toets toe voor de twee regels van "Large model".
5. Laat een andere partij dan de bouwer het keuringsbestand ondertekenen.

---
Automatische keurder, model `claude-sonnet-5-5`, 23099 tokens in, 3457 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
