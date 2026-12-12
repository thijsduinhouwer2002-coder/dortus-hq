# Keuring antwoord Pro-koper heup en schouder te laag, 12 dec 2026, keurder (losse Claude)
Wat ik keurde: `commercie/antwoorden/2026-12-12-everret-heup.md` (mailtekst en bronnen), tegen `ev53/p26/log.txt`, `ev53/hand/*/log.txt`, `ev53/meet.py`, `ev53/hand2.py`, beeld `ev53/p26/r/dicht.png` (zelf bekeken), `betaald/rig.py` kogel_schuif (r. 277), `betaald/figuur.py` r. 198, `gewricht.py` r. 290 tot 335, eerdere mails `2026-12-12-everret-42.md` en `2026-12-11-everret-1223.md`.
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: bedanken voor de screenshots, alleen geteste weg noemen, verbetering zonder datum.
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Bedankt voor de screenshots: staat er ("thank you for the screenshots"). | Feit | hoog | |
| A2 | "works in 5.3", 8 gewrichten, nek overgeslagen: `p26/log.txt` "8 joints. Skipped: Neck (only a tiny ball fits here ...)". Past bij zijn "I had to manually place the neck". | Feit | hoog | |
| A3 | "hip cut ... about 16 mm below the top of the thigh bone": meet.py meet `punt`, en dat is `cj_snijpunt` (figuur.py r. 198), dus echt de snede, niet het kogelmidden. 16,5 mm volgens de bron; "about 16" is goed. Op dicht.png zelf gezien: de romp loopt door tot net onder het kruis, beide dijen beginnen daaronder. | Feit (getal uit de bron, niet zelf nagemeten) | hoog | meet.py opnieuw draaien |
| A4 | "shoulder cut about a third of the way down the upper arm": 14,5 van 43,6 mm = 33%. Op dicht.png zelf gezien: de schouderkop (deltaspier) hoort bij de romp, de bovenarm begint lager. | Feit | hoog | |
| A5 | "moves the cut down the limb until the ball joint has room to turn without hitting the body": klopt met kogel_schuif, eerst `naad_vrij=True` (bolnaad buiten de romp, vol bereik). In gewone woorden goed. | Feit | hoog | |
| A6 | "legs sit close together and arms close to the chest, so it ends up lower": de code-uitleg maakt dit aannemelijk, maar niet getest (geen proef met benen of armen verder uit elkaar). Wordt als feit gebracht. | Vermoeden | midden | een proef met gespreide pose |
| A7 | "Too thin here for a ball joint" bij hoger plaatsen met de hand: alle negen logs in `hand/` geven precies die melding. Let op: de add-on schuift het kogelmidden nog 9 tot 13 mm voorbij de cursor; alleen h0 (kogel ~13 mm) en s0 (~10 mm) liggen echt hoger dan de automatische plek (16,5 en 14,5 mm). h10, r20 en s20 liggen zelfs lager en falen ook. De zin in de mail blijft waar (hoger geprobeerd, faalt), maar de bronregel "allemaal hoger" klopt niet helemaal, en de echte les is: met de hand lukt op dit model geen enkele heup of schouder, ook niet op de plek waar het automatisch wel lukt. | Feit | hoog | |
| A8 | Geen weg genoemd die niet getest is; "I don't have a way ... that I can recommend" is eerlijk. Er zijn wel ongeteste kansen (zie Kan 1). | Feit | hoog | |
| A9 | Verbetering zonder datum, "I will let you know when it is in an update": geen datum, geen hoogte beloofd. Taak R13 staat in taken.md. | Feit | hoog | |
| A10 | Zijn tweede klacht ("cuts a large portion of the arm out of the body") is uitgelegd als "de romp houdt de bovenkant van de arm". Past bij dicht.png, maar de maker zag zijn exportedbody.png niet, en ik ook niet. Het kan ook betekenen dat er een hap uit de romp bij de oksel is. | Vermoeden | midden | exportedbody.png naast dicht.png leggen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen naam, mailadres of adres van de koper in het bestand; `check.py` op het bestand: OK. | Feit | hoog | 2 |
| B2 | Niet beweerd: geprint, klikt, datum. | Feit | hoog | 5 |
| B3 | Elk cijfer in de bronnen met GEZIEN en pad. | Feit | hoog | 5 |
| B4 | Geen gedachtestreepjes in de mail. Toon vriendelijk, eerlijk, kort genoeg (zes korte alinea's). | Feit | hoog | 8 |

## Deel C: zou de koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hij krijgt gelijk en een eerlijke uitleg, maar niets om nu mee verder te kunnen. Dat is eerlijk, maar mager voor iemand die betaald heeft en al drie keer schreef. | Zie Kan 1: als een kleinere kogel met de hand wel hoger lukt, is dat de weg die hij zoekt. | midden |
| C2 | "I rebuilt your BasicMale.fbx" klinkt alsof we zijn bestand veranderd hebben. | "I ran your BasicMale.fbx at 300 mm in Blender 5.3 with the steps from my last mail" | klein |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later, liefst voor versturen)
1. **Mogelijk een weg die werkt, niet getest.** In alle handproeven stond Diameter op Auto (hand2.py zet alleen `as_bron`). Het paneel heeft Auto uit plus een eigen Diameter (eigenschappen.py `kogel_auto`, `kogel_mm`), en het type Pin. Probeer op `pro_voor_rig.blend` de knop Hip en Shoulder met de cursor op h0 en s0, Auto uit en een kleinere kogel (bijv. 8 en 10 mm; de automatische schouder was 8 mm, de heup 17,5 mm). Lukt dat met Good fit, dan is dat de geteste weg om in de mail te zetten; lukt het niet, dan blijft de mail zo. Pas noemen na een proef.
2. Zin over de oorzaak (A6) iets voorzichtiger: "I think the reason is ..." of "On your model the legs sit close together ..., which pushes it lower". De code-uitleg mag blijven, het "waarom op jouw model" is niet nagespeeld.
3. Hoofdchat: leg zijn exportedbody.png naast `ev53/p26/r/dicht.png` voor versturen (A10). Ziet zijn romp er anders uit (een hap uit de oksel in plaats van een schouderkop aan de romp), dan klopt de schouderzin niet.
4. C2: "rebuilt" vervangen door "ran" en "the same steps" door "the steps from my last mail".
5. Bronregel bij "tried higher by hand" aanpassen (A7): niet alle negen plekken zijn hoger, en ook op de automatische hoogte faalt de knop met de hand. Dat laatste hoort als los punt in R13 (de knop met de hand weigert waar Figure from rig wel slaagt).
6. Eventueel één zin over de nek: dat hij de nek zelf geplaatst heeft is goed nieuws, nu staat dat er niet in.
