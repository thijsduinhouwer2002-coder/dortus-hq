# Winkelset: plaatsplan · V5, 22 dec 2026, bijgewerkt 17:06 NL

**Stand 17:06.** Live: dortus.com, Gumroad Pro, Superhive Pro, Gumroad gratis. Klaargezet in `dortus-uitgaven/winkelset-2212/`: `profiel-def`, `itch-pro-def`, `itch-free-def`, `bundel-def` (de twee tegels wachten op N4 in `wacht-op-keuring/`). Elke map heeft de beelden, `sha256.txt`, `plak.html` met `@@BEELDn@@` op de plek van elk beeld, en `beelden.txt` (plek, bestand, alt). Opnieuw maken: `python winkelset-controle-winkels.py maak <winkel> <map winkel> <nieuwe map>`. Oude pagina's: `oud-live/teksten-1700/`, voor Gumroad gratis `teksten-1415/`.

**Stand 15:35, besluiten van de hoofdchat (15:22)**
- **Hoofdbeeld is `1e` (hond, VRoid G, robot), in alle winkels.** Won de blinde test ronde 3, twee keer plek 1. Uitzondering: de gratis versie houdt `F1`, want `1e` laat Pro zien.
- **N4 zegt ja op Gumroad Pro (16:14):** galerij `1e`, `2` (GIF), `4` **stil**, `6` stil, `7`. Beeld `3` en de herstelde GIF van `4` komen erbij na een eigen keuring. In de tekst `2`, `6`, `5`, `8`. Tekst: `gumroad-klaar-met-vroid.html`. `T`, `1b` en `1c` vervallen; `1d` is alleen nog reserve.
- **VRoid G: 8 gewrichten, 9 delen, nek overgeslagen.** Nergens negen of tien bij G.
- **De gratis kit is figuur D.** Zijn huidige beelden blijven staan en de tegel "Free VRoid figure STL" vervalt voorlopig.
- **Ja van Thijs op het verwijderen is er** (14:59, `besluiten.md`): alleen de 74 uit `winkelset-weg-lijst.md`, en pas als het nieuwe beeld klaar en gekeurd is. De aantallen veranderen niet door deze besluiten.
- **Eerst Gumroad Pro helemaal, openbaar gecontroleerd. Daarna pas Superhive en dortus.com** (UUR-1405). Niet vóór 17:00.
- **De sitepatch is weer één patch** (deel 3), want op beide delen staat nu G.

**Niets geplaatst, niets live gezet.** Nieuwe beelden komen uit `dortus-uitgaven/winkelset-2212/winkel/`. Namen volgen `ontwerp/winkelset/reeks.json` en `opmaak.py`: stil is `<beeld>-<taal>-<formaat>.jpg`, bewegend is `<beeld>-<formaat>.gif`.
**Terug kan altijd:** de oude beelden staan in `dortus-uitgaven/winkelset-2212/oud-live/`, 324 regels in `lijst.csv`. Onder "weg" staat steeds de naam van de kopie.

## 0. Vóór de eerste klik
1. **Ja van Thijs op verwijderen: er**, 22 dec 14:59. Geldt alleen voor de 74 uit `winkelset-weg-lijst.md`.
2. **Alle beelden van één winkel klaar en gekeurd**, inclusief blinde test op beeld 1 en F1. Begin niet aan een winkel met een halve set.
3. **Vaste werkwijze per winkel (deel 2, 4, 6 en 7):**
   - a. Kopieer de gekeurde beelden van die winkel naar een eigen map, `winkelset-2212/<winkel>-def/`. Daar verandert niets meer aan. Hieronder heet die `<map>`.
   - b. `python winkelset-controle-winkels.py vooraf <winkel> <map>`. Alleen verder bij GOED.
   - c. Verse kopie van de oude pagina bewaren. Dan pas wisselen.
   - d. Na het opslaan `python winkelset-controle-winkels.py live <winkel> <map>`, met dezelfde opties.
   - Winkels: `free`, `bundel`, `profiel`, `itch-pro`, `itch-free`, `superhive`. Opties: `--zonder-3`, `--vier gif` (itch, als de nieuwe GIF gekeurd is), `--zonder F3`, `--na-actie`.
4. **Niet plaatsen tussen 15:30 en 17:00 NL.** Om 16:00 komt de Short Neck Pro live en stuurt bezoekers naar de winkels.

## 1. Gumroad Pro
Hooguit 8 covers, nu 7, straks 5 (of 6 met beeld 3). Tekst: `teksten/gumroad-klaar-met-vroid.html`. `<map>` is de bevroren map `winkelset-2212/gumroad-def/`.

| Plek | Bestand | Moet te zien zijn |
|---|---|---|
| Cover 1 | `1e-en-1920x1080.jpg` | hond, VRoid G en robot naast elkaar, kop eronder; hoofd van G vast |
| Cover 2 | `2-1280x720.gif` | de lus, met VRoid G erin |
| Cover 3 | `4-en-1920x1080.jpg` | robot met gebogen knie, labels Elbow en Knee. **Niet** `4-1280x720.gif`: die is afgekeurd, de robot springt |
| Cover 4 | `6-en-1920x1080.jpg` | stilbeeld van de echte opname, de knop Figure from rig |
| Cover 5 | `7-en-1920x1080.jpg` | robot heel en in tien delen, **Before** en **After** |
| Cover 6, later | `3-en-1920x1080.jpg` | drie houdingen van G, met "VRoid sample avatar. Pro placed 8 joints on it and skipped the neck." |
| Tegel | `tegel-pro-en-1200x1200.jpg` | robot open |
| Tekst, van boven naar beneden | `2`, `6`, YouTube-blok, `5-1280x720.gif`, `8-en-1920x1080.jpg` | plek en alt staan in `teksten/LEESMIJ.md` |

**Beelden alleen uit `winkel/`.** In de proefmappen staan oude versies met dezelfde naam.
**Beeld 3 of de GIF van 4 later toevoegen:** opnieuw bevriezen met `--vervang`, dan alleen die cover erbij of wisselen, opslaan en de live-controle draaien. De tekst verandert niet.

**Weg:** alle zeven oude covers, de oranje tegel, de oude beschrijving en twee schermbeelden. Kopie in `oud-live/gumroad/`. Cover 4 heeft het **bureau**.

### Stap I. Klaarleggen, bezoekers merken niets
1. Na de keuring: `python bevries.py maak --zonder-3 --gekeurd "N4 16:14, V1 16:20"` in `ontwerp/winkelset`. (Later: zonder `--zonder-3`, of met `--vier gif`, en dan met `--vervang`.) Dan `python winkelset-controle-gumroad.py vooraf <map>`. Pas verder bij **GOED** van allebei, en bekijk elk beeld zelf op volle grootte en op 390 breed. Vlak voor het plaatsen nog `python bevries.py controleer`.
2. Bewaar de oude tekst: `curl -s https://duinhouwer8.gumroad.com/l/click-joints-pro.json > oud-live/gumroad/pro-oud.json`. Een kopie van 14:15 ligt al in `oud-live/teksten-1415/`, ook van itch, BOOTH en de andere Gumroad-producten. Doe het vlak voor de wissel nog een keer, dan is het de laatste stand.
3. Open het tekstbestand uit de bevroren map in de browser, klaar om te kopiëren.
4. Sluit andere zware programma's en wacht tot er niets meer rendert. De editor liep op 21 dec drie keer vast.

### Stap II. Proef van één minuut: wanneer wordt een cover openbaar?
Upload `1e` in de editor en klik **niet** op Save. Draai `python winkelset-controle-gumroad.py tel`.
- **Nog 7 covers:** manier A. Laat `1e` staan en ga door met stap III manier A, alles in één keer opslaan.
- **8 covers:** manier B. Covers zijn meteen openbaar. Sleep `1e` meteen naar plek 1 en ga door met stap III manier B.

### Stap III, manier A: niets is zichtbaar tot Save
1. Beschrijving: alles selecteren, nieuwe tekst plakken, de beelden op hun plek uploaden, het YouTube-blok onder de vier stappen laten staan. Koppen, lijsten en links nakijken.
2. Covers: zeven oude weg, de andere nieuwe erin, volgorde volgens de tabel.
3. Tegel vervangen. Titel, prijs, opties en bestanden niet aanraken.
4. Eén keer **Save changes**, wachten op "Changes saved!". Kopers niet mailen als hij dat vraagt.
5. Controle, stap IV.

### Stap III, manier B: covers meteen zichtbaar, tekst pas na Save
De tekst gaat eerst klaar, zodat het gemengde stuk zo kort mogelijk is.
1. **Beschrijving** plakken met de beelden en het YouTube-blok. **Nog niet opslaan.**
2. Kijk of de tekst nog in de editor staat na de upload van `1e`. Is hij weg, dan eerst de tekst plakken en opslaan, daarna pas de covers.
3. Oude covers 4 (bureau), 5 en 6 weg. Nu 5, met de nieuwe vooraan.
4. Upload de drie volgende: `2`, `4` (stil) en `6`. Nu 8.
5. **Save changes.** Tekst en bovenkant zijn nu nieuw.
6. De laatste vier oude weg: 1, 2, 3 en 7. Nu 4, alles nieuw.
7. Upload `7`. Nu 5. Doet `3` mee, dan die ook. Tegel vervangen. **Save changes.**
8. Controle, stap IV.

Het gemengde stuk is stap 3 tot 6, een paar minuten. Van 17 tot 21 dec waren er 67 bezoeken voor al onze Gumroad-producten samen, ongeveer 13 per dag. De kans dat iemand net dan kijkt is klein (GOK: 5% bij vijf minuten). Nooit het product op onzichtbaar zetten: dan werkt de kooplink niet.

**Loopt de editor vast?** Eerst `python winkelset-controle-gumroad.py tel` draaien om te zien wat er echt staat. Pagina herladen, verder bij de eerste stap die nog niet klopt. Niets dubbel uploaden.
**Terug naar oud?** Oude covers uit `oud-live/gumroad/` in dezelfde volgorde, tekst uit `pro-oud.json`.

### Stap IV. Controle met curl
`python winkelset-controle-gumroad.py live <map>`, met dezelfde map. Uitgang 0 is goed. Het script kijkt of:
- de covers precies de bevroren set zijn (het script leest `lijst.json` uit `<map>`) en elke cover **precies ons bestand** is, op de goede plek, met `1e` vooraan;
- de beelden in de tekst de goede zijn en in de goede volgorde staan, en het YouTube-blok er nog is;
- er geen oude cover, tegel of oud schermbeeld meer staat;
- elke alinea en elke link uit het tekstbestand op de pagina staat, zonder CONCEPT, BEELD of door V1 afgekeurde woorden;
- prijs $19, Personal en Studio, XMAS30 en de kortingsregel kloppen.

Getest met een nagemaakte pagina: de goede geeft GOED, en zes met elk één fout (volgorde, ander hoofdbeeld, alinea, beeld weg, link, T erbij) geven FOUT. Past Gumroad een beeld bij het uploaden zelf aan, dan meldt hij "is niet precies": dan met het oog vergelijken.
**Daarna zelf kijken**, in een venster zonder inlog, op 1366 en 390 breed: speelt de lus, staat de knop goed, is de tegel op het profiel nieuw? Klik één keer door tot het scherm vóór betalen.

De aparte landingspagina wacht: publiceren vraagt gumroad-cli met toestemming van Thijs.

## 2. Superhive Pro (hoofdchat, in Chrome; curl geeft 403)
Beelden 2400x1200, alleen stil. Tekst: `teksten/superhive-product-page.html`. **Galerij en tekst worden los opgeslagen.** Een paar minuten nieuwe galerij met oude tekst is dus niet te vermijden; deze volgorde houdt dat kort en laat nergens een leeg vak.

| Plek | Nieuw | Weg (kopie in `oud-live/uit-repo/`) |
|---|---|---|
| Uitgelicht | `1e` | `superhive-pro_uitgelicht_Superhive-r2.jpg` |
| Galerij, na de film | `3`, `4`, `7`, `5`, `6`, `8` (N4, 16:22) | `..._vergelijk-r2-2400.jpg`, `..._detail-r2-2400.jpg`, r7 (1501720), oude omslag achteraan (1514974, **bureau**) |
| Film | blijft `Yte--ysR1ZI` | geen |

In de tekst:

| Plek in het tekstbestand | Bestand |
|---|---|
| [BEELD 2] | `4-en-2400x1200.jpg`, want een GIF kan hier niet |
| [BEELD 3] | `3-en-2400x1200.jpg` |
| [BEELD 7], [BEELD 5], [BEELD 6], [BEELD 8] | het beeld met dat nummer |

**Klaarleggen**
1. **Map staat klaar: `winkelset-2212/superhive-def/`**, zeven beelden uit `winkel/` (16:38), alle door N4 goedgekeurd in dit formaat, met controlegetallen in `sha256.txt`. Vooraf-controle: GOED. Vlak voor het plaatsen nog eens: `python winkelset-controle-winkels.py vooraf superhive <map>`.
2. **Oude tekst staat klaar: `oud-live/superhive/product-page-1635.html`**, gelijk aan de editor (lengte en controlegetal kloppen). Ook de drie winkelbeelden uit die tekst staan daar. Documentation en FAQ wijzigen niet, dus daar is geen kopie van.
3. Schrijf de volgorde van de galerij op en noteer elk `productimage`-nummer dat in de oude Overview staat (1501720, 1471475 en 1493039). Leg de vijf oude beelden naast onze kopieën. Klopt er een niet: eerst downloaden.
4. Korting is om 16:34 gezien ($13.30 en $34.30), dus de actieregel mag erin.

**Wisselen**
1. Galerij: nieuwe beelden erin, `1e` als uitgelicht, `vergelijk`, `detail` en de oude omslag eruit. **r7 (1501720), en 1471475 en 1493039 als die er nog staan, blijven nog even, achteraan.** Opslaan: "Image Gallery saved."
2. Zet de adressen van de nieuwe beelden in `adressen.txt`, per regel `4 https://assets.superhivemarket.com/...`, voor 3 tot en met 8. Maak dan de plakklare HTML:
   `python winkelset-controle-winkels.py plak superhive adressen.txt superhive-plak.html` (staat de korting er niet: ook `--zonder-actie`). Het zet de beelden met alt-tekst op hun plek en weigert als er een ontbreekt.
3. Product Page: hele tekst vervangen door die HTML, opslaan: "Product Page saved." Titel, prijs, opties en bestand niet aanraken.
4. Bekijk de openbare pagina: laden alle beelden in de tekst? Dan pas r7 en de andere achterblijvers uit de galerij, opslaan.

**Documentatie en FAQ:** geen nieuwe tekst en geen wissel. Op 22 dec 05:06 bijgewerkt en gekeurd. Kijk alleen of er een oud beeld in staat en of niets de nieuwe pagina tegenspreekt (25 cm, 4.5 of nieuwer).

**Controle in Chrome**
- [ ] venster zonder inlog: uitgelicht is nieuw, galerij is 6 plus de film, geen bureau
- [ ] elk beeld in de tekst laadt, nergens [BEELD, CONCEPT of ACTIE
- [ ] prijs, korting, Personal en Studio als ervoor; de film speelt
- [ ] 1366 en 390 breed; zoekkaart van Superhive toont het nieuwe beeld (kan later komen)
- [ ] zichtbare paginatekst opslaan en `python winkelset-controle-winkels.py live superhive <map> --pagina <bestand>`: elke alinea nagelopen

**Terug:** oude HTML plakken en opslaan, oude beelden uploaden, uitgelicht terug, opslaan. Oude beelden krijgen een nieuw adres: zet dat ook in de oude Overview.

## 3. dortus.com, één patch
`winkelset-site-g.patch`, past op `dd046d5` (origin/main, 15:25), 0 kerstregels geraakt. De losse robotpatch is vervallen. Eén commit, dus met git terug te draaien. Kan pas als `1e` (Engels en Japans) en `3-en-800x1000.jpg` klaar en gekeurd zijn.

| Wat | Waar |
|---|---|
| Deelbeeld `1e-en-1200x630.jpg` | 9 pagina's |
| Hoofdbeeld van de filmpjespagina's, uit dezelfde bestanden als het makerspakket | /yt/ en /tt/ |
| Makerspakket, zes beelden van `1e` en de zip | /click-joints/creators/ |
| `vroid-pose.jpg` wordt beeld `3` | 10 pagina's, Engels, Japans, Koreaans en Chinees |

**Opdrachten in volgorde (Git Bash).** Voorwaarde: N4 zegt ja op `1e` en `3`. Stop bij de eerste die niet klopt.
```bash
SITE=C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/site-winkelset-g
ROL=C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112
SET=C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212

# 1. schoon beginnen op de nieuwste versie; status moet leeg zijn
git -C "$SITE" fetch origin && git -C "$SITE" status --short && git -C "$SITE" checkout --detach origin/main
# 2 en 3. patch, beelden en controle in één keer; moet eindigen op GOED
python "$ROL/winkelset-site.py" klaar "$SITE" "$SET/winkel"
# 4. in een tweede venster (blijft draaien, stop met Ctrl+C): zelf kijken op 390 en 1366 breed, http://localhost:8123/yt/ enzovoort
python -m http.server 8123 --bind 127.0.0.1 -d "$SITE"
# 5. commit; de eerste regel moet leeg zijn (geen nieuwe of verwijderde bestanden)
git -C "$SITE" status --short | grep -v '^ M'
git -C "$SITE" add -u
git -C "$SITE" commit -m "Winkelset: nieuw hoofdbeeld, VRoid G en eerlijke teksten" -m "Co-Authored-By: Claude Code <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RMWUyfkV7ZfHE5b4CxW85s"
# 6. push; weigert git, dan is de site intussen gewijzigd: niet forceren, opnieuw vanaf 1
git -C "$SITE" push origin HEAD:main
git -C "$SITE" ls-remote origin main && git -C "$SITE" rev-parse HEAD
# 7. live-controle met curl, elk gewijzigd bestand byte voor byte; na een paar minuten herhalen tot GOED
python "$ROL/winkelset-site.py" live "$SITE"
```
**Terug:** `git -C "$SITE" revert --no-edit HEAD && git -C "$SITE" push origin HEAD:main`, dan opdracht 7.

- **Bekijken:** /yt/, /tt/, /click-joints/, /click-joints/creators/, /click-joints/vroid/, /click-joints/merch/, /avatar/, /avatar/vroid-figure/, /avatar/free-kit/, /click-bind/, één gids, /ja/avatar/, /ja/click-joints/vroid/, /ja/click-joints/merch/, /ko/avatar/, /zh-hans/avatar/, /zh-hant/avatar/.
- **Is de sitemap weg?** `git -C C:/Users/thijs/Projects/dortus-site worktree add --detach <map> origin/main`. Niet werken in `dortus-site` zelf: die map loopt 34 commits achter en heeft wijzigingen van een ander.
- De oudere map `site-winkelset` heeft nog de robotversie: niet gebruiken.
- Browsers en GitHub Pages bewaren bestanden 10 minuten. Zie je zelf nog het oude beeld, wacht dan even.

4. **Tot dit live is, blijft het bureau op 12 plekken staan** via `vroid-pose.jpg`.
5. De drie witte beelden van D blijven: rond de twintig pagina's gebruiken ze als testbewijs van D.

**V1 zegt ja op de tekst** (nakeuring, `winkelset-teksten-keuring.md` onderaan), ook op de link `Free kit (the one in school uniform)`. De patch wacht alleen nog op de beelden `1e` en `3`.

**/yt/ en /tt/**, waar kijkers van filmpjes binnenkomen: `1e` bovenaan (breed op de computer, vierkant op de telefoon), de schermopname `pro-rig.jpg` lager bij de lijst, en de Blender-versie bij de prijs. Zinnen van V1 (15:50). `/ja/avatar/` kreeg de schermopname van `/ja/click-joints/vroid/` erbij; de versie stond er al.

**Ook verwerkt, allemaal ja van V1 (16:00-keuring):** kop, alinea, meta description en lijstregel over eindstops op /tt/ (die laatste ook op /yt/), de openingszin "Your avatar, your game hero, your own design: in parts that move." op beide, de twee X-teksten en de regel over de beelden op /click-joints/creators/, en de twee kan-punten op /click-joints/prints/ en /click-joints/gids/ai-3d-model-poseable/.

**Belasting (V1, `v1-kassa-2212.md`):** 29 pagina's kregen bij de koopknop "Prices exclude tax. Sales tax or VAT is added at checkout where it applies.", of de Japanse, Koreaanse of Chinese vorm (geen moedertaalcontrole). De zin noemt geen bedrag, dus klopt ook tijdens de korting. Home, /click-joints/, /yt/, /ja/avatar/ en de Duitse, Spaanse, Franse, Portugese en Indonesische pagina zeiden het al. Bewust niet: /click-joints/creators/ (teksten voor affiliates), /click-joints/prints/ (waarde van een prijs) en /ja/click-joints/vroid/ (koopknop is BOOTH in yen).
**Koopknoppen:** nergens `wanted=true`. Zonder voorgekozen versie waren er 8: de knop op /click-joints/press/ en 7 adressen in de gegevens voor zoekmachines. In de patch hersteld. Los nakijken: `python winkelset-site.py kassa <sitemap>`.

**Alt van `1e`** eindigt overal op "Text: Your character, made to pose. Blender add-on." Dat klopt alleen met de versie met "Blender add-on" bij het logo (`winkel/`, 16:11; de staande versie is daar nieuwer dan in `kijk6/`). Beeld en tekst dus samen plaatsen.

**Pagina's met `figuren-2.jpg` en `kit-d.jpg`:** de tekst klopt, want beide tonen D (10 delen, 9 gewrichten). Dat `kit-d.jpg` nog een korte broek toont, staat er al bij.

Tweede ronde, zelfde dag of later: `og-2026-12.jpg` (EN en JA), `figuren-2.jpg`, `home-joints.mp4`, `gratis-vs-pro.*`, `kit-d.jpg`, `pro-rig.jpg`, `bend.jpg`, `panel.jpg`, `poster-1200.jpg` en het perspakket.

## 4. Gumroad Free, daarna het profiel
Welke manier (A of B) Gumroad volgt, weet je uit de proef bij Pro, deel 1 stap II.

### Free
| Plek | Nieuw | Weg (kopie in `oud-live/gumroad/`) |
|---|---|---|
| Cover 1 | `F1-en-1920x1080.jpg` | `click-joints-free_cover-1.jpg` (**bureau**) |
| Cover 2 | `F2-en-1920x1080.jpg` | `click-joints-free_cover-2.jpg` |
| Cover 3 | `F3-960x540.gif` | |
| Cover 4 | `8-en-1920x1080.jpg` | |
| Tegel | `tegel-free-en-1200x1200.jpg` | was er niet |
| Tekst | `teksten/gumroad-free-klaar.html`, met F1, F2, F3 en 8 | oude tekst met cover 2 erin |

Zet elk beeld direct boven zijn onderschrift; plek en alt staan in `teksten/LEESMIJ.md`.
1. Vooraf-controle `free`. Is F3 er niet: `--zonder F3`, en laat in de tekst het onderschrift "Recorded in Blender with the free version..." weg. Free kan dan gewoon door.
2. Verse kopie: `curl -s https://duinhouwer8.gumroad.com/l/click-joints-free.json > <kopiemap>/free-oud.json`.
3. Beschrijving vervangen, beelden erin. Nog niet opslaan.
4. Nieuwe covers erbij, F1 vooraan. Er is ruimte (hooguit 8), dus nooit leeg. Dan de twee oude weg. Tegel uploaden.
5. Eén keer **Save changes**, "Changes saved!". Naam, summary, prijs 0 en bestanden niet aanraken, kopers niet mailen.
6. Live-controle `free`. Kijk zelf: 390 breed, en de gratis download tot het scherm vóór bevestigen.

**Terug:** `click-joints-free_cover-1.jpg` en `-2.jpg` uploaden, tekst uit `free-oud.json` (veld `description_html`), eigen tegel weg. Cover 2 ook weer in de tekst.

### Profiel (na Pro en Free, want de tekst stuurt daarheen)
| Plek | Nieuw | Weg |
|---|---|---|
| Banner | `profiel-en-1920x800.jpg` | `profiel_banner.jpg` (**bureau**) |
| Tekst eronder | `teksten/gumroad-profiel-klaar.html` | er stond niets |
| Bio | bovenin datzelfde bestand | "Blender add-ons for 3D printing your characters." |

1. Vooraf-controle `profiel`: **nu al GOED**. Kopie van de oude pagina: `oud-live/teksten-1415/gumroad_profiel.html`.
2. Zelfde tekstvak: nieuwe banner **boven** de oude zetten, tekst eronder, dan de oude banner weg. Opslaan. Profielfoto en productrij blijven.
3. Bio wijzigen in Settings, opslaan.
4. Live-controle `profiel`: banner, tekst, drie links en bio.

**Terug:** `profiel_banner.jpg` terug, tekst weg, oude bio terug.

## 5. BOOTH gratis (9296940) en kit (9318023)
Eén keer "Save to publish", dus geen gemengd moment. De Japanse versies staan nu in `reeks.json`, steeds `-ja-1200x1200.jpg`. Alleen F3 is er niet in het Japans.
- Gratis: F1, F2, 8, dan de twee Japanse buigbeelden (plek 4 en 5) laten staan of F3. Weg: plek 1, 2, 3, 6, 7, 8, 9 en 10. **Plek 10 en 1 hebben het bureau.** Kopieën `9296940_1` tot `_10`.
- **Klaargezet: `winkelset-2212/booth-free-def/`** met `beelden.txt` (volgorde, wat weg mag, kopie, controle). Wacht op een keuring van de Japanse beelden.
- Kit: **wacht**, zie deel 10 punt 1.

## 6. itch
Eén keer **Save** zet cover, beelden en tekst tegelijk live, dus geen gemengd moment. GIF's hooguit 3 MB. **Pro kan met `--zonder-3`:** dan is de tweede screenshot `4-en-1920x1080.jpg`, want de GIF van 4 is afgekeurd, en vervalt [BEELD 3] met onderschrift. F3 ontbreekt nog.

### Pro
| Plek | Nieuw | Weg (kopie in `oud-live/itch/`, naam `click-joints-pro_...`) |
|---|---|---|
| Cover | `1e-en-630x500.jpg` | `cover-og-image.jpg` (**bureau**) |
| Screenshots | `1e-en-1920x1080.jpg`, `4-960x540.gif` | `screenshot-1.gif`, `-2.jpg` (**bureau**), `-3.jpg` |
| Tekst | `teksten/itch-pro.html` | oude tekst |
| In de tekst | [BEELD 2], [5]: `-960x540.gif`. [3], [6], [7], [8]: `-en-1920x1080.jpg` | |
| Trailer | blijft `Yte--ysR1ZI` | geen |

Maar twee screenshots: de rest staat al in de tekst, en zo ziet niemand alles dubbel.
1. Vooraf-controle `itch-pro`.
2. Verse kopie: `curl -s https://thijs-dortus.itch.io/click-joints-pro > <kopiemap>/itch-pro-oud.html`.
3. Tekst vervangen. Op elk [BEELD n] het beeld uploaden en het woord [BEELD n] weghalen. Alt invullen.
4. Cover en screenshots wisselen. **Save.** Prijs, bestanden en trailer niet aanraken.
5. Live-controle `itch-pro`, daarna 1366 en 390 breed bekijken.

**Links:** zes oude meetlinks verdwijnen (de vooraf-controle noemt ze). "Try it free" heeft in de nieuwe tekst geen utm meer; was `itch-pro-free`. V2 kan die terugzetten.

### Free
**Er is geen nieuwe tekst voor itch Free.** De huidige tekst blijft; alleen het beeld erin wisselt.

| Plek | Nieuw | Weg (naam `click-joints_...`) |
|---|---|---|
| Cover | `F1-en-630x500.jpg` | `cover-og-image.jpg` (**bureau**) |
| Screenshots | `F1`, `F2` als `-en-1920x1080.jpg`, `F3-960x540.gif` | `screenshot-1.jpg`, `-2.jpg`, `-3.jpg` (**bureau**) |
| In de tekst, boven "See the difference." | `8-en-1920x1080.jpg`, alt uit `LEESMIJ.md` | GIF van dortus.com; het bestand blijft op de site staan |
| Trailer | blijft `65JiRlDupNc` | geen |

1. Vooraf-controle `itch-free`, zonder opname met `--zonder F3`: **dan kan deze pagina al**, na keuring van F1.
2. Verse kopie als bij Pro, van `/click-joints`. Beeld in de tekst, cover en screenshots wisselen. **Save.** Live-controle `itch-free`.

**Terug, beide pagina's:** oude cover en screenshots uit `oud-live/itch/`, tekst uit de verse kopie (blok `formatted_description`), Save. De GIF van Free staat nog op dortus.com, dus die link werkt meteen weer.

## 7. Gumroad bundel, gratis figuur, Click Bind
### Bundel: wacht
Nodig: `tegel-bundel` in twee maten (robot en VRoid G) en de GIF van 5.

| Plek | Nieuw | Weg (kopie `pose-and-print-bundle_...`) |
|---|---|---|
| Cover | `tegel-bundel-en-1920x1080.jpg` | `cover-1.jpg` (**bureau**) |
| Tegel | `tegel-bundel-en-1200x1200.jpg` | `thumbnail.jpg` (**bureau**) |
| Tekst | `teksten/gumroad-bundel-klaar.html`, met `6-en-1920x1080.jpg` boven "Step 3 with Click Joints Pro." en `5-1280x720.gif` boven "Is it right for your character?" | oude tekst |

1. Vooraf-controle `bundel`. Verse kopie van `/l/pose-and-print-bundle.json`.
2. Tekst vervangen, beelden erin. Nieuwe cover **erbij**, dan pas de oude weg. Tegel. Eén keer **Save changes**. Prijs blijft $27, geen kortingsregel.
3. Live-controle `bundel`: ook prijs en beide meetlinks.

De fout over Click Bind op Mixamo, Meshy en Tripo is live al hersteld (curl, 15:15), dus er is geen haast met deze tekst.
**Terug:** `cover-1.jpg` en `thumbnail.jpg` terug, tekst uit de verse kopie.

### De andere twee
1. **Gratis figuur: wacht**, zie deel 10 punt 1.
2. **Click Bind (Gumroad, BOOTH 9410457, Superhive, /click-bind/):** wacht op `bind-voor` en `bind-na`, die met de hand gemaakt moeten worden. Bewijsbeelden blijven. Japans en 2400x1200 staan nu in de reeks.

## 8. BOOTH Pro 9296907: NIET VOOR DE BEOORDELING OP 29 DEC
Daarna in één keer: `1e`, `6`, `7`, `3`, `5`, `8`, steeds `-ja-1200x1200.jpg`. Weg: alle zeven oude (`9296907_1` tot `_7`; plek 1 en 6 **bureau**). Kleine correctie op de vervanglijst: plek 6 is Japans, niet Engels (daar hersteld).

## 9. Daarna
| Plek | Nieuw | Wanneer |
|---|---|---|
| Blender Extensions | `F1`, `F2`, `F3`, `-en-1920x1080.jpg`. Nooit 1 tot 8 | na 26 dec, met Free 0.1.15 en ja van Thijs |
| GitHub-README | `F1-en-1920x1080.jpg` als `media/droom.jpg`, `F3-960x540.gif` als `media/click-joints.gif`; deelbeeld `F1-en-1200x630.jpg`. Eén commit; zin over "whole figure" is dan ook weg | na Gumroad Free |
| BlendKit Pro | `1e`, `6`, `7`, `3`, `5`, `-en-1200x1200.jpg` | na Superhive |
| BlendKit Free | `F1`, `F2`, `F3`, `-en-1200x1200.jpg` | idem |
| YouTube-omslagen | demo `Yte--ysR1ZI`: `6`; Ball Joints: `5`; Articulated: `1e`. Van 1920x1080 naar 1280x720 verkleinen, onder 2 MB | laatste |
| Printables, Thangs, Cults3D | kit D: wacht, deel 10 punt 1. Figuur G: daar past het nieuwe G-beeld wel | laatste |
| ArtStation | `1e`, `3`, `7`, `-en-1200x1200.jpg` (tegel nu **bureau**) | laatste |

## 10. Wat nog open is
1. **De gratis kit (Gumroad, BOOTH 9318023, Printables 1944474, dortus.com) is figuur D.** Besluit: huidige beelden blijven staan tot er een eigen render van D is. BOOTH-kit plek 1 houdt dus zolang de groene mat.
2. **Teksten van itch Pro en Superhive:** de zin over de hond staat er sinds 15:33 in, onder beeld 2.
3. **Profielbanner:** blijft de robot (`profiel-en-1920x800.jpg`), want die heeft een eigen kop. Moet daar ook `1e` op, dan is een nieuwe opmaak nodig.
4. Met de hand: opname `F3`, `bind-voor`, `bind-na`.
5. **Meten:** alle meetlinks uit de nieuwe teksten staan bij naam in `meters/bronnen.py` (15:33).
6. De Japanse zinnen in de patch zijn door geen Japanse lezer bekeken. Ze zijn vooral korter gemaakt.

## 11. Na afloop, per winkel
Eén regel in `commercie/geplaatst.md` met tijd en controle. Na de laatste winkel: zoek op "bureau" in `winkelset-vervanglijst.md` en vink de 45 plekken af. Op 27 dec: kortingsregel uit de Gumroad-tekst (controle met `--na-actie`) en de kerstregels van dortus.com weg.

## Wat ik niet heb
Geen kopie van Thangs, Cults3D en Jinxxy (geblokkeerd of offline). Superhive en ArtStation zijn eigen bronbestanden, niet live nagekeken; de Superhive-tekst van 16:35 wel, zie `oud-live/superhive/`. Van BOOTH en BlendKit is van een deel alleen de versie van 1024 pixels bewaard; van 22 beelden ligt het grotere origineel erbij. Of Gumroad pas bij Save publiceert en of een link na verwijderen blijft werken, is niet getest.
