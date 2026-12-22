# Winkelset: plaatsplan · V5, 22 dec 2026, bijgewerkt 14:16 NL

**Stand 14:16**
- **Eerst Gumroad Pro helemaal, openbaar gecontroleerd. Daarna pas Superhive en dortus.com** (UUR-1405). Niet vóór 17:00.
- Teksten Gumroad, Superhive en itch: akkoord van V1 (13:43). **Let op:** `teksten/gumroad-klaar.html` is daarna nog aangepast door V2 (14:12). Laat V1 het verschil nog zien vóór plaatsen.
- Docs-blokje "Before you buy" staat live (site `42ff732`). De sitepatch past ook daarop.
- **VRoid D is afgewezen, G komt ervoor in de plaats** (N2 bouwt). Gevolgen in deel 10. Valt G ook af, dan de robot en geen beeld 3.
- Beeld 8 toont nu links de echte gratis robot (0.1.14, één gewricht).
- Alle namen in dit plan staan gelijk in `reeks.json`, ook de Japanse. Van de map `winkel/` is nog niets klaar; de renders lopen.

**Niets geplaatst, niets live gezet.** Nieuwe beelden komen uit `dortus-uitgaven/winkelset-2212/winkel/`. Namen volgen `ontwerp/winkelset/reeks.json` en `opmaak.py`: stil is `<beeld>-<taal>-<formaat>.jpg`, bewegend is `<beeld>-<formaat>.gif`.
**Terug kan altijd:** de oude beelden staan in `dortus-uitgaven/winkelset-2212/oud-live/`, 324 regels in `lijst.csv`. Onder "weg" staat steeds de naam van de kopie.

## 0. Vóór de eerste klik
1. **Ja van Thijs op verwijderen.** Leg hem `winkelset-weg-lijst.md` voor, één keer voor alles. Zonder dat ja niet beginnen.
2. **Alle beelden van één winkel klaar en gekeurd**, inclusief blinde test op beeld 1 en F1. Begin niet aan een winkel met een halve set.
3. **Niet plaatsen tussen 15:30 en 17:00 NL.** Om 16:00 komt de Short Neck Pro live en stuurt bezoekers naar de winkels.

## 1. Gumroad Pro
Hooguit 8 covers, nu 7. Volgorde: open robot vooraan.

| Plek | Nieuw bestand | Weg (kopie in `oud-live/gumroad/`) |
|---|---|---|
| 1 | `1-en-1920x1080.jpg` | cover 1 |
| 2 | `2-1280x720.gif` | cover 2 |
| 3 | `3-en-1920x1080.jpg` (G) | cover 4, **bureau** |
| 4 | `4-1280x720.gif` | cover 7 |
| 5 | `5-1280x720.gif` | cover 6 |
| 6 | `6-1280x720.gif` | geen |
| 7 | `7-en-1920x1080.jpg` | cover 5 |
| 8 | `8-en-1920x1080.jpg` | cover 3 |
| Tegel | `tegel-pro-en-1200x1200.jpg` | oranje tegel |
| Tekst | `teksten/gumroad-klaar.html`, met daarin beeld 6, 5, T en 8 | hele oude beschrijving en twee schermbeelden |

### 1a. Klaarleggen, bezoekers merken niets
1. Alle bestanden hierboven in één map. Elk beeld een laatste keer op volle grootte en op 390 breed bekeken, gekeurd en akkoord.
2. Bewaar de oude tekst: `curl -s https://duinhouwer8.gumroad.com/l/click-joints-pro.json > oud-live/gumroad/pro-oud.json`. Een kopie van 14:15 ligt al in `oud-live/teksten-1415/`, ook van itch, BOOTH en de andere Gumroad-producten. Doe het vlak voor de wissel nog een keer, dan is het de laatste stand.
3. Open `gumroad-klaar.html` in de browser, klaar om te kopiëren.
4. Sluit andere zware programma's en wacht tot er niets meer rendert. De editor liep op 21 dec drie keer vast.

### 1b. Proef van één minuut: wanneer wordt een cover openbaar?
Upload `1` in de editor en klik **niet** op Save. Draai `python winkelset-controle-gumroad.py tel`.
- **Nog 7 covers:** manier A. Laat `1` staan en ga door met 1c, alles in één keer opslaan.
- **8 covers:** manier B. Covers zijn meteen openbaar. Sleep `1` meteen naar plek 1 en ga door met 1d.

### 1c. Manier A: niets is zichtbaar tot Save
1. Beschrijving: alles selecteren, nieuwe tekst plakken, de vier beelden op hun plek uploaden. Koppen, lijsten en links nakijken.
2. Covers: zeven oude weg, de andere zeven nieuwe erin, volgorde 1 tot 8.
3. Tegel vervangen. Titel, prijs, opties en bestanden niet aanraken.
4. Eén keer **Save changes**, wachten op "Changes saved!". Kopers niet mailen als hij dat vraagt.
5. Controle, deel 1e.

### 1d. Manier B: covers meteen zichtbaar, tekst pas na Save
De tekst gaat eerst klaar, zodat het gemengde stuk zo kort mogelijk is.
1. **Beschrijving** plakken met de vier beelden. **Nog niet opslaan.**
2. Kijk of de tekst nog in de editor staat na de upload van `1`. Is hij weg, dan eerst de tekst plakken en opslaan, daarna pas de covers.
3. Oude covers 4 (bureau), 5 en 6 weg. Nu 5, met de nieuwe vooraan.
4. Upload `2`, `3` en `4`, naar plek 2, 3 en 4. Nu 8.
5. **Save changes.** Tekst en bovenkant zijn nu nieuw.
6. De laatste vier oude weg: 1, 2, 3 en 7. Nu 4, alles nieuw.
7. Upload `5`, `6`, `7` en `8`. Tegel vervangen. **Save changes.**
8. Controle, deel 1e.

Het gemengde stuk is stap 3 tot 6, een paar minuten. Van 17 tot 21 dec waren er 67 bezoeken voor al onze Gumroad-producten samen, ongeveer 13 per dag. De kans dat iemand net dan kijkt is klein (GOK: 5% bij vijf minuten). Nooit het product op onzichtbaar zetten: dan werkt de kooplink niet.

**Loopt de editor vast?** Eerst `... tel` draaien om te zien wat er echt staat. Pagina herladen, verder bij de eerste stap die nog niet klopt. Niets dubbel uploaden.
**Terug naar oud?** Oude covers uit `oud-live/gumroad/` in dezelfde volgorde, tekst uit `pro-oud.json`.

### 1e. Controle met curl
`python organisatie/codex/team/rollen-2112/winkelset-controle-gumroad.py <map met beelden>`. Uitgang 0 is goed. Zonder beeld 6: `--aantal 7`. Het script kijkt naar:
- 8 covers in de goede volgorde, en elk bestand precies gelijk aan het onze;
- geen enkele oude cover, tegel of oud schermbeeld meer;
- elke alinea en elke link uit `gumroad-klaar.html` staat op de pagina, geen CONCEPT of BEELD;
- elk beeld in de tekst geeft 200;
- prijs $19, Personal en Studio, korting XMAS30 en de kortingsregel.

Getest op de pagina van nu (geeft terecht FOUT) en op een nagemaakte goede pagina (GOED). Past Gumroad een geüpload beeld zelf aan, dan meldt hij "plek x is niet ..." terwijl het beeld klopt: dan met het oog vergelijken.
**Daarna zelf kijken**, in een venster zonder inlog, op 1366 en 390 breed: speelt de lus, staat de knop goed, is de tegel op het profiel nieuw? Klik één keer door tot het scherm vóór betalen.

De aparte landingspagina wacht: publiceren vraagt gumroad-cli met toestemming van Thijs.

## 2. Superhive Pro (2400x1200, alleen stil)
Tekst akkoord: `teksten/superhive-product-page.html`, in dezelfde opslag of er vlak voor.
Eén keer opslaan ("Image Gallery saved") en dan is de hele galerij gewisseld. Open eerst de pagina in Chrome en schrijf de echte volgorde op; ik heb die alleen uit ons logboek.

| Plek | Nieuw bestand | Weg (kopie in `oud-live/uit-repo/`) |
|---|---|---|
| Uitgelicht | `1-en-2400x1200.jpg` | `superhive-pro_uitgelicht_...` |
| Galerij 1 tot 6 | `3`, `4`, `5`, `6`, `7`, `8`, steeds `-en-2400x1200.jpg` | vergelijking, detail, **bureau achteraan** (1514974), r7 |
| Film | blijft `Yte--ysR1ZI` tot er een nieuwe film is | geen |

1. **Eerst de tekst:** r7 staat ook in de Overview en wordt daar uit de galerij geladen (1501720). Vervang dat beeld in de tekst en sla op. Anders ontstaat een leeg vak.
2. Upload de zes galerijbeelden, zet het uitgelichte beeld, haal de oude weg, sla één keer op.
3. Bekijk de openbare pagina in Chrome. Controleer ook dat de prijs $13.30 nog klopt.

## 3. dortus.com, klaar als patch
**Eén commit, dus nooit gemengd en met git terug te draaien.** Past op `42ff732` (nieuwste, 14:12 nagekeken), 17 pagina's, kerstregels niet geraakt (nagezocht: 0 regels).
- `winkelset-site.patch`: alleen tekst. Alt-teksten zonder bureau en mat, de twee Japanse met de nieuwe kop うちの子を、可動フィギュアに。, vijf bijschriften zonder "Sample D" omdat het beeld nu G is, en `og-droom-1200.jpg?v=2212` zodat andere sites het nieuwe beeld ophalen (zelfde manier als `og-2026-12.jpg?v=1225`).
- `winkelset-site.py`: zet de beelden erin en maakt de zip van het makerspakket opnieuw. Weigert als er een beeld mist, een maat niet klopt of een plekhouder achterblijft.
- Losse sitemap met plekhouders: `C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/site-winkelset`. Weg na een herstart? `git worktree add --detach <map> origin/main` en de patch opnieuw toepassen. **Push die map nooit zolang `controle` FOUT zegt.**

| Bestand op de site | Nieuw | Kopie in `oud-live/site/` |
|---|---|---|
| `click-joints/og-droom-1200.jpg`, 9 pagina's | `1-en-1200x630.jpg` | ja |
| `click-joints/media/results/vroid-pose.jpg`, 12 plekken | `3-en-800x1000.jpg` (G) | ja |
| `creators/click-joints-en-9x16`, `-1x1`, `-16x9` | `1-en-1080x1920`, `-1200x1200`, `-1920x1080` | ja |
| `creators/click-joints-ja-9x16`, `-1x1`, `-16x9` | `1-ja-1080x1920`, `-1200x1200`, `-1920x1080` | ja |

1. `python winkelset-site.py vul <sitemap> <map winkel>`, daarna `controle`. Uitgang 0 betekent: naar de keurder.
2. Kijk zelf naar /click-joints/, /avatar/ en /click-joints/creators/ op 1366 en 390 breed.
3. Is origin/main verder gegaan: patch opnieuw toepassen op de nieuwste stand, niet deze map pushen.
4. **`--set-b` nu NIET gebruiken.** De drie witte beelden van D zijn testbewijs: rond de twintig pagina's zeggen erbij "AvatarSample_D, Pro 1.2.25, 9 van 9". Met G erin kloppen die zinnen niet meer. Gevolg: tot die teksten mee zijn, staat er één nieuw beeld naast witte bewijsbeelden. Dat is minder mooi, maar wel eerlijk.

Tweede ronde, zelfde dag of later: `og-2026-12.jpg` (EN en JA), `figuren-2.jpg`, `home-joints.mp4`, `gratis-vs-pro.*`, `kit-d.jpg`, `pro-rig.jpg`, `bend.jpg`, `panel.jpg`, `poster-1200.jpg` en het perspakket.

## 4. Gumroad-profiel en Free
1. **Profiel:** banner wordt `profiel-en-1920x800.jpg` (weg: `profiel_banner.jpg`, **bureau**). Eén wissel, één keer opslaan.
2. **Free:** upload `F1-en-1920x1080.jpg`, `F2-en-1920x1080.jpg`, `8-en-1920x1080.jpg` en `F3-960x540.gif`, zet F1 vooraan. Er is ruimte, dus daarna pas de twee oude weg (`click-joints-free_cover-1.jpg` met **bureau**, `cover-2.jpg`).
3. Beeld in de beschrijving vervangen door `8-en-1920x1080.jpg`. Eigen tegel uploaden: `tegel-free-en-1200x1200.jpg`.

## 5. BOOTH gratis (9296940) en kit (9318023)
Eén keer "Save to publish", dus geen gemengd moment. De Japanse versies staan nu in `reeks.json`, steeds `-ja-1200x1200.jpg`. Alleen F3 is er niet in het Japans.
- Gratis: F1, F2, 8, dan de twee Japanse buigbeelden (plek 4 en 5) laten staan of F3. Weg: plek 1, 2, 3, 6, 7, 8, 9 en 10. **Plek 10 en 1 hebben het bureau.** Kopieën `9296940_1` tot `_10`.
- Kit: **wacht**, zie deel 10 punt 1.

## 6. itch (alles in één keer opslaan)
| Pagina | Cover 630x500 | Beelden | Weg |
|---|---|---|---|
| Pro, tekst akkoord: `teksten/itch-pro.html` | `1-en-630x500.jpg` | `2`, `4`, `5`, `6` als `-960x540.gif` (hooguit 3 MB), `3`, `7`, `8` als `-en-1920x1080.jpg` | cover en beeld 2 (**bureau**), beeld 1 en 3 |
| Free | `F1-en-630x500.jpg` | `F1`, `F2`, `8` stil, `F3-960x540.gif` | cover en beeld 3 (**bureau**), beeld 1 en 2 |

In de tekst van Free staat een GIF die van dortus.com komt (`gratis-vs-pro-staand.gif`). Vervang hem op itch door `8`, en laat het bestand op de site staan.

## 7. Gumroad bundel, gratis figuur, Click Bind
1. **Bundel:** upload `tegel-bundel-en-1920x1080.jpg`, daarna de oude cover weg (**bureau**). Tegel wordt `-1200x1200` (**bureau**).
2. **Gratis figuur: wacht**, zie deel 10 punt 1.
3. **Click Bind (Gumroad, BOOTH 9410457, Superhive, /click-bind/):** wacht op `bind-voor` en `bind-na`, die met de hand gemaakt moeten worden. Bewijsbeelden blijven. Japans en 2400x1200 staan nu in de reeks.

## 8. BOOTH Pro 9296907: NIET VOOR DE BEOORDELING OP 29 DEC
Daarna in één keer: `1`, `3`, `5`, `6`, `7`, `T`, steeds `-ja-1200x1200.jpg`, plus `8-ja-1200x1200.jpg`. Weg: alle zeven oude (`9296907_1` tot `_7`; plek 1 en 6 **bureau**). Kleine correctie op de vervanglijst: plek 6 is Japans, niet Engels (daar hersteld).

## 9. Daarna
| Plek | Nieuw | Wanneer |
|---|---|---|
| Blender Extensions | `F1`, `F2`, `F3`, `-en-1920x1080.jpg`. Nooit 1 tot 8 | na 26 dec, met Free 0.1.15 en ja van Thijs |
| GitHub-README | `F1-en-1920x1080.jpg` als `media/droom.jpg`, `F3-960x540.gif` als `media/click-joints.gif`; deelbeeld `F1-en-1200x630.jpg`. Eén commit; zin over "whole figure" is dan ook weg | na Gumroad Free |
| BlendKit Pro | `1`, `3`, `5`, `6`, `7`, `-en-1200x1200.jpg` | na Superhive |
| BlendKit Free | `F1`, `F2`, `F3`, `-en-1200x1200.jpg` | idem |
| YouTube-omslagen | demo `Yte--ysR1ZI`: `6`; Ball Joints: `5`; Articulated: `1`. Van 1920x1080 naar 1280x720 verkleinen, onder 2 MB | laatste |
| Printables, Thangs, Cults3D | kit D: wacht, deel 10 punt 1. Figuur G: daar past het nieuwe G-beeld wel | laatste |
| ArtStation | `1`, `3`, `7`, `-en-1200x1200.jpg` (tegel nu **bureau**) | laatste |

## 10. Wat nog open is
1. **De tegel "Free VRoid figure STL" toont straks het verkeerde figuur.** Hij gebruikt render 3, en dat wordt G. De gratis kit op Gumroad, BOOTH 9318023, Printables 1944474 en dortus.com is figuur **D**. Wie G ziet en downloadt, krijgt iemand anders. Keuze: G als kit aanbieden (bestaat al op Printables 1957720, andere cijfers), of het oude beeld laten staan. Advies: laten staan. Eén daarvan, BOOTH-kit plek 1, heeft nog de groene mat; dat staat ook in de lijst voor Thijs.
2. **Aantallen van G** moeten uit de nieuwe uitvoer van N2 komen. De eerdere G (14 dec) had 9 delen en 8 gewrichten. Beeld T zegt "Four sample figures. Nine joints each.": dat mag alleen als G er echt negen krijgt.
3. **Beeld T en de tekst eronder verschillen:** T telt vier figuren, de tekst noemt robot, hond en houten pop. V2 en V4 moeten hetzelfde aantal kiezen.
4. **Klopt "VRoid" nog als beeld 3 de robot wordt?** Dan gaan ook `vroid-pose.jpg` en zijn alt-teksten niet door. Dat beeld staat op 12 plekken met tekst over VRoid.
5. Met de hand: opnames `6` en `F3`, `bind-voor`, `bind-na`. Zonder 6: zeven covers, en het bijschrift bij de opname uit de tekst.
6. De Japanse zinnen in de patch zijn door geen Japanse lezer bekeken. Ze zijn vooral korter gemaakt.

## 11. Na afloop, per winkel
Eén regel in `commercie/geplaatst.md` met tijd en controle. Na de laatste winkel: zoek op "bureau" in `winkelset-vervanglijst.md` en vink de 45 plekken af. Op 27 dec: kortingsregel uit de Gumroad-tekst (controle met `--na-actie`) en de kerstregels van dortus.com weg.

## Wat ik niet heb
Geen kopie van Thangs, Cults3D en Jinxxy (geblokkeerd of offline). Superhive en ArtStation zijn eigen bronbestanden, niet live nagekeken. Van BOOTH en BlendKit is van een deel alleen de versie van 1024 pixels bewaard; van 22 beelden ligt het grotere origineel erbij. Of Gumroad pas bij Save publiceert en of een link na verwijderen blijft werken, is niet getest.
