# Winkelteksten Click Joints Pro (V2, 22 dec 2026)
**CONCEPT.** Zelfde verhaal als `../landing.html`, korter, voor winkels zonder landingspagina. V1 keurde ze op 22 dec (`winkelset-teksten-keuring.md`); G1, G2, G3, S1 en B1 tot en met B3 zijn letterlijk verwerkt.

| Bestand | Plek | Let op |
|---|---|---|
| `gumroad-beschrijving.html` | niet meer gebruiken | vervangen door de twee versies hieronder |
| `gumroad-klaar.html` | Gumroad Pro, Description | reserve, alleen als VRoid G toch afvalt |
| `gumroad-klaar-met-vroid.html` | Gumroad Pro, Description | **DEFINITIEF (22 dec 15:20)**, met VRoid G in de galerij; V1: ja na drie correcties, verwerkt |
| `superhive-product-page.html` | Superhive Pro, Product Page | geen winkellinks, geen terugbetaalzin (regel van Superhive niet nagekeken), 12 maanden updates |
| `itch-pro.html` | itch Pro, Description | geen actieregel: op itch is geen korting gezien. Studio staat op Gumroad |
| `booth-pro-ja.txt` | BOOTH Pro, 商品説明 | pas na 29 dec, eerst laten nalezen door iemand die Japans leest |

- `[BEELD n]` is het beeldnummer uit `winkelset-stijlgids.md`. Vervang het door dat beeld, of haal de regel weg als het beeld er niet is.
- De regel tussen `ACTIE START` en `ACTIE EINDE` gaat na 26 december weg. Bij Superhive eerst in Chrome zien dat de korting er echt op staat.
- Plak de HTML eerst in een bestand, open dat in de browser en kopieer de opgemaakte tekst naar de winkel. Zo blijven koppen en lijsten staan.

## Links op de live Gumroad-pagina (curl, 22 dec 13:25 NL) en waar ze blijven
Alle links met utm staan in `gumroad-klaar.html` met precies dezelfde meetgegevens.

| Link live | Nieuwe plek |
|---|---|
| docs, `utm_source=gumroad-pro-docs&utm_medium=winkel` | "Beginner guide", bovenaan |
| gratis versie, `utm_source=gumroad-pro-free&utm_medium=winkel` | "Try it free", bovenaan |
| docs, `utm_source=gumroad-quickstart&utm_medium=winkel&utm_campaign=pro` | "the guide shows every click", onder de vier stappen |
| gratis VRoid-figuur, `utm_source=gumroad-pro&utm_medium=free-kit&utm_campaign=free-kit-link` | "Want to see a result first?" (definitief) of onder "You know them" (reserve) |
| docs, `utm_source=gumroad-docs&utm_medium=winkel` | "Docs", onderaan |

Zonder utm: Digital Production en GitHub blijven. Het YouTube-blok blijft, onder de vier stappen.

**Installeren en Quick Start:** kort onder de vier stappen, met link naar https://dortus.com/click-joints/docs/#first-figure . Daar staan installeren, VRoid-import, schalen, proefgewrichten, plaatsen en exporteren (GEZIEN met curl).

Nieuw: `utm_source=gumroad-vroid&utm_medium=winkel&utm_campaign=pro`, van stap 1 naar https://dortus.com/click-joints/vroid/#blender . Die stap legt .vrm naar .glb en Bone Dir op Temperance uit, de stap erna de 30 cm (GEZIEN met curl, 22 dec 15:17 NL).

## Gumroad Pro: waar elk beeld komt (15:20 NL, kopersroute van N4)
**Galerij:** 1e (hond, VRoid G, robot) · 2 · 4 · 6 · 7 · 3 (VRoid G). Tot de blinde test gewonnen is, blijft het huidige hoofdbeeld op plek 1. **Beeld T vervalt overal.**
Commentaar in de HTML verdwijnt bij het plakken, dus gebruik deze lijst:

| In de beschrijving | Direct boven deze regel | Alt |
|---|---|---|
| 2, `2-1280x720.gif` | "3D renders of our own dog, robot and artist's mannequin." | `Animated 3D render: a dog, a robot, an artist's mannequin and a VRoid sample avatar come apart at their joints and go back together in a new pose` |
| 6, `6-1280x720.gif` (de GIF; in de galerij staat het stilbeeld) | "Recorded in Blender with our sample robot. Processing time cut. Colors only mark the parts." | `Blender recording: a robot with its rig, a click on Figure from rig, then the same robot in ten parts, each in its own color. Text: One button: Figure from rig.` |
| YouTube-blok (bestaand) | "Real screen recording in Blender. Processing time cut." | |
| 5, `5-1280x720.gif` | "3D render. A ball joint at the shoulder, a hinge at the knee." | `Animated 3D render: a shoulder ball joint tilts and a knee hinge bends, up close` |
| 8, `8-en-1920x1080.jpg` | "3D render. Pro placed nine joints on this sample robot." | `3D render: left the free version with one joint, right Pro with nine joints on the same robot` |

- **VRoid G:** 8 gewrichten, 9 delen, nek overgeslagen (`figuren/vroid-g.log`, Pro 1.2.30, Blender 5.3.0, 30 cm). Zeg nergens negen bij G. "9 of 9" gaat over een ander VRoid-figuur (D, van de gratis kit).
- **Beeld 2 moet G laten zien.** Alt, onderschrift en `bevries.py` gaan daarvan uit; de lus van 15:27 (`kijk5/2-1280x720.gif`) heeft haar, die van 15:09 (`bevries/`) niet. Komt ook VRoid F erin, dan `VRoid sample avatars`.
- **Beeld 6 als stilbeeld** (galerij, Superhive, bundel, landingspagina) heeft als onderschrift `Stills from a Blender recording with our sample robot. Processing time cut. Colors only mark the parts.` en als alt `Two stills from a Blender recording: a robot with its rig and the Figure from rig button, then the same robot in ten parts, each in its own color. Text: 1 Figure from rig. 2 See the ten parts. One button: Figure from rig.`
- **De editor kent alles wat erin staat:** genummerde lijst, cursief, opsomming, vet, koppen en links. GEZIEN in de broncode van Gumroad, `RichTextEditor.tsx`; niet live geprobeerd.
- **Landingspagina:** geen galerij, dus daar staan 1 (1e), 3, 4 en 7 ook in de pagina. `vul_in.py` kiest de VRoid-versie zelf: is link 3 leeg, dan komt de tekst zonder.

**Beloftes zonder eigen beeld, nagekeken:** "See the bend in degrees" staat in `KAART.md` ("met de buighoek in graden"). "Red means too far" staat niet in `KAART.md`, wel in de code (`eigenschappen.py`: "the parts that collide turn red") en in de docs. "Pose it on your desk" is de droomzin; `KAART.md` zegt "poseable 3D print figures".

## Alt-teksten voor het hoofdbeeld en 3
- **1e, het hoofdbeeld (V1: ja):** `3D render: a dog, a VRoid sample avatar and a robot side by side, each pulled apart at its joints. Text: Your character, made to pose. Blender add-on.` Onderschrift: `3D render. Our own dog and robot, with a VRoid sample avatar. Results vary by model.`
- **1d, alleen reserve zonder VRoid:** `3D render: a dog, a robot and an artist's mannequin side by side, each pulled apart at its joints. Text: Your character, made to pose.`
- **3:** `3D render: the same VRoid sample avatar in three poses: waving, hand on her hip, and one knee bent. Text: A new pose every day.`

`vul_in.py` kiest alt en onderschrift van beeld 1 en 2 zelf: met link 3 die van 1e, zonder link 3 die van 1d.

## Belasting, twijfel en links naar Pro (22 dec, uit `v1-kassa-2212.md`)
- **Btw-zin** (`Prices exclude tax. Sales tax or VAT is added at checkout where it applies.`) staat bij Gumroad Pro, bundel, gratis (bij Pro) en de landing. Hij staat buiten ACTIE START en EINDE, dus hij blijft na 26 dec.
- **Niet bij itch:** itch rekent btw standaard bovenop de prijs, maar bij "Direct to you" kan de verkoper dat uitzetten (GEZIEN met curl, https://itch.io/docs/creators/payments). Welke stand wij hebben, staat in onze itch-instellingen; dat is niet gezien.
- **Niet bij Superhive:** de pagina's geven curl een 403, dus niet nagekeken.
- **Links naar Pro** hebben altijd `option=` (Personal voorgekozen) en nooit `wanted=true`.
- **`landing.html` met de hand aanpassen.** Er is geen script meer dat hem opnieuw maakt.

## Voorstel BOOTH (Japans), niet doorgevoerd, geen moedertaalcontrole
Voor `booth-pro-ja.txt`, na 29 dec, als het hoofdbeeld 1e met VRoid G erop staat:

| Nu | Voorstel | Betekenis |
|---|---|---|
| `STLに色は付きません。` | `画像の色や目、服の模様は、画像のために付けたものです。STLに色は付かないため、プリント後に塗装してください。` | Kleuren, ogen en kledingpatronen zijn voor de beelden aangebracht. STL heeft geen kleur, dus schilder ze na het printen. |
| `VRoidのサンプルアバター（30 cm、Blender 5.3）では9か所すべてに関節が入り、10パーツになりました。` | `あるVRoidサンプルアバター（30 cm、Blender 5.3）では9か所すべてに関節が入り、10パーツになりました。画像のVRoidサンプルアバターでは8か所で、首には関節が入らなかったため、頭は動きません。` | Bij een VRoid-voorbeeld 9 van 9, tien delen. Bij de VRoid op de beelden 8; de nek kreeg geen gewricht, dus het hoofd beweegt niet. |

## Gumroad Free, bundel en profiel (22 dec, V1: ja, correcties verwerkt)
| Bestand | Plek | Let op |
|---|---|---|
| `gumroad-free-klaar.html` | Click Joints Free, Description | actieregel over Pro na 26 dec weg; naam en summary blijven zoals ze zijn |
| `gumroad-bundel-klaar.html` | Pose & Print Bundle, Description | geen korting op de bundel gezien ($27), dus geen actieregel |
| `gumroad-profiel-klaar.html` | profiel: bio bovenin het bestand, tekstblok onder de banner | nu staat er alleen een banner, geen tekst |

**Beelden** (commentaar verdwijnt bij het plakken; zet elk beeld direct boven deze regel):

| Pagina | Beeld | Boven de regel | Alt |
|---|---|---|---|
| Free | F1 | "3D render. One ball joint, placed with the free version" | `3D render: a robot with one ball joint open at the shoulder. Text: Add a ball joint. Free.` |
| Free | F2 | "3D render of our sample robot. 1: before." | `3D render in two steps: a robot, then the same robot with a ball joint in the shoulder. Text: Pick a spot. Place a joint.` |
| Free | F3 | "Recorded in Blender with the free version" | `Blender recording: placing a joint with the free version of Click Joints` |
| Free | 8 | "3D render. Free: one ball joint, placed by hand." | `3D render: a robot with one joint, marked Free, next to the same robot with nine joints, marked Pro. Text: Place joints manually. Or use your rig.` |
| Bundel | 6 (stilbeeld) | "Step 3 with Click Joints Pro." | `Two stills from a Blender recording: a robot with its rig and the Figure from rig button, then the same robot in ten parts, each in its own color. Text: 1 Figure from rig. 2 See the ten parts. One button: Figure from rig.` |
| Bundel | 5 | boven de kop "Is it right for your character?" | `3D render: close-up of a knee hinge and a shoulder ball joint` |

F3 en `tegel-bundel` bestonden om 14:45 NL nog niet. Zonder F3: laat het bijschrift van F3 weg. Op `tegel-bundel` staat een VRoid: alleen plaatsen als die gekeurd is.

**Links met utm die nu live staan, onveranderd overgenomen**

| Pagina | Link | Nieuwe plek |
|---|---|---|
| Free | Pro, `utm_source=gumroad-free` (met `option=`) | "Click Joints Pro", boven beeld 8 |
| Free | Pro, `utm_source=gumroad-free-gif` (met `option=`) | "See Click Joints Pro", onder beeld 8 |
| Bundel | Click Bind, `utm_source=gumroad-bundel-bind` | "What we tested" |
| Bundel | Pro, `utm_source=gumroad-bundel-pro` | "What we tested" |

Nieuw: `gumroad-free-docs` (gids op Free) en `gumroad-profiel` met campagne `profiel-free`, `profiel-pro` en `profiel-kit`.

**Fout op de live bundel:** daar staat dat Click Bind niet op Mixamo, Meshy of Tripo getest is. De Click Bind-pagina noemt vijf geteste Mixamo-figuren, ook van Meshy en Tripo. De nieuwe tekst volgt de Click Bind-pagina.
