# Keuring blender-gewrichten Pro 1.2.33 (botten die niet langs hun lid liggen), 29-12-2026, automatische keurder
Wat ik keurde: commits 9204bba..5c55ebb (laatste inhoudelijke commit 1a463914b), de diff van recht_bot.py, rig.py, de twee e2e-toetsen, architectuur.md en de drie keuringsbestanden
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Toets tegen de opdracht: ontwerp.md plus de doelen in de keuringsbestanden. Ik kan niets draaien, dus "feit" betekent hier: zo staat het in de diff of in de keuringsbestanden.)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Het doel is AvatarSample_D met Bone Dir "Blender": 9 gewrichten in plaats van 4. De slotkeuring meldt dit uit logs van de bouwer, via drie importroutes. | feit uit het keuringsbestand, zelf niet nagelopen | midden | CI-log van `toetsen_reis_vroid.py` op 1a463914b met "KLAAR 0 FOUT" |
| A2 | Keuring-M1 (knie buigt opzij bij een grens op één kant) is verwerkt: `_houd_stand` laat ook de tegenhanger staan. De nieuwe toets `grens_een_kant` kijkt naar de buigkant. | feit (code), uitslag uit het keuringsbestand | midden | Run van `toetsen_rig_omhoog.py` op de eindcommit |
| A3 | Keuring-M2 (schouders weg bij korte botten) is opgelost in `driekwart` met `cj_recht`. De nakeuring mat 9 van 9 en beide schouders. | feit uit het keuringsbestand | midden | Idem |
| A4 | Keuring-N1 is gerepareerd: `armen_lang` pakt alleen botten met een `_LowerArm`-kind. | feit (de diff laat het zien) | hoog | Een groene ronde LANG en een rode op de oude zip (volgens de slotkeuring is dat zo) |
| A5 | De open fout F1 (`d_gewoon` bleef staan na de eerste ronde) is in de diff opgelost: `d_gewoon = None` per ronde en gezet bij `i == extra_vanaf`. Dat is wat de keurder voorstelde (0 verschillen in 527 runs in zijn eigen kopie). De eindcommit zelf is volgens de tekst niet opnieuw gedraaid. | vermoeden dat het goed is | midden | CI op 1a463914b in 4.2.23, 5.2.3 en 5.3.0 plus de nagebootste lus van de keurder |
| A6 | Geen akkoord van Daan voor 1.2.33 in ontwerp.md. De commit zegt zelf "nog niet uitbrengen". | feit | hoog | `Akkoord: ja` van Daan voor deze versie bovenaan ontwerp.md |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is geen toets verzwakt. Er zijn toetsen bijgekomen, en de rode toets uit keuring M2 is met code gerepareerd. | feit | hoog | Tests niet aangepast om te slagen |
| B2 | `rig.py` is ±1665 regels en groeit nog met ±35 regels. De nieuwe logica staat wel in een eigen bestand (`recht_bot.py`, ±150 regels). | feit | hoog | Bestanden onder ±400 regels (was al overschreden, dus kan) |
| B3 | `architectuur.md` beschrijft `recht_bot.py`, de schouderplekken en de toetsen. De laatste wijziging (maat per ronde, `d_gewoon`) staat er niet in. | feit | hoog | architectuur.md bijgewerkt |
| B4 | Er staan geen persoonsgegevens of sleutels in de diff. | feit | hoog | Geen persoonsgegevens |
| B5 | De nieuwe cijfers in architectuur.md ("4 in plaats van 9") hebben geen GEZIEN/DERDEN/GOK. De keuringsbestanden zijn wel duidelijk over feit en vermoeden. | feit | hoog | Cijfers met GEZIEN/DERDEN/GOK (kan) |
| B6 | Op Blender 4.2 slaagt de toets `grens_een_kant` ook als er geen knie staat. In de ronde LANG is de uitslag op Blender onder 4.5 alleen een logregel. Beide zijn als "zacht" bedoeld en benoemd. | feit | hoog | Toetsen moeten echt iets bewijzen (kan) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
(Er is niets te zien of te spelen in deze tekst. De wijziging is rekenwerk aan de rig en geen nieuw beeld.)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Een koper met een VRoid-avatar op de standaardinstelling krijgt nu waarschijnlijk 9 gewrichten in plaats van 4. Dat is een duidelijke winst, maar ik kan het niet zien. | Daan of Iris kijken naar de uitkomst op AvatarSample_D (knieën naar achteren, schouders op een zinnige plek) | klein |
| C2 | De rokzoom op AvatarSample_D heeft volgens de eerste keuring "happen boven de dijen". Er is niet vergeleken met de uitkomst van vóór de wijziging. | Naast een beeld van 1.2.32 leggen en beslissen | klein |

## Deel C: is het goed genoeg?
Er is geen beeld, hoofdplaatje of winkeltekst die een klant als eerste ziet, dus de blinde test geldt hier niet. Ik geef geen cijfers 1 tot 10, want ik kan niets zien of spelen en ik heb geen concurrent ernaast gelegd. Beeld en speelplezier blijven voor Daan en Iris.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen. De drie moet-punten van de eerste en tweede keuring (M1, M2, N1) zijn verwerkt, en de slotkeuring noemt geen blokkade.

**Kan:**
- Draai CI op de eindcommit 1a463914b (4.2.23, 5.2.3 en 5.3.0) voor het uitbrengen. Het is niet duidelijk dat de laatste wijziging (maat per ronde) daarna nog is gedraaid. Dit is een vermoeden, geen gevonden fout.
- Zet in architectuur.md één zin over `d_gewoon` en de maat per ronde, en zet GEZIEN of DERDEN bij de nieuwe cijfers.
- Splits `rig.py` (±1665 regels) op, bijvoorbeeld de schouderlus.
- Laat `grens_een_kant` ook het bereik controleren (52 in plaats van 120 viel eerder niet op). Zorg dat de toets op 4.2 faalt als er geen knie staat.
- Uitbrengen mag pas na `Akkoord: ja` van Daan voor 1.2.33 in ontwerp.md en een keuring door een agent bij het live zetten.

---
Automatische keurder, model `claude-sonnet-5-5`, 42051 tokens in, 5959 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
