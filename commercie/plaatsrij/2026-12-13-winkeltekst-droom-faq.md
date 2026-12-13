STATUS: GEKEURD door Keurder-winkeltekst (aparte keurder, 13 dec 2026: eerste keuring nee met 5 moets, nakeuring ja, alle moets opgelost)

# Click Joints Pro: winkeltekst met de droom boven, linkrij, tabel, upgrade-FAQ (13 dec 2026)

Opdracht hoofdchat 13 dec. Bron: `commercie/concurrentie/2026-12-12-winkels.md` (top 7, punt 2, 3, 6, 7) en `commercie/concurrentie/2026-12-12-mail-betaling.md` (punt 3, Kit Ops-FAQ). Plaatsen doet de hoofdchat. Geen prijswijziging. Lite op Superhive gaat weg (ja Thijs 13 dec).

## Wat er verandert, in het kort
1. Eerste scherm: alleen de droom, voor wie, en de prijs. Daaronder één rij korte links (video, gids, gratis versie, FAQ).
2. Vergelijking Free, Pro Personal, Studio: alleen wat in de code zit (gratis 0.1.11 en Pro 1.2.27; nagekeken in `click_joints/` en `click_joints/betaald/`: Fit test strip, Make figurine en Thin clothing zitten alleen in `betaald/`).
3. Upgrade-FAQ (abonnement, iets kwijt bij upgrade, werkt het op mijn model, wat als het niet werkt) staat boven de techniek.
4. Blok "15 free updates since 19 Nov 2026".
5. Techniek (VRM naar .glb, Bone Dir Temperance, de Pro-demo-mail, installeren, cookie-fout) staat onderaan in "Guide" en "After you buy", op Superhive in de tabs FAQ en Documentation.
6. Geen kale utm-URL's meer in de tekst: elke link heeft een korte linktekst en een eigen `utm_source`. Uitzondering is BOOTH: daar is de beschrijving platte tekst, dus staan er korte URL's zonder utm (zie de noot bij BOOTH).
7. Changelog op Gumroad en itch ingekort tot de laatste drie versies. De volledige lijst staat op Superhive (Version History).

## Feiten achter de cijfers (alles GEZIEN 13 dec 2026, curl)
- **15 gratis updates sinds 19 nov 2026**: de openbare Version History op Superhive (https://superhivemarket.com/products/click-joints-pro/versions) toont 16 versies: 1.1.0 (19 nov), daarna 1.2.2, 1.2.3, 1.2.8, 1.2.12, 1.2.14, 1.2.15, 1.2.16, 1.2.19, 1.2.21, 1.2.22, 1.2.23, 1.2.24, 1.2.25, 1.2.26, 1.2.27. Dat zijn 15 updates na 1.1.0. Dezelfde versies staan als live in `commercie/geplaatst.md` (1.2.2 op 23 nov tot 1.2.27 op 13 dec 01:01 NL). Op Gumroad gingen ook alle 15 live (geplaatst.md), op itch en BOOTH pas vanaf 1.2.12; daarom staat er "since 19 Nov 2026" en niet "since launch on this store".
- **Laatste versie 1.2.27**: geplaatst.md "13 dec 01:01 hoofdchat: Click Joints Pro 1.2.27 live" (NL-tijd). Superhive toont zelf "Dec 12, 2026" (tijdzone van Superhive, GOK); daarom staat op Superhive "12 Dec 2026", elders "13 Dec 2026" (zelfde datum als het changelog daar).
- **14 dagen geld terug geldt alleen op Gumroad**: Gumroad-JSON `refund_policy.title` = "14-day money back guarantee" (GEZIEN), besluit 7 dec 19:53 (Gumroad, per product). Op Superhive, itch en BOOTH beloven we het niet; zie de vraag aan Thijs onderaan.
- **Superhive**: "Includes 12 months of Support from Dortus, Product updates", verlengen "+12 months: 25% of product price" (GEZIEN in het prijsblok). Daarom zegt de FAQ daar "12 months of updates included", niet "all 1.x updates".
- **Pro zet de gratis versie zelf uit**: `click_joints/betaald/__init__.py` r. 36 tot 46 (addon_utils.disable, niets verwijderd). De oude FAQ en Documentation op Superhive zeggen nog "Disable the free Click Joints first": dat is verouderd.
- **Superhive Documentation-tab** noemt nog `click_joints_pro-1.2.19.zip` (GEZIEN): wordt 1.2.27.
- **Uitkomsten per model** (9 van 9, 7, alleen de twee ellebogen): letterlijk overgenomen uit de huidige, eerder gekeurde Gumroad-tekst.
- Links nagekeken met curl, alle 200: gratis Gumroad `l/click-joints-free`, itch `click-joints`, BOOTH `items/9296940`, extensions.blender.org, dortus.com/click-joints/docs/ (anker `#first-figure` bestaat), dortus.com/ja/avatar/, YouTube aSZYpGMjmio ("Turn your avatar into a 3D printable poseable figure | Click Joints Pro for Blender").

## Niet gedaan (bewust)
- Geen prijswijziging, geen doorgestreepte prijs. Lite op Superhive gaat weg (ja Thijs 13 dec), de tekst noemt Lite niet. PPP op Gumroad (ja Thijs 13 dec) staat niet in de tekst: Gumroad toont dat zelf.
- Geen functies uit v1.3 (dubbele knie, pin standaard, graden zelf invullen, elastiek, wisselgezichten).
- Geen "holds a pose", geen "clicks", niet gezegd dat wij printten.
- Titels niet veranderd.

---

# 1. Gumroad (https://duinhouwer8.gumroad.com/l/click-joints-pro)

## 1a. NIEUW, Description (plakken in de editor van Gumroad; `[tekst](url)` wordt een link met die tekst)

```
## Your character. On your desk. In your hand.

[Watch the video](https://www.youtube.com/watch?v=aSZYpGMjmio) · [Beginner guide](https://dortus.com/click-joints/docs/?utm_source=gumroad-pro-docs&utm_medium=winkel#first-figure) · [Try it free](https://duinhouwer8.gumroad.com/l/click-joints-free?utm_source=gumroad-pro-free&utm_medium=winkel) · FAQ below

The avatar you made in VRoid. The one you wear in VRChat every night. The Mixamo hero you have been animating for months, or the model you made in a tool like Meshy or Tripo. Right now they only live on a screen.

Click Joints Pro turns them into a poseable figure you can 3D print. Bend the knees. Raise an arm. Turn the head. Finally something you can hold, for yourself or as a gift.

For anyone with a 3D character with two arms and two legs, and a 3D printer. No Blender experience needed: load your character, click Figure from rig, export the parts. The guide below shows every click.

**Pro: $19, one payment. Studio: $49, when you want to sell what you make.** Gumroad's 14-day money back guarantee applies.

Featured in [Digital Production](https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/): "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints."

### 15 free updates since 19 Nov 2026

Latest: 1.2.27 on 13 Dec 2026. The last three:
- 1.2.27: FBX characters that came into Blender about 17 m tall now convert to the right size (175 mm, not 17 mm).
- 1.2.26: a character that was in the scene twice no longer loses its skirt.
- 1.2.25: skirts and other thin clothing stay in your printed parts.

Buy once, and every Pro 1.x update is yours.

### Free, Pro or Studio?

Free ($0): ball and pin joints, one at a time. Bend range in degrees, fit colour, Auto size, clearance in mm, Make watertight, Load sample character, export to STL or 3MF.

Pro Personal ($19): everything in Free, plus
- Figure from rig: the whole figure in one click, end stops from your rig
- hinges with an end stop at 90, 115 or 135 degrees, so a knee does not bend backwards
- six body-part buttons for models without a rig (ankle included)
- Fit test strip: five test joints from 0.10 to 0.30 mm
- Make figurine: your character as one statue with a magnet base
- thin clothing such as skirts kept in your parts
For one person and your own projects.

Studio ($49): the same download as Pro, plus a commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people.

Free: about 50 clicks for a full figure. Pro: one button (all 9 joints on the VRoid sample avatar).

### Questions before you buy

**Is it a subscription?**
No. You pay once, and every Pro 1.x update is included.

**Do I lose anything when I upgrade from the free version?**
No. Pro has everything Free has. Enable Pro and it turns the free Click Joints off for you, removing nothing. Your joints and settings stay in the .blend file.

**Does it work with my character?**
It works on characters with two arms and two legs, best from about 25 cm (10 in) tall: slim anime arms need that size for a hinge. Figure from rig needs a rig (an armature). It reads VRoid, Mixamo, Rigify, Auto-Rig Pro, Unreal, Character Creator, Biped and Daz bone names, and CATS and Unity humanoid names for VRChat (tested on our own test figure, not yet on an avatar bought from BOOTH). No rig? Use the six body-part buttons with the 3D cursor.
Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why.

**Can I see it on my own character first?**
Yes, two ways. Install the free Click Joints, scale your figure to about 30 cm and place one ball joint at a shoulder: green means a good fit. Or email your rigged model to thijs@dortus.com with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free.

**What if it does not work for me?**
Gumroad's 14-day money back guarantee applies. Email us too: often it is the size or the import, and we help you get it working.

**I want to sell the figures. Which one?**
Studio. Already bought Pro? Email thijs@dortus.com with your order number and we send a code to upgrade for the difference ($30).

**Never opened Blender?**
We make the kit for you ($29), from an avatar you made yourself in VRoid Studio. Or see the result first: [free print kit of a VRoid sample figure](https://duinhouwer8.gumroad.com/l/free-vroid-figure?utm_source=gumroad-pro&utm_medium=free-kit&utm_campaign=free-kit-link) (CC0, 10 parts, 9 joints).

### Guide: from VRM to STL

1. Rename your .vrm to .glb and open it with File > Import > glTF 2.0. Set Bone Dir to Temperance.
   Mixamo or VRChat FBX? Import it with File > Import > FBX.
2. Make it about 30 cm tall: select the armature, press S and scale it until the mesh is about 0.3 m tall (select the mesh, press N and read Dimensions Z in the Item tab).
3. In the Click Joints tab (press N), click Check mesh. If it says the mesh is not watertight, click Make watertight.
4. Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped.
5. Click Export for one STL or 3MF per part, in millimetres.

Every setting explained: [Click Joints docs](https://dortus.com/click-joints/docs/?utm_source=gumroad-docs&utm_medium=winkel#first-figure).

### Built for real 3D printers

- Clearance in millimetres, 0.20 mm by default, used for every ball, pin and hinge.
- Fit test strip: five small joints from 0.10 to 0.30 mm clearance, each with its number. Print them, then set the clearance of the one that turns without wobble.
- End stops: a hinge stops at 90, 115 or 135 degrees, or at the limit in your rig, and has a back stop, so a knee does not bend backwards.
- Wall check: Good fit means the thinnest wall next to the joint is 1.5 mm or more; under 0.8 mm the joint is not cut, and the panel tells you why.
- Watertight parts, named after what they are, exported as STL or 3MF in millimetres. 3MF opens in Bambu Studio, PrusaSlicer and Cura.
- Make figurine: a solid statue with a round base and a hole for a 6 x 3 mm disc magnet, with extra room so the magnet presses in.

### What you get

- Figure from rig. One button reads your armature. Elbows and knees become hinges with an end stop, shoulders and neck become ball joints, and each hip gets a ball joint or, where none fits, a hinge that swings forward.
- The end stop comes from your rig. If a bone has a Limit Rotation constraint, the hinge stops at that angle (30° to 150°). No limit on one side? It takes the other side (mirrored). No limit at all: a preset per body part.
- Every range in one view. A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from (from rig, mirror or preset).
- Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try.
- No rig? Six presets: Shoulder, Hip, Neck, Elbow, Knee and Ankle. Place the 3D cursor and click the body part.
- Already split your model with another tool? Keep those parts: put the 3D cursor on the knee or elbow and Pro cuts a hinge or ball joint right there.

### Why not a ball joint by hand?

You can. A sphere, a boolean and some offset get you a joint. What you only find out after the print is that the knee bends backwards, the wall next to the socket is 0.4 mm thin, or the ball is stuck. Click Joints shows all three before you print: an end stop on every hinge, the wall and clearance as a number, and the range in degrees.

### Good to know

- Works best on figures with separate arms and legs. On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so.
- On figures where the legs touch (trousers, tunic), hips are skipped with a reason; knees still work.
- Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).
- Print the Fit test strip first: every printer is different.

### Licence

Click Joints is free software under GPL-3.0-or-later. The GPL lets anyone run, study, change and share the code, and nothing on this page takes that away. When you buy Pro or Studio, you pay for the ready-to-install download, all Pro 1.x updates, help when something does not work, and the promise below about what you may do with what you make.

- Free: GPL code, for anything the GPL allows. If you sell what you make with it, we would be glad if you chose Studio; it keeps the updates coming.
- Pro Personal ($19): for one person and your own figures and prints. Please do not sell the STLs, prints or figures you make with it. Want to sell? Choose Studio.
- Studio ($49): for a team or business of up to 5 people. You may sell what you make with Click Joints: figures, prints and articulated STL files, also when you make them on commission for a client. Avatar makers can also offer the buyers of their avatar a printable, poseable figure as a bonus.
- The name Click Joints and the Dortus name are ours: please do not sell copies of the add-on under our name. The code itself stays GPL: anyone may share or sell copies under the GPL, with the source.
- Your character is your part. Studio is our permission only. You still need the right to print and sell the character itself: your own model, or one whose licence allows it.

### After you buy

Install: in Blender 4.2 or newer, go to Edit > Preferences > Get Extensions, open the drop-down menu at the top right and choose Install from Disk. Pick click_joints_pro-1.2.27.zip from your Gumroad library (do not unzip it). Then press N in the 3D viewport and open the Click Joints tab.

Already bought Pro? 1.2.27 is a free update: download it again from your Gumroad library.

Blender says "acquire(): cookie doesn't exist! (when it should)" when you install the zip? Your zip is fine. Close every Blender window, open Blender again and choose Install from Disk once more. Still there after a restart? Send us your Blender version and system and we will help.

Support: [report a problem on GitHub](https://github.com/thijsduinhouwer2002-coder/click-joints/issues) or thijs@dortus.com.

### Changelog

1.2.27 (13 Dec 2026): Every joint "Too thin" on an FBX character? Some exports come into Blender about 17 m tall, and Convert to mm made them about 17 mm. Convert to mm now picks the bigger size for a character on a rig, so that export becomes 175 mm instead of 17 mm. If Figure from rig places nothing on a character under 50 mm, it now tells you the size and how to fix it. Hip and Shoulder buttons with Axis set to 3D cursor now move the ball to the middle of the limb first, the same way Figure from rig does.

1.2.26 (12 Dec 2026): Skirt missing because your avatar was in the scene twice? Make watertight now skips an exact copy that sits in the same spot and pose, so the skirt keeps its thickness. The message names the copy it skipped.

1.2.25 (12 Dec 2026): Skirts are no longer lost. Make watertight and Figure from rig give clothing without thickness a little thickness (about 0.75 mm on a 300 mm figure), so it stays in your parts. Tested on the VRoid sample avatar: the skirt is in the STL files and all 9 joints are placed. Where the hip joints meet the skirt, the joint cuts two small notches into the front hem. On two other VRoid sample avatars with a dress, 8 of 9 joints are placed: place the neck joint by hand. New choice above step 1, "Thin clothing": Add thickness (default) or Leave it out.
```

## 1b. Gumroad, buiten de tekst (instelling, hoofdchat)
- Summary blijft: "Your own character as a poseable action figure on your desk: ball joints and hinges that stop where your rig stops." (al droom, niets aan doen).
- Concurrentie punt 6: het grote mail-inschrijfveld bovenaan (Follow) kleiner of uit, als Gumroad dat toelaat (instelling, niet in de tekst).

## 1c. OUD, Gumroad (GEZIEN 13 dec 2026, curl, description_html omgezet naar tekst)

<details><summary>Oude Gumroad-tekst</summary>

```
## Your character. On your desk. In your hand.
The one you made in VRoid. The avatar you wear in VRChat every night. The Mixamo hero you have been animating for months. Right now they only live on a screen.
Click Joints Pro turns them into a real action figure you can 3D print. Bend the knees. Raise an arm. Turn the head. Put it in the pose that is so them, and leave it on your desk.
Finally something you can hold. Print one for yourself, or give it as a gift.
No Blender experience needed: load your character, click one button, export the parts for your printer. Rig in. Joints out. Also for models made in tools like Meshy or Tripo.
Mixamo or VRChat FBX? Import it, scale it to about 30 cm tall, then click Figure from rig. It reads Mixamo, CATS and Unity humanoid bone names. VRChat avatars: we tested those CATS and Unity humanoid bone names on our own test figure, not yet on an avatar bought from BOOTH.
### Will it work on my character?
1. Try it free first: install the free Click Joints, scale your figure to about 30 cm and place one ball joint at a shoulder. Green means a good fit, yellow fits with a thin wall. "Too thin here" usually means the figure is too small (Pro works best from about 25 cm, 10 in). Free version: https://extensions.blender.org/add-ons/click-joints/?utm_source=gumroad-twijfel
2. Pro adds the rig part: it reads your armature and places the joints and hinges for you (Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, Biped and Daz bone names).
3. Still unsure? Email your rigged model to thijs@dortus.com with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free. Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. That is why we show you yours first.
Gumroad's 14-day money back guarantee applies.
Featured in Digital Production: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." Read the article: https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/
### Free, Pro or Studio?
Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them (all 9 joints on the VRoid sample avatar).
Free ($0, on Blender Extensions): ball and pin joints, one at a time, with the bend range in degrees, a fit colour, Auto size, clearance in mm, Make watertight and export to STL or 3MF. https://extensions.blender.org/add-ons/click-joints/
Pro Personal ($19): everything in Free, plus Figure from rig (the whole figure in one click, end stops from your rig), hinges with end stops at 90, 115 or 135 degrees, six body-part buttons for models without a rig, ankles, the Fit test strip, Make figurine (your character as one statue with a magnet base) and VRoid avatar support. For one person and your own projects.
Studio ($49): the same download as Pro, with a commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people.
### From VRM to STL: a little Blender, not much
1. Rename your .vrm to .glb and open it with File > Import > glTF 2.0. Set Bone Dir to Temperance.
2. Make it about 30 cm tall: select the armature, press S and scale it until the mesh is about 0.3 m tall (select the mesh, press N and read Dimensions Z in the Item tab). Thin anime arms need some size for a hinge.
3. In the Click Joints tab (press N), click Check mesh. If it says the mesh is not watertight, click Make watertight.
4. Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped.
5. Click Export for one STL or 3MF per part, in millimetres.
Never opened Blender? We make the kit for you ($29), from an avatar you made yourself in VRoid Studio.
Want to see the result first? Free print kit of a VRoid sample figure (CC0, 10 parts, 9 joints): https://duinhouwer8.gumroad.com/l/free-vroid-figure?utm_source=gumroad-pro&utm_medium=free-kit&utm_campaign=free-kit-link
### From rig to a figure that moves.
Rigged your character already? Then the hard part is done. Figure from rig reads the bones you made, puts a hinge at every elbow and knee and a ball joint at shoulders, hips and neck, and gives each hinge the limit your rig sets, where it sets one. One button, then you check the list.
### Split with anything. Make it move.
Already split your model into printable parts with another tool? Keep those parts. Open one, put the 3D cursor on the knee or elbow, and Click Joints Pro cuts a hinge or a ball joint right there, with the clearance you set and the range in degrees. Splitting makes it fit on the bed. Click Joints makes it move.
### Built for real 3D printers
(zes punten: clearance 0.20 mm, Fit test strip, end stops, wall check, watertight parts STL/3MF, Make figurine; gelijk aan de nieuwe tekst)
### Why not a ball joint by hand?
(gelijk aan de nieuwe tekst)
### What you get
(zeven punten: Figure from rig, end stop uit de rig, alle bereiken in één beeld, eerlijk als het niet kan, botnamen Rigify/Mixamo/ARP/Unreal/CC/VRoid/Biped/Daz, zes presets, Make figurine)
### Good to know
(vier punten; gelijk aan de nieuwe tekst, plus "Slim anime figures work best at about 250 mm (10 in) tall or more")
### Licence
(gelijk aan de nieuwe tekst, plus "Selling on Etsy or taking commissions? This is the one." en de Studio-upgrade voor $30)
### After you buy
Install ... click_joints_pro-1.2.27.zip ... Coming from the free version: just enable Pro. It turns the free Click Joints off for you and removes nothing. ... cookie-fout ... Already bought Pro? 1.2.27 is a free update ... New to Blender? Step-by-step beginner guide and every setting explained: https://dortus.com/click-joints/docs/?utm_source=gumroad-docs&utm_medium=winkel#first-figure
Support: https://github.com/thijsduinhouwer2002-coder/click-joints/issues or thijs@dortus.com
### Changelog
1.2.27, 1.2.26, 1.2.25, 1.2.24, 1.2.23, 1.2.22, 1.2.21, 1.2.19, 1.2.18, 1.2.16, 1.2.15 (elf alinea's)
```
Ruwe kopie: de pagina zelf (curl https://duinhouwer8.gumroad.com/l/click-joints-pro, prop `description_html`).
</details>

---

# 2. Superhive (https://superhivemarket.com/products/click-joints-pro)

Superhive heeft vijf tabs: About, FAQ, Documentation, Ratings, Version History. De techniek gaat naar FAQ en Documentation; About wordt kort.

## 2a. NIEUW, About (de YouTube-insluiting aSZYpGMjmio blijft bovenaan staan zoals nu)

```
## Your character. On your desk. In your hand.

[Beginner guide](https://dortus.com/click-joints/docs/?utm_source=superhive-docs&utm_medium=winkel#first-figure) · [FAQ](https://superhivemarket.com/products/click-joints-pro/faq) · [Try it free](https://extensions.blender.org/add-ons/click-joints/?utm_source=superhive-pro-free) · [Version history](https://superhivemarket.com/products/click-joints-pro/versions)

The avatar you made in VRoid. The one you wear in VRChat every night. The Mixamo hero you have been animating for months, or the model you made in a tool like Meshy or Tripo. Right now they only live on a screen.

Click Joints Pro turns them into a poseable figure you can 3D print. Bend the knees. Raise an arm. Turn the head. Finally something you can hold, for yourself or as a gift.

For anyone with a 3D character with two arms and two legs, and a 3D printer. No Blender experience needed: load your character, click Figure from rig, export the parts. The Documentation tab shows every click.

**Personal: $19, one payment. Studio: $49, when you want to sell what you make.** 12 months of updates included.

Featured in Digital Production: "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints." [Read the article](https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/)

### 15 free updates since 19 Nov 2026

Latest: 1.2.27 on 12 Dec 2026. The last three:
- 1.2.27: FBX characters that came into Blender about 17 m tall now convert to the right size (175 mm, not 17 mm).
- 1.2.26: a character that was in the scene twice no longer loses its skirt.
- 1.2.25: skirts and other thin clothing stay in your printed parts.

Every version: see the Version History tab.

### Free, Personal or Studio?

| | Free | Personal $19 | Studio $49 |
|---|---|---|---|
| Ball and pin joints, one at a time, bend range in degrees, fit colour, Auto size, clearance in mm, Make watertight, Load sample character, STL and 3MF | yes | yes | yes |
| Figure from rig: the whole figure in one click, end stops from your rig | | yes | yes |
| Hinges with an end stop at 90, 115 or 135 degrees | | yes | yes |
| Six body-part buttons for models without a rig (ankle included) | | yes | yes |
| Fit test strip: five test joints, 0.10 to 0.30 mm | | yes | yes |
| Make figurine: one statue with a magnet base | | yes | yes |
| Thin clothing such as skirts kept in your parts | | yes | yes |
| Sell the figures, prints and STLs you make, also on commission | | | yes |
| People | any (GPL) | 1 | up to 5 |

Free is on Blender Extensions. Free: about 50 clicks for a full figure. Pro: one button (all 9 joints on the VRoid sample avatar).

### Questions before you buy

**Is it a subscription?** No. You pay once. 12 months of updates and support are included; after that you keep your version, and you can extend updates if you want.

**Do I lose anything when I upgrade from the free version?** No. Pro has everything Free has. Enable Pro and it turns the free Click Joints off for you, removing nothing. Your joints and settings stay in the .blend file.

**Does it work with my character?** Characters with two arms and two legs, best from about 25 cm (10 in) tall. Figure from rig needs a rig; no rig, use the six body-part buttons. Blender 4.2 or newer, best in 4.5 and newer. More in the FAQ tab, with results per model.

**What if it does not work for me?** Try the free version on your own character first, or send us your model for a free Pro demo (see the FAQ tab). Bought it and stuck? Message us here on Superhive and we help you get it working.

### Built for real 3D printers

- Clearance in millimetres, 0.20 mm by default, used for every ball, pin and hinge.
- Fit test strip: five small joints from 0.10 to 0.30 mm clearance, each with its number. Print them, then set the clearance of the one that turns without wobble.
- End stops: a hinge stops at 90, 115 or 135 degrees, or at the limit in your rig, and has a back stop, so a knee does not bend backwards.
- Wall check: Good fit means the thinnest wall next to the joint is 1.5 mm or more; under 0.8 mm the joint is not cut, and the panel tells you why.
- Watertight parts, named after what they are, exported as STL or 3MF in millimetres. 3MF opens in Bambu Studio, PrusaSlicer and Cura.
- Make figurine: a solid statue with a round base and a hole for a 6 x 3 mm disc magnet, with extra room so the magnet presses in.

### What you get

- Figure from rig. One button reads your armature. Elbows and knees become hinges with an end stop, shoulders and neck become ball joints, and each hip gets a ball joint or, where none fits, a hinge that swings forward.
- The end stop comes from your rig. If a bone has a Limit Rotation constraint, the hinge stops at that angle (30° to 150°). No limit on one side? It takes the other side (mirrored). No limit at all: a preset per body part.
- Every range in one view. A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from.
- Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try.
- No rig? Six presets: Shoulder, Hip, Neck, Elbow, Knee and Ankle. Place the 3D cursor and click the body part.
- Already split your model with another tool? Keep those parts: put the 3D cursor on the knee or elbow and Pro cuts a hinge or ball joint right there.

### Why not a ball joint by hand?

You can. A sphere, a boolean and some offset get you a joint. What you only find out after the print is that the knee bends backwards, the wall next to the socket is 0.4 mm thin, or the ball is stuck. Click Joints shows all three before you print.

### Licence

(Ongewijzigd laten: het huidige blok "Licence" uit de About-tab, van "Click Joints is free software under GPL-3.0-or-later" tot en met de Studio-upgrade voor $30.)

(De oude blokken "After you buy" en "Changelog" gaan uit About: installeren staat in de Documentation-tab, de versies in de Version History-tab.)
```

## 2b. NIEUW, FAQ-tab (vervangt de drie huidige vragen; Superhive heeft per vraag een eigen veld)

```
Q: Is it a subscription?
A: No. You pay once. 12 months of updates and support are included; after that you keep your version, and you can extend updates if you want.

Q: Do I lose anything when I upgrade from the free version?
A: No. Pro has everything Free has. Enable Pro and it turns the free Click Joints off for you, removing nothing. Your joints and settings stay in the .blend file.

Q: Does it work with my character?
A: It works on characters with two arms and two legs, best from about 25 cm (10 in) tall: slim anime arms need that size for a hinge. Figure from rig needs a rig (an armature). It reads VRoid, Mixamo, Rigify, Auto-Rig Pro, Unreal, Character Creator, Biped and Daz bone names, and CATS and Unity humanoid names for VRChat (tested on our own test figure, not yet on an avatar bought from BOOTH). No rig? Use the six body-part buttons with the 3D cursor. Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why.

Q: Can I see it on my own character first?
A: Yes, two ways. Install the free Click Joints from Blender Extensions, scale your figure to about 30 cm and place one ball joint at a shoulder: green means a good fit, yellow fits with a thin wall. Or email your rigged model to thijs@dortus.com with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free.

Q: What if it does not work for me?
A: Message us here on Superhive or email thijs@dortus.com. Often it is the size or the import, and we help you get it working.

Q: I want to sell the figures. Which one?
A: Studio. Already bought Personal? Email thijs@dortus.com with your order number and we send you a code to upgrade to Studio for the difference ($30).

Q: Will the joints fit on my printer?
A: The default clearance of 0.2 mm works on most well tuned FDM and resin printers, but every printer is different. Print the Fit test strip first and set the clearance of the joint that turns without wobble.

Q: Blender says "acquire(): cookie doesn't exist! (when it should)" when I install the zip?
A: Your zip is fine. Blender's temporary folder for this session was removed while Blender was still open. Close every Blender window, open Blender again and choose Install from Disk once more. Still there after a restart? Send us your Blender version and system and we will help.
```

Noot hoofdchat: de upgrade voor $30 staat nu al in het Licence-blok van de About-tab op Superhive (GEZIEN), dus dit is geen nieuwe belofte.

## 2c. NIEUW, Documentation-tab (alleen twee alinea's van "Getting started" veranderen; de rest blijft)

Was: `Pick click_joints_pro-1.2.19.zip from your Superhive download (do not unzip it).`
Wordt: `Pick click_joints_pro-1.2.27.zip from your Superhive download (do not unzip it).`

Was: `Coming from the free version: turn the free one off first. In Edit > Preferences > Add-ons, search "Click Joints" and untick "Click Joints" (not "Click Joints Pro"). Your joints and settings stay in the .blend file.`
Wordt: `Coming from the free version: just enable Pro. It turns the free Click Joints off for you and removes nothing. Your joints and settings stay in the .blend file.`

Nieuw, bovenaan de tab (de VRM-stappen die uit About gaan):
```
### From VRM to STL

1. Rename your .vrm to .glb and open it with File > Import > glTF 2.0. Set Bone Dir to Temperance. Mixamo or VRChat FBX? Import it with File > Import > FBX.
2. Make it about 30 cm tall: select the armature, press S and scale it until the mesh is about 0.3 m tall (select the mesh, press N and read Dimensions Z in the Item tab).
3. In the Click Joints tab (press N), click Check mesh. If it says the mesh is not watertight, click Make watertight.
4. Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped.
5. Click Export for one STL or 3MF per part, in millimetres.

VRChat avatars: we tested the CATS and Unity humanoid bone names on our own test figure, not yet on an avatar bought from BOOTH.
```

## 2d. Prijsblok Superhive
Personal $19 en Studio $49 ongewijzigd. Lite ($3) gaat weg: ja van Thijs 13 dec (via de hoofdchat). De nieuwe tekst noemt Lite nergens.

## 2e. OUD, Superhive (GEZIEN 13 dec 2026, curl)

<details><summary>Oude About-tab</summary>

```
[video youtube aSZYpGMjmio]
## Your character. On your desk. In your hand.
(dezelfde drie droomalinea's als oud Gumroad)
No Blender experience needed: load your character, click one button, export the parts for your printer. Rig in. Joints out. Also for models made in tools like Meshy or Tripo.
Mixamo or VRChat FBX? Import it, scale it to about 30 cm tall, then click Figure from rig. ...
(daarna, net als oud Gumroad: Will it work on my character? met de Extensions-link ?utm_source=superhive-twijfel en de Pro-demo-mail; Featured in Digital Production; Free, Pro or Studio?; From VRM to STL met Rename .vrm en Bone Dir Temperance; gratis printkit ?utm_source=superhive; From rig to a figure that moves; Split with anything; Built for real 3D printers; Why not by hand; What you get; Good to know; Licence; After you buy; beginner guide ?utm_source=superhive-docs; GitHub issues)
```
</details>

<details><summary>Oude FAQ-tab</summary>

```
Can I use the free Click Joints and Pro at the same time?
No. Disable the free Click Joints first, then enable Pro. Pro does everything the free version does, plus the hinges. Your settings stay in the .blend file.

Will the joints fit on my printer?
The default clearance of 0.2 mm works on most well tuned FDM and resin printers, but every printer is different. Print one small joint first. Too tight: raise the clearance. Too loose: lower it. Then place the joint again.

Blender says "acquire(): cookie doesn't exist! (when it should)" when I install the zip?
Your zip is fine. Blender's temporary folder for this session was removed while Blender was still open, so it cannot install anything until it starts again. Close every Blender window, open Blender again and choose Install from Disk once more. Still there after a restart? Send us your Blender version and system and we will help.
```
</details>

<details><summary>Oude Documentation-tab</summary>

```
### Getting started
Install: in Blender 4.2 or newer, go to Edit > Preferences > Get Extensions, open the drop-down menu at the top right and choose Install from Disk. Pick click_joints_pro-1.2.19.zip from your Superhive download (do not unzip it). Updating from an older Pro? Install the new zip the same way.
Coming from the free version: turn the free one off first. In Edit > Preferences > Add-ons, search "Click Joints" and untick "Click Joints" (not "Click Joints Pro"). Your joints and settings stay in the .blend file.
Open the panel: in the 3D viewport press N and open the Click Joints tab.
Print the Fit test strip first: ... (ongewijzigd)
First click, with a rig: ... (ongewijzigd)
First click, no rig: ... (ongewijzigd)
By hand, on any part: ... (ongewijzigd)
### Figure printing checklist (ongewijzigd)
### Support (ongewijzigd)
```
</details>

---

# 3. itch.io (https://thijs-dortus.itch.io/click-joints-pro)

## 3a. NIEUW, Description (editor van itch; `[tekst](url)` wordt een link)

```
## Your character. On your desk. In your hand.

[Watch the video](https://www.youtube.com/watch?v=aSZYpGMjmio) · [Beginner guide](https://dortus.com/click-joints/docs/?utm_source=itch-docs&utm_medium=winkel#first-figure) · [Try it free](https://thijs-dortus.itch.io/click-joints?utm_source=itch-pro-free) · FAQ below

The avatar you made in VRoid. The one you wear in VRChat every night. The Mixamo hero you have been animating for months, or the model you made in a tool like Meshy or Tripo. Right now they only live on a screen.

Click Joints Pro turns them into a poseable figure you can 3D print. Bend the knees. Raise an arm. Turn the head. Finally something you can hold, for yourself or as a gift.

For anyone with a 3D character with two arms and two legs, and a 3D printer. No Blender experience needed: load your character, click Figure from rig, export the parts. The guide below shows every click.

**Pro: $19 here, one payment.** Want to sell what you make? [Studio ($49) on Gumroad](https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=itchio&utm_medium=referral&utm_content=studio).

Featured in [Digital Production](https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/): "The Pro edition reads the rig, adds hinge stops and settles the clearance question with five small test joints."

### 15 free updates since 19 Nov 2026

Latest: 1.2.27 on 13 Dec 2026. The last three:
- 1.2.27: FBX characters that came into Blender about 17 m tall now convert to the right size (175 mm, not 17 mm).
- 1.2.26: a character that was in the scene twice no longer loses its skirt.
- 1.2.25: skirts and other thin clothing stay in your printed parts.

Buy once, and every Pro 1.x update is yours: the new zip shows up on your itch.io download page.

### Free, Pro or Studio?

Free ($0, [here on itch.io](https://thijs-dortus.itch.io/click-joints?utm_source=itch-pro-vergelijk)): ball and pin joints, one at a time. Bend range in degrees, fit colour, Auto size, clearance in mm, Make watertight, Load sample character, export to STL or 3MF.

Pro Personal ($19): everything in Free, plus
- Figure from rig: the whole figure in one click, end stops from your rig
- hinges with an end stop at 90, 115 or 135 degrees, so a knee does not bend backwards
- six body-part buttons for models without a rig (ankle included)
- Fit test strip: five test joints from 0.10 to 0.30 mm
- Make figurine: your character as one statue with a magnet base
- thin clothing such as skirts kept in your parts
For one person and your own projects.

Studio ($49, on Gumroad): the same download as Pro, plus a commercial licence: sell the figures, prints and articulated STLs you make, also on commission. Up to 5 people.

Free: about 50 clicks for a full figure. Pro: one button (all 9 joints on the VRoid sample avatar).

### Questions before you buy

**Is it a subscription?**
No. You pay once, and every Pro 1.x update is included.

**Do I lose anything when I upgrade from the free version?**
No. Pro has everything Free has. Enable Pro and it turns the free Click Joints off for you, removing nothing. Your joints and settings stay in the .blend file.

**Does it work with my character?**
It works on characters with two arms and two legs, best from about 25 cm (10 in) tall: slim anime arms need that size for a hinge. Figure from rig needs a rig (an armature). It reads VRoid, Mixamo, Rigify, Auto-Rig Pro, Unreal, Character Creator, Biped and Daz bone names, and CATS and Unity humanoid names for VRChat (tested on our own test figure, not yet on an avatar bought from BOOTH). No rig? Use the six body-part buttons with the 3D cursor.
Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why.

**Can I see it on my own character first?**
Yes, two ways. Install the free Click Joints, scale your figure to about 30 cm and place one ball joint at a shoulder: green means a good fit. Or email your rigged model to thijs@dortus.com with the subject "Pro demo". We run Pro on it and send you pictures, with an honest note on what it placed and what it skipped. Free.

**What if it does not work for me?**
Email thijs@dortus.com or leave a comment here. Often it is the size or the import, and we help you get it working.

**I want to sell the figures. Which one?**
Studio, on Gumroad. Already bought Pro? Email thijs@dortus.com with your order number and we send a code to upgrade to Studio for the difference ($30).

**Want to see the result first?**
[Free print kit of a VRoid sample figure](https://duinhouwer8.gumroad.com/l/free-vroid-figure?utm_source=itchio&utm_medium=free-kit&utm_campaign=free-kit-link) (CC0, 10 parts, 9 joints).

### Guide: from VRM to STL

1. Rename your .vrm to .glb and open it with File > Import > glTF 2.0. Set Bone Dir to Temperance.
   Mixamo or VRChat FBX? Import it with File > Import > FBX.
2. Make it about 30 cm tall: select the armature, press S and scale it until the mesh is about 0.3 m tall (select the mesh, press N and read Dimensions Z in the Item tab).
3. In the Click Joints tab (press N), click Check mesh. If it says the mesh is not watertight, click Make watertight.
4. Click Figure from rig and check the list: each joint with its range, and a reason for any joint it skipped.
5. Click Export for one STL or 3MF per part, in millimetres.

Every setting explained: [Click Joints docs](https://dortus.com/click-joints/docs/?utm_source=itch-docs-gids&utm_medium=winkel#first-figure).

### Built for real 3D printers
(blok gelijk aan Gumroad 1a)

### What you get
(blok gelijk aan Gumroad 1a)

### Why not a ball joint by hand?
(blok gelijk aan Gumroad 1a)

### Good to know
(blok gelijk aan Gumroad 1a)

### Licence
(het huidige itch-blok ongewijzigd, met "Pro Personal ($19 here on itch.io)")

### After you buy

Download the zip and do not unpack it. In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip. Then press N in the 3D viewport and open the Click Joints tab.

Blender says "acquire(): cookie doesn't exist! (when it should)" when you install the zip? Your zip is fine. Close every Blender window, open Blender again and choose Install from Disk once more. Still there after a restart? Send us your Blender version and system and we will help.

[Report a problem on GitHub](https://github.com/thijsduinhouwer2002-coder/click-joints/issues) (your Blender version, what you clicked and the message the panel showed). Email: thijs@dortus.com

### Changelog
(de drie alinea's 1.2.27, 1.2.26, 1.2.25 uit Gumroad 1a)

Version 1.2.27. GPL-3.0-or-later. Made by Dortus.

Made a figure with it? A rating or a comment on this page helps others find it, and tells us what to fix first.
```

Voor de hoofdchat: "(blok gelijk aan Gumroad 1a)" betekent: plak dat blok letterlijk uit 1a. Het itch-changelog stond nog op 1.2.21 en 1.2.19 (GEZIEN); dat wordt 1.2.27 tot 1.2.25.

## 3b. OUD, itch.io (GEZIEN 13 dec 2026, curl)

<details><summary>Oude itch-tekst</summary>

```
## Your character. On your desk. In your hand.
(drie droomalinea's, gelijk aan oud Gumroad)
No Blender experience needed ... Rig in. Joints out. Also for models made in tools like Meshy or Tripo.
Mixamo or VRChat FBX? ...
### Will it work on my character?
- Try it free first: ... Free version: https://thijs-dortus.itch.io/click-joints?utm_source=itch-twijfel
- Pro adds the rig part ...
- Still unsure? Email your rigged model to thijs@dortus.com with the subject "Pro demo". ...
Featured in Digital Production: ... Read the article: https://digitalproduction.com/2026/12/10/click-joints-blender-3d-printed-figures/
### Free, Pro or Studio?
... Free ($0, here on itch.io): ... https://thijs-dortus.itch.io/click-joints
... Studio ($49): ... Get Studio on Gumroad: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=itchio&utm_medium=referral&utm_content=studio
### From VRM to STL: a little Blender, not much
(vijf stappen met Rename .vrm en Bone Dir Temperance)
Want to see the result first? Free print kit ...: https://duinhouwer8.gumroad.com/l/free-vroid-figure?utm_source=itchio&utm_medium=free-kit&utm_campaign=free-kit-link
### From rig to a figure that moves.
### Split with anything. Make it move.
### Built for real 3D printers
### Why not a ball joint by hand?
### What you get
### Good to know
### Licence
### After you buy
Report a problem: https://github.com/thijsduinhouwer2002-coder/click-joints/issues ... Email: thijs@dortus.com
### Changelog
1.2.21 (10 Dec 2026): ...
1.2.19 (9 Dec 2026): ...
New to Blender? ... https://dortus.com/click-joints/docs/?utm_source=itch-docs&utm_medium=winkel#first-figure
Version 1.2.27. GPL-3.0-or-later. Made by Dortus.
Made a figure with it? A rating or a comment on this page helps others find it, and tells us what to fix first.
```
</details>

---

# 4. BOOTH (https://dortus.booth.pm/items/9296907)

BOOTH heeft platte tekst: een link kan geen eigen linktekst krijgen. Daarom staat elke link op een eigen regel achter een kort label, zonder utm (korte, leesbare URL). Het verkeer van BOOTH is in de statistieken van Gumroad en dortus.com toch te zien als verwijzer booth.pm (GOK dat dat genoeg is; wil de hoofdchat utm houden, dan alleen achter de gids-link `?utm_source=booth-pro`).

## 4a. NIEUW, 商品説明 (volledige plaktekst, Japans met één Engelse regel zoals nu)

Geteld: 4030 tekens (4114 met Windows-regeleinden); BOOTH-maximum 6000 (huidige tekst 5974, GEZIEN). Alles hieronder vervangt de hele huidige beschrijving; er blijft niets van de oude staan. Het oude blok テストした結果 (met de verouderde zin over losse rokpanelen) en ■ できること zijn geschrapt; Thin clothing staat nu bij 1.2.25.

Studio is op BOOTH niet te koop (één variatie ¥3,000, GEZIEN in de json), daarom staat Studio overal als "$49, Gumroadで購入". De Studio-link is de korte Gumroad-URL zonder `?option=`; Personal staat dan voorgekozen en de koper kiest Studio zelf.

```
あなたのキャラクターが、机の上に立つ。

▶ 動画：https://www.youtube.com/watch?v=aSZYpGMjmio
▶ 日本語ガイド：https://dortus.com/ja/avatar/
▶ 無料版：https://dortus.booth.pm/items/9296940
▶ よくある質問：このページの下

VRoidで作ったアバター。VRChatでいつも一緒のアバター。何か月も動かしてきたMixamoのキャラクター。MeshyやTripoなどのツールで作ったモデル。今はまだ、画面の中にしかいません。

Click Joints Pro は、そのキャラクターを3Dプリント用の可動フィギュアにするBlenderアドオンです。ひざを曲げて、腕を上げて、首をかしげる。やっと、手で持てる。自分のために、プレゼントにも。

腕2本・脚2本の3Dキャラクターと、3Dプリンターがあれば使えます。Blenderの経験は不要。キャラクターを読み込んで、Figure from rig を押して、パーツを書き出すだけ。手順はこのページの下にあります。

Pro：¥3,000（買い切り・個人利用）。作ったものを販売するなら Studio（$49・商用利用、Gumroadで購入）。

English: your VRoid or VRChat avatar, standing on your desk. A Blender addon that turns it into a poseable 3D print figure with ball joints and hinges; no Blender experience needed. Pro ¥3,000, one payment.

■ 2026年11月19日から、無料アップデート15回
最新：Version 1.2.27（2026年12月13日）。最近の3つ：
・1.2.27：約17 mの大きさで読み込まれるFBXキャラクターも、正しい大きさ（17 mmではなく175 mm）に変換されます。
・1.2.26：シーンに同じアバターが2体あっても、スカートが消えなくなりました。
・1.2.25：スカートなどの薄い服に少し厚みが付き、パーツに残ります（「Thin clothing」で外すこともできます）。
一度買えば、Pro 1.x のアップデートはすべて無料です。

■ 無料版・Pro・Studio のちがい
・無料版（¥0）：ボールジョイントとピンジョイントを1か所ずつ（全身でクリック約50回）。曲がる角度の表示、フィット判定の色、Auto size、mm単位のクリアランス、Make watertight、Load sample character、STL・3MF書き出し。
・Pro（¥3,000・個人利用）：無料版のすべてに加えて、Figure from rig（ボタンひとつでフィギュア全体、VRoidサンプルでは9か所すべて）、90°・115°・135°で止まるヒンジ、リグなしでも使える部位別ボタン6つ（足首を含む）、Fit test strip、Make figurine、薄い服をパーツに残す機能。1人で、自分の制作に。
・Studio（$49・商用利用）：Pro と同じzipに商用ライセンス。作ったフィギュア・プリント・可動STLを販売できます（コミッションも可）。最大5人。Studio は Gumroad で購入できます：https://duinhouwer8.gumroad.com/l/click-joints-pro

■ よくある質問
Q. サブスクリプションですか？
A. いいえ。買い切りです。Pro 1.x のアップデートはすべて含まれます。

Q. 無料版からProにすると、何か失いますか？
A. いいえ。Proには無料版の機能がすべて入っています。Proを有効にすると無料版は自動でオフになり、何も削除されません。関節と設定は .blend ファイルに残ります。

Q. 自分のキャラクターで使えますか？
A. 腕2本・脚2本のキャラクターで、高さ約25 cm以上がおすすめです。Figure from rig にはリグ（アーマチュア）が必要です。VRoid、Mixamo、Rigify、Auto-Rig Pro、Unreal、Character Creator、Biped、Daz と、VRChat の CATS・Unity Humanoid のボーン名を読み取ります（BOOTHで購入したアバターでは、まだテストしていません）。リグがなければ部位別ボタンを使います。結果はモデルごとに違います：VRoidのサンプルアバターでは9か所すべて、Mixamo リグのテスト用フィギュアでは7か所、ある購入者の方の Mixamo モデルでは両ひじだけでした。入らない関節は、理由付きでスキップされます。

Q. 買う前に、自分のキャラクターで試せますか？
A. はい。無料版で肩にボールジョイントを1つ置いてみてください（緑は Good fit）。または、リグ付きのモデルを件名「Pro demo」で thijs@dortus.com へお送りください。Pro の結果の画像と、正直なメモを無料でお送りします（返信は英語）。モデルはこのデモにだけ使います。

Q. うまくいかなかったら？
A. thijs@dortus.com（英語）にご連絡ください。多くの場合、原因は大きさか読み込み方で、使えるようになるまでお手伝いします。

Q. 作ったフィギュアを販売したいです。
A. Studio（Gumroad）をお選びください。Pro をお持ちの方は、注文番号を添えてご連絡いただければ、差額（30ドル）でアップグレードできるコードをお送りします。

■ 手順（VRMからSTLまで）
1. .vrm の拡張子を .glb に変え、File > Import > glTF 2.0 で開きます（Bone Dir は「Temperance」）。FBX は File > Import > FBX。
（VRM 1.0 で書き出したファイルは、まだ個別に確認していません。）
2. S キーで拡大・縮小し、高さを約30 cmにします（N キー、Item タブの Dimensions Z）。
3. N キーで「Click Joints」タブを開き、「Check mesh」。not watertight なら「Make watertight」。
4. 「Figure from rig」を押し、一覧で各関節の可動域とスキップの理由を確認します。
5. 「Export」で、パーツごとに STL または 3MF（mm単位）を書き出します。

■ 実際の3Dプリンター向けの設計
・クリアランスはmm単位。初期値は0.20 mmで、ボール・ピン・ヒンジすべてに使われます。
・Fit test strip：クリアランス0.10〜0.30 mmの小さな関節が5つ、それぞれ番号付き。プリントして、ガタつかずに回る番号をクリアランスに設定します。
・ストッパー：ヒンジは90°・115°・135°、またはリグの制限角度で止まります。逆方向へのストッパーもあるので、ひざが逆に曲がりません。
・壁の厚さチェック：関節まわりの一番薄い壁が1.5 mm以上なら Good fit。0.8 mm未満なら関節は切り出さず、理由をパネルに表示します。
・STL または 3MF（mm単位）で書き出し。3MF は Bambu Studio、PrusaSlicer、Cura で開けます。
・Make figurine：丸い台座と 6 x 3 mm の磁石用の穴が付いた一体のフィギュア。

■ ライセンス
コードは GPL-3.0-or-later です。GPL の権利は、このページの内容で制限されません。
・Pro（個人利用）：作ったSTL・プリント・フィギュアは販売しないでください。
・Studio（商用利用、Gumroad）：作ったフィギュア・プリント・可動STLを販売できます（コミッションも可）。
・キャラクター自体をプリント・販売する権利は別に必要です。購入したアバターは利用規約を確認してください。
・「Click Joints」と「Dortus」の名前は当社のものです。当社の名前でアドオンのコピーを販売しないでください。

■ 動作環境
・Blender 4.2以降（4.2 LTS、5.2 LTS、5.3でテスト済み、おすすめは4.5以降）。Windows・macOS・Linux。
・脚がくっついているフィギュア（ズボンなど）では、股関節は理由付きでスキップされます。
・アカウント、ライセンスキーは不要。アドオンの画面表示は英語です。

■ インストール
zipを解凍せずに、Blenderで Edit > Preferences > Get Extensions > 右上の矢印 > Install from Disk を選びます。3DビューポートでNキーを押し、「Click Joints」タブを開きます。

■ サポート
不具合の報告：https://github.com/thijsduinhouwer2002-coder/click-joints/issues
メール：thijs@dortus.com（英語で対応します）

Version 1.2.27。GPL-3.0-or-later。Made by Dortus.
気に入っていただけたら、BOOTHで♡（スキ）を押していただけると励みになります。
```

## 4b. OUD, BOOTH (GEZIEN 13 dec 2026, curl https://booth.pm/ja/items/9296907.json, veld description)

<details><summary>Oude BOOTH-tekst (volledig)</summary>

```
あなたのキャラクターが、机の上に立つ。

VRoidで作ったアバター。VRChatでいつも一緒のアバター。何か月も動かしてきたMixamoのキャラクター。今はまだ、画面の中にしかいません。

Click Joints Pro は、そのキャラクターを3Dプリント用の可動フィギュア（球体関節）にするBlenderアドオン（Blender addon）です。手に取って、ひざを曲げて、腕を上げて、首をかしげる。いちばんその子らしいポーズで、机に飾れます。やっと、手で持てる。

Blenderの経験は不要。キャラクターを読み込んで、ボタンを押して、パーツを書き出すだけ。Rig in. Joints out.（リグを読み込めば、関節はおまかせ。）VRoid（.vrm）や、MeshyやTripoなどのツールで作ったモデルにも対応しています。

MixamoやVRChatのFBXは、読み込んだら高さ約30cmにスケールしてから Figure from rig をクリックしてください。Mixamo、CATS、Unity Humanoid のボーン名を読み取ります。

English: your VRoid or VRChat avatar, standing on your desk in any pose. A Blender addon that turns it into a poseable 3D print figure with ball joints and hinges; no Blender experience needed.

■ 無料版・Pro・Studio のちがい
無料版は関節を1か所ずつ（全身でクリック約50回）、Proはボタンひとつで9か所すべて（VRoidサンプル）。
・無料版（¥0）：ボールジョイントとピンジョイントを1か所ずつ配置。曲がる角度の表示、フィット判定の色、Auto size、mm単位のクリアランス、Make watertight、STL・3MF書き出し。https://dortus.booth.pm/items/9296940
・Pro（¥3,000・個人利用）：無料版のすべてに加えて、Figure from rig（ボタンひとつでフィギュア全体、ストッパーの角度はリグから）、90°・115°・135°で止まるヒンジ、リグなしでも使える部位別ボタン6つ、足首、Fit test strip、Make figurine（台座と磁石穴付きの一体フィギュア）、VRoidアバター対応。1人で、自分の制作に。
・Studio（¥7,800・商用利用）：Pro と同じzipに、商用ライセンスが付きます。作ったフィギュア・プリント・可動STLを販売できます（依頼制作・コミッションも可）。最大5人まで。
※ BOOTHで Studio を選べない場合は、こちらから：https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=booth&utm_content=studio

■ VRoid・VRChatアバターを可動フィギュアに
VRoid Studioで作ったアバター（VRChatで使っているものも）は、すでにリグを持っています。Click Joints Pro はそのリグを読み取り、ひじ・ひざ・股関節はストッパー付きのヒンジ、肩と首はボールジョイントにして、3Dプリントできる可動フィギュアにします。

VRM 0.x と 1.0 について：Click Joints に VRM 専用の読み込み機能はありません。VRM ファイルの中身は glTF（.glb）なので、拡張子を .glb に変えて Blender 標準の glTF インポーターで開きます。テストに使ったのは VRoid のサンプルアバターです。VRM 1.0 で書き出したファイルは、まだ個別に確認していません。

手順（Blender を少しだけ使います）
1. VRM の拡張子を .vrm から .glb に変え、File > Import > glTF 2.0 で開きます。Bone Dir は「Temperance」にしてください。ボーンが正しい向きになります。
2. アーマチュアを選んで S キーで拡大・縮小し、メッシュの高さを約30 cmにします（メッシュを選んで N キーを押し、Item タブの Dimensions Z で確認できます）。アニメ調の細い腕にヒンジを入れるには、ある程度の大きさが必要です。
3. Nキーで「Click Joints」タブを開き、「Check mesh」を押します。メッシュが閉じていない（not watertight）と表示されたら、「Make watertight」を押します。
4. 「Figure from rig」を押し、一覧を確認します。各関節の可動域と、スキップした関節の理由が表示されます。
5. 「Export」で、パーツごとに STL または 3MF（mm単位）を書き出します。

テストした結果（正直に）
Version 1.2.15 で、VRoidのサンプルアバター1体を高さ300 mmにしてテストし、9つの関節がすべて入りました。Version 1.2.16 からは、VRoidアバターの脚は必ず1本ずつ別のパーツになります。股関節は、脚を前に振るヒンジです（立つ・歩くポーズ向け）。脚を後ろや横には動かせません。裾が開いたワンピースは、Version 1.2.18 からなめらかに閉じた形で残ります。ばらばらの薄いスカートのパーツは、プリントするフィギュアから外されます。VRChatアバター：CATS と Unity Humanoid のボーン名は、手元のテスト用フィギュア（MakeHuman）で確認しました。BOOTHで購入したアバターでは、まだテストしていません。アバターごとに結果は違うので、Pro が表示する一覧を確認してください。

■ 自分のキャラクターで使える？
1. まず無料版で試せます：... 無料版：https://dortus.booth.pm/items/9296940
2. Pro はリグから作ります：アーマチュアを読み取り、関節とヒンジを自動で配置します。
3. それでも迷ったら、キャラクターを送ってください：... 件名「Pro demo」で thijs@dortus.com へ ...

■ 実際の3Dプリンター向けの設計
（6項目）
■ できること
（7項目）
■ ライセンス（プリントと販売について）
（無料版・Pro・Studio・名前・キャラクターの権利・Pro から Studio へ）
■ 動作環境
（Blender 4.2以降、OS、250 mm、脚がくっついているフィギュア、Pro には無料版のすべて、画面は英語）
■ インストール
VRoidアバターを可動フィギュアにする手順（日本語ページ）
https://dortus.com/ja/avatar/?utm_source=booth-pro&utm_medium=winkel
■ サポート
Version 1.2.27。GPL-3.0-or-later。Made by Dortus.
気に入っていただけたら、BOOTHで♡（スキ）を押していただけると励みになります。作ったフィギュアの感想もお待ちしています。
```
</details>

Het oude blok テストした結果 zei nog dat losse dunne rokpanelen eruit gaan; sinds 1.2.25 klopt dat niet meer. In 4a is het blok geschrapt en staat Thin clothing bij 1.2.25.

---

# Open voor Thijs (via de hoofdchat, één vraag)
14 dagen geld terug staat nu alleen op Gumroad (besluit 7 dec, "Gumroad, per product"). Kit Ops en Cleave noemen een garantie op elke winkel. Wil Thijs dezelfde 14 dagen ook op Superhive, itch en BOOTH beloven? Bij ja wordt het antwoord op "What if it does not work for me?" daar: "Email us within 14 days and you get your money back." Tot die tijd staat er alleen "we help you get it working".
