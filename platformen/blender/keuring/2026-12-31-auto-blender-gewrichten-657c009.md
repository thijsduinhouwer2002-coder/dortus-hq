# Keuring blender-gewrichten gratis 0.1.16 klaarzetten, 31-12-2026, automatische keurder
Wat ik keurde: commit 7274ea21a (reeks f9b3594..657c009), alleen de tekst van de diff. De twee zips zijn niet meegestuurd.
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: de commit zegt "gratis 0.1.16 klaargezet (niet live): main plus de hulp uit 0.1.15". Daan heeft geen akkoord voor 0.1.16 gegeven; het laatste in `ontwerp.md` is Pro 1.2.8.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bouw_0116.py` voegt `paneel.py` van main en van 0.1.15 samen via `git merge-file` met 0.1.14 als voorouder, en stopt bij een conflict. De opzet klopt met wat architectuur.md zegt. | Feit (uit de code) | hoog | Niets nodig. |
| 2 | De zips zelf zijn niet gezien, dus onbekend of de hulp erin zit en of de Pro-modules ontbreken. `bouw_0116.py` neemt alleen `.py` uit `click_joints/`, geen submappen. Dat wijst erop dat `betaald/` er niet in komt. | Vermoeden | midden | `e2e/toets_zips.py` groen op de 0.1.16-zips, plus een lijst van de zipinhoud. |
| 3 | `toets_hulp_gratis.py` klikt de hulp open, laadt het voorbeeld, plaatst twee knieën (de tweede bij Exploded view aan) en eist drie STL's en 0 FOUT. Dat dekt de belofte van de 0.1.15-changelog. Er staat geen runnummer bij. | Vermoeden | midden | Een groene run in 4.2 en 5.x met het logregel `[hulp] KLAAR 0 FOUT`. |
| 4 | De changelogregel over zware modellen is aangepast en klopt met `zwaar.py` in architectuur.md ("stopt met een melding, model blijft heel"). De claim over het Ubuntu-pakket van Blender 5.0 is eruit gehaald. Die was niet te toetsen. | Feit | hoog | Niets nodig. |
| 5 | Het manifest zet de website op `https://dortus.com/click-joints/free/`. Architectuur.md noemt de bewuste keuze voor de kale url (keuring A6). In de diff wordt die `/free/`-pagina nergens gemaakt of gecontroleerd. | Vermoeden | midden | `curl` op die url met status 200 en zonder Pro-blok, vóór indienen. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen bestaande test aangepast; alleen nieuwe bestanden en een changelogregel. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Alle gewijzigde bestanden zijn onder ±400 regels (grootste is `wissel_0116.py` met 100). | Feit | hoog | Bestandsgrootte |
| 3 | Architectuur.md heeft een nieuwe regel voor 0.1.16. De wijziging van de website-url in het manifest staat er niet in. | Feit | hoog | architectuur.md bijgewerkt |
| 4 | De docstring van `bouw_0116.py` zegt dat het stopt als een van de twee oude zips anders is. De 0.1.14-zip heeft geen hash (`OUD["0.1.14"] = None`), dus die wordt niet gecontroleerd en de bouw is daar niet vastgezet. | Feit | hoog | Bouw reproduceerbaar |
| 5 | `wissel_0116.py site1` zet automatisch de datum van vandaag als "checked on" in het perskit, ook als niemand de prijzen heeft nagekeken. De docstring waarschuwt hier zelf voor. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De direct-zip krijgt Pro-links (dortus.com, Gumroad, itch, BOOTH) en nooit een link naar Blender Extensions. De extensions-zip blijft schoon volgens de code. | Feit | midden | Voorwaarden 6.1 en 6.3 |
| 7 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de diff. Het BOOTH-itemnummer is een openbare url. | Feit | hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een nieuwe gebruiker krijgt in het paneel negen stappen "First steps" van een leeg bestand tot drie STL's. Dat is vermoedelijk fijn. Of het ook zo voelt, is uit tekst niet te zien. | Beeld van het paneel met de hulp open, bekeken door Daan of Iris. | klein |
| 2 | De test zoekt de hulpknop op een vaste afstand van de bovenrand van het paneel (3,65 eenheden, daarna 3,5 en 3,85). Daarmee kan de test stuk gaan bij een andere schaal of paneelindeling. | De knop vinden via de paneelstructuur in plaats van via pixels. | midden |
| 3 | De tweede knie is het moeilijke geval (delen uit elkaar). De test dekt dat. Dat lost het grootste ergernispunt uit 0.1.15 op. | Niets. | klein |

## Deel C: is het goed genoeg?
Ik heb geen beeld of spel gezien, dus ik kan geen cijfers geven. Die moeten uit de schermen van de test (`1-dicht` tot `7-export`) komen en worden door Daan of Iris gekeurd. Er is geen nieuw hoofdbeeld, dus de blinde test is niet nodig.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen tekst gezien; er is geen vergelijking met Cleave of Cut Flex gedaan. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Geen winkelbeeld in deze wijziging. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Wacht op Daan met de schermen. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen. De commit zet 0.1.16 alleen klaar en niet live.

**Kan, maar wel vóór live zetten of indienen:**
- Een groene toetsrun (hulp, zips en `toets_zips`) in 4.2 en 5.x laten zien, met runnummer in het ontwerp.
- Controleren dat `dortus.com/click-joints/free/` bestaat en geen Pro-blok toont, en de url-wijziging in architectuur.md zetten.
- Daan keurt de schermen van de hulp en zet zijn akkoord in `ontwerp.md`. Bij live zetten is een keuring door een agent nodig.
- Een hash voor de 0.1.14-zip in `bouw_0116.py` toevoegen of de docstring aanpassen.
- Het perskit pas een nieuwe "checked on"-datum geven na een echte prijscontrole.
- De test minder afhankelijk maken van pixelafstanden.

---
Automatische keurder, model `claude-sonnet-5-5`, 29153 tokens in, 6542 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
