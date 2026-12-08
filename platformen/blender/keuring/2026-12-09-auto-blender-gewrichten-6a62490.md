# Keuring blender-gewrichten Convert to mm voorrang en plakkaart 1.2.19, 09-12-2026 00:46 NL, automatische keurder
Wat ik keurde: commits 87c3605..6a62490 (schaal.py, e2e/toetsen_schaal.py, winkel/plak-1.2.19.md)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `beste_keuze` kiest nu mm als 1 eenheid = 1 mm het figuur tussen 5 en 500 mm brengt. Anders wint de grootste maat, dus Mixamo 1,65 m blijft 165 mm. Dat lost "STL van 32 mm werd 320 mm" in de tekst op. | Feit (diff gelezen) | Hoog | Een groene toetsrun van `toetsen_schaal.py` op de nieuwe code. |
| 2 | De nieuwe toets "STL 32 mm in meterscene" en de omgekeerde verwachting bij "cm-model" bewijzen nog niets. Run 48187344715 draaide op 87c3605e, dus vóór de reparatie 6a62490. | Feit (run-id en commit in de plakkaart) | Hoog | Een nieuwe run op 6a62490 met groen in 4.2, 5.2 en 5.3. |
| 3 | Een figuur van 16,5 cm dat in cm is gebouwd (16,5 eenheden in een meterscene) krijgt nu 16,5 mm in plaats van 165 mm. Dat is bewust, maar voor zo'n gebruiker wordt het figuur tien keer te klein. | Vermoeden | Midden | Zien of paneel of melding de gekozen maat noemt, zodat de gebruiker het meteen merkt. |
| 4 | De Japanse zin zegt nu "逆向きに (パーツAとBを入れ替えて)" waar de Engelse tekst "mirrored" zegt. Ik kan het Japans niet betrouwbaar nakijken. | Vermoeden | Laag | Nakijken door iemand die Japans leest. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De plakkaart noemt nog "deze kaart en zip akkoord ja (aparte keurder, 9 dec)" en de inhoud-hash `97638ce8...` (59 bestanden). `schaal.py` is daarna veranderd en zit waarschijnlijk in die zip. Keuring en hash gelden dan niet meer voor de code zoals hij nu is. | Vermoeden | Midden | Keuring geldt alleen voor wat gekeurd is. Hash opnieuw bouwen met `blendkit-zip.sh` en vergelijken. |
| 2 | De toets is aangepast (cm-model 165 naar 16,5 mm). Dat volgt uit een bewuste gedragswijziging na een keuring en is toegelicht in een commentaar, dus geen aanpassing om te slagen. | Feit | Hoog | Tests niet aanpassen om te slagen: voldaan. |
| 3 | In de plakkaart blijft de STOP-regel staan, met eerlijke vermelding dat "Betaalde build" ook op main rood is. | Feit | Hoog | Eerlijk melden: voldaan. |
| 4 | `architectuur.md` is niet bijgewerkt. De regel over `schaal.py` ("eerst mm, dan m, dan cm") past niet meer bij de volgorde mm, dan grootste van 0,1, 1 en 0,01. | Vermoeden (de tekst was al afgekapt) | Midden | architectuur.md bijgewerkt. |
| 5 | Regelaantal per bestand en persoonsgegevens kon ik niet vaststellen uit de diff. Er staan geen sleutels of persoonsgegevens in de getoonde wijziging. | Feit (alleen diff gezien) | Midden | Bestanden onder ±400 regels. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Niets te zien of te spelen in deze wijziging, dus geen oordeel over uiterlijk. | Niet van toepassing. | klein |
| 2 | Voor wie een figuur in cm bouwde, is de keuze van mm stil fout. | Na "Convert to mm" één regel tonen, bijvoorbeeld "Set to mm: figure is now 16.5 mm", met een manier om terug te gaan. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Dit is een logica- en tekstwijziging zonder beeld of winkelpagina die ik kan zien. Ik geef daarom geen cijfers en verzin ze niet. Daan en Iris keuren het uiterlijk apart.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De plakkaart noemt een keuring en een hash voor een zip die door commit 6a62490 waarschijnlijk niet meer dezelfde is. Haal die "akkoord ja" weg of datum ze opnieuw, bouw de Blendkit-hash opnieuw en zet de nieuwe in de kaart. Draai daarna de e2e op 6a62490 en laat een aparte keurder opnieuw akkoord geven. De nieuwe schaaltoetsen zijn nog nergens gedraaid.

**Kan**
1. Werk `architectuur.md` bij over de volgorde in `schaal.py`.
2. Toon na Convert to mm welke maat gekozen is, en een weg terug (zie deel C, 2).
3. Laat het Japans nakijken, vooral het verschil tussen "gespiegeld" en "in omgekeerde richting".
4. Zoek uit waarom de stap "Betaalde build" op main rood is, voordat 1.2.19 de schuld krijgt. De kaart zegt dat zelf ook al.

---
Automatische keurder, model `claude-sonnet-5-5`, 23751 tokens in, 5459 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
