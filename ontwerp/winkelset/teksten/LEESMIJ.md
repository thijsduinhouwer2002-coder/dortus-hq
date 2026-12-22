# Winkelteksten Click Joints Pro (V2, 22 dec 2026)
**CONCEPT.** Zelfde verhaal als `../landing.html`, korter, voor winkels zonder landingspagina. V1 keurde ze op 22 dec (`winkelset-teksten-keuring.md`); G1, G2, G3, S1 en B1 tot en met B3 zijn letterlijk verwerkt.

| Bestand | Plek | Let op |
|---|---|---|
| `gumroad-beschrijving.html` | niet meer gebruiken | vervangen door de twee versies hieronder |
| `gumroad-klaar.html` | Gumroad Pro, Description | **plakklaar, zonder VRoid-beeld** |
| `gumroad-klaar-met-vroid.html` | Gumroad Pro, Description | **plakklaar, met beeld 3**; alleen als de VRoid gekeurd is |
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
| gratis VRoid-figuur, `utm_source=gumroad-pro&utm_medium=free-kit&utm_campaign=free-kit-link` | "Want to see a result first?" (met VRoid) of onder "You know them" (zonder) |
| docs, `utm_source=gumroad-docs&utm_medium=winkel` | "Docs", onderaan |

Zonder utm: Digital Production en GitHub blijven. Het YouTube-blok blijft, onder de vier stappen.

**Installeren en Quick Start:** kort onder de vier stappen, met link naar https://dortus.com/click-joints/docs/#first-figure . Daar staan installeren, VRoid-import, schalen, proefgewrichten, plaatsen en exporteren (GEZIEN met curl).

## Gumroad: waar elk beeld komt (14:15 NL)
Commentaar in de HTML verdwijnt bij het plakken, dus gebruik deze lijst. Covers, in deze volgorde: 1 (nieuw: 1d, drie figuren), 2, 4, 5, 6, 7 (Before en After), T.

| In de beschrijving | Direct boven deze regel |
|---|---|
| 3 (alleen met VRoid) | "3D render. Colors and faces are painted on for these renders." |
| 6 | "Recorded in Blender with our sample robot. Processing time cut." |
| YouTube-blok (bestaand) | "Real screen recording in Blender. Processing time cut." |
| 5 | het citaat van Digital Production |
| T | "3D render. Our own robot, dog and artist's mannequin" |
| 8 | "3D render. Pro placed nine joints on this sample robot." |

- **Zonder VRoid** mag de VRoid ook niet in beeld 2 (de lus) en beeld T zitten. Kop op T wordt dan `Three sample figures. Nine joints each.`
- **Met VRoid** wordt de kop op T `Four sample figures. Up to nine joints each.` (V1; goud: `Up to nine`). Dat klopt bij elke uitslag van G tot 9.
- **De editor kent alles wat erin staat:** genummerde lijst ("Numbered list"), cursief, opsomming, vet, koppen en links. GEZIEN in de broncode van Gumroad, `RichTextEditor.tsx`; niet live geprobeerd.
- **Landingspagina:** `vul_in.py` kiest de VRoid-versie zelf: is link 3 leeg, dan komt de tekst zonder.

## Alt-teksten voor 1d en 3 (CONCEPT, V1 moet ze nog keuren)
- **1d zonder VRoid:** `3D render: a dog, a robot and an artist's mannequin side by side, each pulled apart at its joints. Text: Your character, made to pose.`
- **1d met VRoid:** `3D render: a dog, a VRoid sample avatar and an artist's mannequin side by side, each pulled apart at its joints. Text: Your character, made to pose.`
- **3:** `3D render: a VRoid sample avatar in a pose`
- **Onderschrift 1d op de landingspagina, zonder:** `3D render. Our own dog, robot and artist's mannequin. Results vary by model.` **Met:** `3D render. Our own dog and artist's mannequin, with a VRoid sample avatar. Results vary by model.`

`vul_in.py` kiest alt en onderschrift zelf. De volgorde hond, midden, pop komt uit `reeks.json`; wijzigt die, pas dan de alt aan.
