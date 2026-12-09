# Keuring blender-gewrichten Pro 1.2.20 (plakkaart en Blendkit-script), 09-12-2026, automatische keurder
Wat ik keurde: commit 66b46bb78 (d9e0a11..66b46bb): `winkel/blendkit-zip.sh` en `winkel/plak-1.2.20.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: de wijziging zegt zelf dat Pro 1.2.20 klaargezet wordt, met één reparatie aan Place hinge (gebogen elleboog). Er is geen add-on-code gewijzigd, alleen een script en een kaart.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De commit, versie en beide hashes in `blendkit-zip.sh` (d9e0a114, 1.2.20, df5764b1, 09263b00) staan letterlijk zo ook op de plakkaart. | Feit | hoog | Staat in de diff. |
| 2 | De winkelzinnen over de gebogen elleboog (MakeHuman, 300 mm, 47 graden, 4.2, 5.2, 5.3) steunen op e2e-run 48214966511 en `toetsen_mens_buig`. Ik kan de run en de test niet zelf zien. | Vermoeden | midden | De Actions-API voor run 48214966511 en het log van `toetsen_mens_buig`. |
| 3 | Het aantal bestanden gaat van 59 naar 60 en er komt `betaald/scharnier_buig.py` bij. Dat klopt met elkaar. | Feit | midden | `unzip -l` op de gebouwde zip. |
| 4 | De kaart zegt dat de keurder "ja op voorwaarde" gaf en dat de voorwaarde (groene run) is gehaald. Dat is alleen te lezen in de kaart zelf. | Vermoeden | midden | Het keuringsbestand van commit d9e0a114 en het bericht van de kapitein. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen testbestanden aangepast in deze wijziging. De kaart noemt een toets die op 1.2.19 faalde en op 1.2.20 slaagt, wat past bij een echte reparatie. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 3 | De kaart zet "Effect op verkoop: GOK" en "GEZIEN" bij de bronnen. De cijfers zijn dus gelabeld. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De kaart zegt "Niet beweren: print tested, AI, Rigify, VRoid". Dat is eerlijk, en de winkelzinnen houden zich eraan. | Feit | hoog | Geen valse claims |
| 5 | De herkomst van 1.2.19 is niet consistent. Het oude script noemde 39217af4 met hashes 9e42e5aa en 97638ce8. De nieuwe commentaarregel noemt 466f4585, en de kaart zegt dat dezelfde methode daar 8ecc8346 en a2c45605 gaf. | Vermoeden | midden | Eén bron van waarheid. Het script faalt veilig bij een verkeerde hash, dus dit blokkeert 1.2.20 niet. |
| 6 | Of `architectuur.md` het nieuwe bestand `scharnier_buig.py` noemt, kan ik hier niet zien. | Vermoeden | laag | `architectuur.md` bijgewerkt. Zoek op "scharnier_buig". |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen, dus ik kan alleen over de tekst oordelen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De winkelzin zegt eerlijk wat er nu kan, met een uitweg ("the message tells you what to try"). Dat is voor kopers duidelijk. | Niets nodig. | klein |
| 2 | Een voorbeeldplaatje van een gebogen elleboog naast de update-tekst zou de verbetering zichtbaar maken. | Een schermafbeelding in de update-log, alleen van wat echt gedraaid is. | midden |

## Deel C: is het goed genoeg?
Voor winkeltekst kan ik geen cijfer geven zonder het naast een concurrent te leggen, en dat kan ik hier niet. Ik geef dus geen cijfers en zet ze niet op 8. Dit is geen beeld dat een klant als eerste ziet, dus de blinde test geldt niet.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Op het niveau van de beste in de winkel? | niet beoordeeld | Alleen tekst. Daan of Iris kijken naar het beeld. |
| Zou ik het zelf kopen of bekijken? | niet beoordeeld | Idem. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Idem. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Check bij het plakken dat de bouw eindigt op "GELIJK aan de geteste zip". Dat is de echte poort, want ik kon de hashes alleen met elkaar vergelijken en niet narekenen.
2. Maak de herkomst van 1.2.19 consistent: 39217af4 en 466f4585, en de hashes 9e42e5aa en 8ecc8346 (en 97638ce8 en a2c45605) tegenover elkaar. Laat het script en de kaart dezelfde commit noemen.
3. De kaart verwijst naar `plak-1.2.19.md`, dat op een andere tak staat dan main. Zet dat bestand ook op main of kopieer de stappen, anders kan de plakker de werkwijze niet vinden.
4. Controleer dat `architectuur.md` `scharnier_buig.py` noemt.
5. Dit is een tekstkeuring van een agent. Voor het live zetten blijft een keuring door een agent op de uitslag zelf nodig, en de Japanse zin voor BOOTH kijkt de keurder van SCHARNIER na zoals de kaart zelf zegt.

---
Automatische keurder, model `claude-sonnet-5-5`, 23114 tokens in, 5351 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
