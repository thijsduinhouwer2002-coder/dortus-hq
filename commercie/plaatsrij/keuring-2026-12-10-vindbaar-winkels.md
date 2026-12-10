# Keuring vindbaar winkels Click Joints, do 10 dec 2026, aparte keurder (agent)
Wat ik keurde: de vijf plakkaarten `commercie/plaatsrij/2026-12-10-vindbaar-{superhive,gumroad,itch,booth,blender-extensions}.md` (werkboom, nog niet gecommit).
Bronnen: `producten/blender-gewrichten/architectuur.md` (#526, #1152, #1153, VRoid-heup #881), `producten/blender-gewrichten/KAART.md` (#1182), `commercie/antwoorden/2026-12-08-mixamo-klant.md`, en curl (do 10 dec avond) op Superhive, itch, Gumroad (alleen curl), `booth.pm/ja/items/9296907.json` en extensions.blender.org.

| Kaart | Akkoord |
|---|---|
| Superhive | **nee** (Moet 1, 2) |
| Gumroad | **nee** (Moet 1, 2) |
| itch.io | **nee** (Moet 1, 2) |
| BOOTH | **nee** (Moet 1, 3) |
| extensions.blender.org | **ja** |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Mixamo "in 3 clicks" zonder schaalstap.** Een Mixamo-FBX komt op ware grootte binnen (1,65 tot 1,7 m, rig-schaal 0,01). Na #1182 kiest Convert to mm ±170 mm. Op een echt Mixamo-figuur (Michelle) gaf dat op 166 mm elleboog, bovenarm en nek "Too thin"; pas op 250 tot 333 mm is alles Good fit (`2026-12-08-mixamo-klant.md`, GEZIEN). KAART #1182: "Pro op een Mixamo van 1,65 m niet getest". De live tekst geeft alleen voor VRM de stap "Make it about 30 cm tall". Wie de nieuwe eerste zinnen volgt ("Mixamo character ... in 3 clicks ... import your character, click Figure from rig, export STL") krijgt dus waarschijnlijk een figuur zonder ellebogen en nek. | feit (bronnen), uitkomst Pro op ware grootte vermoeden | hoog | Figure from rig in 1.2.21 op een Mixamo-FBX zoals hij uit Mixamo komt, zonder schalen |
| A2 | **VRChat is alleen op nagebootste rigs getest.** #1152/#1153: CATS- en Unity-humanoid-botnamen op de MakeHuman-mens en een zelfgebouwde furry-figuur, 9 van 9 (GEZIEN). Geen echte VRChat-avatar (BOOTH-avatars als Manuka en dergelijke met veel losse meshes, accessoires en open kleding) en geen echte Rexouium (architectuur r130). Een VRChat-FBX staat ook op ware grootte, dus zelfde schaalpunt als A1. Wie "VRChat avatar" in de titel leest, denkt aan zijn gekochte BOOTH-avatar. | feit | hoog | proef met één echte VRChat-avatar-FBX op 30 cm |
| A3 | **"ball joints at shoulders, hips and neck" voor een VRoid-avatar klopt niet.** Bij VRoid worden de heupen een scharnier 0 tot 60 graden (of een lijmnaad) (architectuur #881, #953; live changelog "hips 0 to 57 degrees"). De live BOOTH-tekst zegt daarom bij VRoid bewust 「肩と首はボールジョイント」. De nieuwe zin bindt de heupkogel nu direct aan "your VRoid avatar". | feit | hoog | live BOOTH-alinea ■VRoid・VRChat; architectuur r78 |
| A4 | Mixamo-botnamen: alle voorvoegsels (#526), robot-Mixamo-FBX 9 gewrichten (#549), Mixamo 9 van 9 in #1152. "Recognises ... Mixamo" staat al live. Mixamo noemen als ondersteund is dus eerlijk; het gaat alleen om de belofte zonder stappen (A1). | feit | hoog | |
| A5 | 1.2.21 staat live op Superhive, itch, Gumroad en BOOTH (curl GEZIEN), dus de VRChat-FBX-reparatie (1.2.18) zit bij elke koper. | feit | hoog | |
| A6 | "No Blender experience needed", "in 3 clicks", "hinges with end stops", Meshy/Tripo: staan al live, geen nieuwe belofte. Geen v1.3 (standaard, dubbele knie, elastiek, wisselgezichten), geen cijfers, niets over zelf geprint of "klikt", geen AI in titels. bjd terecht weggelaten. | feit | hoog | |
| A7 | extensions: "Load sample character" (117 mm, Shift + rechtsklik, Place joint) staat in What's New 0.1.8 (GEZIEN). VRoid/VRChat/Mixamo alleen in de Pro-alinea, niet als belofte van de gratis versie. Klopt. | feit | hoog | |
| A8 | extensions doorzoekt de beschrijving: zoeken op "superhive" (alleen in onze beschrijving) en "watertight" geeft click-joints (GEZIEN). De redenering voor "vroid" klopt dus; de plek blijft GOK. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Lengtes (python): Superhive titel 130, excerpt 170; Gumroad naam 117, samenvatting 115; itch titel 113 (terugval 105), korte tekst 119 van 120; BOOTH naam 71 (was 64). Allemaal zoals op de kaart. | feit | hoog | winkelregels |
| B2 | Tags: itch 10 van 10; Superhive 12 (2 eruit, 2 erin); BOOTH tags ongemoeid. | feit | hoog | winkelregels |
| B3 | extensions: alleen het veld Description, Pro-verwijzing alleen in de platformbeschrijving, niets in de UI. | feit | hoog | regel 6.1/6.3 |
| B4 | `check.py` op de vijf kaarten: OK. Geen persoonsgegevens. Enige streep is een citaat van de titel van JointLab. | feit | hoog | harde regel 2, 8 |
| B5 | Elk cijfer over plekken heeft GEZIEN of GOK; Discover-regel Gumroad met DERDEN-link. Zoekplekken nagedaan: Superhive "mixamo 3d print" (pose-to-print 1), "vrchat avatar 3d print" (hairband, obitouchiha, facekeys), itch "vroid 3d print" (Voices of the Void Isopod, Spider bomb, Bunny girl): gelijk aan de kaarten (GEZIEN). | feit | hoog | harde regel 5 |
| B6 | Japans (BOOTH): naam en regel 1 natuurlijk. 「Blenderアドオン（Blender addon）です」 is dubbel, maar te verdedigen voor de zoek. Regel 4 「3クリックで。Blenderの経験は不要です。」 begint met een los brokje en leest stroef. | feit | midden | Japans correct en natuurlijk |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De opening "Your own character, standing on your desk, in any pose you like." is goed: droom eerst. Maar de tweede zin is ±55 woorden met een opsomming van bronnen en gewrichten; dat leest als zoekwoorden, niet als droom. | knip in tweeën: wie (VRoid, VRChat, Mixamo) en wat (kogels, scharnieren) | klein |
| C2 | Een VRChat- of Mixamo-koper vindt nergens zijn eigen stappen (alleen VRM). Na de klik op de titel met "VRChat" of "Mixamo" mist hij juist het stuk dat hem over de streep trekt. | één korte regel "Mixamo or VRChat FBX: import it, scale to about 30 cm, click Figure from rig" (zie Moet 1) | klein |
| C3 | itch-titel "Ball Joints for VRoid, VRChat and Mixamo Characters as 3D Print Action Figures" loopt houterig ("for ... as ..."). | bijv. "Turn VRoid, VRChat and Mixamo Characters into 3D Print Action Figures with Ball Joints" (let op de 120: titel heeft geen harde grens, wel lengte nameten) | klein |
| C4 | extensions zin 1 eindigt op ", free." Leest als een los aanhangsel. | "free" naar voren: "Make your own character move, for free: ..." | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | 7 | Pose to Print (https://superhivemarket.com/products/pose-to-print) opent met de wens van de koper in één heldere zin en noemt Mixamo/VRoid in de tags zonder te overbeloven. Onze titels zijn beter vindbaar dan nu, maar de tweede zin is een lijst. |
| Zou ik het kopen op basis hiervan? | 7 | Als VRoid-koper ja. Als Mixamo- of VRChat-koper word ik binnengehaald en dan in de steek gelaten (A1, A2). |
| Zou Thijs er trots op zijn? | 7 | Richting goed (droom, eigen personage, nieuwe zoekwoorden waar we nu niet meedoen); na Moet 1 tot 3 een 8. |
extensions: 8 (kleine, eerlijke wijziging; sample character geeft de beginner een weg; plek 1 op vijf woorden blijft omdat tagline en naam niet veranderen).

Risico plekken verliezen: Superhive klein (poseable, action figure, vroid, ball joint blijven in de titel; "Hinges with End Stops" eruit kan hinge 10 iets laten zakken, laag belang). itch: "poseable" (nu 1) gaat uit de titel naar korte tekst en tag, echt risico; de terugval op de kaart vangt het. BOOTH: "VRM" uit de naam, terugval staat erop. Gumroad: niets te verliezen. Terugvallen zijn concreet en meetbaar: goed.

## Moet (blokkeert) / Kan (mag later)
**Moet**
1. **Superhive, Gumroad, itch, BOOTH: geen Mixamo/VRChat-belofte "in 3 clicks" zonder de stap die het laat werken.** Fout: `Click Joints Pro turns your VRoid avatar, VRChat avatar, Mixamo character or any rigged Blender model into an articulated, poseable action figure to 3D print, in 3 clicks` samen met `No Blender experience needed: import your character, click Figure from rig, export STL.`, en op itch de korte tekst `Your own VRoid, VRChat or Mixamo character as a poseable action figure: ball joints and hinges to 3D print, in 3 clicks`. Waarom: een Mixamo- of VRChat-FBX komt op ware grootte binnen, valt terug op ±170 mm en verliest dan ellebogen en nek (A1); VRChat is alleen op nagebootste botnamen getest (A2). Oplossing (keuze van de maker): voeg in de beschrijving (EN en JP) een korte regel toe, bijvoorbeeld "Mixamo or VRChat FBX: import it, scale it to about 30 cm, click Figure from rig. VRChat support is tested on CATS and Unity humanoid bone names." en haal op itch "in 3 clicks" uit de korte tekst als Mixamo erin staat (of andersom). Mixamo en VRChat in titel en tags mogen blijven zodra die regel er staat.
2. **Superhive, Gumroad, itch: heupkogel bij VRoid.** Fout: `... your VRoid avatar ... in 3 clicks: ball joints at shoulders, hips and neck, and hinges with end stops at elbows and knees.` Waarom: bij VRoid worden de heupen een scharnier 0 tot 60 graden (A3). Oplossing: bijv. `ball joints and hinges with end stops at the shoulders, hips, neck, elbows and knees`, of `ball joints at the shoulders and neck, hinges with end stops at elbows and knees`.
3. **BOOTH regel 3: zelfde fout, en in strijd met de eigen pagina.** Fout: `肩・股関節・首にはボールジョイント（球体関節）、ひじとひざにはストッパー付きヒンジ。` terwijl verderop live staat `ひじとひざはストッパー付きのヒンジ、肩と首はボールジョイント`. Oplossing: bijv. `肩と首にはボールジョイント（球体関節）、ひじ・ひざ・股関節にはストッパー付きヒンジ。` (球体関節 blijft erin voor de zoek).

**Kan**
- C1: tweede zin van de gedeelde Engelse opening in tweeën.
- C3: itch-titel minder houterig.
- C4 (extensions): ", free." naar voren halen.
- B6: BOOTH regel 4 `3クリックで。Blenderの経験は不要です。` natuurlijker, bijv. `Blenderの経験は不要。キャラクターを読み込んで、Figure from rig をクリックして、STLで書き出すだけ（3クリック）。`
- "3 clicks" en "No Blender experience needed" staan op dezelfde pagina als de VRM-stappen (hernoemen, Bone Dir, schalen): al live en mag van Thijs, maar de koper ziet de tegenspraak. Later een keer gelijktrekken.
- "hinges that stop where your rig stops" (Gumroad-samenvatting): klopt alleen met Limit Rotation; VRoid en Mixamo hebben die niet en krijgen de standaard. Al live, laag risico.
- 球体関節 roept in Japan ook 球体関節人形 (BJD met elastiek) op; geen belofte gedaan, maar let op vragen van BJD-kopers tot v1.3.
- Gumroad: hoofdchat kijkt het maximum aantal tags na op de bewerkpagina voor het plakken.

## Nakeuring, do 10 dec 2026, zelfde keurder
Alleen moet 1 tot 3 en kan C1, C3, C4, B6, op de kaarten zoals ze nu in de werkboom staan.

| Kaart | Akkoord |
|---|---|
| Superhive | **ja** |
| Gumroad | **ja** |
| itch.io | **ja** |
| BOOTH | **ja** |
| extensions.blender.org | **ja** (was al ja) |

| Punt | Uitslag |
|---|---|
| Moet 1 | Opgelost. "in 3 clicks" staat niet meer in de nieuwe zinnen van Superhive, Gumroad en itch, ook niet in de korte tekst van itch (alleen nog in "Huidige tekst" en de toelichting). De nieuwe regel `Mixamo or VRChat FBX? Import it, scale it to about 30 cm tall, then click Figure from rig. It reads Mixamo, CATS and Unity humanoid bone names.` klopt met #1182 en de Michelle-proef (Good fit vanaf ±250 tot 333 mm) en met #1152/#1153 (getest op botnamen, belooft geen echte avatar). BOOTH regel 4 zegt hetzelfde in natuurlijk Japans. |
| Moet 2 | Opgelost. `... with ball joints and hinges with end stops.` noemt geen gewricht per plek meer en klopt dus voor VRoid en voor gewone rigs. |
| Moet 3 | Opgelost. `肩と首にはボールジョイント（球体関節）、ひじ・ひざ・股関節にはストッパー付きヒンジ。` past bij de VRoid-alinea verderop op de pagina. Kleine kanttekening (kan): bij een gewone rig of Mixamo worden de heupen wel kogels, dus de zin zegt voor die rigs iets te weinig. Hij belooft niet te veel, dus dit blokkeert niet. |
| C1 | Verwerkt. De tweede zin is ongeveer 35 woorden in plaats van 55, en de opsomming van gewrichten is weg. |
| C3 | Verwerkt. Nieuwe itch-titel 121 tekens (python), terugval 113 (de kaart zegt 111, tik). Leest goed. Korte tekst 111 van 120. |
| C4 | Verwerkt. `Make your own character move, for free: ...` |
| B6 | Verwerkt. `Blenderの経験は不要。…STLで書き出すだけ（3クリック）。` leest natuurlijk. |
| Regels | `check.py` OK. Geen nieuwe v1.3-functies, cijfers of AI in titels. |

Kan (mag later): in de toelichting bij itch het getal van de terugvaltitel op 113 zetten. De tegenspraak tussen "No Blender experience needed" en de regel over schalen direct eronder is klein en eerlijk; laten staan.
