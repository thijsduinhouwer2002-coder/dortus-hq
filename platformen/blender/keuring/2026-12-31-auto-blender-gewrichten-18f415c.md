# Keuring blender-gewrichten (gratis Click Joints 0.1.16), 31-12-2026, automatische keurder
Wat ik keurde: commit 11606812d (018bd93..18f415c): CHANGELOG.md sectie 0.1.16, `keuring/gratis-0.1.16/keuring.md` en `uitgave/wissel_0116.py`
Akkoord: nee

Ik zie alleen tekst. De zips, Blender-proeven en de winkelpagina's heb ik niet gezien.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De nieuwe zin over Make watertight (open beker, schuin deel onder uitgerekte ouder) is nu smal en komt overeen met de metingen die de keuring noemt (28,1 naar 12,4 cm3; 58 naar 35,5 mm). | vermoeden | midden | Zelf draaien op 5.3.0 met de beker en het uitgerekte deel. Ik heb alleen het keuringsbestand. |
| A2 | De changelog zegt "now needs far less memory on a dense mesh". In dezelfde keuring staat A12: voorbeeldfiguur van 225.058 vlakken, piek 1,7 GB in 0.1.15 én 0.1.16. De enige vergelijking vóór en na toont dus geen verschil. | feit (de tegenstrijdigheid), vermoeden (of de claim zelf klopt) | midden | Piekgeheugen van 0.1.15 en 0.1.16 op het model waar 0.1.15 crashte. Is het echt veel lager, dan klopt de zin. |
| A3 | "could crash Blender before" is niet door deze keurder gezien. Onder "Niet gecontroleerd" staat dat hij hiervoor op keuring 1.2.34 steunt. | feit | hoog | De crash van 0.1.15 reproduceren, of het logbestand van keuring 1.2.34 erbij leggen. |
| A4 | De changelog heeft 5 regels voor 0.1.16 en blijft naar schatting onder de 1024 tekens (de eerdere versie was 606). | vermoeden | midden | Tekens van de sectie tellen. De workflow doet dat ook voor de upload. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `wissel_0116.py`: `site1` raakt het perskit niet meer. Nieuwe stap `pers` doet perskit en sitemap en stopt bij een verkeerde telling vóór het schrijven. De volgorde is nu goed (eerst winkels, dan perskit). | feit (diff), vermoeden (gedraaid) | midden | Eerlijke controledatum |
| B2 | De keuring zegt dat `pers` op een verse kopie werkt en de tweede keer stopt. Ik kan dat niet nagaan. | vermoeden | midden | Zelf `pers` twee keer draaien op een kopie van repo dortus |
| B3 | De keuring is geschreven door "dezelfde keurder" in dezelfde commit als de fixes. Of dat echt iemand anders is dan de bouwer, zie ik niet. | vermoeden | laag | Keurder moet iemand anders zijn dan de bouwer |
| B4 | Het keuringsbestand is nergens een persoonsgegeven, sleutel of wachtwoord. Ik zag er geen. | feit | hoog | Geen persoonsgegevens |
| B5 | De "Niet gecontroleerd"-lijst (Windows, Mac, 8 GB, upload, printen) staat er eerlijk in. | feit | hoog | Eerlijk over wat niet is gekeken |

## Deel C: is het goed genoeg?
Er zijn geen beelden. Het is alleen tekst, dus geen blinde test en geen vergelijking met een concurrent.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | niet te geven | Er is niets te zien, alleen release-tekst. |
| Zou ik het zelf bijwerken op basis van dit? | 7 (vermoeden) | De reden is helder, maar "far less memory" is nog niet hard. |
| Zou Thijs er trots op zijn? | 7 (vermoeden) | Eerlijke tekst, maar één zin gaat verder dan de eigen meting. |
De keuring geeft 8, 8 en 8 zonder een concurrent ernaast te leggen. Dat is niet volgens het formulier.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. De zin "now needs far less memory on a dense mesh" (A2) staat tegenover de eigen meting van 1,7 GB in beide versies. Toon vóór uitbrengen een lager piekgeheugen van 0.1.16 op het model dat 0.1.15 liet crashen. Lukt dat niet, maak de zin dan zwakker, bijvoorbeeld "stops with a message instead of crashing if a cut would not fit in memory". Dat is wel gezien op `toetsen_zwaar`.

**Kan**
1. "could crash Blender before" (A3) alleen laten staan als de bron (keuring 1.2.34) naast de uitgave staat.
2. De keuring noemt deel C-cijfers zonder vergelijking. Vul dat aan of zet "niet te geven" bij tekstwerk.
3. Laat een tweede persoon bevestigen dat de keurder niet de bouwer is (B3).
4. De kan-punten K2 tot K4 uit de keuring (`snij_heel` probeert de volgende methode, de grens in `los_stuk.kwijt`, de oude concept-zip een andere naam) blijven open. Dat is goed zo.
5. `wissel_0116.py kijk` controleert het perskit niet. Kijk dat na stap 6 zelf na.

---
Automatische keurder, model `claude-sonnet-5-5`, 26495 tokens in, 4299 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
