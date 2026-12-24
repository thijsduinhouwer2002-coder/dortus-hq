# E18: tweede gewricht en Exploded view, herstel in gratis 0.1.15 (24 dec, 03:50)

**Uitslag: fout bewezen, herstel zit in `concept-0115-c`, beide zips gebouwd. De nieuwe eindproef moet de hoofdchat nog draaien.** Mijn eerdere advies (wachten op 0.1.16) is vervallen: ik verwachtte een verkeerd geplaatst gewricht, het is een weigering bij gewricht 2.

## Gemeten door de hoofdchat (GEZIEN, 4.2.23 en 5.3.0 gelijk; logs in Temp/e18-b_1s7rva)
| Geval | 0.1.15-b | met patch |
|---|---|---|
| knie 2 of elleboog, Exploded uit | goed | goed, zelfde plek |
| knie 2, Exploded aan | geweigerd: "Too close to another joint" | goed, 0,00 mm ernaast |
| elleboog, Exploded aan | geweigerd: "Too thin here" | goed, 0,00 mm ernaast |
| knie 2, Bend 15, Exploded aan of uit | geweigerd: "Too thin here" | goed, 0,08 mm ernaast |
| script met echte plek (zo werkt Figure from rig) | goed | goed |
| cursor gezet, dan pas Exploded uit | geweigerd | geweigerd |

Alle delen dicht en heel. In Pro zit dezelfde fout bij Place joint, de knoppen per lichaamsdeel en Place hinge (uit de code gelezen, daar niets gewijzigd).

## Wat er in concept c anders is dan in b
- `gewricht.py`: 0.1.14 plus precies `e18-exploded.patch` (toets vergelijkt regel voor regel). Verder geen rekencode.
- `paneel.py`: hulp stap 6 ("The body floats up to show the ball ..."), stap 8 ("where you see it now"), de regel bij weigering en de tip na het eerste gewricht. Nog steeds negen stappen en 43 regels.
- CHANGELOG en release notes: nieuw blok "Fixed". Sha's in `d47-zips.json`.
- Toetsen: `toets_zonder_blender.py` 43 (was 40, GEZIEN goed). `toets_0115.py`: beide zips, nieuw schermdeel met Exploded view aan via de echte knop, en de acht gevallen hierboven. Geen controle weg of ruimer. Wel nieuwe verwachte tekst voor de tip, en 30 in plaats van 15 minuten tijd, want er zijn meer sneden.

## Cursor gezet, dan pas Exploded view uit: wordt dat uitgelegd?
De melding zelf niet: "Too close to another joint (keep 35 mm apart)" noemt de oorzaak niet. Er wordt niets gesneden. Nieuw in c: de tip bovenin blijft staan en eindigt op "Then set the 3D cursor.", en de hulp zegt "Always set the 3D cursor after you use Exploded view or Bend, not before." De tip verschijnt alleen bij het tweede gewricht. Voor 0.1.16: de oorzaak in de melding zelf.

## Zinnen voor de uitleg (concept, eerst keuren; Japans, Koreaans en Chinees door een taalkeurder)
Stap 6 "zet Exploded view uit" blijft op de site: goed voor elke versie. /docs/ en /vroid/ niet wijzigen, want Pro heeft het nog nodig.
- **/free/, "Too close or too thin", mag nu:** Nothing was cut. In version 0.1.14 or older, turn off *Exploded view* and set *Bend* to 0. In every version: click the chest, set the 3D cursor on the knee where you see it now, and click *Place joint*.
- **/free/, achter stap 6, pas na de uitgave:** From version 0.1.15 you can leave it on.
- **Japans, zelfde regel:** まだ何も切られていません。バージョン0.1.14以前では、Exploded view をオフ、Bend を0にします。そのあと胸をクリックし、今見えているひざに3Dカーソルを置き直してから、Place joint をクリックします。
- **Japans, achter stap 6, pas na de uitgave:** バージョン0.1.15からは、オンのままでも大丈夫です。
- **/ko/avatar/, mag nu:** 다음 관절을 넣기 전에 자르려는 파트를 클릭하세요. 버전 0.1.14 이하에서는 먼저 Exploded view를 끄세요.
- **/zh-hans/avatar/, mag nu:** 放下一个关节之前，先点选要切的部件。0.1.14 及更早版本请先关闭 Exploded view。
- **/zh-hant/avatar/, mag nu:** 放下一個關節之前，先點選要切的部件。0.1.14 及更早版本請先關閉 Exploded view。
- /ja/click-joints/vroid/ wordt goed met `d57-gidsen.patch`.
