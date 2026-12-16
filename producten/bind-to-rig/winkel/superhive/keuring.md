# Keuring Click Bind Superhive-galerij (2:1), 16 dec 2026 07:35, Daan
Wat ik keurde: `producten/bind-to-rig/winkel/superhive/g2-arm-omhoog.jpg`, `g3-meetbewijs.jpg`, `g4-handen.jpg`, `g5-grenzen.jpg` (werkboom, niet gecommit), met `render_2x1.py`, `opmaak_2x1.py`, `../maak.py`, `../meting/*`, `click_bind/__init__.py`. Bekeken op 2400x1200 en verkleind naar 480x240 (telefoon), naast het gekeurde hoofdbeeld `1-hoofdbeeld-2400x1200.jpg` en de oude 3, 4 en 5.
Akkoord: nee (alleen g3 blokkeert; g2, g4 en g5 zijn akkoord)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle vier 2400x1200 RGB, dus 2:1 en ruim boven 1200 px. Met het hoofdbeeld erbij zijn het 5 beelden: precies het minimum. | Feit (Pillow) | hoog | |
| A2 | Niets uitgerekt: `opmaak_2x1.py` schaalt alleen gelijkmatig (`plak`, één factor) en snijdt bij; figuren komen uit Blender-renders (`render_2x1.py`, `maak.py`, clipframes 15, 83, 195). Geen AI-beeld. | Feit (code) | hoog | |
| A3 | **g3 is dezelfde scène als het hoofdbeeld.** Rechts staat exact dezelfde render (`breed.png`, zelfde camera, zelfde twee figuren, zelfde oranje staafje en label "arm bone", zelfde koppen "Automatic Weights" / "Click Bind"). Alleen de tekstplaat links is anders. Op een telefoon zie je twee keer hetzelfde plaatje. De opdracht en `organisatie/codex/click-bind/uitbrengen.md` (Superhive) vragen aparte scènes. | Feit (beeld naast elkaar) | hoog dat het dezelfde scène is; midden dat Superhive er op afwijst | Superhive-afwijzing of reviewer; of g3 met een ander beeld rechts |
| A4 | g3 getallen kloppen met `meting/avatar-meting.json`: 25,152 of 25,152 (AW), 0 of 25,152 (CB), "111 of 121 bones used (+18 tip bones)" letterlijk uit de melding, Blender 5.3.0. Waarschuwing staat 3x in `binden-avatar-log.txt`. | Feit | hoog | |
| A5 | g3 citeert de foutzin ingekort ("...failed to find solution" met sluitend aanhalingsteken); de echte zin gaat door met "for one or more bones". Het oude 3-meetbewijs had de hele zin. Het hoofdbeeld kort hem ook in, dus geen nieuw probleem. | Feit | hoog | |
| A6 | g4: "Fine hands: on by default" klopt (`fine_hands` default True, knop zet True). 60 graden en duim recht klopt met `render_2x1.py` (-60 op elk vingerbot, 0 bij "thumb"). Reportregels "J_Bip_L_Hand refined / J_Bip_R_Hand refined" letterlijk uit de melding. | Feit | hoog | |
| A7 | g5: "0 and 0" klopt met `cesium-meting.json`; dij 60 en knie 85 graden uit `render_2x1.py`. De gat bij de knie en de geknikte schoen zijn echt zichtbaar en eerlijk benoemd. | Feit | hoog | |
| A8 | g5 "Clean mesh: both work": onderbouwd met 0 punten zonder gewicht en één arm omhoog (`arm_op 0.8`) bij beide. Dat is één pose; "work" is iets ruimer dan getest. Botst licht met g3 ("Every vertex weighted does not guarantee a good pose"). | Feit dat er één pose getest is; vermoeden dat het als te ruim leest | midden | |
| A9 | g2: drie echte clipframes, alleen de Click Bind-helft. Klopt met de clip. | Feit | hoog | |
| A10 | Het paneel-met-rapport-beeld uit `uitbrengen.md` ontbreekt (Blender kan het paneel niet in de achtergrond renderen, zie LEESMIJ). Met 5 beelden is het minimum gehaald, zonder reserve. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen prijs, geen "free" op g2 tot g5. | Feit | hoog | opdracht |
| B2 | Geen Blender-logo of Blender-branding als ontwerpelement. "Blender" staat alleen als bron in tekst (g2 voetnoot, g3 foutzin en versie). | Feit | hoog | Superhive-richtlijnen |
| B3 | Alle tekst Engels; geen beloften buiten wat getest is, behalve de lichte ruimte in A8. Grenzen (schoen, knie) staan er zelf op. | Feit | hoog | Eerlijk (regel 5) |
| B4 | Naamsvermelding CesiumMan (CC BY 4.0) en AvatarSample_D (CC0) staan in beeld. | Feit | hoog | licenties |
| B5 | Geen persoonsgegevens. Bestanden van de bouwer, `opmaak_2x1.py` 194 regels. | Feit | hoog | regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Op 480 breed: koppen van alle vier goed leesbaar. Klein en onleesbaar: voetnoot g2, de vier regels voorbehoud onderaan links in g3, de naamsvermelding in g5. Het voorbehoud in g3 is juist de eerlijke zin, die verdwijnt op een telefoon. | Voorbehoud in g3 groter (minstens 48 px op 2400) of korter; voetnoten mogen klein blijven. | klein |
| C2 | g2 is het sterkste nieuwe beeld: de drie stappen lezen in één oogopslag en vullen de clip aan voor wie hem niet afspeelt. | | |
| C3 | g4 is mooi en rustig, de hand groot. Het rechterblok heeft veel kleine regels; "A finer skin" is jargon voor wie niet rigt. | Eventueel "a finer weight grid around each hand". | klein |
| C4 | g5 is eerlijk en duidelijk met het rode kader; het gat bij de knie valt wel op en mag, want de kop noemt de knie. | | |
| C5 | Stijl past bij het hoofdbeeld (zelfde verloop, gloed, kleuren, lettertype). De oude 3/4/5 waren licht; deze zijn een duidelijke stap vooruit. | | |
| C6 | g3 en het hoofdbeeld samen: een koper die doorklikt ziet dezelfde twee meisjes nog een keer en denkt "heb ik al gezien". | Rechts in g3 iets nieuws: bijvoorbeeld het gewichtsbeeld (weight paint) van beide methoden, of beide figuren van opzij, of een uitsnede van de schouder. Getallen links kunnen blijven. | midden |

## Deel C: is het goed genoeg?
Galerijbeelden, geen eerste beeld: blinde test niet vereist (hoofdbeeld is al GESLAAGD). Vergeleken met het eigen gekeurde hoofdbeeld (8/8/8) en de oude 3/4/5.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Donkere stijl strak doorgevoerd, echte renders, g2 en g4 sterk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Door g3 voelt de galerij als vier beelden plus een herhaling; het voorbehoud is op een telefoon onleesbaar. Zonder g3-herhaling een 8. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, met grenzen in beeld, en elk getal klopt met de meting. |

Per beeld: g2 8/8/8 akkoord, g3 7/7/7 nee, g4 8/8/8 akkoord, g5 8/8/8 akkoord.

## Moet (blokkeert akkoord)
- **g3:** rechts niet dezelfde render als het hoofdbeeld. Kies een andere scène (andere hoek, weight paint, uitsnede) zodat het een eigen beeld is; getallen links mogen blijven. Daarna alleen g3 nakeuren.

## Kan (mag later)
- g3: voorbehoud ("Every vertex weighted does not guarantee a good pose") groter of korter, zodat het op 480 breed leesbaar is; foutzin graag heel ("...for one or more bones"), zoals in het oude 3-meetbewijs.
- g5: "Clean mesh: both work" iets preciezer, bijvoorbeeld "Clean mesh: both bind", zodat het niet botst met het voorbehoud in g3.
- g4: "A finer skin" vervangen door gewonere woorden.
- Een zesde beeld als reserve (bijvoorbeeld het paneel met rapport, als schermafbeelding met de hand gemaakt), zodat één afgekeurd beeld de inzending niet onder de 5 brengt.
- Hoofdbeeld (buiten deze keuring): "Free Blender add-on" staat nog op het featured image; `uitbrengen.md` vraagt dat vóór inzending te controleren.

## Nakeuring g3 (en kan-punten), 16 dec 2026, Daan
Wat ik keurde: nieuwe `g3-meetbewijs.jpg` (render_2x1.py `schouder`, opmaak_2x1.py `g3`), plus g4 en g5, op 2400x1200 en 480x240 naast het hoofdbeeld.
Akkoord: ja

- **Moet g3 opgelost (feit, hoog):** rechts staan nu twee aparte Eevee-renders van het bovenlijf, schuin van voren (hoek_z -25), van dichtbij. Andere camera, andere uitsnede en andere opbouw dan `breed.png` van het hoofdbeeld; naast elkaar lees je het als een nieuw beeld. Pose en staafje zijn dezelfde echte pose, dat mag. Alleen de randen links en rechts lopen in alfa uit; de figuren zelf zijn niet bewerkt of uitgerekt (gelijkmatige schaal 0.9).
- **Getallen g3 opnieuw nagelopen:** 25,152 of 25,152, 0 of 25,152, "111 of 121 bones used (+18 tip bones)", Blender 5.3.0, foutzin nu heel ("...for one or more bones") en alleen als hij in het log staat. Klopt met `meting/`.
- **Voorbehoud** staat nu vet en groot ("A weight on every vertex does not guarantee a good pose."), op 480 breed goed leesbaar. Verwerkt.
- **g5** "Clean mesh: both bind" en **g4** "Extra detail around each hand": verwerkt en eerlijk.
- Cijfers g3: 8 / 8 / 8. De hele galerij nu 8 / 8 / 8.

Kan (blokkeert niet):
- g3: het label "arm bone" raakt bijna het haar en het staafje; 20 tot 30 px naar links of omhoog geeft lucht.
- g3: de uitlopende armen in het midden lopen bijna in elkaar over; een smalle tussenruimte of dunne middenstreep zoals in het hoofdbeeld maakt de twee kolommen duidelijker.
- Blijven staan uit ronde 1: zesde beeld als reserve, en "Free Blender add-on" op het hoofdbeeld controleren vóór inzending.

## Na de nakeuring (bouwer, 16 dec, opdracht hoofdchat, zonder nieuwe keuring)
- g3: dunne middenstreep tussen de twee figuren; "arm bone" 16 px naar links en 30 px omhoog, los van haar en staafje. Zelf bekeken.
- Hoofdbeelden (`../1-hoofdbeeld-2400x1200.jpg`, `-1200x600`, `-1920x1080`, `-1200x1200`): "Free Blender add-on" werd "Blender add-on" (Click Bind wordt betaald, $14.99; geen prijs in beeld). Alleen dat woord: pixelverschil met de gekeurde versie zit alleen in die regel. Zelf bekeken op alle vier maten.
- Nog open: de clip `../2-clip-arm-omhoog.mp4` heeft ook nog "Free Blender add-on" in beeld (opmaak.py is al aangepast; de clip opnieuw zetten valt buiten deze opdracht). Ook `../LEESMIJ.md` noemt nog "Free Blender add-on".
