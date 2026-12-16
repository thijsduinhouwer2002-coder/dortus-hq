STATUS: WACHT OP THIJS (16 dec 12:45 hoofdchat: SE-antwoord 2 alleen vanaf een eigen Stack Exchange-account van Thijs met ook gewone antwoorden; Reddit vraagt inloggen; vraag gaat mee in het dagrapport 21:30). Was: GEKEURD (Lotte, keuring nee, nakeuring ja 9/8/8; keuring-2026-12-15-forum-antwoorden.md). Plaatsen: hoofdchat, volgens "Wat de hoofdchat doet".

# Forum-antwoorden: bestaande vragen over VRoid, Mixamo en kogelgewrichten printen (di 15 dec 2026)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Geen botcontrole omzeild, niet ingelogd, niets geplaatst.

## Uitkomst in drie zinnen
1. Er zijn weinig open draden die passen en waar een antwoord van ons mag: **2 zeker** (3D Printing Stack Exchange), **4 misschien** (Reddit r/VRoid en de Adobe Mixamo-community, regels of open status niet te lezen met curl).
2. De draad met de meeste views (Blender Artists, 42.753 views, GEZIEN) en de beste Blender-vragen (Blender Stack Exchange) **verbieden AI-tekst**; daar staat alleen een feitenlijst voor Thijs, geen kant-en-klaar antwoord.
3. ZBrushCentral heeft goede oude draden (tot 4.974 views), maar verbiedt reclame ("Don't advertise on ZBC. This is not a commercial site", https://www.zbrushcentral.com/faq): niet doen.

## Waar ik zocht (GEZIEN, di 15 dec, 16:00 tot 16:30 UTC)
| Plek | Bereikbaar | Opmerking |
|---|---|---|
| Reddit (.json, old, api) | nee, 403 en 302 naar login | titels en URL's wel via zoekmachine (DuckDuckGo, daarna botcontrole: gestopt) |
| Blender Stack Exchange API | ja | AI-verbod, zie regels |
| 3D Printing Stack Exchange API | ja | AI mag mits vermeld |
| Blender Artists, ZBrushCentral, Bambu-forum, ask.vrchat.com, McNeel (Discourse search.json) | ja | Bambu en VRChat: niets passends; MakerWorld-forum en Ultimaker: geen JSON |
| Adobe community (Mixamo) | ja, draad leesbaar; richtlijnen 404/403 | regels onbekend |
| Yahoo 知恵袋, VRoid-forum | nee (eerder 403 en geen antwoord, kaart 11 dec) | Japans: geen leesbare vraag gevonden |
| Search1API (Reddit-zoek) | nee, koppeling weigert (moet opnieuw inloggen) | |

## Alle gevonden draden (22)
Views en datums GEZIEN via API, tenzij "?" (Reddit: niet te lezen).
| # | URL | Vraag in één zin | Datum | Views / stemmen | Reageren kan? | Al goed antwoord? |
|---|---|---|---|---|---|---|
| 1 | https://3dprinting.stackexchange.com/questions/20743 | Beste manier om een zelfgemaakte actiefiguur te printen, en hoe verbind je losse delen? (resin) | 29 mrt 2023 | 862 views, 3 antwoorden | ja | deels: oriëntatie en delen, niets over verbinden of gewrichten |
| 2 | https://3dprinting.stackexchange.com/questions/19461 | FBX-personage poseren en als OBJ exporteren om te printen | 29 mei 2022 | 871 views, 1 antwoord | ja | één regel ("export as STL"), geen stappen |
| 3 | https://www.reddit.com/r/VRoid/comments/xpwnem/is_it_possible_to_3d_print_vroid_models_on_your/ | Kan ik VRoid-modellen zelf printen? | ? (rond 2022, GOK uit id) | ? | ? waarschijnlijk gearchiveerd | kort: "zet vrm in Blender" |
| 4 | https://www.reddit.com/r/VRoid/comments/zxpik7/potential_for_3d_printing_with_vroid_model/ | vrm omzetten naar een printbestand om eigen OC's te printen | ? (eind 2022, GOK) | ? | ? | onbekend |
| 5 | https://www.reddit.com/r/VRoid/comments/fzgng6/is_there_a_way_to_3d_print_vroid_characters/ | Is er een manier om VRoid-personages te printen? | ? (2020, GOK) | ? | ? waarschijnlijk gearchiveerd | onbekend |
| 6 | https://community.adobe.com/questions-696/downloading-a-frame-as-an-obj-file-589942 | Eén frame van een Mixamo-animatie als OBJ bewaren om te printen | 2021 (laatste antwoord feb 2023) | 8 antwoorden | onbekend | ja, een script en een omzetter |
| 7 | https://blenderartists.org/t/661621 | Kleine personages modelleren en laten printen | 6 feb 2016, laatste 15 feb 2022 | 42.753 views, 12 posts | ja, maar AI-verbod | ja, goed, maar niets over gewrichten |
| 8 | https://blender.stackexchange.com/questions/109488 | Kogelkom in eigen personage snijden geeft lelijke randen met Boolean | 28 mei 2018 | 326 views, 0 antwoorden | ja, maar AI-verbod | nee |
| 9 | https://blender.stackexchange.com/questions/209724 | Figuur splitsen met een kogel- of zwaluwstaartverbinding | 27 jan 2021 | 2.211 views, 1 antwoord | ja, maar AI-verbod | deels |
| 10 | https://blender.stackexchange.com/questions/128034 | Kogelgewricht op robot draait verkeerd bij riggen | 2019 | 1.123 views | ja, maar AI-verbod; gaat over animatie | ja |
| 11 | https://blender.stackexchange.com/questions/316880 | Delen scheiden en waterdicht maken voor print | 20 apr 2024 | 675 views | AI-verbod | ja, geaccepteerd |
| 12 | https://blender.stackexchange.com/questions/295029 | Model in 4 delen splitsen voor kleine printer | 16 jun 2023 | 1.733 views | AI-verbod; geen gewricht | ja |
| 13 | https://blenderartists.org/t/1656400 | Hulp bij gelede printbare figuur | 31 okt 2026 | 170 views | ja | **Thijs antwoordde al op 3 dec**: overslaan |
| 14 | https://blenderartists.org/t/701006 | Snel personages maken voor miniaturen | 4 jan 2018 | 531 views, 0 antwoorden | AI-verbod; statisch | nee |
| 15 | https://www.zbrushcentral.com/t/334183 | Kogelgewrichten in een sculpt zetten | 1 feb 2016 | 4.974 views | reclameverbod | vrager vond het zelf |
| 16 | https://www.zbrushcentral.com/t/328169 | Gewrichten maken in ZBrush voor print van een draak | 5 feb 2015 | 4.706 views | reclameverbod | nee |
| 17 | https://www.zbrushcentral.com/t/308581 | Tutorials voor zeer gelede actiefiguren | 30 mrt 2012 | 3.014 views | reclameverbod | deels |
| 18 | https://www.zbrushcentral.com/t/271624 | Hoe voeg ik gewrichten toe aan een figuur | 1 apr 2008 | 2.744 views | reclameverbod | deels |
| 19 | https://www.zbrushcentral.com/t/360509 | Gewrichten voor beeldje, delen passen niet na Boolean | 18 feb 2020 | 1.590 views | reclameverbod | ja |
| 20 | https://www.zbrushcentral.com/t/309506 | Werkwijze voor gelede figuren uit ZBrush | 16 mei 2012 | 679 views | reclameverbod | link |
| 21 | https://3dprinting.stackexchange.com/questions/14764 | Gelede olifant (print-in-place) zit vast | 10 nov 2020 | 143 views, 0 antwoorden | ja | nee, maar gaat over printinstellingen, niet onze tool |
| 22 | https://forum.bambulab.com/t/236886 | Schoentjes passen niet op figuur | feb 2026 | | ja | al 3 antwoorden (kaart 11 dec) |

## Regels per forum (GEZIEN met curl, tenzij anders)
| Forum | Zelfpromotie | AI-tekst | Mag ons antwoord? |
|---|---|---|---|
| 3D Printing Stack Exchange | mag, mits je in het antwoord zegt dat het jouw product is (https://3dprinting.stackexchange.com/help/promotion) | mag, mits vermeld ("must be properly referenced", https://3dprinting.stackexchange.com/help/gen-ai-policy) | **ja**, met beide vermeldingen in de tekst (staan erin) |
| Reddit r/VRoid | zoekresultaat van de sub: "showcase VRoid-related products you want to sell" (DERDEN, zoekmachine-snippet van https://www.reddit.com/r/VRoid/) | onbekend, zijbalk niet te lezen | **misschien**: Thijs leest eerst de zijbalk en kijkt of de draad niet gearchiveerd is |
| Adobe community | richtlijnen niet te lezen (404/403) | onbekend | **misschien**: Thijs kijkt eerst |
| Blender Stack Exchange | mag met vermelding (https://blender.stackexchange.com/help/promotion) | **verboden** (https://blender.stackexchange.com/help/gen-ai-policy) | **nee** als tekst van ons; Thijs alleen in eigen woorden |
| Blender Artists | één zelfpromotie per week | **verboden** ("Using AI to write a reply is not fine", staf, https://blenderartists.org/t/1598841) | **nee** als tekst van ons |
| ZBrushCentral | "Don't advertise on ZBC. This is not a commercial site." | geen regel gevonden | **nee** |

## De 10 beste, met antwoord of feitenlijst
Volgorde = belang; wanneer en waar plaatsen staat onder "Wat de hoofdchat doet". Links naar onze gidsen (alle drie GEZIEN 200 op 15 dec).

### 1. 3D Printing SE 20743: action figure printen en delen verbinden (mag)
URL: https://3dprinting.stackexchange.com/questions/20743
Taal: Engels. Account: Stack Exchange-account van Thijs (staat bij Thijs, of nieuw aanmaken).

> Disclosure: I make Click Joints, a Blender add-on (free, with a paid Pro version) that I mention at the end. The whole text of this answer was drafted with Claude (Anthropic), an AI assistant, from the add-on's documentation, and posted by me.
>
> For the joining part of your question, it depends on whether the figure should move or just has to be printed in pieces.
>
> **Static figure, printed in parts and glued:**
> 1. Cut where the eye does not look: a belt line, the edge of a sleeve, under the hair at the neck. In Blender you can cut with Bisect, or with a Boolean (Difference) using a big cube.
> 2. Add a key so each part only fits one way: a cylinder or a square peg on one part, and a hole made from a slightly bigger copy of that peg on the other part. Resin and FDM need different gaps, so print one small test peg first.
> 3. For resin, hollow the larger parts and add drain holes before you slice.
>
> **Poseable figure:**
> 1. Cut at the shoulders, elbows, hips, knees and neck.
> 2. Put a ball and socket at shoulders, hips and neck, and a pin (hinge) at elbows and knees.
> 3. What decides if it works: the clearance between ball and socket (print a test joint and adjust), at least about 1.5 mm of wall around the socket so it does not crack, and a socket opening a bit smaller than the ball so it snaps in and holds a pose.
>
> You can model all of that by hand with Booleans, but lining up the ball, socket and gap on a curved limb is fiddly. That is the part Click Joints does in Blender (4.2 or newer, free): put the 3D cursor where the joint goes, click Place joint, and it cuts the mesh into two watertight parts with a ball and socket or a pin at the clearance you set in mm. It shows whether the wall is thick enough and how far a ball joint bends, and exports one STL per part: https://dortus.com/click-joints/gids/ball-joint-3d-print-blender/?utm_source=3dprinting-se&utm_medium=antwoord&utm_campaign=q20743

### 2. 3D Printing SE 19461: FBX-personage poseren en exporteren (mag)
URL: https://3dprinting.stackexchange.com/questions/19461

> Disclosure: I make Click Joints, a Blender add-on (free, with a paid Pro version) that I mention at the end. The whole text of this answer was drafted with Claude (Anthropic), an AI assistant, from the add-on's documentation, and posted by me.
>
> Blender can do this; the pose only stays when you apply it before export. Step by step:
> 1. File > Import > FBX. Select the armature, switch to Pose Mode and rotate the bones. If the FBX has an animation (for example from Mixamo), just move the timeline to the frame you want.
> 2. Back in Object Mode, select the character mesh and apply the pose: in the Modifier properties, open the Armature modifier and choose Apply (or use Object > Convert > Mesh).
> 3. Set the size in millimetres, or the slicer gets a tiny figure: Blender works in metres and the slicer reads an STL as millimetres. In the Scene properties, under Units, set Unit Scale to 0.001 and Length to Millimeters. Then select the armature, press S and scale until the mesh shows the height you want (press N, Dimensions in the Item tab), and press Ctrl+A > All Transforms with the armature and mesh selected. A Mixamo character comes in at real size (about 1.7 m) on a rig with scale 0.01, which is why you scale the rig and not only the mesh.
> 4. Make it printable: the free 3D Print Toolbox extension (Get Extensions in Preferences) checks for holes and thin walls. Hair and clothes that are a single layer need thickness (Solidify modifier) or a Voxel Remesh to become one solid.
> 5. File > Export > STL (or OBJ) and slice as usual.
>
> If you later want a figure that moves instead of one fixed pose: the free version of Click Joints cuts ball or pin joints into the mesh at the 3D cursor, with a clearance in mm, and exports each part as its own STL: https://dortus.com/click-joints/gids/ball-joint-3d-print-blender/?utm_source=3dprinting-se&utm_medium=antwoord&utm_campaign=q19461

### 3. Reddit r/VRoid zxpik7: vrm omzetten om eigen OC's te printen (misschien)
URL: https://www.reddit.com/r/VRoid/comments/zxpik7/potential_for_3d_printing_with_vroid_model/
Eerst: niet plaatsen als er "archived" staat. Zijbalk lezen. Plaats **in één van de drie** Reddit-draden (deze heeft de meest concrete vraag); 3 bijna gelijke antwoorden in één sub lijkt spam.

> Yes, you can. I make a Blender add-on for the joint part (free, with a paid Pro version; link at the end), but most of this works without it:
>
> 1. In VRoid Studio, export your character as VRM.
> 2. Import it into Blender (free). Either install the VRM add-on for Blender, or rename the .vrm to .glb and import it as glTF.
> 3. Hair cards and some clothes are a single layer with no thickness, and a printer can't print that. Give them thickness with a Solidify modifier, or join everything and use Voxel Remesh to turn it into one solid.
> 4. Set the size in millimetres: VRoid avatars come in at life size in metres, and a slicer reads the STL as millimetres. In the Scene properties, under Units, set Unit Scale to 0.001 and Length to Millimeters, then scale until Dimensions (press N) shows the height you want and apply the scale (Ctrl+A > Scale). For a statue, 15 cm can work; for a figure with joints, go for about 30 cm, because anime arms and wrists are thin and a joint needs room.
> 5. For a statue: pose the armature first, then apply the Armature modifier, then export STL.
> 6. For a figure you can pose after printing: cut it at the shoulders, elbows, hips and knees and add joints. The free version of Click Joints does that one joint at a time at the 3D cursor, with a ball and socket or a pin and a clearance in mm. Guide for VRoid (the last step there uses the paid Pro; the free steps work too): https://dortus.com/avatar/gids/vroid-vrm-to-3d-print/?utm_source=reddit&utm_medium=antwoord&utm_campaign=r-vroid
>
> If you'd rather not do it yourself: pixivFACTORY prints VRoid figures as a paid service (posed statue, not poseable).
>
> (Drafted with Claude, an AI assistant, from my add-on's docs.)

### 4. Reddit r/VRoid xpwnem en 5. r/VRoid fzgng6 (alleen als 3 niet kan)
URLs: https://www.reddit.com/r/VRoid/comments/xpwnem/is_it_possible_to_3d_print_vroid_models_on_your/ en https://www.reddit.com/r/VRoid/comments/fzgng6/is_there_a_way_to_3d_print_vroid_characters/
Zelfde tekst als 3, met `utm_campaign=r-vroid-xpwnem` of `r-vroid-fzgng6`. Alleen in één draad tegelijk.

### 6. Adobe Mixamo-community: frame als OBJ voor print (misschien)
URL: https://community.adobe.com/questions-696/downloading-a-frame-as-an-obj-file-589942
Eerst: Thijs kijkt of reageren kan en of de regels promotie toestaan.

> For anyone landing here later: you can also do this in Blender (free) without a script. Import the FBX, move the timeline to the frame you want, select the mesh and apply the Armature modifier, then File > Export > STL or OBJ. Set the size in millimetres first: in Scene properties > Units set Unit Scale to 0.001 and Length to Millimeters, then scale the rig until the mesh is the height you want, because a slicer reads the STL as millimetres.
>
> If you want the printed figure to move instead of keeping one pose, I make a Blender add-on, Click Joints (free, with a paid Pro version), that cuts ball or pin joints into the mesh: https://dortus.com/click-joints/gids/ball-joint-3d-print-blender/?utm_source=adobe-mixamo&utm_medium=antwoord&utm_campaign=frame-obj
>
> (Drafted with Claude, an AI assistant, from my add-on's docs.)

### 7. Blender Artists 661621 (42.753 views): alleen Thijs, eigen woorden
URL: https://blenderartists.org/t/661621. Geen tekst van ons (AI-verbod). Feiten voor Thijs:
- De draad gaat over kleine personages laten printen; niemand noemt gewrichten.
- Wat hij kan toevoegen: wil je dat het beweegt, snij dan bij schouder, elleboog, heup, knie; speling rond 0,2 mm (standaard in Click Joints); wand rond de kom minstens ongeveer 1,5 mm; eerst één testgewricht printen.
- Zeggen dat hij de maker is. Staf daar: tekst moet "ideated and written by humans" zijn (https://blenderartists.org/t/1598841).
- Link: https://dortus.com/click-joints/gids/ball-joint-3d-print-blender/?utm_source=blenderartists&utm_medium=antwoord&utm_campaign=t661621

### 8. Blender SE 109488 (0 antwoorden): alleen Thijs, eigen woorden
URL: https://blender.stackexchange.com/questions/109488. Vraag: Boolean voor een kogelkom geeft rommelige randen. Feiten:
- Rommel na Boolean komt meestal door een mesh die niet dicht is of door overlappende delen; eerst Merge by Distance en 3D Print Toolbox, Boolean-solver Exact.
- De kom moet de bol plus speling zijn (bol iets kleiner snijden dan de holte), niet dezelfde vorm.
- Vermelden dat hij Click Joints maakt; link met `utm_source=blender-se`.

### 9. Blender SE 209724 (2.211 views): alleen Thijs, eigen woorden
URL: https://blender.stackexchange.com/questions/209724. Vraag: figuur splitsen langs een grillige snede en de delen met een kogel verbinden. Feiten: bestaande antwoord legt vertex groups en rip uit; aanvulling kan zijn dat een snede langs een vlak met een kogel of pin makkelijker sluit, en dat Click Joints twee waterdichte delen maakt met een pin of kogel. Link met `utm_source=blender-se`.

### 10. ZBrushCentral 334183 en 328169: niet doen
Reclameverbod. Een antwoord met een link naar onze tool is daar precies wat ze verbieden.

## Wat de hoofdchat doet
1. 3D Printing SE: **eerst alleen nummer 2 (19461)**, en alleen vanaf een account dat ook antwoorden zonder link heeft (hun regel: wie alleen antwoordt waar zijn product past, geldt als verkoper). Nummer 1 pas minstens een week later, of zonder de laatste alinea over de tool. Geen account van Thijs, dan overslaan.
1b. Reddit en Adobe: ook kijken of er een regel over AI-tekst staat. Staat er geen, zet dan toch onderaan: "Drafted with Claude (Anthropic), an AI assistant." Verbieden ze AI-tekst: niet plaatsen.
2. Nummer 3 alleen na een blik op de zijbalk en de status van de draad (1 minuut, met Chrome).
3. Nummers 7 tot 9 aan Thijs geven als feitenlijst, met de vraag of hij er zelf iets bij wil zetten. Niet onze tekst plakken.
4. Meten: elk antwoord heeft een eigen `utm_campaign`. Na 2 weken kijken in de dortus.com-statistiek.

## Eerlijk
- Elk antwoord zegt dat Thijs de maker is. Op Stack Exchange staat ook dat een AI-assistent hielp schrijven (hun regel, en onze regel 5).
- Geen bewering dat wij printten of dat het klikt. Geen prijs. Pro alleen genoemd als "free, with a paid Pro version", zodat niemand een gratis tool verwacht en op een Pro-stap landt.
- Wat de tool doet komt uit `producten/blender-gewrichten/CHANGELOG.md` (0.1.0 tot 0.1.14) en de gids: kogel of pin bij de 3D-cursor, speling in mm (standaard 0,20 mm), twee waterdichte delen, pasvorm en buighoek, STL of 3MF per deel, Blender 4.2 of nieuwer.
- pixivFACTORY: DERDEN, https://cgworld.jp/news/service/2102-pixivfactoryvroid.html (staande figuur, prijs niet genoemd).
