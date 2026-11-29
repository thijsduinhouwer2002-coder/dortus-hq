# Keuring plak-1.2.12 (blender-gewrichten), 29-11-2026 12:13 NL, automatische keurder
Wat ik keurde: commit 2e328ffb8 (a9f8108..2e328ff): KAART.md, winkel/plak-1.2.12.md, plak-1.2.11.md, plak-bovenkant-418.md
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging is alleen tekst: een nieuwe plakkaart die 1.2.11 vervangt, met dezelfde blokken (2a tot 2c, 3a tot 3c, controle) en twee extra regels. De oude kaart en de bovenkant-kaart verwijzen er consistent naar. | Feit | Hoog | Direct uit de diff. |
| 2 | De kaart plakt pas na het ja van Daan in #525. Tot dan geldt 1.2.11, en dat staat in de kaart, in KAART.md en in de kop van 1.2.11. | Feit | Hoog | Direct uit de diff. |
| 3 | De Bend-regel (2b, 3a, 3b) belooft voor "Knee, Elbow and Ankle" dat onderbeen, onderarm of voet meebeweegt. KAART.md beschrijft de fix alleen voor Knee en Elbow, op een figuur zonder rig, met View direction. Enkel en andere asinstellingen worden nergens genoemd. | Vermoeden | Midden | `platformen/blender/pro-1.2.12.md` regel 1 en `toetsen_knie_eind.py` laten zien of Ankle en de cursor-as gedekt zijn. Zo niet, dan belooft de winkeltekst meer dan de toets. |
| 4 | Zip-hash `aafdab90...`, de e2e-run 46240987322 en de herbouw zijn als GEZIEN genoteerd. Ik kan die uit tekst niet nagaan. | Vermoeden | Midden | `pro-zip-vast.sh bouw ...` moet GELIJK geven. |
| 5 | De tenen-toets liep in 5.2.3 niet, wat de kaart eerlijk meldt. De winkeltekst zegt toch "tested on 5.2 LTS". | Feit | Midden | De eerdere groene run 46081457885 is genoemd. Dat is acceptabel, maar de zin is dus iets ruim. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen code en geen tests gewijzigd, dus geen test aangepast om te slagen en architectuur.md hoeft niet mee. | Feit | Hoog | Tests en architectuur |
| 2 | Alle gewijzigde bestanden zijn ruim onder ±400 regels per nieuw bestand (plak-1.2.12.md is 116 regels). | Feit | Hoog | Bestandsgrootte |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. | Feit | Hoog | Persoonsgegevens |
| 4 | Cijfers dragen een label (GEZIEN of GOK). Het verkoopeffect is als GOK gemarkeerd. | Feit | Hoog | GEZIEN/DERDEN/GOK |
| 5 | De tekst bevat nergens "print tested", "we printed" of AI-beeld of -geluid. De controle met curl test op "print tested". | Feit | Hoog | Geen AI op Steam, eerlijkheid |
| 6 | In KAART.md staat nog de oudere regel dat bij het samenvoegen "alleen 83d74fa" of e49e3a3 mee moet. Dat sluit niet aan op 1.2.12 (06d47ad). Step 7 in de plakkaart zegt alleen "tak naar main". | Vermoeden | Laag | Duidelijkheid van de overdracht |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe winkeltekst is leesbaar, kort en vanuit de koper geschreven. Ik zie hem alleen als tekst, dus ik weet niet hoe hij op de pagina staat. | Kijk de pagina na het plakken na met de curl-controle en een schermafbeelding. | Klein |
| 2 | De 2b-lijst heeft 8 regels, waarvan "Also in 1.2.9" een restant is dat een nieuwe koper weinig zegt. | Die regel schrappen of korter maken. | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, video of spel om mee te vergelijken en er is geen blinde-testuitslag. Daarom geef ik geen cijfers. Die zijn voor Daan en Iris. Dit blokkeert het akkoord niet, want er verandert niets visueels.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Maak de Bend-regel in 2b, 3a en 3b gelijk aan wat de toets en `pro-1.2.12.md` echt dekken (A3). Nu staat "Ankle" erin en geen voorwaarde "View direction, figuur zonder rig". Controleer eerst de bron. Dekt die Ankle niet, haal het woord dan weg of voeg de voorwaarde toe.

**Kan**
1. Zet in de kaart dat de tenen-toets in 5.2.3 oversloeg, bij de zin "tested on 5.2 LTS" (A5).
2. Zorg dat de oude regel in KAART.md over 83d74fa en e49e3a3 niet verwart bij het samenvoegen (B6).
3. Schrap of verkort "Also in 1.2.9" in blok 2b (C2).
4. Daan keurt nog de tekst en de pagina na het plakken (zijn ja #525 blijft nodig, zoals de kaart zelf zegt).

---
Automatische keurder, model `claude-sonnet-5-5`, 26401 tokens in, 5085 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
