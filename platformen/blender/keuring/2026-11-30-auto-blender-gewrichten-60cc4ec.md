# Keuring blender-gewrichten (Click Joints 0.1.3, tagline #585), 30-11-2026, automatische keurder
Wat ik keurde: commits f9372ed..60cc4ec (60cc4ec37, alleen tekst en script; de twee zips zijn niet meegestuurd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De nieuwe tagline "Articulated, poseable 3D print figures: ball joints, bend range" is 63 tekens (zelf geteld) en heeft geen eindpunt. | Feit (tellen); dat dit binnen de limiet van Blender valt is vermoeden | Hoog (aantal), midden (limiet) | De stap "Extensie-zip valideren" in e2e 46345598353 |
| 2 | De sha256-waarden `aabffabf...` (extensions-zip) en `c312fc75...` (direct-zip) staan overal gelijk: KAART, plakkaart (tabel en sleeplink), plak-superhive-free en het controlescript. Beide hebben 64 tekens. | Feit (uit de tekst) | Hoog | Niet nodig |
| 3 | Of de zips echt de nieuwe tagline bevatten en deze sha hebben, kan ik niet zien: de zips zitten niet in de tekst. | Vermoeden | Midden | `unzip -p` op `blender_manifest.toml` en `sha256sum` op beide zips |
| 4 | De claim "1e van 1 op articulated en poseable" volgt logisch uit "nu 0 treffers", als de API-meting klopt. Of dit zoekverkeer oplevert, is gok. | Vermoeden | Midden | De API-lijst opnieuw ophalen met `tagline-585.py`; na het plakken het zoekvak in Blender proberen |
| 5 | Controle 4b in het script klopt voor drie gevallen: 0.1.3 met "articulated" geeft GOED, 0.1.3 zonder geeft FOUT, een oudere versie geeft WACHT. | Feit (code gelezen, niet gedraaid) | Midden | Eén keer draaien tegen de live lijst |
| 6 | Of e2e 46345598353 groen is in 4.2.23, 5.2.3 en 5.3.0, wordt alleen gemeld. | Vermoeden | Midden | Die run opvragen via de API |
| 7 | In het zichtbare begin van `CHANGELOG.md` staat bovenaan 0.1.2 en geen kop 0.1.3, terwijl het plakkaart zegt dat de notes uit het changelog komen. | Vermoeden | Laag | Het volledige `CHANGELOG.md` en het manifest van de zip nalezen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test versoepeld: het controlescript kreeg een extra check en een nieuwe sha, geen drempel is verlaagd. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | Het nieuwe script is 25 regels; de andere bestanden zijn kleine wijzigingen. KAART.md groeit met lange regels. | Feit (script), vermoeden (KAART) | Hoog, laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet aangepast. Een tekstwijziging in het manifest raakt geen onderdeel, maar ik zie het bestand niet. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 5 | Het script markeert de volgorde op naam als GOK. KAART en plakkaart noemen "1e" zonder die toevoeging. Bij 1 van 1 maakt dat niet uit; bij "joint 2/2" en "3d print 2/9" wel. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De nakeuring door Daan (#604) staat nog open. Plakken is pas ma 30 nov na 1.2.9. | Feit | Hoog | Keuring vóór uitbrengen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De tagline leest als een rij zoekwoorden met een dubbele punt. Dat helpt bij zoeken, maar leest minder vlot dan de oude zin. | Een korte zin met dezelfde woorden, bijvoorbeeld "Ball joints for articulated, poseable 3D print figures", als de limiet het toelaat. Dan valt "bend range" weg, wat een bewuste keuze moet zijn. | Klein |
| 2 | "bend range" zegt een nieuwe koper weinig. Het echte voordeel is dat je in graden ziet hoe ver het buigt. | De uitleg in de beschrijving op extensions.blender.org laten staan, want de tagline heeft er geen ruimte voor. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Ik kan de taglines van concurrenten niet naast de onze leggen, want die staan niet in de tekst. Een cijfer zou verzonnen zijn. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Een tagline van 63 tekens is hooguit een kleine duw. Zonder zicht op de lijst in Blender kan ik dit niet cijferen. |
| Zou Thijs er trots op zijn? | geen cijfer | Smaakoordeel; dat laat ik aan Daan (#604). |

Het is een kleine tekstwijziging zonder beeld, dus de blinde test is niet van toepassing. De cijfers voor deze wijziging horen bij de nakeuring van Daan (#604), niet bij mij.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voor het plakken de zips uitpakken: staat de nieuwe tagline in `blender_manifest.toml` en kloppen beide sha256-waarden (deel A, 3)?
- Controleren of `CHANGELOG.md` een kop 0.1.3 heeft, of dat het plakkaart bewust de 0.1.2-notes hergebruikt (deel A, 7).
- "1e" bij de zoekwoorden met GOK markeren zolang de volgorde op naam niet is bevestigd (deel B, 5).
- Overwegen de tagline als vlottere zin te schrijven (deel C, 1).
- Het script een nette melding laten geven als de API-lijst leeg terugkomt (nu staat er dan "lijst noemt nog " zonder versie).

---
Automatische keurder, model `claude-sonnet-5-5`, 27503 tokens in, 8402 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
