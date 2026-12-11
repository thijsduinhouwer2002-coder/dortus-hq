STATUS: GEKEURD; Cults3D GEPLAATST 11 dec (zie geplaatst.md), Thangs GEPLAATST 11 dec 15:52 (model 1677781, zie geplaatst.md) (aparte keurder-agent, keuring nee op 2 moet-punten, nakeuring ja, 10 dec 2026, keuring-2026-12-10-printplatforms.md)

# Printplatforms: de gratis VRoid-figuur (kit D) op Thangs en Cults3D (MakerWorld en Thingiverse bewust niet) (do 10 dec 2026, vindbaarheids-agent)

Doel: verkeer. dortus.com had 30 tot 55 weergaven per pad in 6 dagen (`commercie/plaatsrij/2026-12-10-conversie-5.md`). Printers zoeken op printplatforms; deze kit staat nu alleen op Printables (Dortus heeft op Thangs en Cults3D wel al de tolerantietest). Plaatsen doet de hoofdchat (account per platform, Chrome). Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## 1. Wat er al is (GEZIEN)
- **Bestanden:** GitHub-release `printkit-d-30cm` (https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm), curl op de GitHub-API do 10 dec ±19:45 NL: 10 losse `AvatarSample_D_Body_*.stl` (1,1 tot 9,4 MB, elk 6 downloads), `AvatarSample_D_fit_test.zip` (1,4 MB, 8), `AvatarSample_D_free_poseable_figure_30cm.zip` (14,6 MB, 9), `AvatarSample_D_free_README.txt` (8), `AvatarSample_D_30cm_exploded.jpg` (10).
- **Feiten van de kit** (`producten/blender-gewrichten/winkel/plak-gratis-avatarkit.md`, gekeurd): 30 cm, 10 delen, 9 gewrichten; scharnieren ellebogen en knieën 0 tot 135°, heupen 0 tot 60°; kogels nek en schouders ±20°; speling 0,20 mm; fit test 5 kogels en 5 scharnieren van 0,10 tot 0,30 mm. Bron: AvatarSample_D van opengameart, CC0. **Niemand van ons heeft hem geprint.**
- **Beelden** (alleen bestaande renders, geen foto van een print, geen AI-beeld): `ontwerp/pro-avatar-kit-d/beelden/kit-d-1200x1200.jpg` (vierkant, op het beeld staat "Rendered in Blender"), `kit-d-1920x1080.jpg`, `kit-d-slicer.png` (schermbeeld PrusaSlicer, alle 10 delen op één bed), en `AvatarSample_D_30cm_exploded.jpg` uit de release.

## 2. Hoe Printables het doet (GEZIEN, curl op api.printables.com, do 10 dec ±19:40 NL)
Model 1944474 `Articulated Anime Figure from a VRoid Sample Avatar, Poseable, 30 cm, 9 Joints (Free, CC0)`, categorie Action Figures & Statues, licentie CC Public Domain, tags figure, anime, articulated, hinge, poseable, cc0, vrm, vroid. **5 downloads, 0 likes, 43 keer getoond.**
| Zoekwoord | Plek kit | Top 1 |
|---|---|---|
| vroid | **1** van 100 | wij |
| anime figure | 10 van 27 | Hatsune Miku – Anime Figure (1.175 dl) |
| poseable figure | 29 van 54 | Male and Female poseable Figure (550 dl) |
| poseable | 31 van 100 | Poseable Skeleton Army (19.097 dl) |
| articulated figure | niet in top 100 | Iron Man MK3 Articulated Figure (15.961 dl) |
| action figure | niet in top 100 | Iron Man action figure (4.720 dl) |
Les: wie "vroid" typt vindt ons; op de brede woorden wint wie veel downloads heeft. De printplatforms hieronder zijn dus vooral extra plekken om gevonden te worden op "vroid" en "anime figure", niet een manier om "action figure" te winnen.

## 3. Per platform: regels en stand
| Platform | Met curl te lezen? | Wat de regels zeggen | Besluit |
|---|---|---|---|
| **MakerWorld** | zoekpagina en voorwaarden 403; de regels staan op wiki.bambulab.com (200) | GEZIEN (https://wiki.bambulab.com/en/makerworld/tutorials/model-upload-guidelines): "Model gallery images must include at least three real printed images from different angles"; bij overtreding "Missing Real Printed Images" volgen "removal, reduced visibility". En: "Failure to Meet CC0 Model Requirements: Publishing a model under the CC0 license without including photos of a personally printed physical object". Verder verboden: "advertising or marketing content". | **Niet plaatsen.** Wij hebben geen foto van een echte print, en onze licentie is CC0. Pas als iemand de kit print en ons foto's mét toestemming geeft (of Thijs zelf print, besluit 10 dec "testprint nee"). |
| **Thangs** | 403 op zoek en voorwaarden | Wat we al weten (`commercie/geplaatst.md` 4 dec 10:35 en besluiten 4 dec 12:50): account Dortus bestaat, er staat al een gratis model (Ball Joint Tolerance Test, 1672874), een eigen licentie moet je aanmaken, en de AI-instelling staat sinds 4 dec op AI. Verder niet te lezen (GOK). | plakkaart A; hoofdchat leest eerst de regels in Chrome (deel 5) |
| **Cults3D** | 403 op zoek, voorwaarden en robots.txt | Wat we al weten (`geplaatst.md` 4 dec 11:15, besluiten 4 dec 12:50): account thijs_dortus bestaat, er staat al een gratis model (Ball Joint Tolerance Test, CC BY), Cults3D zet links als platte tekst, en er is een vinkje "Made with AI" dat sinds 4 dec aan staat. | plakkaart A, met de kortste zelfpromotie (één regel naar dortus.com, geen link naar een andere winkel; Cults3D is zelf een winkel) |
| **Thingiverse** | 403 op zoek en beleid | Sinds maart 2026 weigert Thingiverse door AI gemaakte content (DERDEN, https://all3dp.com/4/thingiverse-gave-ai-models-the-boot-but-other-repositories-suggest-thats-the-wrong-fight/, genoteerd in `geplaatst.md` 3 dec 16:03 met "Geen nieuwe uploads op Thingiverse en MyMiniFactory"). Wij moeten de AI-vraag eerlijk met ja beantwoorden. | **Niet plaatsen.** Staand besluit van de hoofdchat (3 dec). Wil de hoofdchat het toch, dan is dat een nieuw besluit. |

Ik heb geen botcontrole omzeild. Zoekmachines via curl gaven geen bruikbare uitslag (DuckDuckGo 202, Bing andere uitslagen voor bots); Search1API heeft geen tegoed (402), en geld uitgeven mag niet zonder ja van Thijs.

## 4. Plakkaart A: Thangs en Cults3D (zelfde tekst, eigen utm)
**Titel (97 tekens):** `Poseable Anime Action Figure from a VRoid Sample Avatar, Articulated, 30 cm, 9 Joints (Free, CC0)`. Is het titelveld korter: eerst `, Articulated` weg (84 tekens), dan `, 30 cm` (77).

**Korte tekst of samenvatting (waar een veld is, 138 tekens):** `An anime figure on your desk that you can pose: a VRoid sample avatar as a free, articulated action figure kit, 30 cm, 10 parts, 9 joints.`

**Categorie:** Thangs: wat het dichtst bij "Toys" of "Figures" ligt; Cults3D: Game > Figurines (of "Art" > Figurines, wat er is). Allemaal GOK tot de hoofdchat het formulier ziet.

**Tags (10; minder plekken: van voren af):** `poseable`, `articulated`, `action figure`, `anime figure`, `vroid`, `ball joint`, `hinge`, `figure`, `cc0`, `fit test`

**Licentie:** Creative Commons Public Domain (CC0), zoals de avatar en zoals op Printables. Thangs: een eigen licentie aanmaken met de naam CC0 en de link https://creativecommons.org/publicdomain/zero/1.0/. Heeft een platform geen CC0 (Cults3D gaf eerder CC BY): kies CC BY en vervang in de tekst `License: CC0, like the original. Use it however you like.` door `The original avatar is CC0. This upload is CC BY because this site has no CC0 option; please credit Dortus if you share it.`

**Soort upload:** is er een keuze "Original" of "Remix": **Remix** (gemaakt van een CC0-avatar van opengameart), bron https://opengameart.org/content/vroid-studio-cc0-models.

**Bestanden:** de 10 losse `AvatarSample_D_Body_*.stl`, `AvatarSample_D_fit_test.zip` (of de 20 fit-test-STL's los als zip niet mag) en `AvatarSample_D_free_README.txt`, uit de release hierboven. Weigert een platform een bestand van 9,4 MB (hoofd, romp): dan de hele zip van 14,6 MB, of stoppen en melden.

**Beelden, in deze volgorde:** `kit-d-1200x1200.jpg` (vraagt het platform 4:3 of 16:9: `kit-d-1920x1080.jpg`), `kit-d-1920x1080.jpg`, `AvatarSample_D_30cm_exploded.jpg`, `kit-d-slicer.png`. Bijschrift waar dat kan: onder de drie renders `Render in Blender, not a photo of a print.`, onder het slicerbeeld `PrusaSlicer preview: all 10 parts on one bed.`

**AI-vraag:** vraagt het formulier of AI is gebruikt: eerlijk **ja** ("AI-assisted" als die keuze er is; op Thangs en Cults3D staat die instelling sinds 4 dec al aan, laat hem aan). In de tekst zelf geen AI-regel: besluit Thijs 3 dec 15:48, "In titels en teksten zelf blijft AI weg", alleen het vakje eerlijk aanvinken.

**Beschrijving (Engels, letterlijk plakken; `<bron>` vervangen per platform, zie onder):**
```
An anime figure on your desk that you can pose. This free kit is AvatarSample_D, a VRoid sample avatar, as a poseable, articulated action figure, ready to print: 30 cm tall, 10 parts, 9 joints.

Joints:
- Elbows and knees: hinges that bend 0° to 135°
- Hips: hinges that bend 0° to 60°
- Neck and shoulders: ball joints, 20° each way
Every joint has 0.20 mm clearance.

Sliced in PrusaSlicer 2.7.2 (Prusa MK4, PLA, 0.2 mm layers, supports on): all 10 parts fit on one bed, about 7.5 hours and 134 g of PLA. These are PrusaSlicer's estimates; we did not print this figure ourselves. The pictures are renders in Blender, not photos of a print. If you print it, we'd love to see a make.

Print the fit test first. fit_test has five ball joints and five hinges with clearances from 0.10 to 0.30 mm, each marked on top. Print them with the same printer and settings as the figure. If 0.20 is too tight or too loose on your printer, the figure parts will be too.

Parts: head, torso, upper arms, forearms, thighs and shins. The ball sits on one part and the socket on the other; the socket opening is a little narrower than the ball, so it takes firm, even pressure to push the ball in. Don't force a tight joint, a part can break. README.txt explains each joint and the order to put it together.

The skirt of this avatar is made of loose panels with no thickness. Those panels were left out, so the skirt is shorter than on the avatar. Very thin loose bits of hair and clothing were left out too.

Source: free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha): https://opengameart.org/content/vroid-studio-cc0-models
This AvatarSample_D comes from an early alpha of VRoid Studio and is not the same as the sample with that name in VRoid Studio today. License: CC0, like the original. Use it however you like.

Made with Click Joints Pro, a Blender add-on that turns your own VRoid avatar or rigged character into a figure like this: https://dortus.com/avatar/?utm_source=<bron>&utm_medium=free-kit&utm_campaign=gratis-kit-d
```

**utm per platform (`<bron>`):** Thangs `thangs`, Cults3D `cults3d`. (MakerWorld later: `makerworld`.)

**Waarom zo:**
- Droom eerst ("An anime figure on your desk that you can pose"), dan de feiten van de kit, zoals op Printables. De zoekwoorden poseable, articulated, action figure, anime figure, VRoid staan in titel en eerste zin.
- Zelfpromotie is één regel ("Made with Click Joints Pro ...") naar dortus.com/avatar, geen prijzen en geen winkellinks: op een gratis-modelsite valt een lijst met prijzen als reclame (MakerWorld verbiedt het met zoveel woorden; voor Thangs en Cults3D GOK). dortus.com/avatar heeft zelf de knoppen naar Pro en Studio met eigen utm.
- Eerlijk: "we did not print this figure ourselves" en "renders, not photos" staan er, zoals op Printables (besluit: "We did not print" blijft, `commercie/geplaatst.md` 10 dec 07:19). Nooit "not print tested", nooit "klikt". Geen v1.3, geen nepcijfers (de slicertijd staat er als schatting van PrusaSlicer).
- "turns your own VRoid avatar or rigged character into a figure like this": Figure from rig deed precies dat met deze avatar (README van de kit, gekeurd). Geen "in one click" en geen belofte dat elke avatar zo uitkomt: dat staat op dortus.com/avatar uitgelegd.

## 5. Volgorde voor de hoofdchat (stopt bij de eerste fout)
1. Per platform in Chrome, voor je iets plakt: lees de upload- of communityregels op (a) een eis van echte printfoto's (zoals MakerWorld: dan niet plaatsen), (b) AI-melding, (c) links naar buiten en zelfpromotie, (d) CC0 als licentie. Zet het antwoord als één regel onder deze kaart. Botst iets met deze tekst: niet plaatsen, terug naar Vindbaar.
2. Account: de bestaande accounts gebruiken (Thangs Dortus, Cults3D thijs_dortus; deel 3). Vraagt iets geld of een betaald plan: niet doen, eerst Thijs.
3. Model aanmaken met deel 4. Eerst als concept bekijken waar dat kan.
4. Na plaatsen: één regel in `commercie/geplaatst.md` met de link, en het platform en zijn zoekwoord ("vroid", "poseable figure") toevoegen aan `meters/zoekplek.py` als dat platform curl toelaat (nu niet: beide 403). Zet de regels die je in stap 1 las ook in `commercie/geplaatst.md`, zodat de volgende kaart ze niet als GOK hoeft te schrijven.
5. Meten: bezoeken met `utm_source=thangs` en `cults3d` op dortus.com (Umami), en downloads in het dashboard van elk platform, na 7 dagen in `meters/stand.md`.

## 6. Niet gedaan
- Thingiverse: niet plaatsen (deel 3, AI-weigering sinds maart 2026, besluit hoofdchat 3 dec).
- MakerWorld: niet plaatsen (deel 3). Het enige wat het verandert: een echte printfoto. Dat staat ook bovenaan het bewijs-doel in CLAUDE.md (reviews en printfoto's).
- Printables: niets veranderd. De titel en tags zijn al goed (plek 1 op "vroid"); op de brede woorden beslissen downloads.
