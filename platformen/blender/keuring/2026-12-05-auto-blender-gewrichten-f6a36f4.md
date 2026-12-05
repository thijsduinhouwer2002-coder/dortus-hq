# Keuring blender-gewrichten, keuring #921 (bestand), 05-12-2026 13:15 NL, automatische keurder
Wat ik keurde: commit f6a36f4c2, alleen het bestand `producten/blender-gewrichten/keuring/921/keuring.md`. Ik keurde dus het keuringsdocument en niet de add-on (54a93c0). Akkoord op dit bestand betekent niet dat de add-on mag worden uitgebracht.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging bevat alleen een keuringsbestand en geen code. De add-on, de tests en het ontwerp blijven ongemoeid, dus er is geen gedrag dat ik tegen de opdracht kan toetsen. | feit (bestandslijst) | hoog | |
| 2 | Het bestand volgt de kop en de drie regels van het formulier. "Akkoord: nee" hoort bij de twee moet-punten eronder, dat klopt. | feit | hoog | |
| 3 | De hoofdbewering is dat 54a93c0 Make watertight op AvatarSample_D breekt: de toets is rood op stap 14, met de melding "copy came out much smaller". Met de zip van 1b8888c zou de toets groen zijn. Ik kan dit uit tekst niet narekenen. Het is wel specifiek en gaat over run en commit, dus ik geloof het voorlopig. | vermoeden | midden | Het log van e2e 47514715150 en een eigen run van `toetsen_vroid_heup.py` op beide zips. |
| 4 | De "Next"-regel in CHANGELOG.md zegt dat op AvatarSample_D alle 9 gewrichten worden geplaatst. Volgens deze keuring klopt dat op 54a93c0 niet voor Make watertight. De regel staat onder "Next (not released yet)" en is niet in deze wijziging veranderd, dus er gaat nu niets mis. | vermoeden | midden | Een groene `toetsen_vroid_heup.py` op de uitbrengcommit. |
| 5 | Moet 3 uit #914 staat als "half" opgelost. Dat is eerlijk, want stap 9 is groen en stap 14 rood. | feit (volgens het document) | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, sleutels of wachtwoorden in het bestand. | feit | hoog | geen persoonsgegevens |
| 2 | Het bestand is 27 regels, ruim onder de 400. | feit | hoog | bestanden onder ±400 regels |
| 3 | De licentie van AvatarSample_D (CC0) is gemarkeerd als DERDEN, dus als bron van buiten. Dat past bij de GEZIEN/DERDEN/GOK-regel. | feit | midden | cijfers met GEZIEN/DERDEN/GOK |
| 4 | De keuring zegt niet of de heuptoets of andere tests zijn aangepast om te slagen. Bij een rode toets is dat wel de vraag voor de volgende ronde. | vermoeden | laag | tests niet aangepast om te slagen |
| 5 | Een gewijzigd `architectuur.md` hoort niet bij deze wijziging. Voor de fix die volgt moet het wel bijgewerkt worden. | feit | hoog | architectuur.md bijgewerkt |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Dit is een intern proefbeeld en geen klantbeeld, dus de blinde test en de cijfers 1 tot 10 zijn hier niet van toepassing. Het bestand zegt dat zelf ook en houdt "Deel C" kort. | Zet bij de eerstvolgende keuring een lege Deel C-tabel neer, zodat het formulier compleet blijft. | klein |
| 2 | Het document noemt dat de rok wegvalt en brokjes bij de heupen laat. Het beoordeelt de ogen als klonterig. Ik kan beelden niet zien en neem dit over als de bevinding van de maker. | De volgende keuring kan bij de heupen en ogen een beeld naast het beste voorbeeld leggen. | midden |

## Moet (blokkeert akkoord) / Kan (mag later)
Moet: geen. Het bestand is een nette keuring zonder code en zonder fouten die ik uit tekst kan aanwijzen.

Kan:
1. Geef bij "Wat ik keurde" ook de sha256 van de gekeurde zip (nu staat er alleen de bron), zodat de zip herleidbaar is.
2. Vul Deel B de volgende keer volledig in: tests niet aangepast, grootte en architectuur.md.
3. Zet de lege Deel C-tabel erbij, ook als er geen klantbeeld is.
4. Controleer de "Next"-regel in CHANGELOG.md over AvatarSample_D opnieuw voordat 54a93c0 of een opvolger wordt uitgebracht.

Let op: de twee moet-punten uit de keuring blijven staan. Make watertight op AvatarSample_D moet weer slagen, en e2e moet groen zijn op 4.2, 5.2 en 5.3. Tot dat gebeurt gaat 54a93c0 niet naar een klant.

---
Automatische keurder, model `claude-sonnet-5-5`, 19300 tokens in, 3422 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
