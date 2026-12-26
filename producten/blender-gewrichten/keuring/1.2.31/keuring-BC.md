# Keuring Click Joints Pro 1.2.31 (deel B en C), 2026-12-25, aparte keurder B
Wat ik keurde: click_joints_pro-1.2.31-kandidaat.zip (sha256 79f094a2...feaab48), commit fd2fc0a86, vergeleken met de verkochte 1.2.30 en origin/main.
Akkoord: nee

Eén moet-punt, klein om te herstellen. Verder is deze versie in alles wat ik zelf vergeleek gelijk aan of beter dan de verkochte. Er is niets geprint.

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel en bewijs |
|---|---|---|---|---|
| B1 | De twee gewijzigde bestaande toetsbestanden zijn eerlijk. `toetsen_rig.py` krijgt alleen controles erbij. `toetsen_knie_eind.py` draait één verwachting om (waarschuwing hoort er nu niet te zijn). Dat klopt: 1.2.30 haalde daar 20.774 mm3 uit het lijf weg, 1.2.31 haalt 0 weg. | feit | hoog | Tests niet aanpassen om te slagen. Zelf nagemeten met beide zips, Blender 5.3.1 |
| B2 | `e2e/toetsen_beeldje_schaal.py` ontbreekt in deze tak (weggehaald in ddb9c691d), terwijl de reparatie wel in de zip zit en `betaald/beeldje.py` regel 93 ernaar verwijst. Zelf uit 0c2b4a66d gehaald en gedraaid: 1.2.30 4 FOUT, 1.2.31 0 FOUT. De reparatie werkt dus, maar niets bewaakt hem. | feit | hoog | Tests (kan) |
| B3 | Nieuwe bestanden blijven onder 400 regels: benen_vast 217, los_stuk 204, toetsen_fouten 357, toetsen_benen_vast 164, toetsen_pro_in_beeld 90. Bestaande bestanden groeien over de grens of verder: gesloten 383 naar 578, figuur 377 naar 424, beeldje 393 naar 401, gewricht 478 naar 632, een_lid 437 naar 539, rig 1436 naar 1592. | feit | hoog | Ongeveer 400 regels (kan) |
| B4 | architectuur.md beschrijft de nieuwe bestanden en het gedrag. Regel 37 en 38 zijn fout: "In deze code zet nog niemand het aan" (`los_stuk.LATER`), maar `figuur.py` regel 296 zet het aan. Regel 90 en 91 noemen gratis `schaal.py` en `paneel.py` nog onveranderd. | feit | hoog | architectuur.md (kan) |
| B5 | Geen sleutels of vreemde bestanden in zip of diff. Enige mailadres: het bestaande zakelijke adres in het manifest. | feit | hoog | Openbare repo |
| B6 | Zip is gelijk aan de broncode plus de gewone drie manifestregels. Versie 1.2.31, GPL-3.0-or-later, alleen `files` als permission. Blender valideert hem. | feit | hoog | Licentie en manifest |
| B7 | Gratis deel noemt Pro nergens. toets_zips.py geeft precies 1 FOUT: de lijst GEKEURD, bij 8 bestanden (los_stuk, drie_mf, een_lid, exporteer, gesloten, gewricht, paneel, schaal). | feit | hoog | toets_zips.py |
| B8 | GEKEURD bijwerken mag na akkoord, met een regel over deze keuring erbij. Dat keurt de gratis uitgave 0.1.16 niet; die vraagt een eigen keuring. | oordeel | hoog | toets_zips.py |
| B9 | Workflow: tijdgrens 80 naar 95 minuten, PRO_VERSIE 1.2.31, één extra toets. Geen nieuwe rechten of geheimen. | feit | hoog | Onschuldig |
| B10 | De volledige ronde op GitHub is niet op de eindcommit gedraaid. Dat zegt de bouwer zelf ook. | feit (verslag) | hoog | Voor uitbrengen doen |

## Deel C: zou een koper het fijn vinden?
Zelf met de muis gedaan in Blender 5.3.1:
- **VRoid masc_vroid, 30 cm:** Check mesh, Make watertight, Figure from rig, Export. 9 van 9 gewrichten, ongeveer 3 minuten, 10 STL's, alle 10 dicht en uit één stuk volgens PrusaSlicer. Laden en schalen deed ik met een script.
- **fem_vroid, zonder venster:** 9 van 9, 10 dichte STL's, 161 s. In de map van de bouwer staat 454 s voor 1.2.30; de drukte op de machine kan toen anders zijn geweest.
- **Voorbeeldfiguur:** van opzij Knee geklikt, Good fit, 0 tot 135 graden, buigt naar achteren.
- **cryptovoxels, voeten tegen elkaar:** 4 gewrichten, en daar zit het moet-punt.

| # | Bevinding | Feit of vermoeden, zekerheid | Wat het beter maakt | Moeite |
|---|---|---|---|---|
| C1 | **MOET.** De nieuwe uitleg bij benen die aan elkaar zitten is niet leesbaar op het moment dat de koper hem krijgt. Zie hieronder. | feit, hoog | Korte melding, stappen op eigen regels in het paneel, en één keer | klein |
| C2 | "Armature is not a mesh: click your model" valt in het paneel af tot "click your..." | feit, hoog (kB3.jpg) | "Not a mesh: click your model" | klein |
| C3 | De tooltip van de lichaamsdelen zegt dat knie, elleboog en enkel om je kijkrichting buigen. Met Axis op 3D cursor klopt dat niet. | feit uit code, hoog | "With View direction, ..." | klein |
| C4 | Michelle: de heupen worden terecht geweigerd, maar de reden is "too close to another joint, keep 47 mm apart". Volgens het verslag is het echte probleem dat de snede beide benen pakt. | feit dat het er staat; dat het misleidt is vermoeden, midden | De echte reden noemen | midden |
| C5 | De meldingentabel in de handleiding kent de nieuwe meldingen niet (benen vast, delen door elkaar, vaste kogel). Een Engelse lijst met wat nieuw is in Pro 1.2.31 vond ik ook niet. | feit, hoog | Toevoegen bij uitgave | klein |
| C6 | Goed: "Knee, elbow, ankle: look from the side" past net. "2 parts run through each other" en de melding erbij zijn duidelijk en helemaal leesbaar. "open or broken edges" is beter dan de oude tekst. | feit, hoog | | |

### Bewijs bij C1
- **Knop Knee:** foutvenster met één regel die van het scherm loopt (1600 px breed). Je ziet tot "2: Select the rig and, in Pose M". De rest van stap 2 en heel stap 3 vallen weg. De teksten zijn 511 (MELD) en 445 (MELD_VOETEN) tekens. Beeld: /tmp/cf/shots/kE2.jpg.
- **Figure from rig:** de statusbalk toont "4 joints. 8 loose bits ... a skirt o...t the rig and, in Pose Mode, turn each thigh bone 10 to 15 degrees outward a". Dat de benen aan elkaar zitten staat er niet bij, en het paneel zegt alleen "4 joints". Beeld: kFc.png. Alleen in het Info-venster is alles te lezen (kF3.jpg).
- **Fout in de code:** de uitleg hoort er één keer te staan, daarna "the legs are joined here too". Hij staat er drie keer. MELD_VOETEN eindigt op een punt (`betaald/benen_vast.py` regel 24 en 25), `betaald/figuur.py` regel 185 haalt die punt weg, en dan herkent `betaald/rig.py` regel 1526 de tekst niet. Dezelfde herhaling staat in de uitslag van de bouwer voor AvatarSample_B, een VRoid. `toetsen_benen_vast.py` telt dit alleen voor broek en kuiten, niet voor het voetstuk.
- **Waarom het telt:** het advies werkt. Ik draaide de dijen 12 graden naar buiten en kreeg 8 gewrichten in plaats van 4. De winkeltekst zegt zelf dat vier van de geteste VRoid-figuren een broek of lange jas dragen. Zo'n koper krijgt nu minder gewrichten en ziet niet hoe hij dat oplost.
- **Eerlijk erbij:** de verkochte versie sneed volgens het verslag bij zulke figuren door beide benen. De weigering zelf is dus beter.

## Deel C: is het goed genoeg?
Er zijn geen nieuwe winkelbeelden, dus geen blinde test. Vergeleken met Cleave, alleen via het contactblad in de repo (commercie/plaatsrij/hoofdbeeld-pro/contactblad-cleave.jpg). De winkelpagina https://superhivemarket.com blokkeert ons en het paneel van Cleave heb ik niet gezien.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Paneel rustig, resultaat op VRoid netjes. De belangrijkste nieuwe uitleg loopt van het scherm. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Op twee VRoid-figuren 9 van 9 met dichte bestanden, in ongeveer 3 minuten. |
| Zou Thijs er trots op zijn? | 7 | Sterke reparaties, maar drie keer dezelfde lap tekst voelt onaf. Met C1 opgelost verwacht ik een 8. |

## Moet (blokkeert akkoord)
1. C1: maak de uitleg bij vaste benen leesbaar op het scherm en laat hem één keer zien. `betaald/benen_vast.py` regel 17 tot 25, `betaald/figuur.py` regel 185, `betaald/rig.py` regel 1526. Zet het geval voetstuk met Figure from rig in de toets.

## Kan (mag later)
B2 toets beeldje terugzetten, B3 bestanden splitsen, B4 architectuur.md, C2 paneelregel inkorten, C3 tooltip, C4 reden bij Michelle, C5 handleiding en lijst met nieuws.

## Niet gecontroleerd
- Volledige testronde op GitHub, en Blender 4.2, 4.5 en 5.2. Van 5.3.1 las ik verder alleen de logs van de bouwer (betaalde tests: 0 FOUT).
- Windows en macOS, en de echte importvensters.
- Een Mixamo-figuur zelf door de route; daarvoor las ik de uitslagen van de bouwer (Michelle 7 van 9).
- Het tweede gewricht met de muis bij Exploded view; ik zag alleen de log van `toetsen_pro_in_beeld.py` (0 FOUT, op 40,0 mm).
- De meldingen voor los stuk, vaste kogel en verdwenen deel las ik alleen in de code.
- De winkelpagina van Cleave, en alles wat met echt printen te maken heeft.
