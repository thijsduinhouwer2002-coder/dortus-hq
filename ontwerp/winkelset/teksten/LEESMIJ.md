# Winkelteksten Click Joints Pro (V2, 22 dec 2026)
**CONCEPT.** Zelfde verhaal als `../landing.html`, korter, voor winkels zonder landingspagina. V1 keurde ze op 22 dec (`winkelset-teksten-keuring.md`); G1, G2, G3, S1 en B1 tot en met B3 zijn letterlijk verwerkt.

| Bestand | Plek | Let op |
|---|---|---|
| `gumroad-beschrijving.html` | Gumroad Pro, Description | blijft als vangnet achter de landingspagina |
| `gumroad-klaar.html` | Gumroad Pro, Description | **plakklaar**: zonder CONCEPT en zonder `[BEELD n]`; `<!-- HIER BEELD n -->` wijst de plek aan |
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
| gratis VRoid-figuur, `utm_source=gumroad-pro&utm_medium=free-kit&utm_campaign=free-kit-link` | "Want to see a result first?" |
| docs, `utm_source=gumroad-docs&utm_medium=winkel` | "Docs", onderaan |

Zonder utm: Digital Production en GitHub blijven. Nieuw: een gewone YouTube-link "Watch it work".

**Installeren en Quick Start:** kort onder de vier stappen, met link naar https://dortus.com/click-joints/docs/#first-figure . Daar staan installeren, VRoid-import, schalen, proefgewrichten, plaatsen en exporteren (GEZIEN met curl).
