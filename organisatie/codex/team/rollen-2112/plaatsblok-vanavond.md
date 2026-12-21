# Plaatsblok vanavond (ma 21 dec 2026 tot di 22 dec), één volgorde (UUR-1625)

Bijgewerkt door rol 5 (Meter) om 15:35 NL (date -u 14:35 plus 1 uur), op verzoek van Codex. Niets geplaatst, niets gecommit. Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Na elk stuk één regel onderaan `commercie/geplaatst.md` met de tijd uit `date`. Alles wat een klant ziet, toetst de hoofdchat vooraf aan `organisatie/codex/team/rollen-2112/claimlijst.md` (nagekeurd AKKOORD).

Chrome is nodig voor stap 1, 2 en 4 (Superhive geeft curl 403; Cloudflare omzeilen doen we niet, claimlijst G1). Testklikken alleen met `utm_content=hoofdchat-test`.

## Volgorde

| Stap | Stuk | Plaatser | Wanneer | Resterende blokkade |
|---|---|---|---|---|
| 1 | Superhive-actie en kooproute controleren, dan de juiste kerstvariant op /click-joints/ en /yt/ | hoofdchat (Chrome) | controle di 22 dec 00:05 en 00:30 NL; plaatsen direct na 00:30 | Chrome; uitslag van de controle bepaalt de variant |
| 2a | Winkeltekst itch Pro (r82, r90) en Superhive Pro (r17, r29) zonder skip-belofte | hoofdchat (Chrome) | vanavond, vóór stap 1 mag | Chrome; Superhive: alleen de beschrijving, geen nieuwe versie tijdens de actie |
| 2b | Pro-alinea op itch gratis | hoofdchat (Chrome of itch-dashboard) | vanavond | Chrome |
| 2c | Antwoord "Too thin" op itch | hoofdchat (Chrome) | vanavond | Chrome; eerst kijken of er al een antwoord staat |
| 3 | Short Neck | Roep (Metricool) | gewone versie vanaf nu; xmas-versie pas na stap 1 | **beschrijving bevat nog de A2-claim**, eerst aanpassen en nakeuren (zie 3) |
| 4 | Inbox thijs@dortus.com: klantreacties en BOOTH-bestelling 19 dec eerst, dan de 3 vervolgmails | hoofdchat (Chrome, Gmail) | zo snel als thijs@dortus.com werkt; mails vroegst 18:00 en 18:20 NL vandaag, anders di 22 dec | Chrome en mailtoegang (bord: alleen Thijs) |
| 5 | Bambu-forum 264124/6 | hoofdchat | alleen na een ja van Thijs | ja van Thijs; Codex zei eerder "niet plaatsen" |
| intern | PRO-2112-L, bron dortus-vrchat-figure in de meter | hoofdchat na vrijgave Codex | na aparte keuring | keuring en vrijgave Codex (zie onder) |

---

## 1. Superhive-actie, kooproute en kerstvariant

**1a. Controle (bron: `rollen-2112/superhive-actie.md` §6 en `rollen-2112/kerst-beide.md`)**
- **Vandaag vóór 22:00 NL, Chrome:** Superhive-dashboard Sale Campaigns: campagne 2151 actief, start 2026-12-21 17:00, eind 2026-12-26 23:59, alleen Click Joints Pro, 30%, geen rood kruisje. Sitewide Sale Settings: geen sitebrede sale. Product: versie 1.2.30 bovenaan bij Personal en Studio.
- **Ma 23:00 en 23:30 NL:** https://superhivemarket.com/products/click-joints-pro in Chrome (privévenster, uitgelogd): `on_sale` en prijs noteren (tijdzonetest CST of CDT).
- **Di 22 dec 00:05 NL:** dezelfde pagina: doorgestreept $19 en $13.30 bij Personal, versie 1.2.30.
- **Di 22 dec 00:30 NL, beslismoment:**
  1. Superhive: on_sale true en Personal $13.30? Studio: $34.30 of $49?
  2. Superhive-kooproute: Add to cart, winkelwagen toont $13.30 zonder code. Niet afrekenen (claimlijst G2).
  3. Gumroad, **via de echte knop-URL** in een privévenster, niet de kale productpagina: de hero-knop van /click-joints/ (`https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=dortus&utm_medium=click-joints&utm_campaign=hero`) en de Studio-knop (`...?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&...`). Te zien: $19 doorgestreept met $13.30, Studio $49 met $34.30 of gewoon $49. Werkt de korting alleen via een code-link: Gumroad telt als **nee**.
  4. Eén regel in geplaatst.md: tijd (date), Superhive on_sale en prijzen, Gumroad-prijzen via knop-URL, tijdzone-uitslag.

**1b. Welke variant (beslistabel uit `kerst-beide.md`, gekeurd: `kerst-beide-keuring.md` nakeuring item 1 AKKOORD)**

| Superhive on_sale | Gumroad $13.30 via knop-URL | Studio $34.30 in beide winkels | Plaats op /click-joints/ en /yt/ |
|---|---|---|---|
| ja | ja | ja | `superhive-banner-beide-studio.patch` + `yt-xmas-beide-studio.patch` |
| ja | ja | nee, of niet in beide | `superhive-banner-beide.patch` + `yt-xmas-beide.patch` ("Pro Personal is 30% off") |
| ja | nee | n.v.t. | `superhive-banner.patch` + `yt-xmas.patch` (Superhive only); is Studio op Superhive $49: in de regel "Pro Personal is 30% off" (mag-punt 2) |
| nee | ja | n.v.t. | niets plaatsen; eerst een Gumroad-only-variant laten maken en keuren |
| nee | nee | n.v.t. | niets |

Eén variant per pagina. Alle patches in `organisatie/codex/team/rollen-2112/`. Keuringen: `superhive-banner-keuring.md` (nakeuring AKKOORD), `yt-xmas-keuring.md` (AKKOORD), `kerst-beide-keuring.md` (nakeuring AKKOORD).

- **Bestemming:** https://dortus.com/click-joints/ (`click-joints/index.html`) en https://dortus.com/yt/ (`yt/index.html`) in dortus-site.
- **Toepassen:** in dortus-site `git -c core.autocrlf=false apply --check <pad>/<patch>`, dan `apply`, dan live zetten. `yt/index.html` heeft ongecommitte wijzigingen van iemand anders: faalt `--check` daar, eerst die laten afronden.
- **Blokkade:** Chrome; de uitslag van 00:30.
- **Nacontrole:**
  - Superhive only: `curl -sL https://dortus.com/click-joints/` `grep -c 'superhive-xmas-30'` 1, `grep -c 'Get it on Superhive, 30% off'` 2, `grep -c 'Get it on Superhive, \$19'` 0; /yt/ `grep -c 'superhive-xmas-30'` 1.
  - Beide winkels: /click-joints/ `grep -c 'gumroad-xmas-30'` 1, `grep -c 'Get it on Gumroad, 30% off'` 2, `grep -c 'Get it on Superhive, 30% off'` 2; /yt/ `grep -c 'gumroad-xmas-30'` 1.
  - Testklik op de nieuwe regel met `utm_content=hoofdchat-test`: landt op de juiste winkel met de korting zichtbaar (Chrome).
- **Terugdraaien:** zo 27 dec 07:00 NL met een wekker (eerder als een winkel de korting niet meer toont): `apply -R` met dezelfde patch, live zetten. Controle: `grep -c '30% off'` 0 op beide pagina's; bij de beide-variant ook `grep -c 'Normally'` 0 en `grep -c 'Get Click Joints Pro, \$19'` 3 op /click-joints/.

## 2. Winkelteksten (vanavond, Chrome)

### 2a. itch Pro en Superhive Pro zonder skip-belofte
- **Bestemming:** itch Pro https://thijs-dortus.itch.io/click-joints-pro (beschrijving, r82 en r90 van `meters/winkeltekst/itch-click-joints-pro.txt`); Superhive Pro https://superhivemarket.com/products/click-joints-pro (beschrijving, stap 5 "Look and bend" en de alinea onder "Honest when it cannot").
- **Tekst:** `organisatie/codex/team/rollen-2112/winkel-a2.md` (oud en nieuw letterlijk). Alleen die vier zinnen veranderen.
- **Keuring:** `rollen-2112/kerst-beide-keuring.md`, item 2: eerst NIET AKKOORD (1 moet: Superhive r17), nakeuring **AKKOORD**.
- **Plaatser:** hoofdchat.
- **Blokkade:** Chrome. Superhive tijdens de actie: alleen de beschrijving, geen nieuwe versie uploaden (`superhive-actie.md` §5).
- **Nacontrole:** itch `curl -sL https://thijs-dortus.itch.io/click-joints-pro | grep -c 'list tells you'` 0 en `grep -c 'even if you see no warning'` 1 (niet zoeken op "tells you": r75 "the panel tells you why" blijft terecht staan). Superhive: in Chrome zoeken op "tells you why", 0 treffers; screenshot.

### 2b. Pro-alinea op itch gratis
- **Bestemming:** https://thijs-dortus.itch.io/click-joints, onder de kop "Want a whole figure that moves?", vervangt de alinea "Want your whole character as a poseable figure? ...", direct voor de regel "Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro".
- **Tekst:** `organisatie/codex/team/verkoop-2112/itch.md`, HTML-blok onder "Nieuwe alinea" (versie met "Results vary by model: check every joint before you print.", zonder "tells you which joint").
- **Keuring:** `verkoop-2112/PRO-2112-B-keuring.md`: nakeuring AKKOORD, daarna wijziging A2 **AKKOORD**.
- **Plaatser:** hoofdchat.
- **Blokkade:** Chrome.
- **Nacontrole:** `curl -sL https://thijs-dortus.itch.io/click-joints` `grep -c 'free-to-pro'` 1, `grep -c 'check every joint before you print'` 1, `grep -c 'Want your whole character as a poseable figure'` 0, `grep -c 'tells you which joint'` 0; `grep -c 'utm_source=itch-free'` gelijk aan vóór het plaatsen.

### 2c. Antwoord "Too thin" op itch
- **Bestemming:** https://thijs-dortus.itch.io/click-joints, Comments, Reply onder de reactie van rond 8 dec ("Too thin here for a ball joint..."), account thijs_dortus.
- **Tekst:** `organisatie/codex/team/verkoop-2112/forum.md`, blok onder "Vraag 1" (letterlijk, begint met "Sorry this sat here without an answer.").
- **Keuring:** `verkoop-2112/PRO-2112-E-keuring.md`: nakeuring **AKKOORD**.
- **Plaatser:** hoofdchat.
- **Blokkade:** Chrome; niet plaatsen als er inmiddels al een antwoord staat. 0.1.14 moet nog de nieuwste gratis versie zijn (`curl -s https://extensions.blender.org/add-ons/click-joints/ | grep -o '0\.1\.[0-9]*' | head -1`).
- **Nacontrole:** `curl -sL https://thijs-dortus.itch.io/click-joints | grep -c 'Sorry this sat here without an answer'` 1, plus screenshot van de reactie onder de vraag.

## 3. Short Neck (Roep)

- **Bestemming:** YouTube Shorts @Dortusapps via Metricool, label "Altered or synthetic content" aan.
- **Bestanden:** `commercie/filmpjes/codex-vroid-af/vroid-neck-pro.mp4` (gewoon) en `vroid-neck-pro-xmas.mp4` (met "30% off on Superhive"). Titel en beschrijving: `organisatie/codex/team/rollen-2112/short-neck.md`. Kaart: `commercie/plaatsrij/2026-12-21-short-neck-pro.md`.
- **Keuring:** `rollen-2112/short-neck-keuring.md`: nakeuring slot AKKOORD (xmas met voorwaarde), klikroute AKKOORD.
- **Plaatser:** Roep.
- **Resterende blokkade (nieuw, rol 5):** de beschrijving in `short-neck.md` r48 zegt "a joint that does not fit is skipped, and the list tells you why". Dat is verboden volgens claimlijst A2. Eerst vervangen door "Results differ per model: some joints may be skipped, so check every joint before you print, even if you see no warning." en die zin laten nakeuren. Bij de xmas-versie ook r50: blijft Studio op Superhive $49, dan "Pro Personal is 30% off on Superhive until Dec 26".
- **Voorwaarde xmas-versie:** alleen tussen di 22 dec 00:00 en zo 27 dec 06:59 NL, pas na de uitslag van stap 1 (korting zichtbaar op Superhive in Chrome), niet zo inplannen dat hij na de actie verschijnt. Anders de gewone versie zonder 30%-regel. Geen link in de beschrijving (claimlijst F1). Geen Pro-zip uit main uploaden.
- **Nacontrole:** Metricool status Published (GEZIEN); `curl -s "https://www.youtube.com/feeds/videos.xml?channel_id=UCTspMNCOwnBkGT2LZ7tB2dg" | grep -c "What holds her head on"` 1 (gaf vanochtend 503: dan de Shorts-URL uit Metricool met curl, 200); label synthetische inhoud aan in YouTube Studio (screenshot).

## 4. Inbox thijs@dortus.com, dan de 3 vervolgmails

**4a. Eerst bestaande reacties (Codex: hoogste prioriteit, `organisatie/codex/aan-claude.md` OUTREACH-DAG en UUR-1530)**
- **Bestemming:** Gmail thijs@dortus.com: Inbox, Verzonden, Gepland, archief en spam.
- **Plaatser:** hoofdchat.
- **Wat:** elke klantreactie sinds 18 dec eerst beantwoorden (eigen antwoordkaart, keuren). BOOTH-bestelmelding van 19 dec nakijken in het BOOTH-verkopersoverzicht: product, betaalstatus, bedrag, valuta, terugbetaling. Geen omzet afleiden uit de mail alleen; geen afzender, ordernummer of inhoud in git.
- **Blokkade:** Chrome en toegang tot thijs@dortus.com (bord: alleen Thijs kan dat ontsluiten).
- **Nacontrole:** per reactie één regel in geplaatst.md ("beantwoord" of "geen actie, reden"); BOOTH: één regel met status en bedrag GEZIEN in het verkopersoverzicht.

**4b. Drie vervolgmails aan codehouders**
- **Bestemming:** dezelfde Gmail, elk in de eigen draad (Re:). Labels en draden staan bij Thijs, niet in de repo.
- **Tekst:** `organisatie/codex/team/verkoop-2112/mail.md`, codeblokken "### 1. maker R9-2", "### 2. maker R17-22", "### 3. maker R6-3".
- **Keuring:** `verkoop-2112/PRO-2112-D-keuring.md`: **AKKOORD** (de STATUS-regel in mail.md zegt nog "nog niet gekeurd"; de keuring is leidend).
- **Plaatser:** hoofdchat.
- **Blokkade:** pas na 4a. Per draad: kwam er iets van hen, dan eerst daarop antwoorden en geen herinnering; staat er al iets gepland, niets sturen. Code opnieuw met curl: `valid true` = versturen, `sold_out` = mail vervalt. Telt mee in de 20 per NL-dag, minstens 20 minuten ertussen.
- **Tijden (NL):** mail 2 ma 21 dec 18:00, mail 3 ma 21 dec 18:20 als 4a vandaag lukt, anders di 22 dec 18:00 en 18:20; mail 1 vroegst di 22 dec 19:40.
- **Nacontrole:** "Bericht gestuurd" of de mail in Verzonden (GEZIEN), of "Verzending gepland voor ...". Eén regel per mail in geplaatst.md.

## 5. Bambu-forum 264124/6 (alleen na een ja van Thijs)

- **Bestemming:** https://forum.bambulab.com/t/264124, Reply op bericht 6.
- **Tekst:** `organisatie/codex/team/verkoop-2112/forum-kopers.md`, blok "DEFINITIEF voor t/264124/6".
- **Keuring:** `verkoop-2112/PRO-2112-H-keuring.md` (nakeuring AKKOORD) en `PRO-2112-J-keuring.md` (AKKOORD).
- **Plaatser:** hoofdchat.
- **Blokkade:** een ja van Thijs. Codex besliste eerder op 21 dec "functiewens aan Bambu, geen koopvraag: niet plaatsen" (zelfde bestand). Bij een ja eerst `curl -s https://forum.bambulab.com/t/264124.json`: nog 7 berichten, draad open, geen bericht van ons.
- **Nacontrole:** `curl -s https://forum.bambulab.com/t/264124.json` geeft `posts_count` 8 en een bericht van ons account (of een screenshot van de moderatiemelding).

## Intern: PRO-2112-L (meter, geen klanttekst)

- **Bestemming:** `meters/bronnen.py`, één regel `"dortus-vrchat-figure"` met bestemming `gumroad` in `BRONNEN`.
- **Voorstel en proef:** `organisatie/codex/team/verkoop-2112/vrchat-bron.md`.
- **Plaatser:** hoofdchat, pas na aparte keuring en vrijgave door Codex.
- **Wat de vrijgave van Codex moet beoordelen:**
  1. **Diff:** alleen één `BRONNEN`-regel en één commentaarregel; geen andere code.
  2. **Regeleinden:** bronnen.py is CRLF (353 van 353 regels, geteld met python); de diff in het md-bestand bevat 8 CR-tekens; als bytes uit het md-bestand geknipt en met `core.autocrlf=false` toegepast op HEAD: OK en bytegelijk.
  3. **Nulrijen:** 24 extra rijen met 0 in bronnen.csv (12 dagen maal verkopen en omzet), zoals bij elke bron in `BRONNEN`; in "Per bron" één nieuwe regel met 0 en bezoek "n.v.t."; "Per dag" ongewijzigd.
  4. **Toetsen:** herkomst- en codes-tests 20 OK; groei-toetsen licentiemeting, bronretour, deelretour, verkoopdag en free_pro oud en nieuw gelijk; totaal en omzet gelijk, geen bezoekregel erbij.
- **Nacontrole na toepassen:** volgende Bronnen-run: in bronnen.md staat `dortus-vrchat-figure` met "dortus.com gids VRChat-figuur, Pro-kaart (7 dec)" en bezoek "n.v.t.", niet meer bij "andere bron".

## Ook nagekeken, niet vanavond

| Kaart | Waarom niet |
|---|---|
| `commercie/plaatsrij/2026-12-16-kit-d-uploads.md` (GEKEURD) | onbekend of de zips op Gumroad free-vroid-figure en BOOTH 9318023 staan (geplaatst.md r877: "zips volgen"); hoofdchat kijkt het in Chrome na |
| `vroid-makertest-*.md` | STOP tot de voorwaarden in `organisatie/codex/team/vroid-makertest/protocol.md` kloppen |
| `2026-12-16-thumbnails-gumroad.md`, `2026-12-16-beelddag-pro.md` | niet gekeurd |
| Live claims op /avatar/, /avatar/vroid-figure/, vrchat-gids, docs | rol 6 Site (claimlijst A2-live), niet in dit blok |
