STATUS: WACHT OP ECHTE PRINT. Niet plaatsen tot (1) een codehouder figuur G of D echt geprint heeft en we die foto mogen gebruiken, en (2) de hoofdchat de licentie van de VRoid-voorbeeldavatar zelf in Chrome bevestigd heeft (punt 7). Keuring: zie punt 10.

# Betaald figuur G, 30 cm, met standaard en printgids (di 15 dec 2026, agent figuur-betaald)

Opdracht: ja Thijs 15 dec. Een betaalde uitgewerkte versie van ons VRoid-voorbeeldfiguur klaarzetten, zodat hij live kan zodra er een echte print is. Niets geplaatst, niets geüpload. Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Grondslag: `commercie/vinden/2026-12-15-betaalde-figuren.md` (prijs $9 tot $12, Gumroad eerst, getal op het beeld, effen achtergrond, "make your own" als opening).

## 1. Wat er klaarstaat
| Wat | Pad | Stand |
|---|---|---|
| Delen (9 STL) en fit test (26 STL) | release `voorbeeldfiguur-G` (15 dec 09:20 UTC, opening 98%, dezelfde bestanden als de gratis kit G) | GEZIEN, niet gewijzigd |
| Standaard | `producten/figuren/vroid-betaald/stand/stand_standing.stl` (bron `bron/standaard.py` + `bron/standaard_blender.py`) | nieuw, zie 2 |
| Printgids (Engels) | `producten/figuren/vroid-betaald/printgids.md` en `printgids.pdf` (bron `bron/gids_pdf.py`) | nieuw |
| Winkelbeelden | `producten/figuren/vroid-betaald/beelden/` (bron `bron/render_betaald.py`, `bron/opmaak_betaald.py`) | nieuw, zie 4 |
| Zip voor de winkel | `python3 producten/figuren/vroid-betaald/bron/pakket.py <map>` maakt `Poseable_Anime_Figure_G_30cm.zip` (parts/, fit_test/, stand/, print_guide.pdf) | getest, 24,4 MB, 9 delen + 26 fit test + standaard + gids (GEZIEN); zip niet in de repo (40 MB torso) |
| Extra handen | **niet gemaakt**, zie 3 | ontbreekt |

## 2. Standaard (GEZIEN, gemeten)
- Ronde voet Ø120 x 5 mm, paal achter de figuur (12 x 9 mm), arm naar voren met schoor, C-klem die van achteren om de taille gaat (z 203 tot 210 mm, de smalste plek tussen rok en borst). Hoogte 215 mm. Eén gesloten lichaam (trimesh: watertight, 1 lichaam), 87,2 cm³ (gewicht GOK ±105 g PLA bij volle vulling, minder met 15%).
- De klem volgt de echte doorsnede van de torso-STL uit de release, met 0,30 mm speling. De opening voorin is 32,28 mm, de taille 32,74 mm breed plus 2 x 0,30 speling: de klem moet ±0,9 mm opbuigen om erop te gaan (GEZIEN, `stand/stand_info.json`). Of dat in PLA goed voelt is niet getest: GOK.
- Botsing (GEZIEN, 20.000 punten op de standaard tegen elke STL): kleinste afstand klem tot torso 0,29 mm, geen punt binnen een deel. De voeten staan op de voet (afstand 0,01 mm).
- Het figuur zelf is niet veranderd: geen gat, geen pen.
- Printen: de arm en de klem hangen in de lucht, dus steun eronder (staat in de gids). Bouwhoogte 215 mm (MK4 220, Bambu X1/P1/A1 256, Ender 3 250; A1 mini 180 past niet). Een hogere "vlieg"-standaard (255 mm) heb ik weggelaten: past op te weinig printers.

## 3. Extra handen: weggelaten, eerlijk
De handen zitten vast aan de onderarm (één STL). Een vuist of open hand vraagt een wisselbare pols (nieuw gewricht in de onderarm) en een nieuw gevormde hand. Dat kan niet eenvoudig uit de bestaande hand zonder de onderarm te veranderen, en die is dan niet meer gelijk aan wat een codehouder print. Niet gedaan. De tekst noemt geen handen.

## 4. Beelden (render in Blender, geen foto, geen AI)
Map `producten/figuren/vroid-betaald/beelden/`:
1. `hoofd-1600x1200.jpg` (4:3, hoofdbeeld): de geposeerde figuur op de standaard (linkerbeen opgetrokken, armen verschillend, alleen binnen het gemeten bereik), effen staalblauw, kop "Poseable Anime Figure", "STL files · stand included", gouden pil "30 cm · 8 points of articulation", onderregel "Render in Blender, not a photo of a print."
2. `hoofd-1200x1200.jpg`: zelfde, vierkant.
3. `delen-1600x1200.jpg`: de delen uitgelegd (Exploded view van de add-on) met de standaard ernaast, kop "The parts and the stand". Let op: in de Exploded view blijven de dijen onder de rok, de heupen zijn niet te zien (keuring A6); daarom staat er geen "9 parts" meer op dit beeld. Beter: opnieuw renderen met de dijen los.
Gemaakt van het .blend uit Pro (lokaal, Blender 5.3.0) met het net van de STL's uit de release erin gezet, zodat het beeld de bestanden toont die de koper krijgt. Kleur van de avatar, goud bij de gewrichten, standaard donker.
Punten van articulatie geteld (GEZIEN, `AvatarSample_G_uitslag.json`): schouders 2, ellebogen 2, heupen 2, knieën 2 = **8**. Nek overgeslagen, hoofd vast aan de torso.
**Voor plaatsen:** het hoofdbeeld moet een echte print worden of krijgen (onderzoek punt 4 en 8: toppers tonen echte prints). Plan: echte printfoto van de codehouder als beeld 1, deze render als beeld 2.

## 5. Winkel en prijs
- Winkel: **Gumroad** eerst (onderzoek punt 3), daarna Cults3D. Niet MyMiniFactory zolang de AI-vraag bij ons "ja, AI-assisted" is (hun AI-beleid).
- Prijs: **$5 voorstel (of $5+ betaal wat je wilt)** zolang de delen gelijk zijn aan de gratis kit; **$9** pas als de spelingvarianten 0,15 en 0,25 mm erin zitten (keuring A11). Eerder voorstel was $9 (onderzoek: $5 simpel, $15 tot $20 uitgewerkt met accessoires; wij hebben één standaard, geen handen of wapens). Naar $12 pas als er extra handen of fit-varianten bij zitten. Prijs keurt Daan of Lotte (CLAUDE.md).
- Let op, eerlijk: de 9 delen zijn dezelfde als de gratis kit G op Printables, Thangs en Cults3D. Wat je koopt is de standaard, de printgids en het gemak van één zip. Dat staat in de tekst ("the parts are the same as the free version"). Voorstel om het verschil groter te maken voor live gaan: dezelfde figuur ook met 0,15 en 0,25 mm speling (Pro kan dat, één run per maat), dan is de betaalde versie "fits your printer".

## 6. Tekst (Engels, Gumroad)
**Titel:** `Poseable Anime Figure G: 30 cm Articulated Action Figure STL with Stand`
**Samenvatting (één zin):** `A 30 cm anime figure you print at home and pose on your desk: 8 points of articulation, a stand with a waist clip, and a print guide.`

**Beschrijving:**
```
Put a 30 cm anime figure on your desk and give her a pose: one knee up, elbows bent, standing on one leg. The stand has a clip that goes around her waist from behind.

What you get
- 9 parts, ready to print: torso with head and dress, upper arms, forearms with hands, thighs, shins with shoes
- 8 points of articulation: shoulders (ball joints, 20 degrees each way from arms out to the side; the arms do not hang down along the body), elbows and knees (hinges, 0 to 135 degrees), hips (hinges, 0 to 56 degrees)
- A stand: round base and a clip that goes around the waist from behind
- A fit test strip: ball joints and hinges with clearances from 0.10 to 0.30 mm, so you know before you print the figure
- A print guide (PDF): parts, suggested orientation, suggested settings, assembly order

Size: 30 cm tall. The torso needs 186 mm build height, the stand 215 mm.
Suggested settings: PLA, 0.2 mm layers, 3 walls, 15% infill, tree supports. A starting point; adjust to your printer.

Print the fit test first. All joints use 0.20 mm clearance and a 98% socket opening. If those pieces of the strip are too tight or too loose on your printer, the figure joints will be too.

The parts are the same as our free version of this figure. This paid version adds the stand, the print guide and everything in one download.

The pictures are renders in Blender, not photos of a print. The colours come from the avatar; your print has the colour of your filament, or paint it.

Source: AvatarSample_G, a free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha): https://opengameart.org/content/vroid-studio-cc0-models. Not the same as the sample with that name in VRoid Studio today.

Made with Click Joints Pro: turn your own character into a poseable figure.
Every joint in this figure was made by Click Joints Pro, a Blender add-on. Load your own character, click once, and get print-ready parts with ball joints and hinges.
https://dortus.com/click-joints/?utm_source=figuur-betaald
```
Na een echte print: de zin over renders aanpassen naar wat het beeld dan is ("Photo of a print by <naam, met toestemming>").

**Tags (Gumroad, max 5 aanbevolen; Cults3D meer):** `articulated figure`, `poseable`, `action figure stl`, `anime figure`, `ball joint`; extra voor Cults3D: `3d print figure`, `stand`, `fit test`, `30cm`, `cc0`.

## 7. Licentiecheck (moet, voor plaatsing)
De licentie van de VRoid-voorbeeldavatar moet de **hoofdchat zelf in Chrome** bevestigen voor plaatsing: de officiële VRoid-helppagina "Do VRoid Studio's sample models come with conditions of use" (vroid.pixiv.help, gaf curl 403). Wat we nu hebben: opengameart zegt CC0 voor AvatarSample D tot G (GEZIEN 14 dec), en het VRM-bestand zelf zegt commercieel gebruik, bewerken en herverdelen toegestaan, vermelding niet nodig (GEZIEN 14 dec). Verkopen van een betaald bestand leunt dan op CC0 uit de tweede hand. Nooit "VRoid" als merk in de titel (staat er niet in).

## 8. Bestandslijst in de zip
```
parts/Body_torso.stl              (40,0 MB)
parts/Body_left_upper_arm.stl     parts/Body_right_upper_arm.stl
parts/Body_left_forearm.stl       parts/Body_right_forearm.stl
parts/Body_left_thigh.stl         parts/Body_right_thigh.stl
parts/Body_left_shin.stl          parts/Body_right_shin.stl
fit_test/ (26 STL)
stand/stand_standing.stl          (0,3 MB)
print_guide.pdf
```
De zip is 24.409.382 bytes, 37 bestanden (GEZIEN, `pakket.py` 15 dec, uit de release).

## 9. Hoe opnieuw maken
1. `python3 bron/standaard.py <torso.stl uit de release> <map>` en `blender -b --python bron/standaard_blender.py -- <map>` (Blender 4.2 of 5.3).
2. Het .blend: `ontwerp/voorbeeldfiguur/bron/bouw.py` met Pro van main (lokaal 15 dec, 851 s, zelfde 8 gewrichten als de release). Dan `bron/render_betaald.py` met AV_STL (delen uit de release), AV_STAND en de pose uit `.github/workflows/voorbeeldfiguur.yml` (AV_HOEK 195, AV_DRAAI 55, AV_UIT 1.5), AV_ALLEEN figuur en uit.
3. `python3 bron/opmaak_betaald.py <kit_figuur.png> <kit_uit.png> 8 beelden`, `python3 bron/gids_pdf.py printgids.md printgids.pdf`, `python3 bron/pakket.py <map>`.

## 10. Keuring
- Keuring 1 (aparte keurder, `commercie/plaatsrij/keuring-2026-12-15-figuur-betaald.md`): **Akkoord nee**, deel C 5/4/6. Goed: 8 gewrichten (release), utm 200, standaard gesloten 87,2 cm³, render overal gemeld, geen AI of VRoid in titel, check.py OK.
- Moet-punten en wat ermee gedaan is:
  1. Beloftes over de klem en vrij poseren: tekst en gids aangepast ("a clip that goes around her waist", "made to grip"; geen "so the pose stays" of "the way you want"). Gedaan.
  2. Schouderbereik: tekst en gids zeggen nu dat de armen 20 graden rond de uitgestrekte houding bewegen en niet langs het lichaam hangen (de render met 20 graden omlaag laat dat zien). Gedaan.
  3. Delenbeeld toont geen 9 losse delen (dijen onder de rok): kop veranderd naar "The parts and the stand"; opnieuw renderen met de dijen los is **open**.
  4. Reden om te betalen: prijsvoorstel naar $5 zolang er geen spelingvarianten zijn; varianten 0,15 en 0,25 mm maken is **open**. Prijs naar Daan of Lotte.
  5. Blinde test en Daan of Lotte op het hoofdbeeld: **open**, pas zinvol met de echte printfoto als beeld 1.
- Geen nakeuring gedaan (tijd op); punten 3, 4 en 5 blijven staan voor plaatsing.
(volgt)
