# Kopersreis Pro rond het terugzetten van de sale (Iris, #725)

Vier ingangen tot het Gumroad-afrekenscherm, zonder te kopen, op telefoon (390 x 844) en laptop (1366 x 768), met Playwright. Script: `kopersreis-2dec/reis.js`, ruwe uitslag `kopersreis-2dec/uitslag-di1dec-1311.json`, schermbeelden in `kopersreis-2dec/` (`<tel|lap>-<ingang>-0` eerste scherm, `-2-gumroad`, `-3-afrekenen`).

## Deel 1: nulmeting di 1 dec ±13:10 NL (sale nog aan)

De opdracht is voor wo 2 dec ±00:39. Ik liep hem nu al, op twee manieren:
- **live**: de sites zoals ze nu zijn (sale nog aan);
- **na**: dortus.com zoals hij morgen wordt. Ik voegde de tak `claude/na-sale-2dec` (26b3b42) droog samen met de huidige main van de repo dortus (deae1d1) en draaide die lokaal. Gumroad, Extensions en Superhive zijn in beide gevallen live.

**Samenvoegen gaat schoon** (GEZIEN): main is sinds de plakkaart verschoven (42a11af werd deae1d1, met de 0.1.4-links in `click-joints/index.html`), maar git voegt automatisch samen, de 0.1.4-sleeplink blijft, en /yt en /click-joints tellen 0 salewoorden.

### Per ingang (GEZIEN, telefoon / laptop gelijk tenzij anders)

| Ingang | Tikken tot kassa | Prijs onderweg | Prijs in kassa | Salewoorden | Drempel |
|---|---|---|---|---|---|
| 1 /yt live | 2 | knop "$14.25 (was $19)" | US$14.25 (code CYBER25) | /yt 6, Gumroad 8, kassa 2 | na vannacht verlopen code in de link |
| 1 /yt na | 2 | knop "$19" in het eerste scherm | US$19 | /yt 0, Gumroad 4, kassa 0 | Gumroad-tekst tot Thijs stap 2 plakt |
| 2 /click-joints live | 3 (menu Pro, knop, I want this) of 2 met 7 tot 9 schermen scrollen | $19, "25% off" | US$14.25 | pagina 2, Gumroad 8, kassa 2 | idem |
| 2 /click-joints na | 3 of 2 met 6 tot 8 schermen scrollen | $19 | US$19 | pagina 0, Gumroad 4, kassa 0 | idem |
| 3 Blender Extensions | **3** (Gumroad, Personal kiezen, I want this) | geen prijs op Extensions | US$19 | Extensions 0, Gumroad 4, kassa 0 | **geen voorgekozen licentie: "Choose an option"** (#752) |
| 4 Gumroad gratis | **3** (Pro-link, Personal kiezen, I want this) | $0 en $19 | US$19 | gratis 2 (CYBER25-alinea), Pro 4, kassa 0 | **idem** (#752) |

Op Gumroad Pro telefoon staat Gumroads Subscribe-blok boven de producttitel; op de laptop zit de echte koopknop onder de vouw (y 1261 tot 1385 bij 768 hoog) en wordt de vaste knop bovenin bij het laden door de Subscribe-knop afgedekt (GEZIEN). Aangevuld in #616 (Bram).

### Controle-script nu (`winkel/controle-na-sale.sh`, 12:40 NL, GEZIEN)
FOUT op /yt, /click-joints, Gumroad Pro (tekst en salecover), Gumroad gratis en 11 YouTube-beschrijvingen; WACHT op Superhive; GOED op voorpagina, /click-cuts, /tt, Gumroad Click Cuts, Blender Extensions en 2 YouTube-filmpjes. Alles wat FOUT is, staat in `winkel/plak-na-sale-2dec.md` (stap 1 tot 4). De geplande Short EXUnYa1Bvvk (`marketing/wachtrij/2026-12-02-yt-short-pro-stl-stil.md`) heeft geen salewoorden en linkt naar `dortus.com/yt/` (GEZIEN).

### Wat al goed is na stap 1 (GEZIEN, lokaal)
/yt na de samenvoeging: kop, uitleg en de knop "Get Click Joints Pro, $19" in het eerste scherm op de telefoon, link met Personal voorgekozen en utm, kassa US$19 na 2 tikken. Let op: de pagina vloeit in; een schermbeeld vóór ±2 s is leeg of half doorzichtig (geen fout van de site).

### Drempels en eigenaar
1. **Extensions en Gumroad gratis zonder `option=`**: 1 tik meer, "Choose an option" als knoptekst. Issue **#752** (Bram).
2. **Gumroad-profielblok boven de koopknop** (telefoon en laptop): aangevuld in **#616** (Bram).
3. Alle salewoorden: al gedekt door de plakkaart van #723; geen nieuw issue.

## Deel 2: na het terugzetten (wo 2 dec, nog te doen)

Run van wo 2 dec ±00:39: eerst `bash producten/blender-gewrichten/winkel/controle-na-sale.sh`, dan `node producten/blender-gewrichten/kopersreis-2dec/reis.js <map> "live|3-|4-"` (de ingangen "na" vallen dan samen met "live"), en deze tabel invullen met de echte stand. Verwacht: overal 0 salewoorden, kassa US$19, Gumroad Pro-cover zonder sticker, Superhive WACHT tot en met wo 2 dec.
