# M55 · De kniezin van Click Bind · wo 23 dec 2026 · CONCEPT, nog keuren, niets geplaatst
**Uitslag: bij de drie VRoids is de zin onvolledig en daardoor misleidend. Bij KayKit en Mixamo mag hij blijven.** Het been gaat echt met het bot mee, maar in dezelfde proefpose is het vlak boven de knie afgeknepen en scheurt de schoen. Dat laatste stond er niet bij.
## Bewijs (alles GEZIEN)
- **Welke buiging hoorde bij de zin?** Geen lichte: arm 65 graden omhoog, bovenbeen 40 naar voren, **knie 80** (`producten/bind-to-rig/LEESMIJ.md`, deel Breedtetest). De beelden `proef/breedte/v023/D.jpg`, `E.jpg` en `F.jpg` vergroot bekeken: bij alle drie een afgeknepen been boven de knie en een kapotte schoen. Ons eigen oordeel was toen al "matig".
- **Dieper** (bovenbeen 60, knie 85; `schoen-53/`, middelste kolom is 0.2.3): het bovenbeen klapt bij alle drie plat. M49 heeft gelijk.
- **"Deeply" is te mild voor de schoen.** Ook bij een kleine stap (30 en 20 graden) rekt de schoen op zijn ergste plek 614 tot 704% (json; er is geen beeld van). De winkeltekst van 16 dec zei eerst "when we bent the leg", zonder "deeply".
- **Het rapport waarschuwde niet** bij D, E en F (rek 5,6 tot 8,5% van de hoogte, de grens is 10%). Met de standaardimport waarschuwt het wel bij E en F. Vertrouwen op het rapport is dus niet genoeg.
- **KayKit en Mixamo:** Knight en Xbot zelf bekeken, knie en schoen heel. De andere figuren volgens de oude tabel, niet opnieuw bekeken.
## A. dortus.com: alles zit in [m55-kniezin-2312.patch](m55-kniezin-2312.patch)
Gemaakt op `aedc6ec`, past ook op `1535905` (nieuwste HEAD bij afronden, `git apply --check` goed). LF, 6 bestanden, 12 regels. Niet voor 29c395e: M46 en M40 zijn sindsdien live.
| Plek | Nieuwe zin |
|---|---|
| `/click-bind/` vraag "Will it work on my model?" | ..., Click Bind weighted every vertex, and the raised arm and the leg followed the rig. With the knee bent about 80 degrees, the leg pinched just above the knee and the shoe tore. Expect some weight painting there, and check skirts and shoulders too. |
| `/click-bind/` blok Proof | In a deep knee bend the shoe still tore and the thigh flattened just above the knee. |
| `/click-bind/` "Most vertices without weight" | ..., so check the shoulders, fingers, knees and shoes. |
| `/click-bind/` grenzen, kop en tekst | **Knees, shoes and clean meshes.** On our three VRoid samples, the leg pinched just above the knee and the shoe tore when we bent the knee about 80 degrees. With the leg raised higher, the thigh went flat. The report does not always warn about this, so try a knee bend yourself. (ook de alt-tekst; het beeld zelf zegt al "shoe and knee deform") |
| Vergelijkpagina `automatic-weights-alternatives` | ..., every vertex got a weight, and the raised arm and the leg followed the rig. / **Where it falls short:** on those three avatars, bending the knee about 80 degrees pinched the leg just above the knee and tore the shoe. On other characters, some small parts needed touch-up, ... |
| Gids Bone Heat, Engels | On all three, a deep knee bend tore the shoe and flattened the thigh just above the knee, so you may still need to paint some weights. |
| Gids, Japans | このサンプル3体では、ひざを深く曲げると靴が裂け、ひざのすぐ上がつぶれました。 (en 肩、ひざ、靴、スカート) |
| Gids, Koreaans | VRoid 샘플 3개 모두 무릎을 깊게 굽히면 신발이 찢어지고 무릎 바로 위가 납작하게 눌렸습니다. |
| Gids, Chinees | 在 3 个 VRoid 示例角色上，膝盖弯得很深时，鞋子都撕裂了，膝盖上方的大腿也被压扁了。 |
## B. Winkels, live (curl 23 dec)
| Plek | Nieuwe zin |
|---|---|
| **Gumroad** "What we tested", VRoid (**zin V**) | **Three VRoid sample avatars** where Automatic Weights failed: every vertex got a weight, and the raised arm and the leg followed the rig. With the knee bent about 80 degrees, the leg pinched just above the knee and the shoe tore, so expect some weight painting there. |
| **Gumroad** "The shoe still tore when we bent the leg deeply." (**zin S**) | In a deep knee bend the shoe still tore and the thigh flattened just above the knee. |
| **BOOTH** 注意, VRoid | ...Click Bind ではすべての頂点にウェイトが入り、上げた腕と脚がリグについて動きました。ただし、ひざを約80度曲げると、3体ともひざのすぐ上がつぶれ、靴が裂けました。ひざ、靴、スカート、肩は確認して、必要ならウェイトを手で直してください |
| **BOOTH** testdeel | ただし、ひざを深く曲げると靴が裂け、ひざのすぐ上がつぶれました。(volgende zin blijft) |
| **Superhive** | 403, niet gekeken. De tekst van 16 dec bevatte de schoenzin: zin S, en zin V als de VRoid-zin er staat. |
## C. Concepten die klaarliggen
| Concept | Doen |
|---|---|
| **M46**, plakvelden in `keuring-m46m40-2312.md` | Blok 2: zin S. Samenvatting: "Raise an arm and pose your character on the rig you already have." (zonder "bend a knee", want daar staat geen grens bij). |
| **M11** itch (md en `itch-bind-def/plak.html`), **M14** Superhive (`1-beschrijving.html`), `bind-def/plak.html`, brontekst `ontwerp/winkelset/teksten/gumroad-bind-klaar.html` | Zin S en zin V. |
| **M14** `3-faq.txt` | ...every vertex got a weight, and the raised arm and the leg followed the rig. With the knee bent about 80 degrees, the leg pinched just above the knee and the shoe tore. On nine KayKit characters made of separate rigid pieces, the raised arm and bent knee followed the rig; other low-poly kits are not tested yet. |
| **CGDive v1c**, Results and limits | "The shoe still tore in a deep knee bend." wordt zin S. Laatste zin: "Expect some weight painting around shoulders, knees, skirts and shoes." Bijschrift bij het grenzenbeeld klopt al. V1 en v1b zijn vervangen door v1c. |
| **M2** itch-tools | We tried it on three VRoid sample avatars and nine KayKit characters: the raised arm and the leg followed the rig. On the VRoids, the knee and shoe still needed weight painting. (de KayKit-tekst bij GameDevDB blijft) |
| **M13** MODELING HAPPY | On three VRoid sample avatars the raised arm and the leg followed the rig, but bent knees and shoes still needed weight painting. Check shoulders and skirts too. |
| **M48** Spaans en Portugees | ES: En los 3 avatares de ejemplo de VRoid, al doblar mucho la rodilla se rompió el zapato y el muslo quedó aplastado justo encima de la rodilla. PT: Nos 3 avatares de exemplo do VRoid, com o joelho muito dobrado, o sapato rasgou e a coxa ficou achatada logo acima do joelho. |
| **M52** video, 5:45 | Deep knee bends still tore the shoe and flattened the thigh. Your character needs a rig that already fits. |
## Blijft staan
"Raise an arm, bend a knee and see your character strike its first pose": uitnodiging, de grens staat op dezelfde pagina. KayKit- en Mixamo-zinnen, ook op de Gumroad-bundel. "It also checks a raised arm and a bent knee, and tells you where a part stretches far": klopt boven de 10%.
**Niet gedaan:** Japans, Koreaans, Chinees, Spaans en Portugees niet door een moedertaalspreker gelezen. De pagina's met de patch zijn niet in een browser bekeken. Volgorde: laten keuren, dan site, Gumroad, BOOTH.
