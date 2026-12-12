# Recept: een productvideo van Click Joints die er echt uitziet (12 dec 2026)

Voor elke regisseur-agent die een korte video (TikTok, Shorts, Reels) of een winkelbeeld van Click Joints maakt.
Opdracht hoofdchat 12 dec, na "onze video's zijn slecht". De analyse van virale voorbeelden staat apart in
`commercie/concurrentie/2026-12-12-video.md`; dit is het maakrecept. Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Eerst lezen: eerlijke stand (12 dec, na spec A)
**Een render haalt het niveau van de voorbeelden niet. Er is een echte print nodig.** Thijs besliste 12 dec: geen video's
maken of plaatsen tot we zeker weten hoe het goed moet. Alles hieronder is onderzoek; niets is voor publicatie of de wachtrij.

Wat de proeven lieten zien (GEZIEN, zelf bekeken naast T13 van Kady en Black Widow van SnapForge):
1. **Het tafereel kan wel echt lijken.** Eiken bureau, groene snijmat met cm-raster, toetsenbord, kopje, mat PLA, zacht raamlicht, handcamera: los bekeken lijkt dat op een foto.
2. **De figuur verraadt het.** Geen handen (in elke echte video poseert een hand de figuur, en een CG-hand mag niet), anime-gezicht als opgeplakte laag, facetten op de low-poly kleding, te schoon, en de figuur beweegt zelf of staat op één been zonder om te vallen. Naast T13 en Black Widow ziet het eruit als een nette render, niet als een video van een ding. **Volgens de lat van de hoofdchat is het dus niet af, en met renders alleen komt het daar niet.**
3. **Ronde 3 (eerste proef) toonde kleding die de koper niet krijgt.** Pro 1.2.24 laat de VRoid-rok weg bij Make watertight (#979; gemeten met `sneeuwbal/kleding.py`: Bottoms 64 procent van de punten verder dan 1,2 mm van de delen). Een "rokband" uit de droomvideo-kern kleurde dijen en heup marine, zodat het leek alsof de rok er nog was. Dat was fout. De rokband staat nu standaard uit (`CJ_ROKBAND=1` alleen om te vergelijken). Zonder die band toont AvatarSample_D een blote heup met losse reststroken: **niet te tonen**. `proef-na.mp4` niet gebruiken.
4. **Er is nu geen VRoid-figuur die we eerlijk kunnen tonen.** AvatarSample_D: rok weg. AvatarSample_E en F (CC0, jurk): Make watertight mislukt met de standaardinstellingen ("the copy came out much smaller than your model"), geen figuur (`bouw_e.log`, `bouw_f.log`). AvatarSample_D op 150 mm (de maat uit spec A): maar 3 gewrichten (ellebogen te dun, schouders en heupen "place it by hand"); op 300 mm zijn het er 9. Spec A is daarom op 300 mm gedaan.
5. **Wat wel nodig is:** een echte print, gefilmd met handen, door een maker die het zelf printte ("printed by @maker", nooit "we printed"). Zie de rangorde in de concurrentie-analyse, optie a. Daarvoor moet de figuur wel kloppen: eerst een avatar waarvan Pro de kleding houdt (broek of dikke kleding), of de rok in Pro oplossen.

Het recept hieronder blijft bruikbaar voor het tafereel (licht, lens, materiaal, montage) zodra er een figuur is die we mogen tonen, en voor stilstaande winkelbeelden met het label Render.

## Het recept in 10 regels
1. Een figuur, geen avatar: vaste filamentkleuren per stof, nooit de anime-textuur van VRoid (die ziet eruit als een game).
2. Mat PLA: ruwheid 0,36 tot 0,50, printlagen van 0,16 mm als bump in objectruimte, 0,6 mm doorschijn (subsurface).
3. Een echte plek: houten bureau en HDRI van een echte kamer (Poly Haven, CC0), één echt voorwerp voor de schaal (meetlint).
4. Licht: één groot zacht raamlicht van links voor plus de HDRI; geen gekleurde neonlampen, geen lege studio.
5. Lens: 100 mm, f/5,6, scherp op het gezicht, camera op ooghoogte van de figuur (12 cm boven het bureau).
6. Handcamera: noise-modifier op de camera, 0,3 graad en 1,5 mm, traag (schaal 26 tot 40 frames).
7. Beweging: figuur op twos (15 standen per seconde, stop-motion), camera op ones; altijd beginnen in een pose, nooit in T-pose.
8. Cycles 96 samples plus OptiX-denoise, AgX Medium High Contrast, 1080 x 1920, 30 bps (±3 s per beeld op een RTX 4060).
9. Montage met Pillow en ffmpeg: 2 tot 4 woorden per kaart, Poppins ExtraBold 78 px, binnen de veilige zone, label Render altijd.
10. Keur naast echte productvideo's (handen, bureau, macro). Valt het af, dan niet plaatsen: de keurlat onderaan is hard.

## Bestanden
| Pad | Wat |
|---|---|
| `commercie/filmpjes/recept/bouw_figuur.py` | Figure from rig van Pro (zip als argument) op AvatarSample_D, 300 mm, bewaart een .blend. `CJ_SUBDIV=1` maakt de kleding eerst glad (zie eerlijk oordeel: kost de nek). |
| `commercie/filmpjes/recept/figuur_kern.py` | Delen, kleur per vlak, geverfde ogen, gewrichten en poses (overgenomen uit de droomvideo, zonder textuurblok). |
| `commercie/filmpjes/recept/proef.py` | Het tafereel: materiaal, bureau, HDRI, licht, macrolens, handcamera, tijdlijn, render. |
| `commercie/filmpjes/recept/proef_a.py` | Spec A "Pose voor pose": eiken bureau, snijmat met cm-raster, toetsenbord (eigen vormen), kopje (Poly Haven tea_set_01), pennen, 50 mm f/4, handcamera 0,3 graad en 2 mm, elke 0,5 s een pose op 10 standen per seconde. `RX`/`RY` en `BEELDEN` voor één still (bijv. 1080x1350). |
| `commercie/filmpjes/recept/monteer.py` | Montage: ondertitels, label Render, zoompunch, mp4. `SPEC=A`: tekst 88 px, label Render rechtsboven 44 px. |
| `dortus-uitgaven/recept-video/` | Alles wat niet in de repo hoort: assets van Poly Haven, de .blend-bestanden, renders, proefbeelden. |

Opnieuw maken (Git Bash, Windows):
```
B=/c/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe; R=C:/Users/thijs/Projects/dortus-hq/commercie/filmpjes/recept
# 1. figuur (±8 min, lege Blender-instellingen, Pro uit de winkelzip)
"$B" -b --factory-startup --python $R/bouw_figuur.py -- <pro.zip> <avatar.glb> <figuur.blend>
# 2. beelden (±8 min voor 150 beelden; eerst stilstaand testen met BEELDEN=0,120 en schaal 50)
ASSETS=<map met poly haven-bestanden> SAMPLES=96 "$B" -b <figuur.blend> --factory-startup --python $R/proef.py -- <uitmap> 0 149 1 100
# 3. montage
python $R/monteer.py <uitmap> <uit.mp4> [muziek.wav]
```
Assets ophalen (CC0, één keer): `https://api.polyhaven.com/files/<naam>` geeft de downloadlinks; gebruikt zijn
`artist_workshop` (HDRI 2k), `wood_table_001` (diff, nor_gl, rough 2k), `measuring_tape_01` en `potted_plant_04` (gltf 1k).

## De stappen met instellingen

### 1. Figuur en kleur
- Figure from rig met de gewone instellingen (speling 0,2 mm, kogels automatisch). Pro 1.2.24 gaf op AvatarSample_D 9 gewrichten en 10 delen (GEZIEN, `dortus-uitgaven/recept-video/bouw.log`).
- Kleur per vlak uit de avatar, daarna per stofsoort (Tops, Bottoms, SKIN ...) samenvoegen wat alleen geschilderde schaduw is: tinten die in waargenomen ruimte minder dan 0,22 uit elkaar liggen worden één kleur (huid 0,35, mond één kleur). Een vest is één filament.
- Meerderheidsfilter over buurvlakken (4 rondes) haalt losse vlekken weg. Op de bovenarmen mag geen marine van het vest (bemonsterfout naast het vest); die vlakken worden wit.
- Snijvlakken van gewrichten krijgen de kleur van het deel zelf: zo ziet een echte print eruit (alleen een naad, geen geel).
- Ogen en wenkbrauwen blijven een opgeplakte laag, als matte verf (ruwheid 0,55). Mond: één roze vlak, geen tanden.

### 2. Materiaal: mat PLA (Principled BSDF)
- Basiskleur: kleur per vlak, verzadiging 0,92, helderheid 0,95 (filament is nooit zo fel als een scherm).
- Ruwheid 0,36 tot 0,50 via een noise (schaal 0,6). Specular IOR Level 0,45. Geen coat (PLA is niet gelakt).
- Subsurface Weight 0,12, Radius (1, 0,6, 0,35), **Subsurface Scale 0,0006** (de wereld is in meters, dus 0,6 mm; de standaard 0,05 is 5 cm en maakt was).
- Printlagen: Texture Coordinate Object, Z gedeeld door 0,16 (mesh in mm), Ping-Pong 0,5, Bump sterkte 0,25, afstand 0,00004. Een heel lichte noise (0,05) op Z laat de lagen licht golven. In objectruimte bewegen de lagen mee met het deel.
- Wat niet hielp: Weld plus Smooth by Angle tegen de facetten op het vest. Die facetten zitten in de vorm zelf (VRoid-kleding is low-poly), dus een echte print heeft ze ook.

### 3. Tafereel
- Bureau: vlak van 2,4 m met `wood_table_001` (diff, rough, normal map, schaal 1,4).
- HDRI `artist_workshop`, sterkte 0,9, gedraaid 220 graden (warme kamer met een schilderij, onscherp). 40 graden geeft een raam met groen (licht en luchtig); 300 graden toont een schilderij met een gezicht, niet doen.
- Rekwisieten: meetlint vlak naast de voeten (schaal zonder woorden), plant ver achter. Geen fel gekleurde voorwerpen: een oranje bureaulamp trok de blik weg en is eruit.
- Licht: vlaklamp 0,9 x 1,2 m, 60 W, kleur (1, 0,95, 0,88), links voor op 0,75 m. Randlicht 0,3 m, 8 W, rechts achter.

### 4. Camera
- 100 mm, sensor 36 mm verticaal, f/5,6, 7 lamellen. Afstand 1,2 m naar 1,11 m (push-in), 12 cm hoog, scherp op het gezicht (23,5 cm).
  Waarom: op 1,2 m met 100 mm en f/5,6 is de scherptediepte ±4 cm; de figuur is scherp, de kamer is zacht. Op f/2,8 is het gezicht scherp en de handen al zacht (macro-gevoel, maar dan zie je de pose niet).
- Handcamera: camera is kind van een "statief"-leeg-object dat de baan volgt; op de camera zelf staat een NOISE-modifier per kanaal (draaiing 0,3 graad, plaats 1,5 mm, schaal 26 en 40, fase per as anders). Zo trilt de camera om zijn eigen punt, niet om de figuur. Python: `bpy_extras.anim_utils.action_get_channelbag_for_slot(action, slot).fcurves` (Blender 5 heeft geen `action.fcurves` meer).
- Draait langzaam 10 graden mee (24 naar 14).

### 5. Beweging
- Begin in pose (handen in de zij, hoofd scheef), wissel op 2,3 tot 2,9 s naar zwaaien, houd vast tot 5 s.
- Figuur op twos: frame afronden naar even (`f - f % 2`) voor de pose; de camera loopt op ones door. Dat geeft het stop-motion-gevoel van speelgoedreclames en verbergt dat de figuur "zelf" beweegt. Zelfde idee als de Stepped-modifier (stapgrootte 2).
- Poses blijven binnen de gemeten gewrichten (ellebogen en knieën 0 tot 135, heupen 0 tot 60, kogels ±20).

### 6. Render
- Cycles, GPU OptiX, 96 samples, OptiX-denoise, max bounces 8. AgX, look Medium High Contrast. 1080 x 1920.
- Gemeten op de RTX 4060 Laptop: 150 beelden in 7,5 min, ±3 s per beeld op volle grootte, plus ±35 s laden (GEZIEN, `ronde3.log`).

### 7. Montage (`monteer.py`)
- Pillow tekent de tekst, ffmpeg (libx264, crf 17, yuv420p, faststart) maakt de mp4. Werkt headless op Windows, geen licentie nodig.
- Tekst: 2 tot 4 woorden, Poppins ExtraBold 78 px (OFL, staat in `regisseur-31/fonts/`), wit, zwarte rand 8 px, bovenin vanaf 280 px.
- Veilige zone (1080 x 1920): boven 240 px, onder 660 px, links 120 px, rechts 160 px vrij. Het script stopt als tekst erbuiten valt.
- Label Render: klein, linksonder, net boven de onderste band, in elk beeld.
- Zoompunch: 5 procent in 0,25 s op het moment van de wissel, daarna langzaam terug. Snijden: om de 1 tot 2 s een nieuw beeld of een nieuwe kaart (zie de concurrentie-analyse: echte video's snijden ±1 s).

## Bronnen en licenties
| Bron | Waarvoor | Licentie |
|---|---|---|
| [Poly Haven](https://polyhaven.com/license), [FAQ](https://polyhaven.com/faq), API `api.polyhaven.com` | HDRI, hout, meetlint, plant | CC0, commercieel vrij, geen naamsvermelding nodig (wel gevraagd, niet verplicht) |
| [ambientCG](https://ambientcg.com) | alternatief voor texturen | CC0 (DERDEN, via een blog; op de site zelf controleren voor gebruik) |
| [Blender-handleiding, F-Curve Modifiers](https://docs.blender.org/manual/en/latest/editors/graph_editor/fcurves/modifiers.html) | Noise (handcamera), Stepped (op twos) | documentatie |
| [Stop Motion Style Animator](https://extensions.blender.org/add-ons/stop-motion-style-animator/) | gratis extensie: op twos plus jitter | GPL (Blender-extensie) |
| [Stop-O-motion](https://infamedavid.gumroad.com/l/Stop-O-motion) | Stepped plus noise per knop | GPL v3, gratis |
| [Blender Studio, Sprite Fright](https://studio.blender.org/blog/animation-motivation-advice) | Stepped-modifier van ones naar twos in een echte productie | blog |
| [Hariedo, FDM-materialen](https://hariedo.gumroad.com/l/layers) | gratis FDM-plasticmaterialen (20+) als vergelijking | Gumroad, voorwaarden op de pagina |
| [3D Print Shaders](https://superhivemarket.com/products/3dprintshaders) | betaalde shader met laaghoogte | betaald, niet gekocht (geld alleen na ja van Thijs) |
| [nicolaigaina/ai-video-captions](https://github.com/nicolaigaina/ai-video-captions) | ondertitels woord voor woord (Hormozi-stijl) met faster-whisper, pysubs2 en ffmpeg | GitHub, licentie in de repo controleren |
| [MatteoFasulo/Whisper-TikTok](https://www.github.com/MatteoFasulo/Whisper-TikTok) | Whisper plus ffmpeg voor TikTok | GitHub |
| [Remotion, licentie](https://www.remotion.dev/docs/license/pricing) en [FAQ](https://www.remotion.dev/docs/license/faq) | montage in React | gratis tot 3 personen (wij: Thijs plus agents, GOK dat dit telt als 1); daarboven "Automators" $0,01 per render, minimaal $100 per maand |
| [Remotion, veilige zones](https://www.remotion.dev/elements/overlays/social-safe-zones/), [Socialync](https://www.socialync.io/tools/safe-zones/tiktok), [Adaptlypost](https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide) | veilige zone TikTok | DERDEN; TikTok publiceert geen vaste maat |
| [OSF-preprint, 46.605 TikTok-hooks](https://sciety.org/articles/activity/10.31235/osf.io/rj2mz_v1) | hooks: toon en genre tellen, geen toverzin | DERDEN |
| [Influencer Marketing Hub](https://influencermarketinghub.com/viral-tiktok-hooks-examples/) | 71 procent beslist in 3 s, eigen onderzoek van de site | DERDEN, zwak |
| [FlippedNormals, karakter belichten](https://blog.flippednormals.com/how-to-shade-and-light-a-3d-character-in-blender/) | subsurface omlaag, radius klein | DERDEN |
| [Miniature faking](https://en.wikipedia.com/wiki/Diorama_effect) | kleine scherptediepte maakt iets klein | DERDEN |

Montage, wat te kiezen:
- **Pillow plus ffmpeg (gekozen):** geen afhankelijkheden, headless, alles in Python, gratis.
- **MoviePy:** MIT, prettig voor knippen en geluid, maar trager bij 1080 x 1920 per beeld en de API veranderde in versie 2.
- **Remotion:** mooiste typografie en woord-voor-woord-ondertitels (TikTok-sjabloon), headless met Node en Chrome. Voor Dortus vermoedelijk gratis (team van 3 of minder; GOK of agents meetellen, vraag Remotion bij twijfel). Pas kiezen als we veel video's per dag maken.
- **Woord-voor-woord-ondertitels** horen bij een stem. Zonder stem: korte kaarten op de beat zijn genoeg.

## Formule voor de korte video (bronnen hierboven, plus de concurrentie-analyse)
- Hook in seconde 0: al iets zien bewegen of iets wat niet klopt (de figuur poseert al). TikTok: 63 procent van de best klikkende advertenties zegt de kern in de eerste 3 s (DERDEN, TikTok-gids via de zoekresultaten).
- Lengte 7 tot 15 s; om de 1 tot 2 s iets nieuws (pose, kaart of snede).
- Tekst groot en kort: 70 tot 90 px op 1080 breed, 2 tot 4 woorden, nooit onder 1260 px.
- Eind: één regel met wat het is en waar ("Click Joints Pro, link in bio"), label Render blijft staan.

## Eerlijkheid
- Alles is een render en krijgt het label Render in elk beeld. Geen AI-beelden, geen AI-personen, geen handen van mensen (ook geen 3D-handen die op een echt persoon lijken).
- We beweren nooit dat wij printten of dat het klikt. Tekst gaat over wat de klant krijgt: zijn eigen figuur, poseerbaar.
- De facetten op het vest blijven zichtbaar: zo komt de figuur uit de add-on, dus zo zou hij ook printen. Niet wegpoetsen met een rendertruc.
- Het meetlint is een echt voorwerp op echte maat: de figuur van 30 cm staat op echte schaal.

## Proefbeelden (lokaal, niet in de repo)
Zie onder "Voor en na". Alle paden in `C:\Users\thijs\Projects\dortus-uitgaven\recept-video\`.

## Voor en na
Paden (lokaal, `C:\Users\thijs\Projects\dortus-uitgaven\recept-video\`):
- `proef-na.mp4` (NIET GEBRUIKEN: rokband toont een rok die niet in de delen zit, zie boven): proef van ronde 3, 5,0 s, 1080 x 1920, 150 beelden (ronde 3, Pro 1.2.24, 9 gewrichten).
- `vergelijking-voor-na-echt.jpg`: voor (droom-1), na (deze proef), en twee echte productvideo's (SnapForge en Kady, alleen lokaal, niet van ons).
- `voor-contactblad.jpg` en `na-contactblad.jpg`: contactbladen met hetzelfde ffmpeg-commando. `na-elk-5e.jpg`: elk vijfde beeld.
- `ronde3/p0000.png` tot `p0149.png`: losse beelden; `proef-tafereel.blend`: het tafereel om verder te werken.
- Tussenrondes: `test`, `test2` tot `test9`, `rot40`, `rot220`, `rot300`, `ronde2`.

Drie rondes:
1. Ronde 1 (eerste opzet): figuur stond meteen op een bureau met een onscherpe kamer. Fout: ruitpatroon op het vest, oranje lamp trok de blik, meetlint als zwarte vlek.
2. Ronde 2: kleuren per stof samengevoegd, vlekfilter, mouwen schoon, HDRI 220 graden (warme kamer), lamp weg, ruimer kader voor tekst en voeten.
3. Ronde 3: de volledige 5 s met handcamera, stop-motion-wissel van "handen in de zij" naar zwaaien, montage met tekst en label Render.

Eerlijk oordeel (zelf bekeken, naast de echte beelden):
- **Tegen het oude beeld wint het duidelijk.** Oud: anime-render in een lege kamer, gele gewrichten, poster-licht. Nieuw: een figuur van mat plastic op een echt houten bureau, kamer onscherp erachter, zacht raamlicht, de camera ademt. Het leest als "een ding op een tafel", niet als "een game".
- **Naast echte productvideo's valt het nog af.** Wat het verraadt: (1) geen handen; elke virale echte video heeft handen die de figuur vasthouden of poseren, en dat kunnen wij eerlijk niet renderen; (2) de facetten op het vest (lage polygonen van VRoid) en de opgeplakte anime-ogen; (3) te schoon: geen stof, geen kras, geen naad die je echt ziet; (4) de figuur beweegt zelf.
- Conclusie: dit recept maakt een geloofwaardig "Render"-beeld voor de winkel en voor de eerste 2 seconden van een video. Om écht naast echte video's te staan zijn echte printfoto's en echte handen nodig (van kopers of gratis gebruikers, meter Bewijs). Niet doen alsof.
- Gladder maken van de kleding met `CJ_SUBDIV=1` vóór Figure from rig werkte voor de vorm, maar Pro 1.2.24 sloeg toen de nek over ("only a tiny ball fits here", 8 gewrichten, 9 delen; GEZIEN, `bouw_glad.log`). Iets voor de bouwers van de add-on.
- Nog te doen in een volgende ronde: meetlint staat net buiten beeld (positie (-0,11, 0,09) verschuiven naar ±(-0,07, 0,12)); de tekst staat vlak boven het hoofd: kader iets ruimer (afstand ±1,3 m) zodat het hoofd lager staat.

## Spec A "Pose voor pose" (12 dec, proef)
- Beelden: `C:\Users\thijs\Projects\dortus-uitgaven\recept-video\spec_a\p0000.png` tot `p0044.png` (1,5 s; render gestopt omdat de figuur niet te tonen is, zie boven). Overzicht: `spec-a-3.jpg`.
- Assets erbij (CC0, Poly Haven): `oak_veneer_01`, `tea_set_01` (alleen `cup_small_01`), `stationery_supplies`. Mok en toetsenbord staan niet bij Poly Haven: het toetsenbord is eigen (bak met 75 toetsen), de mok is een kopje.
- Afwijkingen van de spec, met reden: figuur 30 cm in plaats van 15 cm (op 15 cm maakt Pro maar 3 gewrichten); f/4 in plaats van f/2,8 (op 0,65 m is f/2,8 maar ±1 cm scherp, de voeten vallen weg; echte telefoonvideo's zijn juist overal scherp).
- Rendertijd: ±20 s per beeld (toetsenbord met afgeronde toetsen plus scherptediepte, en de machine deelde de GPU met andere agents). Voor 150 beelden ±50 min.
- Oordeel: het tafereel klopt (raster geeft de schaal in elk beeld, kopje en toetsenbord lezen als echt). De figuur niet: blote heup met reststroken van de rok, een pose op één been zonder steun, geen hand. Niet af en niet te tonen.

## Keurlat voor de volgende regisseur (hard)
Een video gaat niet naar de hoofdchat als één van deze nee-punten waar is:
1. Nee: T-pose of A-pose in welk beeld dan ook (behalve bewust een "voor"-beeld van de avatar in het paneel).
2. Nee: de anime-textuur van VRoid op de figuur. Wel: vaste kleuren per stof.
3. Nee: een lege kamer, een effen studiomuur of een vloer zonder rand. Wel: bureau, echte HDRI, een echt voorwerp voor de schaal.
4. Nee: camera die stilstaat of perfect glad rijdt. Wel: handcamera (noise) en een kleine push-in.
5. Nee: alles scherp. Wel: 85 tot 100 mm, f/4 tot f/5,6, scherp op het gezicht.
6. Nee: glanzend of wasachtig plastic (ruwheid onder 0,3, of Subsurface Scale niet aangepast).
7. Nee: fel gekleurde voorwerpen of lampen in beeld die meer opvallen dan de figuur.
8. Nee: tekst buiten de veilige zone, meer dan 6 woorden op een kaart, of kleiner dan 60 px.
9. Nee: geen label Render, of tekst die zegt of laat denken dat wij printten of dat het klikt.
10. Nee: AI-beeld, AI-stem die zich als mens voordoet, AI-persoon, of een hand die op een echt mens lijkt.
11. Nee: gele of oranje gewrichtsvlakken. Wel: de kleur van het deel.
12. Nee: kleding of delen in beeld die niet in de geëxporteerde delen zitten (controle: `producten/blender-gewrichten/sneeuwbal/kleding.py`), of een gekleurde band die ontbrekende kleding nadoet. Ook nee: een blote heup of reststroken waar kleding was.
13. Nee: een pose die een echte figuur niet kan houden (op één been zonder steun, zwevend).
14. Nee: een render die naast de bovenste rij echte video's (T13, Black Widow) als game oogt. Dan is er een echte print nodig, geen betere render.
15. Nee: niet zelf bekeken. Maak een contactblad (`ffmpeg -i f.mp4 -vf "fps=1.2,scale=270:-1,tile=7x2" -frames:v 1 blad.jpg`), leg het naast een echte productvideo uit de concurrentie-analyse en vraag: zou ik hier stoppen met scrollen? Twijfel is nee.
