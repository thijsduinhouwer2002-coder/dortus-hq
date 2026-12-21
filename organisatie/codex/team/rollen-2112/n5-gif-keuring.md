# Keuring N5 GIF gratis-vs-pro (Gumroad Free, beschrijving), 2026-12-21 22:03 NL, losse keurder (Claude)
Wat ik keurde: organisatie/codex/team/rollen-2112/n5-proef/beelden/gumroad-free-gratis-vs-pro-2026-12-21-960x540.gif, naast de live GIF (https://public-files.gumroad.com/359nmkk1napmahyfyt97yn0iy16l, opgehaald met curl in een scratchmap buiten de repo), recept maak.py deel 3, en oud-nieuw-gratis-vs-pro-gif.png
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 960x540, 145 frames, loop 0 (eindeloos), net als het origineel | Feit (PIL) | hoog | |
| 2 | Onder y 58 is het verschil met het origineel in elk frame hooguit 3 kleurwaarden (gemiddeld hooguit 0,15), geen pixel boven 40: alleen paletruis, geen zichtbare verandering | Feit (PIL, numpy, alle 145 frames) | hoog | |
| 3 | Linkerhelft van de kopband (x onder 485) wijkt hooguit 1 waarde af; rand boven y 8 en de deellijn zijn gelijk | Feit | hoog | |
| 4 | Rechterkop is in alle 145 frames pixel voor pixel gelijk (verschil 0 met frame 0): geen flikkering, geen resten van "the whole figure" | Feit | hoog | |
| 5 | Nieuwe kop: midden x 721 (oud 720), inkt y 17 tot 46 (oud 17 tot 48), zelfde groen als de oude kop (hoofdkleur 169,220,187 in beide), vet schreefloos zoals de linkerkop; ondertitel onveranderd (inkt x 148 tot 879, y 58 tot 99 in beide). Met eigen ogen bekeken in frame 0, 40, 90 en 144: netjes, zelfde gewicht als "Free: one joint at a time" | Feit | hoog | |
| 6 | Tijden per frame niet gelijk aan het origineel, anders dan het commentaar in maak.py zegt: origineel 80/90/80 (totaal 12080 ms), nieuw 80 met elke 12 frames 120 en een laatste frame van 40 ms (totaal 12040 ms). Afwijking hooguit 40 ms opgeteld; een haper van 40 ms eens per seconde en een iets korter laatste beeld voor de herhaling | Feit (PIL) | hoog | Naast elkaar afspelen; ik verwacht het niet te zien |
| 7 | Bestand 3.026.329 bytes, origineel 3.032.328: zelfde grootte | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Tekst vrij van A1 ("the whole figure" weg; "joints from your rig" is de toegestane vorm uit de claimlijst), A3 (geen "all 9", "every joint") en C3 (geen "clicks", "snap", "printed", "holds a pose") | Feit | hoog | claimlijst A1, A3, C3 |
| 2 | Geen AI-beeld: zelfde Blender-opname ("Recorded in Blender"), alleen een tekstregel vervangen | Feit | hoog | CLAUDE.md regel 5 |
| 3 | Geen persoonsgegevens; oude GIF niet in de repo gezet | Feit | hoog | regel 2 |
| 4 | Recept maak.py deel 3 zegt "tijden per frame gelijk aan het origineel", dat klopt niet (zie A6) | Feit | hoog | eerlijk in eigen notities |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Kop leest nu iets technischer dan "the whole figure", maar de ondertitel "One click on your rigged character" draagt de droom nog. Zelfde keuze als het goedgekeurde perskitbeeld | niets nodig | |
| 2 | De kopband rechts is nu effen (18,19,27), het origineel had lichte ruis (18 tot 20, 19 tot 22). Verschil 2 tot 3 waarden, met het oog niet te zien | niets nodig | |

## Deel C: is het goed genoeg?
Geen hoofdbeeld (beeld in de beschrijving), dus geen blinde test nodig volgens de opdracht. Vergeleken met de live GIF zelf: alleen de kop is anders, en die is even strak als de oude.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Gelijk aan de live GIF, die al op dit niveau stond; nieuwe kop zit even strak als de oude |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Verschil Free/Pro blijft in één oogopslag duidelijk |
| Zou Thijs er trots op zijn? | 8 | Eerlijker zonder iets te verliezen |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
- Frametijden echt gelijk maken aan het origineel (80/90/80, laatste 80 ms), bijvoorbeeld door de GIF met PIL op te slaan met `duration=duren` of de bestaande frames met een ander palet te houden; of het commentaar in maak.py deel 3 rechtzetten. Niet zichtbaar, dus geen blokkade.
