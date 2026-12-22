# Winkelset: plaatsplan · V5, 22 dec 2026, bijgewerkt 14:45 NL

**Stand 14:45**
- **Eerst Gumroad Pro helemaal, openbaar gecontroleerd. Daarna pas Superhive en dortus.com** (UUR-1405). Niet vóór 17:00.
- **Nieuwe reeks:** beeld 1 is nu `1d` (drie figuren naast elkaar, kop eronder), 7 is Before en After, 5 heeft de namen Hinge en Ball joint. Eerdere versies van 5 en 7 in `winkel/` (14:15) zijn oud.
- **Twee smaken, kies vóór je begint.** *Zonder VRoid* (standaard): 7 covers, tekst `gumroad-klaar.html`. *Met VRoid*: 8 covers, tekst `gumroad-klaar-met-vroid.html`, alleen als G gekeurd is.
- Teksten zijn aangepast op de keuring van V1 van 14:30 (nagezocht: "Sped up" en "wooden doll" zijn weg).
- De sitepatch is gesplitst: het robotdeel kan los, het G-deel wacht op het verslag van G.
- `1d` vervangt het hoofdbeeld pas als het in de blinde test **ons huidige hoofdbeeld verslaat** (N4, 14:14: dat won nog twee keer).

**Niets geplaatst, niets live gezet.** Nieuwe beelden komen uit `dortus-uitgaven/winkelset-2212/winkel/`. Namen volgen `ontwerp/winkelset/reeks.json` en `opmaak.py`: stil is `<beeld>-<taal>-<formaat>.jpg`, bewegend is `<beeld>-<formaat>.gif`.
**Terug kan altijd:** de oude beelden staan in `dortus-uitgaven/winkelset-2212/oud-live/`, 324 regels in `lijst.csv`. Onder "weg" staat steeds de naam van de kopie.

## 0. Vóór de eerste klik
1. **Ja van Thijs op verwijderen.** Leg hem `winkelset-weg-lijst.md` voor, één keer voor alles. Zonder dat ja niet beginnen.
2. **Alle beelden van één winkel klaar en gekeurd**, inclusief blinde test op beeld 1 en F1. Begin niet aan een winkel met een halve set.
3. **Niet plaatsen tussen 15:30 en 17:00 NL.** Om 16:00 komt de Short Neck Pro live en stuurt bezoekers naar de winkels.

## 1. Gumroad Pro
Hooguit 8 covers, nu 7.

| Plek zonder VRoid | Plek met VRoid | Nieuw bestand | Moet te zien zijn |
|---|---|---|---|
| 1 | 1 | `1d-en-1920x1080.jpg` | drie figuren naast elkaar, kop eronder. Zonder VRoid: hond, robot, pop |
| 2 | 2 | `2-1280x720.gif` | de lus. Zonder VRoid ook geen VRoid in de lus |
| | 3 | `3-en-1920x1080.jpg` | G in een houding |
| 3 | 4 | `4-1280x720.gif` | robot buigt, met Elbow en Knee op het stille beeld |
| 4 | 5 | `5-1280x720.gif` | twee vakken met de namen **Hinge** en **Ball joint** |
| 5 | 6 | `6-1280x720.gif` | echte opname |
| 6 | 7 | `7-en-1920x1080.jpg` | robot heel en in tien delen, **Before** en **After** |
| 7 | 8 | `8-en-1920x1080.jpg` | Free naast Pro |
| Tegel | Tegel | `tegel-pro-en-1200x1200.jpg` | robot open |
| Tekst | Tekst | tekstbestand met beeld (3,) 6, YouTube, 5, T en 8 | zie de lijst in `teksten/LEESMIJ.md` |

**Laatste cover is 8, niet T.** `LEESMIJ.md` van V2 noemt T als laatste. T toont dezelfde figuren als 1d en staat al in de tekst; 8 beantwoordt "waarom betalen?". V2 moet die regel gelijk trekken.
**Weg:** alle zeven oude covers, de oranje tegel, de oude beschrijving en twee schermbeelden. Kopie in `oud-live/gumroad/`. Cover 4 heeft het **bureau**.

### Stap I. Klaarleggen, bezoekers merken niets
1. `python winkelset-controle-gumroad.py vooraf <map>` (met `--vroid` als G meedoet). Pas verder bij **GOED**. Het controleert of alles er is, maten, of GIF's bewegen en onder 5 MB zijn, of een beeld ouder is dan `reeks.json`, en of 1d, 5, 7 en T in de reeks kloppen. Daarna elk beeld zelf bekijken op volle grootte en op 390 breed.
2. Bewaar de oude tekst: `curl -s https://duinhouwer8.gumroad.com/l/click-joints-pro.json > oud-live/gumroad/pro-oud.json`. Een kopie van 14:15 ligt al in `oud-live/teksten-1415/`, ook van itch, BOOTH en de andere Gumroad-producten. Doe het vlak voor de wissel nog een keer, dan is het de laatste stand.
3. Open het gekozen tekstbestand in de browser, klaar om te kopiëren.
4. Sluit andere zware programma's en wacht tot er niets meer rendert. De editor liep op 21 dec drie keer vast.

### Stap II. Proef van één minuut: wanneer wordt een cover openbaar?
Upload `1d` in de editor en klik **niet** op Save. Draai `python winkelset-controle-gumroad.py tel`.
- **Nog 7 covers:** manier A. Laat `1d` staan en ga door met stap III manier A, alles in één keer opslaan.
- **8 covers:** manier B. Covers zijn meteen openbaar. Sleep `1d` meteen naar plek 1 en ga door met stap III manier B.

### Stap III, manier A: niets is zichtbaar tot Save
1. Beschrijving: alles selecteren, nieuwe tekst plakken, de beelden op hun plek uploaden, het YouTube-blok onder de vier stappen laten staan. Koppen, lijsten en links nakijken.
2. Covers: zeven oude weg, de andere nieuwe erin, volgorde volgens de tabel.
3. Tegel vervangen. Titel, prijs, opties en bestanden niet aanraken.
4. Eén keer **Save changes**, wachten op "Changes saved!". Kopers niet mailen als hij dat vraagt.
5. Controle, stap IV.

### Stap III, manier B: covers meteen zichtbaar, tekst pas na Save
De tekst gaat eerst klaar, zodat het gemengde stuk zo kort mogelijk is.
1. **Beschrijving** plakken met de beelden en het YouTube-blok. **Nog niet opslaan.**
2. Kijk of de tekst nog in de editor staat na de upload van `1d`. Is hij weg, dan eerst de tekst plakken en opslaan, daarna pas de covers.
3. Oude covers 4 (bureau), 5 en 6 weg. Nu 5, met de nieuwe vooraan.
4. Upload de drie volgende: `2`, `4` en `5` (met VRoid: `2`, `3` en `4`). Nu 8.
5. **Save changes.** Tekst en bovenkant zijn nu nieuw.
6. De laatste vier oude weg: 1, 2, 3 en 7. Nu 4, alles nieuw.
7. Upload de rest: `6`, `7` en `8` (met VRoid: `5`, `6`, `7` en `8`). Tegel vervangen. **Save changes.**
8. Controle, stap IV.

Het gemengde stuk is stap 3 tot 6, een paar minuten. Van 17 tot 21 dec waren er 67 bezoeken voor al onze Gumroad-producten samen, ongeveer 13 per dag. De kans dat iemand net dan kijkt is klein (GOK: 5% bij vijf minuten). Nooit het product op onzichtbaar zetten: dan werkt de kooplink niet.

**Loopt de editor vast?** Eerst `python winkelset-controle-gumroad.py tel` draaien om te zien wat er echt staat. Pagina herladen, verder bij de eerste stap die nog niet klopt. Niets dubbel uploaden.
**Terug naar oud?** Oude covers uit `oud-live/gumroad/` in dezelfde volgorde, tekst uit `pro-oud.json`.

### Stap IV. Controle met curl
`python winkelset-controle-gumroad.py live <map>`, met dezelfde opties als vooraf. Uitgang 0 is goed. Het script kijkt of:
- het aantal covers klopt (7 of 8) en elke cover **precies ons bestand** is, op de goede plek: 1d vooraan, 5 met namen en 7 als Before en After dus alleen als die versies in de map staan;
- de beelden in de tekst de goede zijn en in de goede volgorde staan, en het YouTube-blok er nog is;
- er geen oude cover, tegel of oud schermbeeld meer staat;
- elke alinea en elke link uit het tekstbestand op de pagina staat, zonder CONCEPT, BEELD of door V1 afgekeurde woorden;
- prijs $19, Personal en Studio, XMAS30 en de kortingsregel kloppen.

Getest met een nagemaakte pagina: twee goede geven GOED, en vijf met elk één fout (volgorde, oud beeld 1, alinea, beeld weg, link) geven FOUT. Past Gumroad een beeld bij het uploaden zelf aan, dan meldt hij "is niet precies": dan met het oog vergelijken. Is opname 6 niet klaar: `--zonder-6`, en haal dan ook het onderschrift bij die opname weg; dat meldt het script als ontbrekende alinea.
**Daarna zelf kijken**, in een venster zonder inlog, op 1366 en 390 breed: speelt de lus, staat de knop goed, is de tegel op het profiel nieuw? Klik één keer door tot het scherm vóór betalen.

De aparte landingspagina wacht: publiceren vraagt gumroad-cli met toestemming van Thijs.

## 2. Superhive Pro (2400x1200, alleen stil)
**Voor alle winkels hierna geldt:** hoofdbeeld is `1d`, zoals op Gumroad. Zonder VRoid vervalt `3` overal.
Tekst akkoord: `teksten/superhive-product-page.html`, in dezelfde opslag of er vlak voor.
Eén keer opslaan ("Image Gallery saved") en dan is de hele galerij gewisseld. Open eerst de pagina in Chrome en schrijf de echte volgorde op; ik heb die alleen uit ons logboek.

| Plek | Nieuw bestand | Weg (kopie in `oud-live/uit-repo/`) |
|---|---|---|
| Uitgelicht | `1d-en-2400x1200.jpg` | `superhive-pro_uitgelicht_...` |
| Galerij 1 tot 6 | `3`, `4`, `5`, `6`, `7`, `8`, steeds `-en-2400x1200.jpg` | vergelijking, detail, **bureau achteraan** (1514974), r7 |
| Film | blijft `Yte--ysR1ZI` tot er een nieuwe film is | geen |

1. **Eerst de tekst:** r7 staat ook in de Overview en wordt daar uit de galerij geladen (1501720). Vervang dat beeld in de tekst en sla op. Anders ontstaat een leeg vak.
2. Upload de zes galerijbeelden, zet het uitgelichte beeld, haal de oude weg, sla één keer op.
3. Bekijk de openbare pagina in Chrome. Controleer ook dat de prijs $13.30 nog klopt.

## 3. dortus.com, klaar als patch in twee delen
Past op `42ff732`, kerstregels niet geraakt (0 regels). Per deel één commit, dus met git terug te draaien. Zinnen van V1 (14:30) staan er letterlijk in.

| Deel | Wat | Wanneer |
|---|---|---|
| **robot**, `winkelset-site-robot.patch` | deelbeeld op 9 pagina's, makerspakket met zes beelden en zip, alt-teksten | **kan vandaag** na een laatste blik. Klaargezet met de echte beelden van 14:15 in de losse sitemap |
| **g**, `winkelset-site-g.patch` | `vroid-pose.jpg` op 10 pagina's (Engels, Japans, Koreaans, Chinees) met bijschriften | pas met het verslag van G. Valt G af: niet toepassen |

1. Losse sitemap: `C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/site-winkelset`. Weg na een herstart? `git worktree add --detach <map> origin/main`.
2. `python winkelset-site.py klaar <sitemap> <map winkel> --deel robot`, en later `--deel g --n <aantal gewrichten uit het verslag>`. Het script vult [n] in, weigert zonder aantal en eindigt met een controle. Uitgang 0: naar de keurder. Volgorde van de delen maakt niet uit.
3. Kijk zelf naar /click-joints/, /avatar/vroid-figure/ en /click-joints/creators/ op 1366 en 390 breed.
4. **Belangrijkste zin in deel g**, op /avatar/vroid-figure/ onder het grote beeld: "Another VRoid sample avatar (CC0), not the one in the free kit". Het script weigert als die ontbreekt.
5. **Tot deel g live is, blijft het bureau op 12 plekken staan** via `vroid-pose.jpg`.
6. Het deelbeeld blijft de robot alleen (`1-en-1200x630.jpg`), want daar keurde V1 de alt-tekst op. Wil je daar ook `1d`, dan moeten vier alt-teksten mee en opnieuw langs V1.
7. De drie witte beelden van D blijven: rond de twintig pagina's gebruiken ze als testbewijs van D.

**Nog aan V1 vragen, voor deel g:**
- `/avatar/` toont bij "Parts" figuur D en bij "Pose" straks G, zonder dat erbij staat dat het een ander figuur is. Voorstel: daar dezelfde zin als op /avatar/vroid-figure/.
- `/avatar/vroid-figure/`, derde beeld: alt "The **same** VRoid sample avatar before and after". Dat is D, terwijl het grote beeld dan G is. Voorstel: "same" weg.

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
| Pro, tekst akkoord: `teksten/itch-pro.html` | `1d-en-630x500.jpg` | `2`, `4`, `5`, `6` als `-960x540.gif` (hooguit 3 MB), `3`, `7`, `8` als `-en-1920x1080.jpg` | cover en beeld 2 (**bureau**), beeld 1 en 3 |
| Free | `F1-en-630x500.jpg` | `F1`, `F2`, `8` stil, `F3-960x540.gif` | cover en beeld 3 (**bureau**), beeld 1 en 2 |

In de tekst van Free staat een GIF die van dortus.com komt (`gratis-vs-pro-staand.gif`). Vervang hem op itch door `8`, en laat het bestand op de site staan.

## 7. Gumroad bundel, gratis figuur, Click Bind
1. **Bundel:** upload `tegel-bundel-en-1920x1080.jpg`, daarna de oude cover weg (**bureau**). Tegel wordt `-1200x1200` (**bureau**).
2. **Gratis figuur: wacht**, zie deel 10 punt 1.
3. **Click Bind (Gumroad, BOOTH 9410457, Superhive, /click-bind/):** wacht op `bind-voor` en `bind-na`, die met de hand gemaakt moeten worden. Bewijsbeelden blijven. Japans en 2400x1200 staan nu in de reeks.

## 8. BOOTH Pro 9296907: NIET VOOR DE BEOORDELING OP 29 DEC
Daarna in één keer: `1d`, `3`, `5`, `6`, `7`, `T`, steeds `-ja-1200x1200.jpg`, plus `8-ja-1200x1200.jpg`. Weg: alle zeven oude (`9296907_1` tot `_7`; plek 1 en 6 **bureau**). Kleine correctie op de vervanglijst: plek 6 is Japans, niet Engels (daar hersteld).

## 9. Daarna
| Plek | Nieuw | Wanneer |
|---|---|---|
| Blender Extensions | `F1`, `F2`, `F3`, `-en-1920x1080.jpg`. Nooit 1 tot 8 | na 26 dec, met Free 0.1.15 en ja van Thijs |
| GitHub-README | `F1-en-1920x1080.jpg` als `media/droom.jpg`, `F3-960x540.gif` als `media/click-joints.gif`; deelbeeld `F1-en-1200x630.jpg`. Eén commit; zin over "whole figure" is dan ook weg | na Gumroad Free |
| BlendKit Pro | `1d`, `3`, `5`, `6`, `7`, `-en-1200x1200.jpg` | na Superhive |
| BlendKit Free | `F1`, `F2`, `F3`, `-en-1200x1200.jpg` | idem |
| YouTube-omslagen | demo `Yte--ysR1ZI`: `6`; Ball Joints: `5`; Articulated: `1d`. Van 1920x1080 naar 1280x720 verkleinen, onder 2 MB | laatste |
| Printables, Thangs, Cults3D | kit D: wacht, deel 10 punt 1. Figuur G: daar past het nieuwe G-beeld wel | laatste |
| ArtStation | `1d`, `3`, `7`, `-en-1200x1200.jpg` (tegel nu **bureau**) | laatste |

## 10. Wat nog open is
1. **De tegel "Free VRoid figure STL" toont straks het verkeerde figuur.** Hij gebruikt render 3, en dat wordt G. De gratis kit op Gumroad, BOOTH 9318023, Printables 1944474 en dortus.com is figuur **D**. Wie G ziet en downloadt, krijgt iemand anders. Keuze: G als kit aanbieden (bestaat al op Printables 1957720, andere cijfers), of het oude beeld laten staan. Advies: laten staan. Eén daarvan, BOOTH-kit plek 1, heeft nog de groene mat; dat staat ook in de lijst voor Thijs.
2. **Aantallen van G** moeten uit de nieuwe uitvoer van N2 komen. De eerdere G (14 dec) had 9 delen en 8 gewrichten. De kop van T is daarom nu "Four sample figures. Up to nine joints each." (V1).
3. **Zonder VRoid moet T nog om:** `reeks.json` toont er nu vier, met de VRoid. Dan drie figuren en de kop "Three sample figures. Nine joints each." De controle vooraf meldt dit.
4. **Valt G af,** dan blijft `vroid-pose.jpg` met het bureau op 12 plekken staan. Er is dan een ander VRoid-beeld nodig, geen robot: de tekst daar gaat over VRoid.
5. Met de hand: opnames `6` en `F3`, `bind-voor`, `bind-na`. Zonder 6: één cover minder, en het bijschrift bij de opname uit de tekst.
6. De Japanse zinnen in de patch zijn door geen Japanse lezer bekeken. Ze zijn vooral korter gemaakt.

## 11. Na afloop, per winkel
Eén regel in `commercie/geplaatst.md` met tijd en controle. Na de laatste winkel: zoek op "bureau" in `winkelset-vervanglijst.md` en vink de 45 plekken af. Op 27 dec: kortingsregel uit de Gumroad-tekst (controle met `--na-actie`) en de kerstregels van dortus.com weg.

## Wat ik niet heb
Geen kopie van Thangs, Cults3D en Jinxxy (geblokkeerd of offline). Superhive en ArtStation zijn eigen bronbestanden, niet live nagekeken. Van BOOTH en BlendKit is van een deel alleen de versie van 1024 pixels bewaard; van 22 beelden ligt het grotere origineel erbij. Of Gumroad pas bij Save publiceert en of een link na verwijderen blijft werken, is niet getest.
