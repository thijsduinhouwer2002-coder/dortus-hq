# Keuring demostraat Pro demo (sjabloon, script, testbeelden), vr 11 dec 2026, aparte keurder-agent
Wat ik keurde: `commercie/antwoorden/sjabloon-pro-demo.md`, `producten/blender-gewrichten/levering/pro_demo.py` en `pro_demo.sh` (nog niet gecommit), testuitslagen mixamo en vroid in de scratchpad van de maker (`demotest/`), Gumroad-pagina Pro (curl 200, 11 dec).
Akkoord: nee (3 moet-punten, alle drie klein; daarna nakeuring op alleen die punten)

## Deel A: doet het wat beloofd is?
Belofte: het aanbod in `commercie/plaatsrij/2026-12-11-pro-demo.md` (beelden van Pro op je eigen model, eerlijk wat werkte en wat niet, model alleen voor de demo) en de werkwijze onderaan het sjabloon (importeren, 30 cm, altijd Make watertight, Figure from rig, losse stukken tellen, 3 renders, joints.txt).

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Importeren: FBX, GLB/glTF, VRM (kopie als .glb, Bone Dir Temperance) en .blend zitten erin (`importeer`). Getest zijn alleen FBX (Mixamo) en VRM (AvatarSample_D). .blend, losse .glb en Meshy/Tripo zijn niet gedraaid. | feit | hoog | een run op een .blend en een Meshy-GLB met rig |
| A2 | Schalen: rig geschaald op de hoogte van alle meshes van de rig samen, daarna transform_apply. uitslag.json zegt hoogte_mm 300. De regel "model: ... hoogte" uit de log heb ik niet gezien (zie A8). Docstring zegt "gemeten op het grootste lichaam", de code meet alle meshes samen (de opmerking in de code klopt wel). | feit | midden | de volle log van een eerste run |
| A3 | Altijd Make watertight: `bpy.ops.click_joints.maak_gesloten()` wordt onvoorwaardelijk aangeroepen, ook als Check mesh "dicht" zegt. Mixamo-test: `check_zegt_dicht: true` en toch 7 gewrichten. Dat is precies de les van de MakeHuman-koper. | feit | hoog | |
| A4 | Figure from rig: gedraaid; fout of 0/1 delen geeft MISLUKT, en pro_demo.sh eindigt dan met exit 1. Goed. | feit | hoog | |
| A5 | Losse stukken: `eilanden` telt stukken van minstens 15% van de grootste maat per deel. Het losse onderbeen van 10 dec (67 mm in een romp van zo'n 150 mm) wordt zo gevonden. Kleine losse stukjes (zoals het mondpuntje van 10 dec) vallen onder de grens; daarvoor is stap 3 (kijken) nodig, en die staat in de werkwijze. | feit (code), vermoeden (onderbeen gevonden) | midden | het model van 10 dec opnieuw door het script halen |
| A6 | Drie renders en joints.txt: alle zes beelden en beide joints.txt bestaan en kloppen met uitslag.json (Mixamo 7 geplaatst, heupen overgeslagen met reden; VRoid 9 van 9, 0 los). | feit | hoog | |
| A7 | Buigrichting (03-joints, beide modellen met eigen ogen bekeken): ellebogen buigen naar voren, schenen naar achteren. Goed. Alleen onderarm en scheen buigen (45°); heup, schouder en nek staan recht. | feit | hoog | |
| A8 | De logs in de testmappen komen van een tweede run die alleen de beelden opnieuw maakte (`Read blend: ...figuur.blend`). Bij die tweede run overschrijft `tee` het demo.log van de echte run, dus het bewijs van de echte run (vlakken, duur, Make watertight) staat alleen nog in uitslag.json. | feit | hoog | |
| A9 | Model wissen: de werkwijze wist het model en figuur.blend uit de klantmap. Maar bij een .vrm maakt het script een kopie van het klantmodel in `tempfile.mkdtemp()` (%TEMP%) en ruimt die nooit op; de `trap` in pro_demo.sh ruimt alleen de Blender-instellingen op. Dan blijft het model van de klant op schijf staan en is "I'm deleting it now" niet waar. | feit | hoog | |
| A10 | Prijs in het sjabloon klopt: Gumroad-pagina Pro (curl 200) toont $19 en "Studio ($49)" op dezelfde pagina. | feit | hoog | |
| A11 | Duur in de werkwijze (134 s en 179 s) staat in uitslag.json (`seconden`), Blender 5.2.5. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen "prints", "clicks", "snaps", "ready to print" in de mailtekst; de invulregels verbieden het ook. "One thing to fix before printing" belooft niets over een print. | feit | hoog | regel 5 |
| B2 | Geen korting, geen v1.3; de regel staat ook in de invulregels. | feit | hoog | opdracht |
| B3 | Optionele zin regel 23: het voorbeeld "smaller than about 20 cm they get too thin" is niet getest (niets in de testuitslagen of de lessen meet 20 cm). Voorbeelden in een sjabloon worden overgenomen; dan beloven we meer dan getest is. | feit | hoog | niet meer beloven dan getest |
| B4 | Persoonsgegevens: geen namen of adressen in sjabloon of script; klantmap staat buiten de repo. `check.py` op de drie bestanden: OK. | feit | hoog | regel 2 |
| B5 | Elk getal moet uit joints.txt of uitslag.json komen (GEZIEN); dat staat er. | feit | hoog | regel 5 |
| B6 | Model wissen: zie A9 (tijdelijke VRM-kopie blijft staan). Stap 5 zegt ook niet wie wist (agent of hoofdchat). | feit | hoog | opdracht: model na het antwoord wissen |
| B7 | pro_demo.py 287 regels, onder de grens. | feit | hoog | |
| B8 | utm_source=pro-demo op de link, bron staat al in meters/bronnen.py volgens het aanbod. | feit | hoog | meten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | 03-joints snijdt bij beide modellen het hoofd af (Mixamo bij de kin, VRoid bij de ogen) en de voeten half. Iemand die zijn eigen personage stuurt, krijgt een beeld zonder gezicht. Bij VRoid lopen de benen van voor en achter door elkaar, daardoor is het buigen lastig te lezen. | hele figuur in beeld (schaal ruim 1,1 en midden op de figuur), of een close-up per gewricht | klein |
| C2 | 01 en 02 zijn duidelijk: kleuren per deel, exploded laat kogels en scharnieren goed zien. Wel vlak (Workbench), geen huidkleur of textuur. Voor een demo prima en eerlijk. | eventueel een vierde beeld van achteren of 3/4 | midden |
| C3 | Mixamo: de kom van de schouderkogel steekt als een cilinder buiten de bovenarm uit (01, 02, 03). VRoid: scharnierknokkels en een donkere kier onder de rok (01). Dat is wat Pro maakt, dus eerlijk, maar een klant vraagt ernaar. | de maker noemt het in het antwoord als hij het ziet (de regel "of je iets ziet op de beelden" dekt dit) | klein |
| C4 | BOOTH heeft het aanbod in het Japans (`2026-12-11-pro-demo-winkels.md`) en de werkwijze vangt "デモ", maar er is alleen een Engels sjabloon. | Japans sjabloon, apart gekeurd | midden |
| C5 | "a close-up of the joints bent": alleen ellebogen en knieën buigen in het beeld. | "a side view with the elbows and knees bent" | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld van een winkel, dus geen blinde test nodig; wel gelegd naast het eerdere, verzonden antwoord aan de Mixamo-koper (`dortus-uitgaven/klanten/everret/antwoord.md`).
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit? | 6 | tekst 8 (kort, eerlijk, zelfde toon als het verzonden antwoord); 01 en 02 7; 03 5 door afgesneden hoofd en rommelig zijbeeld |
| Zou ik het zelf kopen op basis hiervan? | 7 | op VRoid zeker overtuigend (9 van 9); 03 helpt niet |
| Zou Thijs er trots op zijn? | 7 | ja op de straat en de eerlijkheid; niet op een beeld zonder gezicht |

## Moet (blokkeert akkoord)
1. **A9/B6:** de tijdelijke kopie van een .vrm (`tempfile.mkdtemp()` in `importeer`) na het importeren wissen (of in de uitmap zetten en in stap 5 meewissen). Zonder dit blijft het klantmodel in %TEMP% staan en is "I'm deleting it now" niet waar.
2. **C1:** 03-joints zo kaderen dat het hele hoofd erop staat (liefst de hele figuur); daarna opnieuw renderen voor mixamo en vroid en zelf kijken.
3. **B3:** het voorbeeld in regel 23 ("smaller than about 20 cm they get too thin") vervangen door iets wat getest is, of de voorbeeldzin weghalen.

## Kan (mag later)
- A8: bij een run alleen voor de beelden het log niet overschrijven (bijvoorbeeld `demo-beelden.log`), zodat de log van de echte run blijft.
- B6: in stap 5 noemen wie wist (de hoofdchat, direct na versturen).
- C4: Japans sjabloon voor BOOTH-mails.
- C5: "close-up of the joints bent" vervangen door "side view with the elbows and knees bent".
- A1: één run op een .blend en een Meshy- of Tripo-GLB met rig voordat zo'n mail binnenkomt; tot dan in de werkwijze zetten dat die soorten nog niet getest zijn.
- Docstring pro_demo.py: "gemeten op het grootste lichaam" wordt "over alle meshes van de rig".

## Nakeuring, vr 11 dec 2026 09:40, zelfde keurder (alleen de drie moet-punten)
Akkoord: ja

| # | Moet-punt | Gezien | Oordeel |
|---|---|---|---|
| 1 | A9: tijdelijke .vrm-kopie | `importeer` wist de map nu in een `finally` (`shutil.rmtree`), ook als de import misgaat. Nieuwe VRoid-run 09:34 tot 09:37: KLAAR, 9 van 9, 201 s; volle log in demo.log (model 300,0 mm, Make watertight, Figure from rig 192 s). In %TEMP% staan nog twee `model.glb` van 09:23 en 09:26: van de testruns van vóór de fix, en het is het VRoid-voorbeeld, geen klantmodel. | opgelost |
| 2 | C1: 03-joints | Beide beelden zelf bekeken: hele figuur met hoofd en voeten in beeld. Ellebogen buigen naar voren en knieën naar achteren, bij Mixamo en VRoid. | opgelost |
| 3 | B3: voorbeeld 20 cm | De optionele zin is weg uit het sjabloon. | opgelost |

Kan-punten nagelopen: demo-beelden.log (Mixamo-map, demo.log van de echte run blijft), stap 5 "hoofdchat, direct na versturen", "side view with the elbows and knees bent", stap 2 noemt niet-geteste soorten en Japanse mails. Klopt.

Kan (nieuw): de twee oude testkopieën `model.glb` in %TEMP% (mappen tmp9wlknks4 en tmp_nfj90iq) laat de maker zelf weghalen.
