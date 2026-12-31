# Keuring blender-gewrichten Pro 1.2.34 en gratis 0.1.16 (zwaar geheugen), 29-12-2026, automatische keurder
Wat ik keurde: commit 191849045 (19108e7..1918490), alleen de diff als tekst
Akkoord: nee

## Deel A: doet het wat beloofd is?
Er is geen ontwerp voor 1.2.34. Ik toets tegen de commitbelofte en de changelog: geen vol geheugen meer op zware modellen.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `zwaar.geheugen()` leest op macOS `os.sysconf("SC_PHYS_PAGES")`. Die naam bestaat volgens mijn kennis niet in Python op macOS. Dan valt het geheugen stil terug op 8 GB, dus de grens is 4 GB. Een Mac met 32 of 64 GB kan zo een snede geweigerd krijgen die ruim zou passen. | Vermoeden | Midden | Een toets op een Mac, of `os.sysconf_names` bekijken. Zou `hw.memsize` (sysctl) gebruiken, dan is het weg. |
| 2 | De oorzaak (afgekeurde goede H, daarna Exact met Self Intersection) wordt weggenomen via de controle met de echte huid (`h_echte_huid`) en de grens `MAX_UNION_EXACT`. De logica in `snij_heel` (TeZwaar overslaan, alleen weigeren als er geen goed alternatief is) klopt bij lezen. | Feit (code gelezen) | Hoog | Dat het ook op de trein en robot werkt, staat alleen als GEZIEN in de tekst (piek 1,8 en 1,3 GB). Een groene run zie ik niet. |
| 3 | De toets bouwt een klein figuur na (romp met twee benen) en zet `MAX_UNION_EXACT` op 10 en het geheugen op 1 MB. Dat bewijst de takken, niet het echte zware geval. | Feit | Hoog | Een run met een echt zwaar model, of een duidelijke afspraak dat de handmatige proef op trein en robot genoeg is. |
| 4 | De schatting dekt alleen Booleans met de Exact-solver. Manifold en de voxel-remesh zelf worden niet bewaakt. De changelogzin "no longer runs Blender out of memory" belooft meer dan de bewaking dekt. | Feit | Midden | Een zwaar model met Manifold (4.5+) in de run. |
| 5 | Bij `TeZwaar` ruimt `ruim_op(hulp)` op en blijft het model heel. De toets eist dit ook (geen restjes, model niet verborgen), maar zonder run is dat onbevestigd. | Vermoeden | Midden | Een groene run van `toetsen_zwaar.py` in 4.2, 5.2 en 5.3. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is bijgewerkt met een alinea over `zwaar.py`. De cijfers zijn als GEZIEN gemarkeerd. | Feit | Hoog | architectuur.md bijgewerkt: voldaan |
| 2 | `toets_zips.py` zet de hashes van `een_lid.py`, `gewricht.py` en `zwaar.py` in dezelfde commit om, met de zin "Keuring keuring/1.2.34/". Die keuring bestaat in de diff nog niet. De hashlijst zegt dus alvast "gekeurd". | Feit | Hoog | Toets niet aanpassen om te slagen |
| 3 | `betaald/omhulsel.py` is gewijzigd, maar ik zie in de diff geen hashwijziging ervoor. Of die map elders gecontroleerd wordt, kan ik niet zien. | Vermoeden | Laag | Toets niet aanpassen om te slagen |
| 4 | `een_lid.py` (meer dan 380 regels) en `gewricht.py` (meer dan 570 regels) zijn al boven de 400. Deze commit maakt ze langer. `zwaar.py` is met 78 regels klein. | Feit | Midden | Bestanden onder ±400 regels |
| 5 | Ik zie geen persoonsgegevens, sleutels of wachtwoorden in de diff. | Feit | Hoog | Geen persoonsgegevens |
| 6 | Er is geen spelerstekst van Hats en geen AI-beeld of -geluid. | Feit | Hoog | Hats en Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De weigering is eerlijk en geeft een uitweg: grotere Voxel size, opnieuw Make watertight, of een plek verderop. Dat is beter dan een crash. | Noem erbij hoeveel geheugen de computer heeft, zodat de gebruiker de grens begrijpt. | Klein |
| 2 | Een Mac-gebruiker met veel geheugen kan zonder reden "te zwaar" krijgen (zie A1). Dat voelt als een kapot product. | Het echte geheugen lezen via sysctl. | Klein |
| 3 | De melding noemt "Voxel size" en "Make watertight". Voor wie het model niet eerst door Make watertight haalde, is de uitweg onduidelijk. | Een zin voor het geval het model al gesloten was. | Klein |

## Deel C: is het goed genoeg?
Dit is een foutmelding en een veiligheidsrem, geen beeld of spel. Ik kan uit tekst geen cijfers geven en doe dat dus niet. Het oordeel hierboven rust op de tekst van de code. De blinde test is niet van toepassing.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Niet te geven | Alleen tekst gezien, geen vergelijking mogelijk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Niet te geven | Geen winkelbeeld in deze wijziging. |
| Zou Thijs er trots op zijn? | Niet te geven | Een crash die een nette melding wordt is wel winst. Dit blijft een vermoeden tot er een run is. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Los het geheugen op macOS op (A1, C2): lees het totaal via `sysctl hw.memsize`, of laat de rem uit als het geheugen niet te vinden is. De vaste 8 GB is een gok die kopers met een grote Mac onterecht blokkeert. Zekerheid midden, het herstel is klein.

**Kan**
1. Maak de keuringszin in `toets_zips.py` waar: zet het hasch-akkoord pas bij de keuring, of schrijf "wacht op keuring" (B2).
2. Leg uit of `betaald/omhulsel.py` een eigen hashcontrole heeft (B3).
3. Voeg een groene run van `toetsen_zwaar.py` in 4.2, 5.2 en 5.3 toe aan de commit. Nu staat nergens dat die gedraaid heeft.
4. Verzwak de changelogzin of bewaak ook Manifold (A4).
5. Splits `gewricht.py` en `een_lid.py` ooit op (B4).

---
Automatische keurder, model `claude-sonnet-5-5`, 30627 tokens in, 7053 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
