# Keuring blender-gewrichten, Click Joints gratis 0.1.7, 09-12-2026, automatische keurder
Wat ik keurde: commit 3c3b545 (744d3ab..3c3b545), alleen de tekst van de diff. De zip `click_joints-0.1.7.zip` is niet meegestuurd en ik heb geen testlog gezien.
Akkoord: nee

## Deel A: doet het wat beloofd is?
Getoetst tegen de belofte in de commit (#1182, Mixamo op ware grootte) en de changelog van 0.1.7.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `beste_keuze` laat mm voorgaan als dat binnen 5 tot 500 mm valt. Anders wint de grootste geldige keuze, dus 1,65 eenheden geeft 0,1 en 165 mm. Dat volgt uit de code en klopt met de changelog. | Feit | Hoog | Groene run van `toetsen_schaal.py` op 4.2, 5.2 en 5.3. |
| 2 | De drie nieuwe rondes (mens 1,65 m, 16,5 en 32 eenheden) zouden de eerdere moet 1 uit de keuring van 9 dec (STL van 32 mm werd 320 mm) afdekken. | Feit (tekst van de test) | Midden | Testlog met de drie rondes op GESLAAGD. |
| 3 | De voxelfix deelt door de grootste schaal van `matrix_world`. Dat is juist voor een uniforme rigschaal van 0,01. Bij niet-uniforme schaal is het een benadering. | Feit uit de code, effect een vermoeden | Midden | Test met een niet-uniforme schaal, of de remesh op een echte Mixamo-FBX. |
| 4 | `schaal.py` kan `ob.dimensions` gebruiken, dat de schaal van een ouder (de rig met 0,01) niet meetelt. Dan zou een echte Mixamo-mesh onder een rig verkeerd gemeten worden. De test van Convert to mm gebruikt geen rig. De rigtest dekt alleen Maak gesloten. | Vermoeden, `maat_mm` stond niet in de diff | Laag | `maat_mm` lezen, of een test met Convert to mm plus een gewricht op een mesh onder een rig met schaal 0,01. |
| 5 | De opmerking "GEZIEN 5.3.0" en "GEZIEN 4.2.23" (1.855.310 tegen 126 vlakken) komt uit de code. Ik kan die metingen hier niet nakijken. | Vermoeden | Midden | De e2e-logregels `VOXEL RIG` en de schaalstappen. |
| 6 | `klein_noot` voegt bij "Too thin" een Engelse zin toe als het figuur kleiner is dan 50 mm. De zin noemt de maat en Unit Scale. Dat is nuttig en staat in de changelog. | Feit | Hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet bijgewerkt. Daar staat nog dat `schaal.py` "eerst 1 eenheid = 1 mm, dan 1 m, dan 1 cm" kiest. Nu zijn dat mm, cm, 0,1 (getoond als mm) en m, met mm als voorrang en anders de grootste. Ook de voxel-deling door de objectschaal in `gesloten.py` en `klein_noot` ontbreken. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | De test is op één plek ruimer gemaakt: 1e-9 werd 1e-6 keer de verwachting. De reden is gegeven (float32 geeft 0,10000000149) en de marge blijft strak. Daarnaast zijn er nieuwe stappen bijgekomen. | Feit | Hoog | Tests niet aangepast om te slagen |
| 3 | De hashes in `GEKEURD` van `toets_zips.py` zijn bijgewerkt voor vier gewijzigde bestanden. Dat hoort bij de werkwijze. Ik kan niet nagaan of ze overeenkomen met de zip. | Vermoeden | Midden | Zip gelijk aan gekeurde bron |
| 4 | De changelog heeft 4 regels in gewone gebruikerstaal en blijft onder de 1024 tekens. De sectie 0.1.6 kreeg een datum. | Feit | Hoog | Changelog-regels |
| 5 | Of `gewricht.py` onder de ±400 regels blijft, kan ik uit de diff niet zien. | Vermoeden | Laag | Regelaantal van het bestand |
| 6 | Er is geen betaalde versie genoemd in de gratis changelog of de codeteksten. | Feit | Hoog | Gratis zip zonder Pro-verwijzing |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in de tekst.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een Mixamo-koper hoeft nu niet meer zelf Unit Scale uit te zoeken. Dat is een duidelijke verbetering. | Een melding die vooraf zegt hoeveel mm het figuur wordt na Convert to mm. | klein |
| 2 | De extra zin bij "Too thin" wordt lang. Het is een vermoeden dat ze in de paneelmelding afkapt. | Op een scherm bekijken hoe lang de melding wordt. | klein |

Deel C, is het goed genoeg: dit is werk aan de code zonder beeld voor een klant. Cijfers kan ik hier niet geven. Een blinde test is niet van toepassing. Spelen en kijken blijft voor Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij. De volgorde van de eenheidkeuzes in `schaal.py` klopt niet meer en de nieuwe `klein_noot` en de voxeldeling staan er niet in.

**Kan**
1. Bewijs met een test dat Convert to mm ook goed meet bij een mesh onder een rig met schaal 0,01. Lees ook `maat_mm` na op het gebruik van `ob.dimensions` (zonder ouderschaal).
2. Gebruik bij niet-uniforme objectschaal een duidelijker keuze dan `max` in `gesloten.py`.
3. Laat de e2e-run in 4.2, 5.2 en 5.3 groen zijn voor de release. Controleer daarna of de hashes in `toets_zips.py` bij de zip passen.
4. Kijk met Read naar het scherm om te zien hoe de verlengde "Too thin"-melding eruitziet.
5. Een paar lange regels in de docstring van `schaal.py` kun je korter maken.

---
Automatische keurder, model `claude-sonnet-5-5`, 26836 tokens in, 7370 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
