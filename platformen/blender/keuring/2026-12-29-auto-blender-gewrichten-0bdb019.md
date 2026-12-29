# Keuring blender-gewrichten (raakt-regel naast eigen bereik), 29-12-2026, automatische keurder
Wat ik keurde: commit 0bdb0190e (cf98861..0bdb019): architectuur.md, betaald/figuur.py, betaald/heel_bereik.py, e2e/toetsen_meer_figuren.py
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht in ontwerp.md gaat over het hele product. Ik toets daarom tegen de eigen bedoeling van de commit en tegen de belofte "zie hoe ver het buigt".

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het eigen bereik van het scharnier (`graden`, `cj_bereik_graden`) wordt niet meer verlaagd. Wat in deze stand eerder raakt komt apart als `raakt` in `cj_gewrichten`. Dat staat zo in de diff. | Feit | Hoog | n.v.t. |
| 2 | De panelregel "Touches another part at N°" verschijnt alleen als `raakt` gezet is, en staat onder het gewricht. Dat is eerlijker dan één getal dat twee dingen betekent. | Feit (code) | Hoog | Een schermafbeelding van het paneel met de extra regel |
| 3 | De test eist nu dat het eigen bereik 135 blijft en dat `raakt` bij een muur op 40 mm rond 36° ligt. Bij een muur op 90 mm is er geen `raakt` en geen regel. Dat dekt beide kanten. | Feit | Hoog | n.v.t. |
| 4 | `zet_raakt` wordt gezet voor elk scharnier waarvoor `meet` een uitslag geeft, ook als dat getal niet lager is dan het eigen bereik. Dan kan er "Touches ... at 135°" onder een knie van 135° staan. | Vermoeden | Midden | Een run waarin `meet` iets teruggeeft dat gelijk is aan of hoger is dan het eigen bereik |
| 5 | Wordt `bijwerken` later in een andere stand opnieuw gedraaid en raakt het niets meer, dan blijft een oude `raakt` staan. De test begint steeds met verse objecten en ziet dit dus niet. | Vermoeden | Midden | Een test die `bijwerken` twee keer draait met een verplaatste muur |
| 6 | Het diff toont geen groene run van `toetsen_meer_figuren.py`. Ik kan alleen lezen dat de test klopt, niet dat hij slaagt. | Vermoeden | Midden | Een groene e2e-run op 4.2, 5.2 en 5.3 voor deze commit |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De testwijziging past bij een bewuste ontwerpwijziging (eigen bereik blijft). De muur op 90 mm verwacht nu "geen raakt" in plaats van 135. De test is dus aangepast aan nieuw gedrag en niet versoepeld. | Feit | Hoog | Tests niet aangepast om te slagen: ok |
| 2 | architectuur.md is bijgewerkt voor `heel_bereik.py`. Of elders in dat bestand nog staat dat lijst, bogen of schuif zakken, kan ik niet zien (de tekst is afgekapt). | Vermoeden | Laag | architectuur.md bijgewerkt |
| 3 | `figuur.py` is langer dan 400 regels (de hunk staat bij regel 404 en verder) en wordt nog 3 regels langer. Dat was al zo. | Feit | Hoog | Bestanden onder ±400 regels (bestaande afwijking) |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging gezien. | Feit | Hoog | Geen persoonsgegevens |
| 5 | De bewering "AvatarSample_B knie op 45 graden" staat nog met GEZIEN in het commentaar. Het nieuwe "98 graden elleboog" in de docstring heeft geen GEZIEN of GOK en zegt alleen "CI 29 dec". | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | Er is geen spelerstekst van Hats of AI-beeld in deze wijziging. | Feit | Hoog | Hats en Steam: niet van toepassing |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De regel "Touches another part at 44°" noemt niet welk deel. De koper moet raden of het de jas, de rok of de romp is. De waarschuwing in het bericht zegt "In this pose", maar de panelregel niet. | Het deel noemen (`wie` is al bekend) en "in this pose" erbij zetten | Klein |
| 2 | Het lijstregel zegt "bends to 135" en eronder "touches ... at 45°". Dat lijkt tegenstrijdig, zeker als de koper de arm of het been niet kan bewegen. | Eén korte uitleg in de tooltip of de gids | Klein |
| 3 | De regel heeft een leeg icoon (`BLANK1`). Dat is bedoeld om uit te lijnen, maar de waarschuwing valt daardoor niet op. | Een waarschuwingsicoon of een andere kleur bij grote verschillen | Klein |

## Deel C: is het goed genoeg?
Ik kan dit niet beoordelen: ik zie alleen tekst en geen paneel. Ik geef daarom geen cijfers. Daan moet het paneel met de nieuwe regel bekijken op een echte figuur (bijvoorbeeld AvatarSample_B) en daarvoor cijfers geven. Er is hier geen hoofdbeeld, omslag of thumbnail, dus de blinde test is niet nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Deel A 4: bij `zet_raakt` alleen een `raakt` zetten als het lager is dan het eigen bereik, of dit in de test vastleggen.
- Deel A 5: oude `raakt` wissen als `bijwerken` opnieuw draait en niets meer raakt. Test erbij.
- Deel A 6: de groene e2e-run noemen of linken voor het uitbrengen.
- Deel B 2: architectuur.md nalopen op oude zinnen over zakkende lijst, bogen en schuif.
- Deel B 5: bij de 98° of een eigen meting GEZIEN of GOK zetten.
- Deel C 1 en 2: het deel noemen en "in this pose" op de panelregel.

---
Automatische keurder, model `claude-sonnet-5-5`, 24741 tokens in, 4832 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
