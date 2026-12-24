# D78 · YouTube vanaf 28 dec: teksten, beeld en volgorde · do 24 dec 2026 · CONCEPT, niets geplaatst, Engels nog keuren
**Uitslag:** kat, robotfilm, tekenpop en robot-Short missen alleen muziek. VRoid-film en Bone Heat-film: elk een klein stuk beeld is onwaar geworden en moet eerst opnieuw gemonteerd. Arm, Schaal en Japans: niet plaatsen.
**Vóór 26 dec 16:00, in Metricool (GEZIEN 24 dec 04:50, alle drie nog op live, met onze codemuziek):** op concept zetten: Arm (-6270703258886520366, 26 dec, noemt ook 30% korting), Japans (5994899376187916884, 27 dec 12:00), robotfilm (-1541932338193937051, 28 dec 16:00, gaat naar 30 dec). **Bekeken:** 16 losse beelden per lange film, 7 of 8 per Short, alle ondertitels van de lange films. Niet: beweging, geluid.
## Volgorde, beeld en werk (steeds 16:00 NL, hooguit twee per week; dat dit de beste dagen zijn is GOK)
| Datum | Film (in `winkelset-2212`, tenzij anders) | Onwaar of oud in beeld | Eerst nodig | Waard? |
|---|---|---|---|---|
| ma 28 dec | Short kat, `short-n/kat-piloot-film-2412-043105/stil.mp4` | nee | muziek, 5 min | ja, beste Short |
| wo 30 dec | Robotfilm, `langfiguur/vol/figuur-2312-200052.mp4` | nee, maar op 1:37 ontbreekt "Exploded view uit, Bend op 0"; staat nu in de beschrijving | muziek, 5 min; gratis 0.1.15 live (29 dec), want in 0.1.14 wordt het tweede gewricht vaak geweigerd. Schuift die, dan de film ook | ja |
| wo 6 jan | Bone Heat, `langbind/vol/bone-heat-2312-181151.mp4` | **ja, 5:39:** "11 better, 5 about even, 4 worse" | `lang_bind.sh film` (de json heeft de goede zin al, geen Blender), half uur (GOK); muziek. Startweek Click Bind volgens E29 | ja, zoekfilm |
| zo 10 jan | VRoid-film, `commercie/filmpjes/yt-lang/zonderstem/d22/vroid-zonderstem.mp4` | **ja, 4:40:** "Email us your model, and we'll show you Pro on it, for free." | tekst vervangen, half uur (GOK); muziek; blinde test miniatuur | ja, dichtst bij de koper |
| wo 13 jan | Short tekenpop, `short-n/tekenpop-film-2412-043433/stil.mp4` | nee | muziek, 5 min; cijfers van de kat bekeken | ja |
| za 16 jan | Short robot nieuw, `short-m/film-2312-212917/stil.mp4` | nee | muziek, 5 min; ja van Thijs op deze stijl | ja; de oude "hero or henchman" weg |
| nooit | Shorts Arm, Schaal, Schaal Japans | niets onwaar | nieuw maken | **nee:** paars sjabloon, dat wil Thijs niet meer. Nummer 5 van D42 vervangt Schaal |
- **Toch Arm of Schaal?** Alleen de kortingszin wisselen (D68, 2.2) en [MUZIEK] erbij. Japans: achter `17 cmでは4か所だけでした。` ook `服を着た別のVRoidキャラクター6体では、9か所中8、6、3、3、2、0か所でした。` (staat zo op /ja/avatar/).
- **VRoid, zo:** kopie van `lang_vroid_zonder_stem_d22.sh` met eigen uitvoermap; regel 111 `(333.8, 340.0, 0, "", "")` krijgt de tekst `Long coat, or trouser legs that touch? Pro usually skips the knees and hips there.` Eerst `proef`, dan `maak`.
- **Bone Heat, let op versie 0.3:** die gebruikt geen voxelkopie. Dan klopt "One button for the idea behind fix 3" (4:57) niet meer, en de cijfers horen bij 0.2.4. Verkopen wij op 6 jan 0.3, plaats dan **versie B**: blokken van 4:44 tot 5:55 eruit, alleen de gratis oplossingen plus het slot, `duur` aanpassen. Die veroudert niet. Anders versie A.
- **Muziek onder een lange film, beeld blijft gelijk:** `ffmpeg -threads 1 -i FILM -stream_loop -1 -i NUMMER -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af "volume=0.3" -shortest UIT.mp4` (niet gedraaid; volume op gehoor). Shorts: `MUZIEK=` in hun eigen script.
- **[MUZIEK] hieronder:** pas invullen als Thijs een nummer kiest, en vóór het plaatsen. Mijn voorstel uit D41 (niet gehoord), letterlijk. Kat: `'Origami' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au (shortened)` Tekenpop: `Music: "Night Owl" by Broke For Free (freemusicarchive.org), CC BY 3.0, creativecommons.org/licenses/by/3.0, shortened` Robot-Short: `Music: "Something Elated" by Broke For Free (freemusicarchive.org), CC BY 3.0 US, creativecommons.org/licenses/by/3.0/us, shortened` Lange films: `Music: "Keeping Stuff Together" by Lee Rosevere (freemusicarchive.org), CC BY 4.0, creativecommons.org/licenses/by/4.0, looped` (2:57, dus herhaald; "shortened" klopt dan niet)
- **Voor de hoofdchat:** de tekstpagina onder film 4 (/click-joints/vroid/) biedt nog een gratis Pro-demo aan; vóór 10 jan weg (D65, deel 3). `yt-hips-kat-piloot`, `yt-face-tekenpop` en `yt-cut-robot` staan nog niet in `meters/bronnen.py`.
- **Bij elke film:** niet voor kinderen; eerst privé uploaden voor de claimcontrole. Nooit het teken > in een beschrijving: YouTube weigerde dat op 17 dec, en het stond nog in de oude VRoid-tekst. Links in een Short zijn niet klikbaar: zet bij Related video de robotfilm (de kat pas na 30 dec).
## 1. Short kat · 28 dec · titel: `This cat's legs are too short for hip joints`
```
We make this add-on, Click Joints Pro for Blender. On this cat it made five joints: neck, elbows and knees. It skipped both hips because there was no room above the knees, and it made no shoulder joints either. A script moves the mouse, the camera and the cat; the cuts come from the add-on. We put the colors back on the cut faces and left out 2 min 10 of waiting. Results vary by model.
Model: Cat Pilot from OpenGameArt (CC0). We modified it: mesh closed, colors changed, cut into parts.
The add-on: first link on our channel page, or https://dortus.com/yt/?utm_source=yt-hips-kat-piloot&utm_medium=short&utm_campaign=figuren
[MUZIEK]
```
**Vaste reactie:** `The add-on's own note on the hips: "no room on this 20 mm bone for a ball joint next to the knee, place it by hand or give the knee a smaller range". We haven't tried either on him yet.`
## 2. Lange robotfilm · 30 dec · titel: `How to Make an Articulated Action Figure in Blender for 3D Printing`
```
Your own character as an action figure, with joints that move. This video goes from a Blender model to STL files for your 3D printer. There's no voice, every step is written on screen.

Start free, one joint at a time: https://dortus.com/click-joints/?utm_source=yt-lang-figuur&utm_medium=video&utm_campaign=free#quick-start
Click Joints Pro, the paid one: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=yt-lang-figuur&utm_medium=video&utm_campaign=action-figure
The steps in text: https://dortus.com/click-joints/gids/articulated-figure-3d-print-blender/?utm_source=yt-lang-figuur&utm_medium=video&utm_campaign=gids

0:00 Your own action figure
0:15 Install and check your model
0:55 Free: your first ball joint
1:47 Pro: joints from your rig
3:12 Test how far it bends
3:52 Check and export STL

Second joint refused? In the free version 0.1.14 or older, and in Pro, turn off Exploded view and set Bend to 0 first. Then set the 3D cursor again.

We make Click Joints, so we picked a robot that works well: 9 joints. Your character may get fewer: on VRoid characters it ranged from all 9 down to 0. Legs that touch, or a long coat, usually cost you the knees and hips. Check every joint before you print, even if you see no warning.

Recorded in Blender 5.3 with Click Joints 0.1.14 (free) and Pro 1.2.30. A script moved the mouse and camera, installed the add-ons and filled in a few settings. Blender really made every cut, bend check and STL you see. Waiting is cut out and some clips are sped up. The robot is our own model. The opening and ending are 3D renders, not photos of a print.
You need Blender 4.2 or newer. For Pro we recommend 4.5 or newer. Personal is for your own figures; to sell prints or STLs you need Studio.
[MUZIEK]
#blender #3dprinting #actionfigure
```
**Vaste reactie:** `Which character would you turn into a figure? If you get stuck, tell us the time in the video and what you see. We make Click Joints, the free version is here: https://dortus.com/click-joints/?utm_source=yt-lang-figuur&utm_medium=video&utm_campaign=vast#quick-start`
## 3. Bone Heat-film · 6 jan · titel: `Fix "Bone Heat Weighting: Failed to Find Solution" in Blender 5 (Free Fixes)`
```
Automatic Weights failed and your character stays put? Here are three free fixes, step by step, in Blender 5.3.

Not sure what's wrong with your mesh? Drop it in our free check. The file stays on your computer: https://dortus.com/click-bind/bone-heat-check/?utm_source=youtube-bone-heat&utm_medium=video&utm_campaign=bind
All steps in text: https://dortus.com/click-bind/gids/bone-heat-weighting-failed/?utm_source=youtube-bone-heat&utm_medium=video&utm_campaign=bind

0:00 The error
0:40 Fix 1: separate loose parts
1:50 Fix 2: merge doubles
2:24 Scale and normals
2:57 Fix 3: voxel copy
4:27 Check your weights
4:44 One button: Click Bind

We make Click Bind, the paid add-on at the end ($14.99 before tax), so we're biased. Try the free fixes first: https://dortus.com/click-bind/?utm_source=youtube-bone-heat-bind&utm_medium=video&utm_campaign=bind

The avatar and the knight are two good examples, not the usual result. We tested 98 characters, one pose each. A usable start: Click Bind 45, the voxel copy from fix 3 (done by a script) 40, the free add-on Surface Heat 30, Automatic Weights 8. We used eight of them, the knight too, while building Click Bind. On the other 90 it was 37, 35, 26 and 5. VRoid and anime avatars did worst: 4 of 13 with Click Bind, 6 with the voxel copy. What we call usable is on the Click Bind page. On the knight there's one more free step: turn off Deform on the control bones. In our test that brought it from 73 points out of place per 100 down to 37, together with fix 1 and fix 2. Click Bind got 0. In a deep knee bend the avatar's thigh flattened and the shoe stretched. Expect some weight painting. Your character needs a rig that already fits.

Recorded in Blender 5.3 with Click Bind 0.2.4. A script moved the mouse and camera, posed the characters and filled in a few settings. Blender really ran every bind, merge and weight transfer. Waiting is cut out and some clips are sped up. The plain grey figures are simple models we made for this error. Avatar: AvatarSample_D by VRoid Project. Knight: KayKit Adventurers by Kay Lousberg (CC0).
[MUZIEK]
```
**Vaste reactie:** `Which fix worked for you? If none did, our free check can show you the likely cause. Your file stays on your computer: https://dortus.com/click-bind/bone-heat-check/?utm_source=youtube-bone-heat&utm_medium=video&utm_campaign=vast`
**Versie B:** weg zijn de regel 4:44 en de hele alinea vanaf "The avatar and the knight". "at the end" weg. Laatste alinea zonder "with Click Bind 0.2.4" en zonder de ridder.
## 4. Lange VRoid-film · 10 jan · titel: `VRoid to 3D Print: Turn Your Avatar into a Poseable Figure (Blender)`
```
Your VRoid avatar on your desk, in the pose you pick. This video takes your .vrm file to STL files for your 3D printer. No Blender experience needed: there's no voice, every step is written on screen.

Start free, one joint at a time: https://dortus.com/click-joints/?utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=free#quick-start
Click Joints Pro, joints from one click: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=vroid-3d-print
The same steps in text: https://dortus.com/click-joints/vroid/?utm_source=yt-lang-vroid&utm_medium=video&utm_campaign=gids#blender

0:00 Your avatar as a poseable figure
0:15 Free add-on: your first ball joint
1:07 Import your VRoid avatar (VRM)
1:45 Scale to about 30 cm
2:11 Fit test for your printer
2:46 Make it watertight
3:10 Figure from rig
3:41 How far each joint bends
4:17 Export STL, free and Pro download

Before you buy Pro, look between the legs. A short skirt or a dress above the knee, with a clear gap between the legs, works best. With a long coat, or trousers whose legs touch, Pro usually skips the knees and hips.
Our tests at 30 cm: the avatar in this video got all 9 joints with Pro 1.2.30. Two others, in a dress and a short skirt, got 8 and 6. Four in trousers or a long coat got 3, 3, 2 and 0. In the video you see 1.2.29, which skipped the neck. Check every joint before you print, even if you see no warning.

Can't see .vrm at the end of the file name? In Windows 11, open the folder, click View, then Show, and turn on File name extensions.
VRoid models are open meshes, so Click Joints rebuilds them in steps of about 0.5 mm. Faces and hair tips come out coarser. Every printer is different, so print one joint first. For Pro we recommend Blender 4.5 or newer.
We make Click Joints. Recorded in Blender 5.3, waiting cut out. The avatar in the recording is AvatarSample_D (CC0). The 3D renders and the thumbnail show AvatarSample_G (CC0), with colors painted on. The menu pictures are drawings. Printing your own avatar? Check its license first.
[MUZIEK]
#vroid #3dprinting #blender
```
**Vaste reactie:** `Which avatar would you put on your desk, and is it wearing a skirt or trousers? It really makes a difference here. If you get stuck, tell us the time in the video and what you see.`
## 5. Short tekenpop · 13 jan · titel: `187,558 faces and still no face`
```
We make this add-on, Click Joints Pro for Blender. It cut our own mannequin model into 10 parts with joints in between. A script moves the mouse, the camera and the figure; the cuts come from the add-on. We put the wood color back on the cut faces and left out 8 min 45 of waiting. Green is the add-on's fit color; it doesn't show on every joint here. Results vary by model.
The add-on: first link on our channel page, or https://dortus.com/yt/?utm_source=yt-face-tekenpop&utm_medium=short&utm_campaign=figuren
[MUZIEK]
```
**Vaste reactie:** `Blender counts 187,558 faces on him. None of them can smile.`
## 6. Short robot · 16 jan · titel: `Flat cut at the elbow: hide it or leave it?`
```
We make this add-on, Click Joints Pro for Blender. It cuts the forearm flat so the elbow has room to bend. A script moves the mouse, the camera and the robot; the cuts come from the add-on. We put the colors back on the cut faces and left out 1 min 50 of waiting. The last 6 seconds are a 3D render. Results vary by model.
The add-on: first link on our channel page, or https://dortus.com/yt/?utm_source=yt-cut-robot&utm_medium=short&utm_campaign=figuren
[MUZIEK]
```
**Vaste reactie:** `Hide it or leave it? If you'd hide it, what would you put over it?`
