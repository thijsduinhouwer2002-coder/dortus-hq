# Keuring heupen op VRoid (Pro 1.2.15, tak heup-scharnier), vr 4 dec 2026, Daan
Wat ik keurde: tak `heup-scharnier` 928170c (zip `PRO_VERSIE=1.2.15 bash e2e/maak_zip.sh betaald`, manifest 1.2.15), issue #885.
Hoe: zelf gedraaid, Blender 5.3.0 (pip bpy), AvatarSample_D (CC0, opengameart), glTF-import Bone Dir Temperance, zonder haar, Make watertight, script `proeven/vroid/proef_vroid.py`. Ter vergelijking main (1.2.14, bevat 9c6e695) op dezelfde maten. Elke run apart in een eigen Blender-gebruikersmap.
Akkoord: **ja**, met één moet op de proef (niet op de code).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 360 mm: 9 van 9 gewrichten, beide heupen scharnier 0 tot 60 graden, 10 delen, alle gesloten. Zelfde als de hoofdchat. | feit (GEZIEN) | hoog | |
| 2 | 330 mm: 7 gewrichten, linkerheup scharnier, rechterheup en nek overgeslagen. Zelfde als de hoofdchat. 1.2.14 op 330 mm: 6, nek en beide heupen overgeslagen. De nek valt dus ook al in 1.2.14 weg op 330 mm: geen achteruitgang. | feit (GEZIEN) | hoog | |
| 3 | **300 mm: 7 gewrichten, beide heupen overgeslagen** met de oude melding "only a tiny ball fits here (the bone sits near the skin)". De spleet en het scharnier zijn niet geprobeerd. De hoofdchat schreef 8 (linkerheup scharnier). | feit (GEZIEN) | hoog | Zelfde run met jouw instellingen naast de mijne; kijk of de scharnierroute alleen start bij de reden "legs touch", niet bij "tiny ball". |
| 4 | Scharnier alleen naar voren, 0 tot 60 graden. Staan en één stap naar voren kan; een been naar achter of opzij niet. | feit (bereik in de lijst) | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Deelnamen op de tak nog "Body body" (zonder #858); bekend, valt weg bij samenvoegen met main. | feit | hoog | niet dit punt |
| 2 | Proeftabel op de tak (`proeven/vroid-avatarsample-d.md`) zegt 300 mm: 8. Mijn run: 7. Winkeltekst wordt hieruit geschreven. | feit | hoog | eerlijk, niets beloven boven getest |

## Deel C: ziet de koper nog zijn avatar? (`heup-360mm-daan.png`: heel van voren en opzij, en de heup van voren, achter en opzij)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Heel bekeken is het duidelijk de avatar: hoofd, jasje, armen en benen kloppen. De spleet tussen de dijen zie je als een dunne naad, niet als gat. | | |
| 2 | Van voren zit er een rij van vier scharnierknokkels net onder de rand van het jasje, met een vlakke snede dwars over de dijen. Dat is waar de rok zat (die valt weg bij Make watertight). Het oogt mechanisch, zoals bij elk printbaar poppetje met scharnierheupen. Van achter blijft het zitvlak heel. | Later: de rok terug als losse vaste schil (staat al in het plan figuurkits) dekt de knokkels af. | groot |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top, op het niveau van de beste? | 8 | 9 van 9 met één knop op een avatar: dat kan geen van de drie uit de lat (Cleave, Split 3D Print, JointLab lezen geen rig). Knokkels zichtbaar, zoals bij elk scharnierpoppetje. |
| Zou ik het kopen op basis hiervan? | 8 | Ja, mits de tekst eerlijk zegt: heupen vanaf ongeveer 36 cm. |
| Thijs trots? | 8 | Eerste keer de hele figuur, met heupen. |

## Moet (blokkeert akkoord)
1. Proeftabel op de tak: rij 300 mm aanpassen naar wat het nu doet (7, beide heupen overgeslagen met "only a tiny ball fits"), of laten zien met welke instelling 8 lukt. Elke winkelregel over heupen zegt "from about 36 cm" en niets over 30 cm.

## Kan (mag later)
1. Laat de scharnierroute ook proberen bij de reden "only a tiny ball fits"; dan haalt 300 mm, de maat van al onze teksten, misschien ook de heupen.
2. Releasenote: zeg dat de heup op VRoid een scharnier naar voren is (lopen, stappen), geen kogel; de Gumroad-tekst zegt algemeen "ball joint at the shoulders, hips and neck".
