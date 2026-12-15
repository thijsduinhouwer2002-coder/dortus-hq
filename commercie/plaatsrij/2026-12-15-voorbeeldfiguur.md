STATUS: DEELS GEPLAATST (Printables 14 dec, gepubliceerd 15 dec; Cults3D 15 dec; Thangs nog niet). GEKEURD (aparte keurder: nakeuring 2 deel C 8/8/8; blinde test hoofdbeeld GESLAAGD, Gemini 1,0, organisatie/blindtest/uitslag/voorbeeldfiguur-hoofd-2026-12-14-1726.md). Daan op het hoofdbeeld is gevraagd (berichten/daan.md) maar heeft nog niet gekeken. Nog niet geplaatst.

# Gratis voorbeeldfiguur AvatarSample_G op Printables, Thangs, Cults3D (ma 14 dec 2026, voorbeeldfiguur-agent)

Opdracht: ja Thijs 14 dec, gratis beweegbaar voorbeeldfiguur gemaakt met Click Joints Pro van een CC0 VRoid-voorbeeldavatar, met link naar Pro. Doel: printers bereiken en printfoto's krijgen. Plaatsen doet de hoofdchat (Chrome, bestaande accounts). Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## 1. Waarom AvatarSample_G en niet nog eens D
AvatarSample_D staat al als gratis kit op Printables (1944474), Thangs (1677781) en Cults3D (geplaatst.md 6 en 11 dec). Dezelfde figuur nog eens uploaden is een dubbel model op dezelfde site. Daarom een tweede figuur van een andere avatar uit hetzelfde CC0-pakket: een nieuw model, een nieuwe kans om gevonden te worden, en een tweede bewijs dat Pro het met elke VRoid-avatar doet. In de tekst verwijst hij naar de D-kit als "another free figure".

## 2. Licentie van het voorbeeldmodel (nagekeken 14 dec)
- opengameart, https://opengameart.org/content/vroid-studio-cc0-models (curl 14 dec, GEZIEN): licentie CC0; "These models come from the alpha versions of VRoid Studio and were explicitly released by VRoid under CC0." AvatarSample A tot C ontbreken omdat die andere voorwaarden hebben; D tot G "are unrelated to the samples with the same names in the current version".
- In het VRM-bestand zelf (meta, GEZIEN met Python 14 dec): auteur "VRoidプロジェクト", licentie VRoid Hub met `corporate_commercial_use=allow`, `modification=allow`, `redistribution=allow`, `credit=unnecessary`. Geldt voor E, F en G.
- De officiële VRoid-hulppagina (vroid.pixiv.help 4402614652569) geeft 403 (Cloudflare); niet omzeild. Zelfde stand als besluit 6 dec voor D.
- Wij zetten de figuur op CC0, net als D, en noemen altijd: "free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha)". Nooit "the sample avatar from VRoid Studio".

## 3. Bestanden (GEZIEN in release, zie deel 9)
GitHub-release `voorbeeldfiguur-G`: https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/voorbeeldfiguur-G (CC0-avatar, openbaar). Gemaakt in Actions (workflow `voorbeeldfiguur.yml`, run 49313671005 en de twee runs na 9619ef7 en ec20b7e), Pro van main, Blender 5.3.0, 30 cm.
| Bestand | Wat | Grootte (GEZIEN) |
|---|---|---|
| `AvatarSample_G_Body_*.stl` (9) | torso (met hoofd), 2 upper arms, 2 forearms, 2 thighs, 2 shins | torso 38,1 MB, de rest 1,3 tot 2,4 MB |
| `AvatarSample_G_fit_test.zip` | Fit test strip: 5 kogels en 5 scharnieren, speling 0,10 tot 0,30 mm (20 STL), plus README | 1,3 MB |
| `AvatarSample_G_free_poseable_figure_30cm.zip` | alles samen: parts/, fit_test/, exploded.jpg, README.txt | 22,4 MB |
| `AvatarSample_G_free_README.txt` | uitleg per gewricht, in elkaar zetten, bron en licentie | 3,5 KB |
| `AvatarSample_G_exploded.jpg` | Workbench-beeld van de delen (uit de add-on) | 100 KB |
| `AvatarSample_G_Body_torso.3mf` | dezelfde torso als 3MF (799.618 driehoeken, zelfde maat), voor sites waar 38 MB te groot is. Staat NIET in de release maar bij Thijs: `C:\Users\thijs\Projects\dortus-uitgaven\voorbeeldfiguur-G\` (gemaakt met `ontwerp/voorbeeldfiguur/bron/stl_naar_3mf.py`) | 9,4 MB |
Maten (GEZIEN, gemeten in de STL's): torso 110 x 90 x 186 mm, shin 16 x 37 x 105, thigh 25 x 27 x 63, forearm 67 x 31 x 26, upper arm 48 x 23 x 24. Uitslag Pro (GEZIEN, `AvatarSample_G_uitslag.json`): 8 gewrichten, 9 delen, open: geen, fouten: geen, dijen samen: nee; overgeslagen: Neck ("only a tiny ball fits here"), dus het hoofd zit vast aan de torso.
Waarom G: E kreeg ook 8, maar zonder rechterschouder (één arm vast, scheef); F kreeg 8 zoals G. G heeft beide armen en beide benen beweegbaar en een tweede, ander uiterlijk dan D (jurk, paardenstaart). E en F staan als proef in releases `voorbeeldfiguur-E` en `-F`; niet plaatsen.

## 4. Afgekeken (Printables-API, curl 14 dec ±15:00 NL, GEZIEN; MakerWorld, Thangs en Cults3D geven 403 op zoeken)
| Model | Downloads | Titel | Eerste beeld | Beschrijving | Tags |
|---|---|---|---|---|---|
| Iron Man MK3 Articulated Figure (225299) | 16.002 | "<naam> Articulated Figure", kort | echte foto van de figuur in een stoere pose, geen tekst | eerst wie en wat, dan "FULL INSTRUCTIONS", genummerd: wat zit erin, printen, in elkaar | toy, figure, articulated, poseable, actionfigure, jointed, collectible |
| Substratum Protobody Girl Posable Action Figure (962949) | 1.828 | "<naam> Posable Action Figure" | render-achtig beeld van de hele figuur | "Highly articulated", "15 points of articulation", welk materiaal voor welk deel | figure, girl, actionfigure, balljoint, bjd, balljointeddoll |
| Omega-Man: Poseable Action Figure (638093) | 1.156 | "<naam>: Poseable Action Figure" | foto van de figuur | "Fully poseable action figure with 14 points of articulation", print één plaat, dan in elkaar | figure, poseable, actionfigure |
Patroon dat we kopiëren (niet de inhoud): korte titel met de naam vooraan en "Poseable/Articulated Action Figure"; eerste beeld = de figuur zelf, groot, in een pose, bijna geen tekst; eerste zin "points of articulation"; daarna een genummerde lijst; tags actionfigure, articulated, poseable, balljoint. Wat wij niet hebben: een echte foto. Daarom staat "Rendered in Blender, not a photo of a print." op elk beeld en in de tekst.

## 5. Per platform
| Platform | Account (GEZIEN in geplaatst.md) | Mag het? | utm_source |
|---|---|---|---|
| **Printables** | "Thijs (Dortus)", Google via het Dortus-adres (25 nov) | ja, renders mogen (D staat er zo) | `printables` |
| **Thangs** | "Dortus", gebruikersnaam thijs96514971290 (4 dec) | ja; "Show a real photo ... whenever possible" is een tip (11 dec) | `thangs` |
| **Cults3D** | thijs_dortus (4 dec) | ja; printfoto's zijn een tip; geen downloadlinks in bestanden; geen links naar andere winkels | `cults3d` |
**Ontbrekende accounts: geen.** Printables, Thangs en Cults3D bestaan; er hoeft niets nieuws gemaakt te worden.
MakerWorld staat bewust niet op deze kaart: de regels eisen 3 echte printfoto's (wiki.bambulab.com, curl 14 dec, GEZIEN). Pas als een maker die met toestemming geeft, komt er een aparte kaart. (Het account "thijs dortus" bestaat al.)

Link naar Pro (zelfde doel als de D-kit, de pagina heeft de knoppen naar Pro $19 en Studio $49):
`https://dortus.com/avatar/?utm_source=<bron>&utm_medium=free-figure&utm_campaign=voorbeeldfiguur`
Cults3D zet links als platte tekst; dat is goed zo.

## 6. Tekst (Engels, letterlijk plakken; `<bron>` per platform)
**Titel Printables en Cults3D:** `VRoid Sample Avatar G: Poseable Anime Action Figure, 30 cm, 8 Points of Articulation (Free, CC0)`
**Titel Thangs (max 50 tekens):** `Poseable VRoid Anime Figure G (Free, CC0)`
**Samenvatting (Printables max 120 tekens):** `A free anime action figure you can pose: a VRoid sample avatar in 9 parts with 8 joints, 30 cm tall. Print it, pose it.`
**Categorie:** Printables: Toys & Games > Action Figures & Statues. Cults3D: Game > Action Figures, meta Articulated en Remix. Thangs: Action Figures & Collectibles en Articulated.
**Tags (Printables: losse woorden; anders zoals hier, van voren af als er minder plekken zijn):** `actionfigure`, `poseable`, `articulated`, `vroid`, `anime`, `figure`, `balljoint`, `hinge`, `cc0`, `fittest`
**Licentie:** CC0 (Printables "Creative Commons, Public Domain"; Cults3D CC0 uit de lijst; Thangs licentiebestand CC0-1.0.txt zoals bij D). **Soort:** Remix van https://opengameart.org/content/vroid-studio-cc0-models.
**AI-vraag:** eerlijk **ja** / "AI-assisted" (zelfde als D: het script en de tekst zijn met hulp van AI gemaakt). Geen AI-regel in de tekst zelf.

**Beschrijving:**
```
An anime action figure for your desk that you can pose. This is AvatarSample_G, a free VRoid sample avatar, turned into a poseable figure: 30 cm tall, 9 parts, 8 points of articulation.

Made with Click Joints Pro from the free VRoid sample avatar. Print the Fit test strip first. Show us your print!

Points of articulation:
- Elbows and knees: hinges that bend 0° to 135°
- Hips: hinges that bend 0° to 56°
- Shoulders: ball joints, 20° each way
The head and neck are part of the torso (the neck was too thin at 30 cm for a ball joint). Every joint has 0.20 mm clearance.

1. Fit test strip
fit_test has five ball joints and five hinges with clearances from 0.10 to 0.30 mm, each marked on top. Print them with the same printer and settings as the figure. If 0.20 is too tight or too loose on your printer, the figure joints will be too.

2. Print the parts
Settings we suggest: PLA, 0.2 mm layers, 3 walls, 15% infill, supports on (tree or organic supports come off the hair and hands most easily). Files are in millimetres. The torso (with the head) is the biggest part: 110 x 90 x 186 mm, so check your build height.

3. Put it together
Shoulders: the ball sits on one part and the socket on the other. The socket opening is a little narrower than the ball, so it takes firm, even pressure to push the ball in. Elbows, knees and hips: push the tongue straight into the slot. Don't force a tight joint, a part can break. README.txt explains each joint and the order to put it together.

We did not print this figure ourselves. The pictures are renders in Blender, not photos of a print. The colours come from the avatar's texture; your print will be the colour of your filament, or paint it. Very thin loose bits of hair and clothing were left out because they are too thin to print.

Show us your print! Post a make here, or send a photo (even just of the Fit test strip) and get a free Click Joints Pro code: https://dortus.com/click-joints/prints/?utm_source=<bron>&utm_medium=free-figure&utm_campaign=voorbeeldfiguur

Source: free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha): https://opengameart.org/content/vroid-studio-cc0-models
This AvatarSample_G comes from an early alpha of VRoid Studio and is not the same as the sample with that name in VRoid Studio today. License: CC0, like the original. Use it however you like.

Want your own VRoid avatar, or another rigged character, as a figure like this? Click Joints Pro is the Blender add-on that made this one: https://dortus.com/avatar/?utm_source=<bron>&utm_medium=free-figure&utm_campaign=voorbeeldfiguur
```
Thangs weigert het gradenteken: daar "degrees" in plaats van "°" (zoals bij D).

## 7. Printadvies (staat ook in de beschrijving)
- Eerst de Fit test strip (map fit_test, 20 STL's: 5 kogels en 5 scharnieren van 0,10 tot 0,30 mm), zelfde printer en instellingen als de figuur.
- Voorstel (geen meting, wij printten niet): PLA, laag 0,2 mm, 3 wanden, 15% vulling, steun aan (tree of organic).
- Speling in de figuur: 0,20 mm. Past 0,20 niet in de strip, dan passen de gewrichten van de figuur ook niet; de tekst verwijst dan naar Pro, waarin je de speling zelf kiest.
- Torso is 186 mm hoog: past op bedden met minstens ±190 mm bouwhoogte (MK4, Bambu X1/P1/A1, Ender 3); op een A1 mini (180 mm) niet zonder te schalen, en schalen verandert de speling.
- Geen printtijd of grammen: er is voor G geen slicer gedraaid (bij D wel). Niet verzinnen.

## 8. Beelden, in deze volgorde (alle drie echte Cycles-renders van de STL-delen, geen AI, geen nep-foto)
Map `ontwerp/voorbeeldfiguur/beelden/` (opmaak `bron/opmaak.py`, renders uit de release):
1. `AvatarSample_G-hoofd-1600x1200.jpg` (4:3): hoofdbeeld op alle platforms. Geposeerde figuur groot rechts (been omhoog, knie gebogen), links een uitvergroting van een echte kogel en scharnier en de 9 delen uit elkaar, kop "Free poseable figure", pil "9 parts, 8 joints, 30 cm", onderregel (groot, licht) "Render in Blender, not a photo of a print. Free VRoid sample avatar, CC0." Vraagt een site vierkant: `AvatarSample_G-1200x1200.jpg`.
2. `AvatarSample_G-figuur-1200x1500.jpg`: alleen de geposeerde figuur.
3. `AvatarSample_G-delen-1600x1200.jpg`: "The 9 parts, pulled apart".
Bijschrift waar dat kan: "Render in Blender, not a photo of a print." Op Thangs: elk beeld als "Render" markeren (zoals D).
Let op: de kleuren komen van de textuur van de avatar; een print is één kleur (of beschilderd). Dat staat niet op het beeld; de onderregel zegt wel dat het een render is (zelfde keuze als de gekeurde D-beelden).

## 9. Hoe gemaakt (GEZIEN)
- Avatar: `avatarsample_g.zip` van opengameart (curl in de workflow), `AvatarSample_G.vrm`.
- Pro: `e2e/maak_zip.sh betaald` van main op het moment van de run; `bron/bouw.py` doet precies `levering/maak_kit.py` (glTF Temperance, alle meshes samen, schalen naar 30 cm op het lichaam, Make watertight, Figure from rig, STL per deel, Fit test strip, README) en bewaart het .blend.
- Renders: `bron/render.py` = `ontwerp/pro-avatar-kit-d/bron/render_kit.py` (Cycles 64 samples, kleur per punt van de avatar, goud bij de gewrichten) met doorzichtige PNG. Pose alleen met de eigen gewrichten en binnen het gemeten bereik (GEZIEN `AvatarSample_G_render_kit_figuur.json`): ronde 3 (na keuring 1): linkerheup 45 van 56, linkerknie 94 van 135, linkerelleboog 40 van 135, rechterelleboog 122 van 135, schouders 20 van 20 omlaag, figuur 55 graden gedraaid.
- README: `bron/vrij_readme.py` (zoals gratis_readme.py van D, zonder rokzin want G heeft geen losse rokpanelen; geen "reply to our email").
- Geen AI-beeld, geen foto, niets geprint.

## 10. Volgorde voor de hoofdchat
1. Printables, Cults3D, Thangs: model aanmaken met deel 6, bestanden uit deel 3, beelden uit deel 8. Weigert een site een STL omdat hij te groot is: hoofd en romp als 3MF (zoals D op Printables) of de hele zip.
2. Na plaatsen: één regel in `commercie/geplaatst.md` met de link.
3. Op de pagina van de D-kit (Printables 1944474, Cults3D, Thangs 1677781) mag een regel "Another free figure: <link>" erbij (kleine wijziging, geen keuring).
4. Meten na 7 dagen: downloads per platform en bezoeken met utm_source printables, thangs, cults3d op dortus.com (Umami), in `meters/stand.md`.

## 11. Keuring
- Keuring 1 (aparte keurder, `commercie/plaatsrij/keuring-2026-12-15-voorbeeldfiguur.md`): **nee** op beeld (cijfers 5/5/6). Tekst, cijfers, licentie, utm en accounts goed. Moet: (1) blinde test, (2) pose te stijf, gewricht niet te zien, (3) render-regel onleesbaar.
- Blinde test van het beeld uit ronde 2: **GESLAAGD**, Gemini gemiddeld plek 1,5 (`organisatie/blindtest/uitslag/voorbeeldfiguur-hoofd-2026-12-14-1619.md`; Mistral deed niet mee, 402).
- Opgelost in ronde 3: nieuwe pose (been omhoog met gebogen knie, armen verschillend), uitvergroting kogel en scharnier, onderregel groot en licht; zin over één kleur in de tekst. Blinde test opnieuw gestart voor dit beeld (`?r=3`).
- Nakeuring (zelfde keurder, onderaan het keurbestand): pose en render-regel opgelost, cijfers 7/8/8, **Akkoord nee voorlopig**: wacht op de blinde test van dit beeld (?r=3) en een 8 op "top niveau" (keurder: smooth shading in de render is de kleinste stap; anders beslist de hoofdchat of een 7 genoeg is voor een gratis model zonder printfoto).
- Ronde 4 (15 dec, opdracht coordinator): smooth shading alleen in de render (`bron/render.py`, scherpe randen boven 35 graden blijven), STL's ongewijzigd. Uitslag (GEZIEN, pixelvergelijking ronde 3 tegen 4: gemiddeld verschil 0,29 van 765): bijna geen verschil. Het hoekige zit niet in de shading maar in de vorm zelf: Make watertight maakt een dicht net van 557.516 vlakken dat de platte vlakken van de VRoid-kleding volgt. Wat je ziet is dus de echte vorm van de STL; gladder renderen zonder de vorm te veranderen kan niet, en de vorm veranderen zou de print verkeerd voorstellen. Uitvergroting strakker (alleen schouder en elleboog).
- Nakeuring 2 (ronde 4): deel C **8/8/8**; het hoekige is de echte vorm van de STL, binnen wat eerlijk kan haalt het de lat. Uitvergroting en MakerWorld goed. Enige open punt: de blinde test van dit beeld (r4); bij GESLAAGD is het akkoord ja zonder nieuwe nakeuring.
- Blinde test ronde 4 (beeld r4, set ?r=5): **GESLAAGD**, Gemini gemiddeld plek 1,0 (twee keer eerste keus); Mistral deed niet mee (402). Daarmee is het moet-punt van de keurder weg: akkoord ja volgens zijn nakeuring 2, op de blik van Daan na.
- Eerder nodig (nu alleen nog Daan): nakeuring van het beeld, uitslag blinde test ronde 3, en Daan of Lotte op het hoofdbeeld (gevraagd in `berichten/daan.md`).
- 14 dec 17:35 hoofdchat: Printables GEPLAATST (1957720). Thangs en Cults3D volgen.
- 14 dec 17:37 hoofdchat: STOP plaatsen: Jim printte de D-kit, kogels schouder en hoofd te strak, nek brak. G wacht op de reparatie (commercie/antwoorden/2026-12-14-jim-printfeedback.md).
