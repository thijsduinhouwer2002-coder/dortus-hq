# Keuring antwoord aan de Pro-koper (MakeHuman-mens, vragen over onderdelen), 11 dec 2026, aparte keurder
Wat ik keurde: `commercie/antwoorden/2026-12-11-everret-1223.md` (mail plus bronnen), de drie bijlagen en x-neck-picture2-run-not-to-send.png, zijn beeld met rode cirkels, het voorbeeld met klassieke snedes, de logs, beide blends (kijk.py) en een eigen nieuwe render van beide blends met render.py (in de scratchpad, `keur_r_hand2/los.png` en `keur_r_rechtop/los.png`).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **De kern van de nek-alinea klopt niet.** Beeld 02 kwam NIET uit de verkeerde proef maar uit de goede route (rechtop-blend, kogel 7,5 mm). Bewijs: (1) 02-basicmale-parts.png is byte voor byte gelijk aan `ev2/BasicMale/r2/los.png` (md5 ebd3d2fd...), gerenderd 08:11:15, 20 s nadat `rechtop/pro_hand.blend` werd opgeslagen (08:10:55); `r/los.png` (08:09:28, na het hand2-blend van 08:08:50) is een ander beeld. (2) Mijn eigen render van beide blends met render.py: het hand2-blend toont het hoofd nauwelijks opgetild en geen staafje (uit_elkaar.py tilt deel B op met 1,5 keer de kogeldiameter, bij 2 mm is dat 3 mm); het rechtop-blend toont precies beeld 02: hoofd 11 mm opgetild, dun staafje zichtbaar. (3) De eigen doorsnede 01 (rechtop) toont dezelfde lange steel. Het "thin rod" waar de koper een cirkel om zette is dus de steel van 4,3 mm (cj_nek_r 2,17 mm) van de goede nek, de kogel zit verstopt in het hoofd. De zinnen "You found a real mistake, and it was mine", "Picture 2 ... came from the wrong test run", "That is the thin rod you circled" en "I am sorry for the confusing picture" (als verklaring) zijn onjuist. De GOK-regel in de bronnen ("alleen dit blend heeft zo'n staaf") is weerlegd. | Feit | hoog | md5 plus tijden in de scratchpad, en de twee nieuwe renders naast beeld 02 |
| A2 | "I put the 3D cursor further along the neck bone" klopt ook voor het hand2-blend niet: hand.py zet de cursor in beide proeven op dezelfde plek (begin van neck_01, @0.0); in hand2 was de cursor alleen gedraaid langs de botrichting, in de goede route rechtop (rotatie 0, 0, 0). De vorige mail zei zelf in de bronnen "Cursor langs het bot gaf op dezelfde plek Tight". Na A1 hoort deze zin helemaal uit de mail. | Feit | hoog | `ev2/scripts/hand.py` regel 34 en 40, logs hand2 en hand_rechtop |
| A3 | Ellebogen en heupen: de doorsneden zijn eerlijk. Delen in elkaar (delta_location op nul in snee.py), tong in sleuf met knokkel (cj_knokkel_r 2,7 mm), heupkogel aan de romp in een kom van de dij, niets ontbreekt. De gegevens van ellebogen, knieën, schouders en heupen zijn in beide blends gelijk, dus de uitleg geldt ook voor beeld 02. "0 to 135", "±20°", "same colour" kloppen met kijk.py en het paneel. | Feit | hoog | kijk.py op beide blends, beelden 02 en 03 bekeken |
| A4 | Nekdoorsnede 01 is zelf eerlijk (kogel op steel aan het romp-deel, kom in het hoofd, in elkaar). Maar hij staat op zijn kant (nek horizontaal, hoofd links, romp rechts) zonder uitleg; de koper ziet niet direct wat hoofd en wat romp is. | Feit | midden | beeld 01 bekeken |
| A5 | "Picture 2 from my first mail" en "the steps from my first mail": dat was niet zijn eerste mail van ons (10 dec ging er al een, 019). Het beeld en de stappen kwamen uit de mail van 11 dec ochtend. | Feit | hoog | `2026-12-10-everret-019.md`, `dortus-uitgaven/klanten/everret/2026-12-11/antwoord.md` |
| A6 | "the pattern is already close to the example": te sterk. Het voorbeeld heeft losse handen en voeten (pols en enkel) en strakke, gestileerde delen; ons beeld 02 snijdt op dezelfde plaatsen bij nek, schouders, ellebogen, heupen en knieën, maar de handen zitten aan de onderarm en de voeten aan het onderbeen. Eerlijk is: "it cuts at the same places as the example at ...; the difference is wrists and ankles". | Feit (vergelijking beelden) | midden | voorbeeld en beeld 02 naast elkaar |
| A7 | Ankles via "More bones": klopt, knop heet in het paneel "More bones (ankles too)" (figuur.py regel 258). Niet op zijn model geprobeerd, en dat staat er eerlijk. | Feit | hoog | betaald/figuur.py, rig.py regel 982 |
| A8 | De vraag "hoe moet de nek bewegen" wordt beantwoord (kogel, ±20°). Goed. | Feit | hoog | paneel |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen naam, adres of mailadres van de koper in de repo-tekst; bijlagen buiten de repo. | Feit | hoog | regel 2 |
| B2 | Geen bewering over printen, klikken of sterkte; geen nieuwe versie of datum beloofd. Goed. | Feit | hoog | regel 5 |
| B3 | Bronnen GEZIEN, maar de belangrijkste bewering (beeld 02 uit verkeerd blend) staat op een GOK die nu weerlegd is. Een mail die een fout toegeeft die niet gebeurd is, is ook oneerlijk. | Feit | hoog | regel 5 |
| B4 | Geen gedachtestreepjes in de Nederlandse tekst; mail via hoofdchat. | Feit | hoog | regels 4 en 8 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Na de ware uitleg blijft zijn echte zorg staan: is een steel van ruim 4 mm in een nek van 20 mm niet dun? Daar zegt de mail niets over. | Getallen geven (kogel 7,5 mm, steel ongeveer 4,3 mm, figuur 300 mm) en eerlijk zeggen dat we de sterkte niet geprint hebben; groter op schaal geeft een dikkere steel. Niets beloven. | klein |
| C2 | Beeld 01 op zijn kant. | Eén zin: "head on the left, body on the right", of het beeld een kwartslag gedraaid meesturen. | klein |
| C3 | Toon is vriendelijk, kort, per vraag een kopje. Goed. | | |

## Deel C: is het goed genoeg? (persoonlijke mail)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 4 | Opbouw en doorsneden ellebogen en heupen zijn sterk; de nek-alinea vertelt een verkeerd verhaal. |
| Zou ik als koper tevreden zijn? | 4 | Hij krijgt een uitleg die niet klopt; legt hij beeld 02 naast doorsnede 01, dan ziet hij dezelfde steel en vertrouwt hij de rest niet meer. |
| Zou Thijs er trots op zijn? | 3 | Onder zijn naam een fout toegeven die er niet was. |

## Moet (blokkeert akkoord)
1. **Nek-alinea herschrijven (A1, A2, B3):** weg met "real mistake ... mine", "wrong test run", "cursor further along the neck bone", "2 mm ball on a 1 mm stem", "Tight" en de excuses voor het beeld. Wel: het staafje is de steel van de nekkogel uit de stappen van de mail; in de opengewerkte weergave wordt het hoofd opgetild en zit de kogel van 7,5 mm nog in het hoofd, daardoor zie je alleen de steel (ongeveer 4 mm dik bij 300 mm hoogte). Bijlage 1 laat hem in elkaar zien. Bronregels aanpassen (GOK-regel en "hand2"-regels), en de kop "Geen 1.2.23 ... de nek op het beeld kwam van een verkeerde proef" bovenaan ook.
2. **"my first mail" vervangen (A5)** door "my mail of 11 December" (of "this morning" als hij vandaag weggaat), op beide plekken.
3. **"the pattern is already close to the example" afzwakken (A6)** tot: same places at neck, shoulders, elbows, hips and knees; the difference is wrists and ankles.

## Kan (mag later)
- C1: getallen van kogel en steel noemen, zonder sterkte te beloven.
- C2: zeggen welke kant hoofd en romp is op bijlage 1.
- A7: knopnaam letterlijk: "More bones (ankles too)".
- x-neck-picture2-run-not-to-send.png niet meer gebruiken als bewijs: het toont het hand2-blend, niet beeld 02.

Na de moet-punten één nakeuring van alleen die punten.

## Nakeuring (de enige), 11 dec 2026, zelfde keurder
Wat ik keurde: de herziene `commercie/antwoorden/2026-12-11-everret-1223.md`, alleen de moet-punten en de verwerkte kan-punten.
| Punt | Oordeel | Waarom |
|---|---|---|
| Moet 1 nek-alinea | ok | Geen fout meer toegegeven; "thin rod is the stem of the neck ball", 7,5 mm en steel van ongeveer 4 mm kloppen met het rechtop-blend (cj_kogel_r 0,00375, cj_nek_r 0,00217). "ball is still inside the head": het opgetilde hoofd (11 mm) met zijn kraag bedekt de kogel, op beeld 02 is alleen de steel te zien; aanvaardbaar. Kop "Geen 1.2.23" en bronregels aangepast, GOK weg, x-neck alleen als hand2-beeld. |
| Moet 2 "my first mail" | ok | Nu "my mail this morning", met de voorwaarde in de bronnen (morgen: "my mail of 11 December"). De hoofdchat moet die voorwaarde bij versturen echt toepassen. |
| Moet 3 patroon | ok | "same places as your example at the neck, shoulders, elbows, hips and knees. The difference is the wrists and ankles." Eerlijk. |
| Kan C2 bijlage 1 | ok | "lying on its side: head on the left, body on the right" klopt met beeld 01. |
| Kan C1 maten | ok | Maten genoemd, niets over sterkte beloofd. |
| Kan A7 knopnaam | ok | "More bones (ankles too)" letterlijk. |

Deel C opnieuw (persoonlijke mail): ziet het er top uit 8, tevreden als koper 8, Thijs trots 8. Elke cirkel krijgt een eerlijk antwoord met een eigen doorsnede.

Akkoord: ja
