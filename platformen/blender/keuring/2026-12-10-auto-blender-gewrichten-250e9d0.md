# Keuring blender-gewrichten Click Joints gratis 0.1.8 (knop Load sample character), 10-12-2026 00:11 NL, automatische keurder
Wat ik keurde: commit 250e9d078 (824a467..250e9d0), tekst van de diff. De zip `click_joints-0.1.8.zip` is niet meegestuurd en geen testlog of beeld.
Akkoord: nee

## Deel A: doet het wat beloofd is?
De ontwerp.md noemt dit voorbeeldfiguur niet, dus ik toets tegen de belofte in de CHANGELOG van 0.1.8.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De knop "Load sample character" staat in stap 1 van het paneel, de operator is geregistreerd en `voorbeeld` zit in `MODULES`. | Feit | hoog | Staat in de diff van `paneel.py` en `__init__.py`. |
| 2 | De maten kloppen met de code: 136 mm breed (hand op x=62 plus straal 6, dubbel) en 117 mm hoog (hoofd z=104 plus 13). | Feit | hoog | Rekensom op `BOLLEN`. |
| 3 | Het figuur is gesloten, 100 tot 140 mm, op de cursor, en Place joint op elleboog en knie geeft twee gesloten delen. | Vermoeden | midden | De toets `toetsen_voorbeeld.py` eist dit, maar er is geen log. Bevestigen kan met een groene e2e-run in 4.2.23 en 5.x. |
| 4 | De architectuur zegt "Good fit", maar de toets eist alleen "geen rode passing". Een oranje (Tight) voorbeeld zou ook slagen. | Feit | hoog | Een toets op `cj_passing == "groen"` voor elleboog en knie, of een log met de passing per gewricht. |
| 5 | In de echte interface (Shift + rechtsklik op de huid, dan Place joint) is het vermoedelijk gelijk aan de toets. | Vermoeden | midden | De toets bootst de klik na met `ray_cast` en een vaste kijkrichting. Een Xvfb-run of schermafbeelding zou het bevestigen. |
| 6 | De zip 0.1.8 klopt met de nieuwe hashes in `toets_zips.py`. | Vermoeden | laag | De zip is niet meegestuurd. Alleen een groene run van `toets_zips.py` bevestigt dit. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets bijgekomen en geen bestaande toets is verzwakt. Alleen de hashlijst in `toets_zips.py` is bijgewerkt voor de gewijzigde en nieuwe bestanden. | Feit | hoog | Tests niet aangepast om te slagen: ok. |
| 2 | `voorbeeld.py` is 106 regels en `toetsen_voorbeeld.py` 113. De grootte van `paneel.py` en `test_achtergrond.py` is uit de diff niet te zien. | Feit en vermoeden | midden | Bestanden onder ±400 regels: waarschijnlijk ok. |
| 3 | `architectuur.md` heeft een nieuwe alinea over `voorbeeld.py`. De beschrijving van stap 1 in `paneel.py` noemt de nieuwe knop nog niet. | Feit | hoog | architectuur.md bijgewerkt: bijna ok. |
| 4 | Er is geen Pro-knop of Pro-link in de gratis build. De reden (voorwaarden 6.1 en 6.3) staat erbij. | Feit | hoog | Voorwaarden extensions.blender.org: ok. |
| 5 | Het figuur is zelf in code gebouwd en valt onder GPL-3.0-or-later. Er is geen extern model of AI-beeld. | Feit | hoog | Eigen werk en licentie: ok. |
| 6 | "±40.000 driehoeken" in `architectuur.md` heeft geen label GEZIEN, DERDEN of GOK. Het staat nergens in een log. | Feit | hoog | Cijfers met GEZIEN, DERDEN of GOK. |
| 7 | Ik zie geen persoonsgegevens of sleutels in de wijziging. | Feit | hoog | Geen persoonsgegevens: ok. |
| 8 | De CHANGELOG heeft 2 regels voor 0.1.8 (maximaal 5) en 0.1.7 heeft nu een datum. | Feit | hoog | Changelog-regel: ok. |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een nieuwe gebruiker ziet dit figuur als eerste, en niemand heeft het bekeken. Vermoeden: een glad poppetje uit bollen en cilinders, zonder gezicht en met een T-houding, voelt na 30 seconden goedkoop. | Een schermafbeelding laten beoordelen door Daan. Eventueel gezicht of handen toevoegen en een lichte pose. | midden |
| 2 | Na het laden moet de gebruiker zelf de cursor op een arm of been zetten. Alleen de melding onderaan zegt hoe. | Een korte hint in het paneel zelf, of de cursor automatisch op de elleboog zetten. | klein |
| 3 | De knop blijft altijd zichtbaar, ook als de gebruiker al een eigen mesh heeft, en elke klik voegt een extra figuur toe. | De knop kleiner of grijs maken als er al een Sample character is. | klein |
| 4 | Het figuur is 7 mm tussen de benen gebouwd zodat de knie werkt. Vermoeden: dat ziet er smal en onnatuurlijk uit. | Op een beeld controleren. | klein |

## Deel C: is het goed genoeg?
De blinde test geldt voor hoofdbeelden en is hier niet van toepassing. Dit is wel iets wat een klant als eerste ziet, dus de cijfers zijn verplicht. Ik kan geen beeld zien en heb geen concurrentvoorbeeld naast het figuur gelegd, dus ik geef geen cijfer. Een cijfer verzinnen zou oneerlijk zijn.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Geen beeld en geen vergelijking met een concurrent. Naast te leggen: het voorbeeld van Cleave of Cut Flex op Superhive. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zelfde reden. |
| Zou Thijs er trots op zijn? | geen cijfer | Zelfde reden. Daan keurt uiterlijk. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Geen cijfers voor deel C en geen beeld van het voorbeeldfiguur. Een screenshot uit de echte Blender (4.2 en 5.x, het figuur met de ring van de passing) moet naast het beste voorbeeld van een concurrent gelegd en beoordeeld worden, door Daan op uiterlijk. Elk cijfer moet 8 of hoger zijn.
2. Geen bewijs van een groene e2e-run met `toetsen_voorbeeld.py` en `toets_zips.py` op de zip `click_joints-0.1.8.zip`. Run-id en sha256 moeten bij de keuring worden gezet voor het uitbrengen.

**Kan**
1. Toets op een Good fit (groen) van elleboog en knie, in plaats van alleen "niet rood". De architectuur noemt nu "Good fit".
2. Een label (GEZIEN, DERDEN of GOK) bij "±40.000 driehoeken" in `architectuur.md`.
3. De paneelbeschrijving van stap 1 in `architectuur.md` bijwerken met de nieuwe knop.
4. Een hint na het laden over de cursor, en de knop grijs maken als het figuur er al is (Deel C punt 2 en 3).

---
Automatische keurder, model `claude-sonnet-5-5`, 30502 tokens in, 5700 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
