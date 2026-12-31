# Keuring blender-gewrichten (gratis Click Joints 0.1.15), 29-12-2026, automatische keurder
Wat ik keurde: commit 372553a95 (9f0942d..f9ea496), alleen de tekst van `CHANGELOG.md`. De zip `uitgave/click_joints-0.1.15.zip` is niet meegestuurd en dus niet gekeurd.
Akkoord: ja

Dit ja gaat alleen over de changelogtekst. Het zegt niets over de zip of over het uitbrengen op extensions.blender.org. Zonder de bewijzen uit de kan-lijst is de zip niet gekeurd.

## Deel A: doet het wat beloofd is?
Er is geen opdracht voor 0.1.15 in `ontwerp.md`. De laatste Akkoord-regels gaan over Pro 1.2.8 en oudere versies. Ik toets daarom de changelog aan zichzelf en aan de regels in de kop van `CHANGELOG.md`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De sectie 0.1.15 (29 Dec 2026) staat onder 0.1.16 (not released yet), dus nieuwste bovenaan. De datum klopt met vandaag. | Feit | hoog | n.v.t. |
| 2 | De sectie heeft 4 regels (max 5), geschreven vanuit de gebruiker. De lengte is geschat op ±850 tekens, onder de 1024 van extensions.blender.org. | Vermoeden | midden | Tekens tellen van het stuk dat `click-joints-uitgave.yml` pakt. |
| 3 | De claim dat Place joint de tweede snede niet meer weigert met Exploded view of Bend aan, is niet te toetsen. De code zit niet in deze wijziging. | Vermoeden | laag | Een groene e2e met twee gewrichten achter elkaar bij Exploded view aan, in 4.2.23, 5.2.3 en 5.3.0. |
| 4 | "First steps: two knees" met negen stappen en drie STL-bestanden en de "tips" zijn alleen beschreven. | Vermoeden | laag | Schermafbeelding van het paneel (ingeklapt en open) uit de echte Blender, en de e2e. |
| 5 | "Shape of the joints, fit and export are the same as in 0.1.14" is niet te controleren. Er staat al een 0.1.16-sectie met fixes voor de cut en Make watertight, dus de zip kan 0.1.16-code bevatten. | Vermoeden | midden | Diff van de add-on tussen de 0.1.14-zip en de 0.1.15-zip: alleen paneel en snede-fix. Manifest in de zip zegt `0.1.15`. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, sleutels of wachtwoorden in de tekstwijziging. | Feit | hoog | Geen persoonsgegevens |
| 2 | Er is geen testbestand in de wijziging, dus niets is aangepast om te slagen. Of de e2e groen is, zie ik niet. | Feit (tests) / Vermoeden (e2e groen) | midden | Tests niet aangepast om te slagen |
| 3 | `architectuur.md` zit niet in deze wijziging. Het nieuwe paneelstuk "First steps" staat in het zichtbare deel niet beschreven. Het afgekapte deel kan het wel hebben. | Vermoeden | laag | architectuur.md bijgewerkt |
| 4 | Of de zip geen betaalde modules bevat, is niet te zien. | Vermoeden | laag | Twee builds uit één bron, `toets_zips` |
| 5 | De changelog noemt geen cijfers zonder bron. "Nine steps" en "three STL files" zijn telbaar in het paneel. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Dit is alleen uit de tekst afgeleid, ik heb niets gezien of gespeeld.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het ingeklapte stappenplan met het voorbeeldfiguur is een goede start voor nieuwe gebruikers. | Het blok na de eerste geslaagde export vanzelf dichtklappen of weglaten. | klein |
| 2 | De fix zegt nog dat je het deel moet klikken en de cursor moet zetten. Exploded view staat standaard aan en is de oorzaak van de fout. | Place joint zelf laten omgaan met uit elkaar geschoven of gebogen delen, zonder instructie. | midden |
| 3 | De tips noemen "start cube hides it". Dat is een valkuil die de add-on zelf kan oplossen. | De startkubus automatisch verbergen bij Load sample character. | klein |

## Deel C: is het goed genoeg?
Er is geen beeld, geen schermafbeelding en geen blinde test aangeleverd. Ik geef daarom geen cijfers (vermoeden: ze zouden alleen een gok zijn). Daan of Iris moeten het nieuwe paneel zien voor het naar buiten gaat. Dit is geen beeld dat een klant als eerste ziet, dus de blinde test geldt hier niet.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet gegeven | Niets gezien, geen vergelijking met Cleave of Cut Flex gemaakt. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven | Een changelog zegt hier te weinig over. |
| Zou Thijs er trots op zijn? | niet gegeven | Geen beeld van het paneel. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen, uit de tekst is geen echt probleem te halen.

**Kan (vooraf aan uitbrengen):**
1. De bewijzen halen die ik niet had: sha256 van de zip, `toets_zips` groen, e2e groen in 4.2.23, 5.2.3 en 5.3.0, manifestversie `0.1.15`, en de diff tegen 0.1.14. Zonder die bewijzen is de zip niet gekeurd.
2. Schermafbeelding van het nieuwe paneel (ingeklapt en open) laten zien aan Daan of Iris.
3. `architectuur.md` controleren op het paneelstuk "First steps".
4. Tekens in de changelogsectie tellen (max 1024).
5. De punten uit deel C 2 en 3 meenemen voor 0.1.16.

---
Automatische keurder, model `claude-sonnet-5-5`, 19376 tokens in, 4858 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
