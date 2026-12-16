# Keuring Make watertight met schil (SCHIL_VOXELS, schil_erbij), 16 dec 2026, keurder-watertight (Claude)
Wat ik keurde: `click_joints/gesloten.py` (werkboom op 3fd1c7a36, niet gecommit: SCHIL_VOXELS = 2.0, `schil_erbij`, gebruikt in `dichte_kopie`), beelden en metingen in `proef/2026-12-16-watertight/`, probleembeeld `organisatie/codex/droombeelden/stl-controle.png`.
Akkoord: nee (de aanpak en het beeld zijn goed; vier kleine moet-punten, zie onder)

Zelf bekeken met Read: watertight-voor-na.jpg, kit-stl-voor-na.jpg (plus uitsnede kraag en schouder op 2x), kit-exploded-voor-na.jpg, stl-controle.png. Alle json's gelezen. Zelf niets in Blender gedraaid.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Pony: in de release zie je in de STL door de pony heen (de spleten uit stl-controle.png). Na: de pony is een dichte rij lokken, nergens achtergrond tussen de lokken, voor en schuin. | Feit (beeld) | hoog | |
| A2 | Achterhaar: release heeft een rafelige zaagrand met losse punten aan de onderkant van de bob. Na: een gesloten, rechte onderrand. | Feit (beeld) | hoog | |
| A3 | Zijlok rechts in beeld (links van het figuur): blijft dradig en getrapt, met losse dunne slierten langs de wang, voor en na ongeveer gelijk. Geen gat, wel een rommelige rand. | Feit (beeld) | hoog | |
| A4 | Kraag: de twee ronde gaten boven de strik zijn weg in de remesh (watertight-voor-na) en in de STL (kit-stl-voor-na). In de STL-uitsnede zit nog één piepklein donker puntje rechts boven de knoop (ongeveer 1 voxel). | Feit (beeld); of het puntje een gat of een kuiltje is: vermoeden | hoog / laag | De open randen van Body_torso.stl in een slicer of in Blender met Select Non Manifold op die plek bekijken |
| A5 | Strik: de rafelige uitsparing onder de strik is weg, de onderkant is een dichte, ronde rand. | Feit (beeld) | hoog | |
| A6 | Gezicht: niet slechter. Neus, mond, kin gelijk. Oogleden en wimperrand iets voller (de schil geeft de wimperkaart dikte), maar niet ruwer dan voor. Haarlok over het linkeroog gelijk. | Feit (beeld) | hoog voor "niet slechter" | |
| A7 | Remesh zelf: voor en na 0 foute randen, gesloten, maat 259 x 54 x 304 mm gelijk (verschil 0,5 mm in hoogte), tijd 3,1 s naar 3,6 s, voxel 0,506 mm. De figuur wordt dus niet dikker. | Feit (remesh-voor/na.json) | hoog | |
| A8 | Kit-STL's minder dicht dan de release. Foute randen per STL, release -> na: hoofd 9 -> 34 (open 6 -> 22), romp 18 -> 34 (open 12 -> 22), rechterdij 0 -> 3 (was dicht, nu open), rechterbovenarm 30 -> 9, linkerbovenarm 15 -> 15. Totaal 72 -> 95 foute randen, 4 -> 5 STL's niet dicht. Een "watertight"-fix waarvan de print-STL's meer open randen hebben dan voorheen is een achteruitgang die een koper in de slicer kan zien. | Feit (manifold-release.json, manifold-na.json) | hoog | |
| A9 | kit-uitslag-na.json zegt `"open": []`, maar 5 van de 10 STL's zijn volgens manifold-na.json niet dicht. De eigen controle van de add-on en de STL-meting spreken elkaar tegen (gold ook al voor de release). | Feit dat ze verschillen; oorzaak (export, samenvoegen van punten bij STL) vermoeden | hoog / laag | Dezelfde meting op de mesh in Blender vóór export en op de STL na import |
| A10 | Schouder: de snede ligt anders. Release: romp zonder mouw, kogel steekt uit, bovenarm met de hele mouw (7.672 en 8.593 mm3). Na: de romp houdt de mouwkop, de kogel zit in een verzonken ring, bovenarm korter (5.120 en 5.340 mm3, ongeveer 35% minder). Ziet er netjes uit en verbergt de kogel beter; wel een rafelige verticale mouwrand op de romp in vooraanzicht. Niet slechter, wel anders. | Feit (beeld, json); oordeel "netjes" is mijn smaak | hoog / midden | Pose-proef van de schouder: haalt hij nog ±20 zonder botsing met de mouwkop |
| A11 | Nek ±15 in plaats van ±20. Minder beweging is voor een koper slechter. Waarschijnlijk raakt het nu dichte achterhaar (dat tot op de nek doorloopt, A2) eerder de romp. | Feit (kit-uitslag-na.json); oorzaak vermoeden | hoog / midden | Bouwer: kit met SCHIL_VOXELS = 0 maar verder gelijk draaien en de nekgraad vergelijken |
| A12 | Alle 9 gewrichten zijn er, 10 delen, 26 fit-tests, 0 fouten, 236 s. Linkerheup en rechterheup 0 tot 60, knieën en ellebogen 0 tot 135. | Feit (kit-uitslag-na.json) | hoog | |
| A13 | Geen e2e-uitslag meegeleverd (toetsen_vroid_haar, toetsen_gat, toets_zips). | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Het hele bestand staat nu met CRLF (HEAD was LF). Daardoor is `git diff` 336 regels eruit, 381 erin; de echte wijziging is 45 regels (zichtbaar met `--ignore-cr-at-eol`). Ook de sha256 voor toets_zips verandert erdoor. | Feit (`file`, sha256) | hoog | Leesbare diff, les "CRLF naar LF" uit eerdere keuringen |
| B2 | `gesloten.py` zit in de gratis zip en staat in toets_zips.py `GEKEURD` met sha256 dac2e31a. De nieuwe stand (ook na LF) is 57a86d11, dus toets_zips gaat rood tot de hash en de regel erboven zijn bijgewerkt. | Feit (sha256 zelf gerekend) | hoog | Gratis zip gelijk aan de gekeurde stand |
| B3 | architectuur.md zegt nog: "Het gratis gesloten.py en een_lid.py blijven gelijk aan de gekeurde stand; de VRoid-aanpak van #900 zit in Pro". Deze fix verandert het gratis gedrag (elke open mesh krijgt een schil, ook in de gratis Make watertight). Mag, en is voor gratis gebruikers waarschijnlijk beter, maar architectuur.md moet het zeggen. | Feit | hoog | architectuur.md bijgewerkt |
| B4 | Bestand 381 regels, onder 400. Commentaar met GEZIEN, datum en proef, geen persoonsgegevens. | Feit | hoog | |
| B5 | Geen tests aangepast. | Feit (alleen gesloten.py gewijzigd in deze diff) | hoog | |

## Code-aanpak (vraag 4)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| K1 | Verstandig: dichte meshes blijven ongewijzigd, alleen open meshes krijgen een schil, naar binnen (offset -1), dikte in voxels zodat hij meeschaalt met `veilige_voxel` en de Mixamo-schaal (#1182). Solidify-modifier met gewone dikte in plaats van bmesh.ops.solidify, met reden (pieken op VRoid). Het origineel gaat erbij naast de gedichte mesh, dus de vorm van het gat-dichten blijft. | Feit (code) | hoog |
| K2 | 2 voxels heeft weinig marge: 1 voxel liet volgens het commentaar nog twee kraaggaten. Bij een ander VRoid-model of een dunner kledingstuk kan 2 net te weinig zijn. Prima als begin, maar alleen getest op AvatarSample_D. | Vermoeden | midden |
| K3 | "Naar binnen" hangt af van de normalen. Een dichte mesh met omgekeerde normalen telt als open (`is_gesloten` eist volume > 0) en krijgt dan een schil naar buiten: 1 mm dikker. Zelfde bij een deel met negatieve schaal in de tak met meer delen (`m.transform` met negatieve determinant keert de winding). | Vermoeden (code gelezen, niet gedraaid) | midden |
| K4 | In Pro dikt `dun.py` vrij hangende vellen (rok) al 0,75 mm, en nu komt daar 2 voxels schil bij (uit het origineel). dun.py zegt zelf dat 1,2 mm de heupen liet wegvallen (7 van 9). Op D gaat het goed (9 van 9, heupen 0 tot 60), dus hier geen probleem gezien. | Feit dat beide gebeuren; risico op andere modellen vermoeden | hoog / laag |
| K5 | `schil_erbij` laat het tijdelijke object staan als Solidify faalt (geen try/finally), en gebruikt `context.scene`; Make watertight vanuit de paneeltoets heeft volgens `figuur_delen` soms een nep-context. | Vermoeden | laag |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Een koper die de gratis kit opent ziet nu een heel kapsel en een hele strik in plaats van gaten: dit was het eerste dat opviel in stl-controle.png. Grote winst. | | |
| C2 | Het haar is nog duidelijk getrapt (voxelstreepjes) en de zijlok rafelt. Op 30 cm geprint valt het trapje grotendeels weg, de slierten niet. | Na de remesh een lichte Smooth alleen op haar, of losse slierten onder 1 mm weghalen | midden |
| C3 | Nek ±15 voelt stijver bij poseren dan ±20. | Uitzoeken of het haar de oorzaak is (A11) | klein tot midden |

## Deel C: is het goed genoeg?
Vergeleken met de release (zelfde kit) en met stl-controle.png, niet met een concurrent-kit: het gaat hier om een fix, niet om een hoofdbeeld. Geen blinde test nodig (geen eerste beeld voor een klant).
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Haar, pony, kraag en strik dicht en rustig; trapjes en de rafelige zijlok houden het onder een gladde sculpt-kit. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | De gaten waren een reden om de kit weg te klikken; die reden is weg. |
| Zou Thijs er trots op zijn? | 8 | Ja op het beeld; niet op een STL die in de slicer meer open randen meldt dan de vorige (A8). |

## Moet (blokkeert akkoord)
1. **A8/A9**: de kit-STL's hebben meer open randen dan de release (hoofd 22, romp 22, rechterdij nu ook open). Laat zien waar ze zitten en maak ze dicht, of toon dat hoofd, romp en rechterdij na STL-import 0 open randen hebben (dan zit het in de meting). Zolang een "watertight"-fix de print-STL minder dicht maakt, niet uitbrengen.
2. **A13/B2**: e2e draaien: toetsen_vroid_haar (9 van 9), toetsen_gat, toets_zips met nieuwe sha256 voor gesloten.py en een regel "Opnieuw 16 dec" erboven. Uitslag in de commit.
3. **B1**: gesloten.py terug naar LF, zodat de diff 45 regels is en de hash klopt met wat er in git komt.
4. **B3**: architectuur.md bij `gesloten.py`: de schil (SCHIL_VOXELS, schil_erbij) staat nu in het gratis deel, en de zin "blijft gelijk aan de gekeurde stand" aanpassen.

## Kan (mag later)
- A11/C3: nek ±15 tegen ±20 verklaren (proef met SCHIL_VOXELS = 0) en zo mogelijk terug naar ±20.
- K3: schil alleen naar binnen als het volume van het origineel positief is, anders offset +1 (of normalen eerst goed zetten).
- K2: een tweede VRoid-model (ander kapsel, rok) door Make watertight halen voor de marge van 2 voxels.
- C2: slierten en trapjes in het haar.
- A4: het ene puntje rechts boven de knoop nakijken.
- K5: try/finally rond het tijdelijke object.

## Aanvulling 16 dec 21:10, na bericht van de bouwer (zelfde keurder)
Opnieuw bekeken: gesloten.py (nu LF, diff 47 regels erbij, alleen de docstring van `schil_erbij` anders dan wat ik keurde; sha256 na LF 452a1f24), watertight-voor-na.jpg (opnieuw gemaakt 21:04, met Read bekeken: zelfde beeld als eerst, haar, pony, kraag en strik dicht), remesh-na.json (381.658 vlakken, 0 foute randen), manifold-na.json (ongewijzigd) en architectuur.md.

| Moet | Stand | Feit of vermoeden |
|---|---|---|
| 1 (A8/A9, open randen kit-STL's) | **Open.** manifold-na.json zegt nog steeds hoofd 22, romp 22, rechterdij 2 open randen (release 6, 12, 0). Daar is niets nieuws over. | Feit |
| 2 (e2e) | Deels. De bouwer meldt toetsen_gat en toetsen_schaal 0 fouten (5.3.0 gratis en Pro, 4.2.23 gratis), toetsen_delen en toetsen_dun 0 FOUT. Ik heb die logs niet gezien. toetsen_vroid_haar (de toets voor precies dit model) is niet genoemd. toets_zips volgt na akkoord: die volgorde is goed. | Melding van de bouwer, niet door mij gezien |
| 3 (CRLF) | **Klaar.** Bestand is weer LF. | Feit |
| 4 (architectuur.md) | Bijna. De schil staat erin, maar direct daarna staat nog "Het gratis `gesloten.py` en `een_lid.py` blijven gelijk aan de gekeurde stand (toets_zips.py)"; dat spreekt de nieuwe zin tegen. Maak er bijvoorbeeld van: "gelijk aan de gekeurde stand van 16 dec". | Feit |

Akkoord blijft: **nee**, tot moet 1 is opgelost of verklaard, toetsen_vroid_haar groen is (9 van 9) en de zin in architectuur.md klopt. Cijfers blijven 8, 8, 8.
