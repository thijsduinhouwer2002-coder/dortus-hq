# Keuring blender-gewrichten, plak 1.2.12 klaar en #549-proef, 29-11-2026, automatische keurder
Wat ik keurde: commit e2426b216 (2a4f7c4..e2426b2), alleen tekst en het proefscript
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: het bericht #524 en `ontwerp.md`. Daar staat Daan ja voor 1.2.8, 1.2.6 enzovoort. Een ja op 1.2.12 staat alleen in `plak-1.2.12.md` zelf (#525).

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `plak-1.2.11.md` is duidelijk als vervallen gemarkeerd. De regel noemt Daan ja op 1.2.12, #525 en de livedatum ma 30 nov. | Feit (uit de tekst) | hoog | Niets nodig. |
| 2 | `plak-1.2.12.md` noemt Daan ja (8, #525, ook op de warning-zin). Het ja zelf staat niet in deze wijziging. | Vermoeden | midden | De regel in #525 of in de keuring van Daan teruglezen. |
| 3 | Beweerd wordt dat de zip opnieuw is gebouwd uit 06d47adf en GELIJK is aan de geteste zip. Daarop zouden 9 gewrichten zijn gemeten (kogels in nek, schouders en heupen). | Vermoeden (alleen de tekst van de bouwer, geen log in de wijziging) | midden | Het logbestand van de proef met `fbx_m_kijk`, of een run van `e2e/toetsen_rig_kijk.py` op de zip. |
| 4 | De proef gebruikte een nep-vooraanzicht en alleen Blender 5.3.0. Echte venster-gedrag en 4.2 en 5.2 zijn niet getoond. | Vermoeden | midden | Dezelfde proef in 4.2.23 en 5.2.3, of de e2e met `toetsen_rig_kijk.py` in de drie versies. |
| 5 | `proef_549_fbx.py`: een kapotte regel met geneste aanhalingstekens (`fbx = "os.path.join(...)"`) is hersteld. De harde paden naar `/home/claude/...` zijn relatief gemaakt. De relatieve paden kloppen met de maplay-out. | Feit (diff gelezen) | hoog | Een run van het script. |
| 6 | KAART zegt dat de fix van #549 gelijk is aan #455 op tak 419. `pro-volgende.md` zegt dat bij het samenvoegen twee versies van `as_bron` en `toetsen_rig_kijk.py` tot één gemaakt moeten worden. Dat zijn dus niet exact dezelfde bestanden. | Vermoeden | midden | Een `git diff` tussen die bestanden op main en tak 419. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen test is aangepast om te slagen. Het enige gewijzigde proefscript had een syntaxfout en harde paden. | Feit | hoog | Tests niet aanpassen om te slagen |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | hoog | Geen persoonsgegevens |
| 3 | De nieuwe cijfers (9 gewrichten) staan als GEZIEN, de bewering over "geen 1.2.13 nodig" als tekst van de bouwer. Alleen GEZIEN is door mij niet te controleren. | Vermoeden | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Er is geen code veranderd, dus `architectuur.md` hoefde niet bij. De afgebeelde bestanden lijken ruim onder de 400 regels, behalve KAART.md, waarvan ik de totale lengte niet zie. | Vermoeden | laag | Bestanden onder ±400 regels |
| 5 | In `pro-volgende.md` staan onder "Changelog (Engels...)" nu Nederlandse regels en een intern verwijzinkje ("tekst volgens Daan Moet 1 en C2 in #550"). Dat gaat fout als iemand het blok letterlijk plakt. | Feit | hoog | Winkeltekst moet Engels en schoon zijn |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Dit zijn alleen tekstbestanden. Er is geen beeld of spel om te spelen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De Engelse regel "Figure from rig now works the same with Axis set to View direction" is voor een koper duidelijk. Ik zie hem hier niet zelf in de plakkaart, alleen verwezen. | Controleer dat de regel echt in blok 2b van de plakkaart staat. | klein |
| 2 | De reeks plakkaarten (1.2.9, gratis 0.1.3, dan 1.2.12) is voor de plakker vrij zwaar. De stop-bij-eerste-fout-regel helpt. | Bovenaan één regel "dit is de laatste kaart, de rest is vervallen". | klein |

## Deel C: is het goed genoeg?
Niet beoordeeld. Er is geen beeld, hoofdbeeld, omslag of speelbare wijziging in deze commit, dus ik kan geen cijfer geven zonder te verzinnen. De blinde test en vergelijking met concurrenten horen bij de productbeelden en zijn hier niet aan de orde. Daan ja op 1.2.12 (#525) geldt voor de inhoud.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Geen beeld in deze wijziging. |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Alleen interne plakkaarten. |
| Zou Thijs er trots op zijn? | n.v.t. | Niet te zien uit tekst. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Haal de Nederlandse regels en het interne verwijzinkje uit het blok "Changelog (Engels...)" in `pro-volgende.md`, of zet ze duidelijk als opmerking buiten het te plakken blok (B5).
2. Zet het logbestand van de proef (9 gewrichten) of de run van `toetsen_rig_kijk.py` bij de plakkaart, zodat het GEZIEN te controleren is (A3).
3. Draai dezelfde #549-proef ook in 4.2.23 en 5.2.3, en liefst met een echt venster (A4).
4. Maak duidelijk of de fix van #549 en #455 nu wel of niet identiek is (A6). Bij het samenvoegen van tak 419 met main moeten `as_bron` en `toetsen_rig_kijk.py` echt tot één gemaakt worden.
5. De oudere KAART-alinea over #549 zegt nog "gaat mee na 1.2.12". Dat klopt niet meer en staat nu tegenover de nieuwe alinea. Corrigeer of markeer hem als achterhaald.

---
Automatische keurder, model `claude-sonnet-5-5`, 22831 tokens in, 4982 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
