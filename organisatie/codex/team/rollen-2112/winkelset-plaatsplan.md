# Winkelset: plaatsplan · V5, 22 dec 2026, 13:10 tot 13:21 NL

**Niets geplaatst, niets live gezet.** Nieuwe beelden komen uit `dortus-uitgaven/winkelset-2212/winkel/`. Namen volgen `ontwerp/winkelset/reeks.json` en `opmaak.py`: stil is `<beeld>-<taal>-<formaat>.jpg`, bewegend is `<beeld>-<formaat>.gif`. De map was om 13:18 nog leeg.
**Terug kan altijd:** de oude beelden staan in `dortus-uitgaven/winkelset-2212/oud-live/`, 324 regels in `lijst.csv`. Onder "weg" staat steeds de naam van de kopie.

## 0. Vóór de eerste klik
1. **Ja van Thijs op verwijderen.** Ik ken alleen zijn akkoord op de stijl ("maak nu de winkel"). Is "oude beelden weg" daar niet mee bedoeld, vraag het één keer voor de hele lijst.
2. **Alle beelden van één winkel klaar en gekeurd**, inclusief blinde test op beeld 1 en F1. Begin niet aan een winkel met een halve set.
3. **Niet plaatsen tussen 15:30 en 17:00 NL.** Om 16:00 komt de Short Neck Pro live en stuurt bezoekers naar de winkels.
4. **Eerst een proef op Gumroad:** upload één nieuw beeld en klik nog niet op Save. Kijk met curl of het aantal covers verandert:
   `curl -s https://duinhouwer8.gumroad.com/l/click-joints-pro.json` en tel `covers`.
   - Verandert er niets: **manier A**, alles klaarzetten en één keer opslaan. Dan is er geen gemengd moment.
   - Verandert het wel: **manier B** hieronder. Dan is de galerij enkele minuten gemengd, maar staat het nieuwe beeld steeds vooraan en is hij nooit leeg.

## 1. Gumroad Pro
Hooguit 8 covers, nu 7. Doel: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, in die volgorde.

| Plek | Nieuw bestand | Weg (kopie in `oud-live/gumroad/`) |
|---|---|---|
| 1 | `1-en-1920x1080.jpg` | cover 1, `click-joints-pro_cover-1.jpg` |
| 2 | `2-1280x720.gif` | cover 2, `click-joints-pro_cover-2.gif` |
| 3 | `3-en-1920x1080.jpg` | cover 4, **bureau**, `click-joints-pro_cover-4.jpg` |
| 4 | `4-1280x720.gif` | cover 7, `click-joints-pro_cover-7.jpg` |
| 5 | `5-1280x720.gif` | cover 6, `click-joints-pro_cover-6.gif` |
| 6 | `6-1280x720.gif` | geen |
| 7 | `7-en-1920x1080.jpg` | cover 5, `click-joints-pro_cover-5.jpg` |
| 8 | `8-en-1920x1080.jpg` | cover 3, `click-joints-pro_cover-3.jpg` |
| Tegel | `tegel-pro-en-1200x1200.jpg` | oranje tegel, `click-joints-pro_thumbnail.png` |

**Manier B, stap voor stap:**
1. Upload `1` en sleep hem naar plek 1. Nu 8.
2. Verwijder oud 4 (bureau), 5 en 6. Nu 5.
3. Upload `2`, `3` en `4`, zet ze op plek 2, 3 en 4. Nu 8. Opslaan.
4. Verwijder de vier laatste oude. Nu 4, en alles is nieuw.
5. Upload `5`, `6`, `7` en `8`. Nu 8. Opslaan. Vervang de tegel.
6. Controle met curl: 8 covers, goede volgorde. Kijk zelf op telefoonbreedte.

**Daarna pas de landingspagina.** Haal de acht links uit `covers` (veld `original_url`), zet ze in `ontwerp/winkelset/beelden.json`, draai `python ontwerp/winkelset/vul_in.py` en plak `landing-klaar.html`. De pagina gebruikt dan dezelfde bestanden als de galerij: **verwijder die covers later niet zomaar**, want of de link dan blijft werken weet ik niet. Quick Start-beelden blijven staan. De beschrijving uit `teksten/gumroad-beschrijving.html` is het vangnet en is nog niet gekeurd.

## 2. Superhive Pro (2400x1200, alleen stil)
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
**Eén commit, dus nooit gemengd en met git terug te draaien.** Basis is `f816652`, 17 pagina's, kerstregels niet geraakt (nagezocht: 0 regels).
- `winkelset-site.patch`: alleen tekst. Alt-teksten zonder bureau en mat, en `og-droom-1200.jpg?v=2212` zodat andere sites het nieuwe beeld ophalen (zelfde manier als `og-2026-12.jpg?v=1225`).
- `winkelset-site.py`: zet de beelden erin en maakt de zip van het makerspakket opnieuw. Weigert als er een beeld mist, een maat niet klopt of een plekhouder achterblijft.
- Losse sitemap met plekhouders: `C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/site-winkelset`. Weg na een herstart? `git worktree add --detach <map> origin/main` en de patch opnieuw toepassen. **Push die map nooit zolang `controle` FOUT zegt.**

| Bestand op de site | Nieuw | Kopie in `oud-live/site/` |
|---|---|---|
| `click-joints/og-droom-1200.jpg`, 9 pagina's | `1-en-1200x630.jpg` | ja |
| `click-joints/media/results/vroid-pose.jpg`, 12 plekken | `3-en-800x1000.jpg` **ontbreekt in reeks.json** | ja |
| `creators/click-joints-en-9x16`, `-1x1`, `-16x9` | `1-en-1080x1920`, `-1200x1200`, `-1920x1080` | ja |
| `creators/click-joints-ja-9x16`, `-1x1`, `-16x9` | `1-ja-1080x1920`, `-1200x1200`, `-1920x1080` (de laatste **ontbreekt**) | ja |

1. `python winkelset-site.py vul <sitemap> <map winkel>`, daarna `controle`. Uitgang 0 betekent: naar de keurder.
2. Kijk zelf naar /click-joints/, /avatar/ en /click-joints/creators/ op 1366 en 390 breed.
3. Is origin/main verder gegaan: patch opnieuw toepassen op de nieuwste stand, niet deze map pushen.
4. **Neem bij voorkeur `--set-b` mee:** `vroid-front`, `vroid-exploded` en `vroid-joints` staan naast `vroid-pose` op dezelfde pagina's, op wit. Zonder set B staat daar één nieuw beeld naast oude witte. Alt-teksten van set B dan nog nakijken.

Tweede ronde, zelfde dag of later: `og-2026-12.jpg` (EN en JA), `figuren-2.jpg`, `home-joints.mp4`, `gratis-vs-pro.*`, `kit-d.jpg`, `pro-rig.jpg`, `bend.jpg`, `panel.jpg`, `poster-1200.jpg` en het perspakket.

## 4. Gumroad-profiel en Free
1. **Profiel:** banner wordt `profiel-en-1920x800.jpg` (weg: `profiel_banner.jpg`, **bureau**). Eén wissel, één keer opslaan.
2. **Free:** upload `F1-en-1920x1080.jpg`, `F2-en-1920x1080.jpg`, `8-en-1920x1080.jpg` en `F3-960x540.gif`, zet F1 vooraan. Er is ruimte, dus daarna pas de twee oude weg (`click-joints-free_cover-1.jpg` met **bureau**, `cover-2.jpg`).
3. Beeld in de beschrijving vervangen door `8-en-1920x1080.jpg`. Eigen tegel uploaden: `tegel-free-en-1200x1200.jpg`.

## 5. BOOTH gratis (9296940) en kit (9318023)
Eén keer "Save to publish", dus geen gemengd moment. **Wacht op Japanse versies:** `F1`, `F2`, `8` en `tegel-gratis-figuur` hebben in `reeks.json` nog geen Japans. Geen Engelse beelden op de Japanse pagina zetten.
- Gratis: F1, F2, 8, dan de twee Japanse buigbeelden (plek 4 en 5) laten staan of F3. Weg: plek 1, 2, 3, 6, 7, 8, 9 en 10. **Plek 10 en 1 hebben het bureau.** Kopieën `9296940_1` tot `_10`.
- Kit: tegel Gratis figuur vooraan. Weg: plek 1 (**mat**, korte broek) en 3. Plek 2 pas weg als er een kitbeeld is.

## 6. itch (alles in één keer opslaan)
| Pagina | Cover 630x500 | Beelden | Weg |
|---|---|---|---|
| Pro | `1-en-630x500.jpg` | `2`, `4`, `5`, `6` als `-960x540.gif` (hooguit 3 MB), `3`, `7`, `8` als `-en-1920x1080.jpg` | cover en beeld 2 (**bureau**), beeld 1 en 3 |
| Free | `F1-en-630x500.jpg` | `F1`, `F2`, `8` stil, `F3-960x540.gif` | cover en beeld 3 (**bureau**), beeld 1 en 2 |

In de tekst van Free staat een GIF die van dortus.com komt (`gratis-vs-pro-staand.gif`). Vervang hem op itch door `8`, en laat het bestand op de site staan.

## 7. Gumroad bundel, gratis figuur, Click Bind
1. **Bundel:** upload `tegel-bundel-en-1920x1080.jpg`, daarna de oude cover weg (**bureau**). Tegel wordt `-1200x1200` (**bureau**).
2. **Gratis figuur:** upload `tegel-gratis-figuur-en-1920x1080.jpg`, daarna de twee paarse weg. Tegel `-1200x1200`.
3. **Click Bind (Gumroad, BOOTH 9410457, Superhive, /click-bind/):** wacht op `bind-voor` en `bind-na`, die met de hand gemaakt moeten worden. Bewijsbeelden blijven. Voor BOOTH en Superhive ontbreken Japans en 2400x1200.

## 8. BOOTH Pro 9296907: NIET VOOR DE BEOORDELING OP 29 DEC
Daarna in één keer: `1`, `3`, `5`, `6`, `7`, `T`, steeds `-ja-1200x1200.jpg`, plus `8` als die Japans is. Weg: alle zeven oude (`9296907_1` tot `_7`; plek 1 en 6 **bureau**). Kleine correctie op de vervanglijst: plek 6 is Japans, niet Engels (daar hersteld).

## 9. Daarna
| Plek | Nieuw | Wanneer |
|---|---|---|
| Blender Extensions | `F1`, `F2`, `F3`, `-en-1920x1080.jpg`. Nooit 1 tot 8 | na 26 dec, met Free 0.1.15 en ja van Thijs |
| GitHub-README | `F1-en-1920x1080.jpg` als `media/droom.jpg`, `F3-960x540.gif` als `media/click-joints.gif`; deelbeeld `F1-en-1200x630.jpg`. Eén commit; zin over "whole figure" is dan ook weg | na Gumroad Free |
| BlendKit Pro | `1`, `3`, `5`, `6`, `7`, `-en-1200x1200.jpg` | na Superhive |
| BlendKit Free | `F1`, `F2`, `F3`, `-en-1200x1200.jpg` | idem |
| YouTube-omslagen | demo `Yte--ysR1ZI`: `6`; Ball Joints: `5`; Articulated: `1`. Van 1920x1080 naar 1280x720 verkleinen, onder 2 MB | laatste |
| Printables, Thangs, Cults3D | `tegel-gratis-figuur-en-1200x1200.jpg` vooraan, delenbeeld blijft | laatste |
| ArtStation | `1`, `3`, `7`, `-en-1200x1200.jpg` (tegel nu **bureau**) | laatste |

## 10. Wat V4 of de render nog moet leveren
1. **D staand, 800x1000, zonder kop:** houding, dicht, open, knie gebogen. Namen die `winkelset-site.py` verwacht: `3-en-800x1000`, `d-dicht-en-800x1000`, `d-open-en-800x1000`, `d-knie-en-800x1000`. Zonder de eerste gaat dortus.com niet door.
2. **`1-ja-1920x1080.jpg`** voor het makerspakket.
3. **Japans** voor `F1`, `F2`, `8`, `tegel-gratis-figuur` en `tegel-bind`.
4. Met de hand: opnames `6` en `F3`, `bind-voor`, `bind-na`. **Zonder 6 kan Gumroad Pro niet als hele set.** Reserve: zeven beelden zonder 6, nooit een oud schermbeeld ertussen.
5. Verhouding met de stijlgids: die zegt dat beeld 1 ook D en de hond toont, `reeks.json` rendert alleen de robot. Mijn alt-teksten volgen de reeks. Komt er toch een groep, dan moeten vier alt-teksten mee.

## 11. Na afloop, per winkel
Eén regel in `commercie/geplaatst.md` met tijd en controle. Na de laatste winkel: zoek op "bureau" in `winkelset-vervanglijst.md` en vink de 45 plekken af. Op 27 dec: `vul_in.py --zonder-actie` en de kerstregels weg.

## Wat ik niet heb
Geen kopie van Thangs, Cults3D en Jinxxy (geblokkeerd of offline). Superhive en ArtStation zijn eigen bronbestanden, niet live nagekeken. Van BOOTH en BlendKit is van een deel alleen de versie van 1024 pixels bewaard; van 22 beelden ligt het grotere origineel erbij. Of Gumroad pas bij Save publiceert en of een link na verwijderen blijft werken, is niet getest.
