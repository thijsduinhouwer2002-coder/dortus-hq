# Keuring conversie 4 "gratis tegen Pro" (mp4, gif, jpg), 10 dec 2026, aparte keurder (Claude)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-conversie-4.md` en `commercie/plaatsrij/beelden/2026-12-10-gratis-vs-pro/` (gratis-vs-pro.mp4 1920x760 12,07 s, gratis-vs-pro.gif 960x380, gratis-vs-pro.jpg). Stilstaande beelden uit de mp4 op 0, 2, 4, 6, 8, 10 en 11,5 s, uit de GIF op 4 s, en uit de bronfilms bend-loop.mp4 (1280x720, 16 s) en pro-rig-loop.mp4 (1920x1080, 12 s), beide met curl van dortus.com gehaald, met eigen ogen bekeken. dortus.com/click-joints/ en /click-joints/docs/ gelezen met curl.
Akkoord: **nee**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De film is wat het bestand belooft: links de gratis film (houten ledenpop, groene ring, Exploded view), rechts de Pro-film (robot, Figure from rig, graden per gewricht, aan het eind de lijst "9 joints · 2 rig · 2 mirror · 5 preset"). Maten, duur en loop kloppen. | feit | hoog | ffprobe en frames |
| A2 | Uitsnede rechts snijdt door de gradenlabels aan de linkerrand: op 4 en 6 s staat er "30°" en "30°" in plaats van "±30°", op 11,5 s "0°". In de bronfilm staan ze heel (x ±800). Ook de kop "Click Joints" van het paneel is bovenaan half weggesneden. Dit ziet een koper direct als slordig. | feit | hoog | f4.png, f6.png, f11.5.png naast pro6.png |
| A3 | "Every joint gets a type and a bend range" klopt met wat in beeld staat: alle 9 gewrichten in de lijst hebben soort en bereik (5 daarvan uit een preset, dat staat er eerlijk bij). Zelfde zin als in de Pro-film en op dortus.com. | feit | hoog | f11.5.png, curl click-joints |
| A4 | "The whole figure in one click" klopt alleen met een gerigd figuur in een gangbare rig. De site zegt dat ook ("reads common rigs (Mixamo, VRoid, Rigify, Auto-Rig Pro and more)"); de lat noemt dat MMD, CloudRig, gewone namen (Knee/Elbow) en de MPFB-standaardrig (1 van 9) niet of nauwelijks werken. In het beeld staat alleen "Figure from rig", in de begeleidende zinnen (Gumroad free, docs) staat geen rig-voorwaarde. Voor wie een model zonder rig heeft (veel Meshy/Tripo-modellen) belooft de zin meer dan Pro doet. | feit | hoog | `organisatie/lat/click-joints-pro.md` regel over rig lezen; plakzinnen punt 1 en 4 |
| A5 | De "one click" zelf is niet te zien: rechts verschijnen de gewrichten zonder dat je een knop ziet indrukken (0 s oranje botten, 2 s zwarte botten, 4 s gewrichten). De kop belooft een klik die de film niet toont. | feit | midden | f0, f2, f4 |
| A6 | "Free: one joint at a time" klopt met de gratis versie (docs: ball of pin joint per keer plaatsen, bereik zien). Niets in beeld dat de gratis versie niet kan. | feit | hoog | curl docs "What you get, free" |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI-beeld: beide bronfilms zijn opnames en renders uit Blender; de robot is eigen werk (studio-3, `figuur_robot.py`), de ledenpop eigen render. "Recorded in Blender" klopt. | feit | hoog | regel 5 |
| B2 | Niet op extensions.blender.org: staat er expliciet (punt 5). Goed. | feit | hoog | regel 6.1/6.3 masterplan |
| B3 | Punt 2 (itch.io gratis) en punt 3 (Gumroad en Superhive Pro) hebben geen eigen `utm_source`. Op itch staat de GIF boven een Pro-link; die link moet een eigen bron krijgen (bijv. `itch-free-gif`), anders is deze proef op itch niet te meten. | feit | hoog | CLAUDE.md "elke link naar buiten krijgt een eigen utm_source" |
| B4 | Prijs "$19" in de docs-zin klopt met Pro Personal. Geen persoonsgegevens, geen cijfers zonder bron. | feit | hoog | regel 2 en 5 |
| B5 | Geen hoofdbeeld, dus geen blinde test nodig; staat er goed bij ("niet als omslag", "niet als hoofdbeeld"). | feit | hoog | keuren, deel C |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Op een telefoon (GIF op ±390 px breed, factor 0,4) zijn de koppen net leesbaar (±8 px), maar de onderregels (±5 px), de gradenlabels (±5 px) en het paneel (±2 px) niet. Juist het bewijs van Pro (graden, de lijst met 9 gewrichten) valt weg. | Grotere onderregels; rechts strakker snijden zodat de robot groter wordt; of een staande/vierkante versie (gratis boven, Pro onder) voor telefoon en itch. | midden |
| C2 | Bijna de helft van het Pro-vak is het Blender-zijpaneel, 10 van de 12 s vrijwel leeg grijs met onleesbare knoppen. De robot vult maar ±1/4 van het vak. | Snijd op de robot plus labels; laat de lijst pas aan het eind zien, of als losse vergrote inzet. | klein tot midden |
| C3 | Links een warme, mooie render, rechts een grijs Blender-scherm met een kleine robot: Pro ziet er minder aantrekkelijk uit dan gratis. Voor een upsell werkt dat tegen je. | Rechts dichter op het figuur, of het eind van de Pro-film met de gebogen knie groot in beeld. | midden |
| C4 | Breedte 2,5:1 wordt in een galerij (Gumroad, itch) een dunne strook. | Een 16:9- of 4:5-versie naast de brede. | midden |
| C5 | Er is geen moment "klik": de belofte "one click" mist een zichtbare knop of cursor. | Een korte markering "1 click" of de knop Figure from rig even oplichten op het moment dat de gewrichten verschijnen (alleen als dat zo in de opname zit; niets nabootsen). | klein |

## Deel C: is het goed genoeg?
Vergeleken met de galerij van Cleave (https://superhivemarket.com/products/cleave: grote, strakke beelden met één boodschap per beeld, figuur vult het kader) en Split 3D Print (https://superhivemarket.com/products/split-3dprint).
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Idee is sterk en eerlijk, koppen zijn helder. Maar afgesneden labels, half lege grijze helft rechts en een kleine robot; bij Cleave vult het figuur het beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Op desktop snap je het verschil; op telefoon zie je alleen twee koppen en twee kleine beelden. |
| Zou Thijs er trots op zijn? | 6 | De afgesneden "30°" valt meteen op. |
Cijfers onder 8: **Akkoord nee**.

## Moet (blokkeert akkoord)
1. **Uitsnede rechts repareren** (A2): geen gradenlabel afgesneden (linkerrand naar bron-x ±780 of smaller schalen) en de paneelkop niet half weg.
2. **Leesbaar op telefoon en Pro groter in beeld** (C1, C2): het lege zijpaneel grotendeels weg of klein, robot en graden groter, onderregels groter; toets op een frame verkleind naar 390 px breed dat koppen, onderregels en gradenlabels te lezen zijn.
3. **Rig-voorwaarde in de begeleidende zinnen** (A4): punt 1 en punt 4 noemen dat het om een gerigd figuur gaat, bijv. "Pro does the whole rigged figure in one click (Mixamo, VRoid, Rigify and more)". Beloof niet meer dan getest is.
4. **Eigen utm_source voor itch** (B3), bijv. `utm_source=itch-free-gif&utm_medium=conversie` op de Pro-link onder de GIF.

## Kan (mag later)
- Een staande of vierkante versie voor telefoon, itch en socials (C4).
- Het klikmoment zichtbaar maken als het in de opname zit (A5, C5).
- Rechts eindigen op de groot in beeld gebogen knie met "Left knee: bends 0° to 120°", zodat Pro er net zo mooi uitziet als gratis (C3).

## Nakeuring (10 dec 2026, ±19:05 NL, zelfde keurder)
Wat ik keurde: de nieuwe bestanden in `beelden/2026-12-10-gratis-vs-pro/` (liggend 1920x1080 en GIF 960x540, staand 1080x1920 en GIF 540x960, beide 12,07 s) en de bijgewerkte `2026-12-10-conversie-4.md`. Frames op 1, 4, 6, 10 en 11,5 s uit beide mp4's, en een GIF-frame van beide versies verkleind naar 390 px breed, met eigen ogen bekeken.
Akkoord: **ja**

| Moet | Oordeel | Bewijs |
|---|---|---|
| 1. Uitsnede rechts | Opgelost. Geen afgesneden gradenlabel meer en geen paneelkop. Alleen bij de inzoom aan het eind staat "±20" half achter een kegel; zo zit het in de bronfilm, dat is geen snijfout. | b4.png, b11.5.png, s11.5.png |
| 2. Telefoon, Pro groter | Opgelost. Staand op 390 px: koppen, onderregels en graden zijn goed te lezen en de robot vult het vak. Liggend op 390 px: koppen en onderregels leesbaar, graden klein maar zichtbaar. Het lege zijpaneel is weg. | sg390.png, g390.png |
| 3. Rig-voorwaarde | Opgelost. In beeld staat "One click on your rigged character". In de plakzinnen van punt 1 en 4 staat "your whole rigged figure in one click (Mixamo, VRoid, Rigify and more)". De kop zegt nu "Pro: the whole figure", zonder belofte over elke rig. | conversie-4.md regel 16, 21 en 24 |
| 4. utm itch | Opgelost: `utm_source=itch-free-gif&utm_medium=conversie`. De link geeft HTTP 200 (curl). Socials krijgen ook een eigen bron (`social-gif`). | conversie-4.md regel 22 en 25 |

Deel C opnieuw (naast de galerij van Cleave): ziet er top uit **8** (twee schone vakken, figuur groot, één boodschap per vak); zou ik het bekijken of kopen **8** (het verschil is in 3 seconden duidelijk, ook staand op een telefoon); zou Thijs er trots op zijn **8**.

Kan (mag later):
- Liggend: links van het Pro-vak loopt een smalle donkere streep (rest van de rand van de werkbalk, x ±1032 tot 1040). Een paar px verder naar rechts snijden.
- "Recorded in Blender" staat rechtsonder half over de rand van het Pro-vak; iets hoger of erbuiten zetten.
- Liggend staat het gratis vak met veel lege ruimte boven en onder (16:9-film in een hoog vak). Dat mag, maar de film iets groter zetten maakt de linkerkant sterker.
