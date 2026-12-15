STATUS: AANGEHOUDEN door hoofdchat 15 dec 20:55 (beeld toont gaten in nek en kraag, gescheurd haar: schrikt meer af dan het eerlijk maakt; tekst op BOOTH zegt de ruwheid al. Eerst Pro-uitvoer verbeteren (voxelgrens), dan nieuw eerlijk beeld). Was GEKEURD (keurder-eerlijk-hoofd: keuring nee 8/7/8, nakeuring 15 dec ja 8/8/8: commercie/plaatsrij/keuring-2026-12-16-eerlijk-hoofd.md). Hoofdchat plaatst.

# Eerlijk extra winkelbeeld: grijze Pro-uitvoer, hoofd en bovenlijf (di 15 dec 2026, agent eerlijk-beeld)

Waarom: het hoofdbeeld van Click Joints Pro (BOOTH, Gumroad, Superhive) toont kleur, opgeplakte ogen en gladde schaduw. Dat levert Pro niet (`commercie/plaatsrij/2026-12-16-booth-ja.md` sectie 2f). Dit extra beeld laat een koper zien wat hij echt krijgt: grijze delen, het gezicht zo ruw als de STL, de kogels van nek en schouders. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Beelden (`commercie/plaatsrij/eerlijk-hoofd/`)
| Bestand | Maat | Voor |
|---|---|---|
| `eerlijk-hoofd-ja-1200x1200.jpg` | 1200x1200 | BOOTH Pro 9296907 (zelfde maat als beeld 1 en 2 daar) |
| `eerlijk-hoofd-ja-1920x1080.jpg` | 1920x1080 | reserve; op BOOTH liever de 1200x1200 (Japans groter, advies nakeuring) |
| `eerlijk-hoofd-en-1920x1080.jpg` | 1920x1080 | Gumroad click-joints-pro (galerij 16:9) |
| `eerlijk-hoofd-en-2400x1200.jpg` | 2400x1200 | Superhive click-joints-pro (galerij 2:1) |
| `eerlijk-hoofd-en-1200x1200.jpg` | 1200x1200 | reserve (itch, socials) |

Label in beeld: "Actual Pro output, uncolored" / 「Proの実際の出力（色なし）」. Uitleg eronder: Pro 1.2.29, VRoid-voorbeeldavatar (CC0), 30 cm, Blender-render van de geëxporteerde delen zonder verf met platte schaduw, hoofd en armen 9 mm uit de kom om de gewrichten te tonen, gezicht, ogen en haarpunten worden ruwer (Make watertight bouwt het model opnieuw uit blokjes van ±0,5 mm; bouwlog: "Voxel raised to 0.51 mm"), kleur komt van filament of verf.

## Hoe gemaakt (GEZIEN, 15 dec)
1. `bouw_figuur.py` met `click_joints_pro-1.2.29.zip` (de huidige Pro) op AvatarSample_D (CC0, `dortus-uitgaven/werk-droomvideo/avatar_d.glb`), CJ_HOOGTE 300: FINISHED, 9 gewrichten, 10 delen; nek kogel 8,5 mm geplaatst, schouders 10,5 en 11,0 mm geplaatst. Log: `dortus-uitgaven/recept-video/eerlijk-hoofd/bouw-1229.log`, .blend daarnaast.
   `bouw_figuur.py` print sinds deze run ook de naam van de Pro-zip in de log (K3).
2. `commercie/filmpjes/recept/eerlijk_hoofd.py`: alleen de 10 delen van Pro, één grijs materiaal, elk vlak plat (geen use_smooth, geen Smooth by Angle), geen opgeplakte ogen, geen pose (de stand zoals Pro exporteert, armen uit). Hoofd en armen 9 mm verschoven (zoals de optie "uit elkaar" van Pro); de vorm van de delen is niet veranderd. Cycles 128 samples, AgX.
3. Breed (16:9, 2:1) apart gerenderd met SHIFT_X -0,36 (figuur rechts, linkerarm loopt naar de tekst, rechterelleboog in beeld).
4. `commercie/filmpjes/recept/opmaak_eerlijk_hoofd.py`: label en uitleg, maten zoals de huidige winkelbeelden (curl 15 dec: BOOTH 1024x1024 en 1024x576 verkleind uit 1200x1200 en 1920x1080, Gumroad 16:9, Superhive 1200x600 uit 2400x1200).

## Plaats per winkel (advies)
| Winkel | Plek | Waarom |
|---|---|---|
| BOOTH Pro 9296907 | **derde** (na beeld 1, de render op het bureau, en beeld 2, de voor/na) | Advies keurder (K4): de voor/na legt eerst uit wat Pro doet. De Japanse tekst zegt al 「画像はすべてBlenderのレンダー」 en blok 3 noemt het ruwere gezicht; BOOTH-kopers kijken de eerste 2 tot 3 beelden. Direct na de droom laten zien wat je echt krijgt voorkomt een teleurgestelde koper en een slechte review. |
| Gumroad click-joints-pro | **tweede** | Zelfde reden; Gumroad toont de galerij als schuifbalk, het tweede beeld zie je met één klik. |
| Superhive click-joints-pro | **achteraan** | Blender-kopers op Superhive kennen grijze meshes en lezen de specs; daar is het bewijs, geen waarschuwing. Uitgelicht beeld blijft de render. |

Hoofdbeeld (eerste) nergens vervangen: dit is een extra beeld, de droom blijft voorop.

## Keuring
Keurder: zie `commercie/plaatsrij/keuring-2026-12-16-eerlijk-hoofd.md`.
