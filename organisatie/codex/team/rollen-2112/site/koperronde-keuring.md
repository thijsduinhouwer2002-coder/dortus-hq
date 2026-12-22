# Keuring koperronde Click Joints (punten 2, 4, 5, 6, 7 en 9), di 22 dec 2026, 02:31 NL, aparte keurder

Patch A (`site/koperronde-live.patch`): **Akkoord: nee**. Eén moet-punt (M1). Wordt ja zodra M1 letterlijk is overgenomen, zonder nakeuring.
Patch B (`koperronde-codex-paginas.patch`): **Akkoord: ja**

Wat ik keurde: beide patches op dortus-site origin/main 8cb2007 (na `git fetch`). De werkmap v5-site2 is precies origin/main plus A plus B.

## Moet

**M1 (patch A, `click-joints/docs/index.html`, laatste knop, r619).** Na deze patch staat boven "30% off" en staan de Gumroad-links op $13.30 en $34.30, maar de laatste knop van de pagina blijft $19. Het script raakt alleen links naar Gumroad; deze knop gaat naar /click-joints/#pro. Zonder de patch waren alle prijzen op de pagina gelijk, dus de tegenspraak komt door de patch. GEZIEN op 1280 en 390 px met de klok op 22 dec.

Oud:
```
Click Joints Pro, $19 <span class="arrow" aria-hidden="true">&rarr;</span></a>
```
Nieuw:
```
See Click Joints Pro <span class="arrow" aria-hidden="true">&rarr;</span></a>
```
De rest van de `<a>` blijft gelijk. Klopt ook na 27 dec.

Patch B: geen moet-punten.

## Deel A: doet het wat beloofd is?

| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs, of wat het zou weerleggen |
|---|---|---|---|---|
| A1 | Beide patches passen los op origin/main, en B past ook na A. Geen CR-tekens | feit | hoog | `git apply --cached --check` op een lege index van 8cb2007 |
| A2 | HTML van alle 7 pagina's: geen verkeerd gesloten of open tags, geen dubbele id's | feit | hoog | eigen controle met html.parser. Geen volledige W3C-validatie |
| A3 | Kerstregel op docs en /avatar/ werkt: 1 regel per pagina, knoppen $13.30 en $34.30. Een open pagina springt op 27 dec 05:59Z terug naar $19 en $49; nieuw geladen na de grens ook. Uitzondering: M1 | feit | hoog | toets.js gelezen en gedraaid. Het script leest de tijd alleen met Date.now, en dat is wat de toets verzet |
| A4 | De kerstregel zelf blijft na 27 dec staan ("Dec 22–26"). Het script haalt hem niet weg, ook niet op / en /click-joints/ | feit | hoog | "regels":1 na de grens, zie K1 |
| A5 | Terugbetalen klopt. Gumroad Pro: "14-day money back guarantee" in de instelling en in de tekst, plus "Email us too". /click-joints/ zegt hetzelfde. "on Gumroad" staat er steeds bij, dus er is geen belofte voor Superhive | feit | hoog | curl 02:25 NL |
| A6 | De bundel geeft 30 dagen, Pro los 14. De nieuwe tekst verandert dat niet; het blijft punt 4 van de koperronde, voor de hoofdchat | feit | hoog | bundelpagina: "within 30 days" |
| A7 | terms.html: alleen een verwijzing. "Atlassian and Shopify apps" klopt met artikel 1 en 14 van dezelfde pagina. Geen nieuwe belofte, datum terecht ongewijzigd | feit | hoog | terms.html r60 tot 80 en r197 |
| A8 | Pasproef in Pro maakt de huidige gewrichtsvorm: **de redenering klopt voor 1.2.30** | feit (code gelezen, niet gedraaid) | hoog | zie hieronder |
| A9 | Sleeplink: 302 en dan 200, 71857 bytes, sha256 gelijk aan de naam, manifest 0.1.14. Letterlijk dezelfde link als op de pagina van Blender Extensions, en de API biedt ook 0.1.14 met dezelfde hash | feit | hoog | curl en API 02:25 tot 02:30 NL |
| A10 | Bijschrift pro-rig.jpg klopt: grijze testfiguur, "5.3.0" rechtsonder, "9 joints" in de lijst. Ouder dan 1.2.30: het bestand is van 20 nov (4095165, "Pro 1.1 (figuur uit rig)") en de gids articulated-figure noemt dezelfde lijst Pro 1.1 | feit | hoog | beeld bekeken, git log |
| A11 | Nieuwe links en ankers werken: #support en #compare bestaan en de pagina springt erheen op 1280 en 390 px. Mailto's kloppen | feit | hoog | eigen browserproef. De Superhive-link zelf niet geopend (geeft 403 op curl); het is hetzelfde productadres als in de live kerstregel |
| A12 | "$30" in plaats van "the difference ($30)" en "Both add-ons for $27" kloppen tijdens en na de actie | feit | hoog | koperronde punt 3 en 4 |

**A8, nagelopen in de zip van 1.2.30:**
- `betaald/testkaart.py` r115 en r117 roepen `click_joints.plaats` en `click_joints.plaats_scharnier` aan. Dat zijn dezelfde operators als de gewone knoppen, en `betaald/figuur.py` r123 en r127 gebruikt ze ook voor Figure from rig.
- `gewricht.py` rekent via `maat.py`, en `maat.py` r99 leest de instelling Opening: standaard 0,98. De 0,85 in `kies_auto` kiest alleen de kogelmaat.
- De V-spleet (Collar gap) staat standaard aan. Voor de staaf van 20 mm met kogel 12 mm kom ik met de regels van `zet_kraag` op wel een kraag (8,3 mm tegen 10,7 mm, winst boven de 2 mm).
- Er zit geen kant-en-klare STL in de zip. De regel in `van-claude.md` r914 ("de Pro-knop levert een strip-STL van 22 nov") klopt dus niet voor 1.2.30.
- Grens: de knop volgt de Opening en Collar gap die de koper zelf heeft ingesteld. Dat is hetzelfde gedrag als Place joint, dus de zin blijft waar.

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen botsing met de claimlijst. Bijschrift: verleden tijd, over dit ene figuur, met "Results vary by model" (A3). Fit test blijft Pro en de gratis strip blijft op pauze (B3). Geen "snap", "clicks" of "we printed" (C3) | feit | hoog | claimlijst A3, B3, C3 |
| B2 | "30% off on Gumroad and Superhive" voor Personal en Studio mag: GEZIEN om 00:05 NL, $13.30 en $34.30 | feit (log) | hoog | claimlijst E2 tot E5, geplaatst.md r957 |
| B3 | Eigen utm per pagina (medium docs en avatar, content docs-note en avatar-note) | feit | hoog | CLAUDE.md, Meten |
| B4 | Geen nieuwe persoonsgegevens: thijs@dortus.com stond al op de site | feit | hoog | harde regel 2 |

## Deel C: als koper bekeken (1280 en 390 px)

Geen zijwaartse overloop op alle bekeken pagina's. De kerstregel is goed leesbaar op beide achtergronden en de datum breekt niet af. Support en terms wijzen een koper nu meteen goed.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | "Support" (patch B) brengt je bij een blok met de kop "Dortus" | K2 | klein |
| C2 | Bij de bundel staat $27 nu drie keer in één blok | K3 | klein |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | A: 8, B: 8 | Zelfde stijl als de pagina's zelf. Vergeleken met de live kerstregel op https://dortus.com/click-joints/. Geen concurrent ernaast gelegd: dit zijn tekstherstellingen zonder nieuw beeld |
| Zou ik het zelf kopen? | A: 7 (8 na M1), B: 8 | A eindigt nu met een hogere prijs dan bovenaan |
| Zou Thijs er trots op zijn? | A: 7 (8 na M1), B: 8 | zelfde reden |

## Kan (mag later)

- **K1.** Zet docs en /avatar/ op de opruimlijst van 27 dec: de regel `sale-xmas` en `<script src="/sale-2212.js" defer></script>` weghalen.
- **K2 (patch B, `click-joints/index.html`, blok #support).** Kop `<h3>Dortus</h3>` wordt `<h3>Support</h3>`. En na de zin die eindigt op `GitHub</a>.`: ` Refund on Gumroad: within 14 days, email us your order number.`
- **K3 (patch A, click-bind).** `Both add-ons for $27.` wordt `Both add-ons in one purchase.`
- **K4 (docs, prijstabel r579).** `<th scope="row">Price</th>` wordt `<th scope="row">Regular price</th>`. De tabel houdt $19 en $49 tijdens de actie; zo klopt dat altijd.
- **K5 (support.html, FAQ).** Tussen de twee alinea's over terugbetalen zit een groot gat. Alleen uiterlijk.
