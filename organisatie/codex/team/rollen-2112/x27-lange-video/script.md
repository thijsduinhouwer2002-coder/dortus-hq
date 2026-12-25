# X27 · Script: VRM naar STL · vr 25 dec 2026 · gekeurd door X35, zinnen gelijk aan `maak_film.py` met `maak_film-x35.patch`

Lengte rond 6:00 (GOK: 819 gesproken woorden, tempo 2.48 per seconde gemeten aan de Click Together-film, plus rust per scène). De echte tijden komen uit de stem; `montage.py` schuift de beelden mee.
Liggend 1920x1080, 30 beelden per seconde. Codes A, R, P en B staan in `opnamelijst.md`. Stem: rustig, zoals je een vriend helpt. `>` staat alleen in beeld, nooit in de beschrijving.

## 1. Your avatar on your desk · 0:00 tot 0:13 · `haak`
**Beeld:** R1 bureau: het figuur in kleur op een bureau, langzame inzoom (0 tot 4 s). Bij "skip one step" (rond 4 s) harde wissel naar R3 links: de jurk in flarden, van schuin onder.

**Schermtekst:** `3D render, color painted on` klein, hele tijd · bij R3: **Skip one step...**

**Stem:** Your VRoid avatar, as a real figure on your desk. But skip one step, and the dress falls to pieces. Here's how to keep it whole, for free, in Blender.

## 2. Why a quick conversion fails · 0:13 tot 0:35 · `waarom`
**Beeld:** A1: avatar in Blender, camera zakt en kijkt onder de jurk (dun vel). Daarna haarpunten dichtbij. Dan schuiven lijf, gezicht en haar even uit elkaar.

**Schermtekst:** **No thickness** · **Hair under 1 mm** (bij 30 cm) · **Separate pieces**

**Stem:** So why does that happen? An avatar is made for a screen. The dress is a single sheet, with no thickness at all. At thirty centimeters tall, most of the hair is thinner than a millimeter. And the face, the body and the hair are separate pieces. A screen doesn't mind. A printer does.

## 3. Open your VRM in Blender · 0:35 tot 1:02 · `import`
**Beeld:** P1 kaart: VRoid Studio, Export, VRM. P2 kaart: `avatar.vrm` wordt `avatar.glb`. Dan A2: kubus weg, File, Import, glTF 2.0, bestand kiezen, rechts Bone Dir op Temperance, Import, avatar staat er.

**Schermtekst:** **1 Export as VRM** · **Copy the file: .vrm → .glb** · **File > Import > glTF 2.0** · klein: *Bone Dir: Temperance makes the bones easier to click*

**Stem:** First, export your character from VRoid Studio as a VRM file. A VRM is really a glTF file with another name. So make a copy, and change dot VRM to dot GLB. In Blender, delete the cube. Then go to File, Import, glTF, and pick your file.

## 4. Pick a pose · 1:02 tot 1:28 · `pose`
**Beeld:** A3: rig aanklikken, Object Mode wordt Pose Mode, linker bovenarm aanklikken, R, arm omlaag, klik. Andere arm hetzelfde (2x versneld), dan een elleboog. Hoofd recht laten: anders klopt de hoogte 1.737 niet meer.

**Schermtekst:** **2 Pose Mode** · toets **R** groot · klein: *Expression: face mesh > Data > Shape Keys*

**Stem:** Your avatar comes in with its arms straight out. That looks stiff, and it's hard to print. So click the armature, and switch to Pose Mode. Turn the view, so you look at it straight from the front. Click an upper arm bone, press R, bring the arm down, and click. Do the other side too. Then bend an elbow, if you like. Whatever you pick here is how your figure will stand.

## 5. Lock the pose and close the seams · 1:28 tot 1:52 · `vast`
**Beeld:** A4: Object Mode, lijf, gezicht en haar kiezen in de Outliner (Ctrl-klik), Object > Convert > Mesh, rig verbergen met H. Tab, A, M, By Distance, Tab; de melding met het aantal punten vergroot tonen.

**Schermtekst:** **3 Object > Convert > Mesh** · **Tab, A, M > By Distance** · *Do this before you scale*

**Stem:** Now lock that pose in. Go back to Object Mode. In the list at the top right, hold Control, and click the body, the face and the hair. Choose Object, Convert, Mesh. Then click the armature, and press H to hide it. Select the three meshes again, and keep the mouse over the 3D view. Press Tab, then A, then M, and pick By Distance. That closes the tiny seams between the textures. Press Tab to go back.

## 6. Set the size in millimeters · 1:52 tot 2:37 · `maat`
**Beeld:** A5: Scene-tab, Units: Unit Scale 0.001, Length Millimeters. Shift+D, Esc, Ctrl+J, N, Dimensions Z = 1.737 vergroot, kopie weg. Drie meshes, S, 173, Enter, View > Frame Selected, Ctrl+A > Scale.

**Schermtekst:** **4 Unit Scale 0.001 · Millimeters** · som groot in beeld: **300 ÷ 1.737 ≈ 173** · **S 173 Enter** · **Ctrl+A > Scale** · klein: *Use your own avatar's height, and a size that fits your printer*

**Stem:** Next, the size. Printers think in millimeters. In the Scene tab, set Unit Scale to 0.001, and Length to Millimeters. To measure the whole avatar, select all three, then press Shift D, Escape, and Control J. That gives you a joined copy. Press N, and read the Z dimension. Then delete the copy. This one is 1.737. I want three hundred millimeters. Three hundred divided by 1.737 is about one hundred seventy-three. So select the meshes, press S, type 173, and press Enter. Is the figure out of view? Choose View, Frame Selected. Then press Control A, and pick Scale. Without that, the next step goes wrong.

## 7. Give the clothes and hair thickness · 2:37 tot 3:21 · `dikte`
**Beeld:** A6: lijf kiezen, Tab, A, P > By Material, Tab; de Outliner toont nieuwe delen. Jurk aanklikken, Modifiers, Add Modifier > Generate > Solidify, Mode Simple (staat al zo), Thickness 1.5 mm; van onderen zie je een rand komen. Haar: zelfde. Deel met achterhaar aanklikken: zelfde.

**Schermtekst:** **5 The step that saves the dress** · **Dress with sleeves: Simple, 1.5 mm** · **Hair: Simple, 1.5 mm** · klein: *About 1 mm for a 150 mm figure*

**Stem:** Now the step that saves the dress. In this model, the clothes are part of the body. Select the body, press Tab, A, and P, and choose By Material. Press Tab again. Now the dress is its own object. Click it, open the tab with the wrench, and add a Solidify modifier. This dress is one piece with its sleeves, so keep the mode on Simple, and set the thickness to one and a half millimeters. Do the same for the hair: Solidify, Simple, one and a half millimeters. The other mode, Complex, gave the hair long spikes on five of the six VRoid models we tried. And check for back hair. Here it was hiding in the body, and it needs the same thickness.

## 8. Turn it into one solid piece · 3:21 tot 3:44 · `dicht`
**Beeld:** kaart "Save your file first". A7: alle meshes kiezen, Object > Convert > Mesh, Ctrl+J. Data-tab, Remesh, Voxel, 0.5 mm, klik Voxel Remesh, rekentijd weggeknipt, dicht figuur.

**Schermtekst:** **6 Ctrl+S · Convert > Mesh · Ctrl+J** · **Voxel Size 0.5 mm** · label *Waiting time cut*

**Stem:** Now make it one solid piece. Save your file first, so you can come back to this point. Then select all the meshes, and choose Object, Convert, Mesh once more. Press Control J to join them. In the Data tab, open Remesh. Choose Voxel, set the voxel size to half a millimeter, and click Voxel Remesh.

## 9. The difference, seen from below · 3:44 tot 4:08 · `verschil`
**Beeld:** R3: twee renders naast elkaar van schuin onder, links zonder dikte, rechts met. Links eerst alleen, rechts schuift erin. Daarna A8: Tab, Alt+A, muis op figuur, L, Ctrl+I, X > Vertices.

**Schermtekst:** Links **No thickness: 2,204 pieces** · rechts **1.5 mm: one figure + 30 crumbs** (X31; de run vult zijn eigen getallen in) · `3D render` · **Alt+A, L, Ctrl+I, X > Vertices**

**Stem:** Here is the difference, seen from below. Without thickness, the model broke into more than two thousand pieces. With thickness, the dress is whole, and still open underneath. Only some tiny crumbs are left. To remove them, press Tab, then Alt A. Point at the figure, and press L. Then Control I, X, and Vertices.

## 10. Check it and export the STL · 4:08 tot 4:41 · `export`
**Beeld:** A9: toets 2, Alt+A, Select > Select All by Trait > Non Manifold, niets licht op. Tab, File > Export > STL, Selection Only aan, Scene Unit uit, opslaan.

**Schermtekst:** **7 Nothing lights up = closed** · **File > Export > STL** · **Selection Only: on · Scene Unit: off** · klein: *About 300 mm tall, 62 MB*

**Stem:** One last check, still in Edit Mode. Press 2, then Alt A. Choose Select, Select All by Trait, Non Manifold. If nothing lights up, your model is closed. Press Tab, and go to File, Export, STL. Turn on Selection Only, and leave Scene Unit off. Then open it in your slicer, and look through the layers. Is a hair tip or the edge of the dress missing? Open the file you saved, and make that part a bit thicker.

## 11. Good to know before you print · 4:41 tot 5:02 · `eerlijk`
**Beeld:** R1 en R2 om en om: het figuur in één kleur, daarna geverfd. Dan dichtbij het gladde gezicht.

**Schermtekst:** `3D render` · **An STL has no color** · **Not your avatar? Check the license**

**Stem:** Good to know: an STL has no color. The face comes out plain, with rough eyelashes, so you paint the eyes, or use a decal. The figures in this video are 3D renders from Blender, not photos of a print. And if you didn't make the avatar yourself, check its license first.

## 12. Want to pose it afterwards? · 5:02 tot 5:21 · `product`
**Beeld:** Bestaande lus `renders/lus-vroid-d`: hetzelfde figuur gaat open in delen en weer dicht. Daarna B1: de gratis check op dortus.com met groene en witte punten.

**Schermtekst:** **Our add-on: Click Joints Pro (paid)** · **From 9 of 9 joints down to 0** · **Free check, an estimate: dortus.com/click-joints/joint-check**

**Stem:** This gives you a statue. If you want to move the arms and legs, you need joints. We make a paid add-on for that, Click Joints Pro. On our test avatars it placed anywhere from nine joints to none. So check yours first. That's free.

## 13. Slot · 5:21 tot 5:35 · `slot`
**Beeld:** R1 bureau, rustig, 7 s zonder tekst onderin (eindscherm: volgende film en abonneren).

**Schermtekst:** **Which avatar would you put on your desk?**

**Stem:** The link below the video has all the steps in text. So, which avatar would you put on your desk?

## Bron per bewering
| Zin | Bron |
|---|---|
| Jurk is een vel; haar bij 30 cm dunner dan 1 mm | X23, `../x17-ja-gidsen/naspelen-x23.md`: 72% van het haar dunner dan 0,8 mm, midden 0,45 mm (GEZIEN) |
| 1.737 hoog, 173, 0,0001 m, 0.5 mm, 62 MB | X23, AvatarSample_G in Blender 5.3.0 (GEZIEN). Met 173 in plaats van 172,7 wordt het 300,5 mm |
| Meer dan 2.000 stukken zonder dikte, 24 met dikte (1 figuur, 23 kruimels), 0 open randen | X23, zelfde model, armen 60 graden omlaag (GEZIEN). **Andere pose, andere telling:** neem het getal uit de eigen opname over in scène 9, en pas de stem aan als het onder 2.000 komt |
| Complex gaf pieken in het haar bij 5 van 6 modellen, Simple bij geen | X23 (GEZIEN) |
| Jurk ook op Simple: Complex gaf 2 pieken bij de oksels (6,3 mm van de avatar), Simple geen (hooguit 1,5 mm); beide 0 open randen | X30 en X31, AvatarSample_G in Blender 5.3.0 (GEZIEN 25 dec) |
| Click Joints Pro: van 9 van 9 tot 0 | onze gids en `/click-joints/joint-check/` (GEZIEN 25 dec) |
| 1 mm bij 150 mm | onze live gids; geen meting bij deze film (niet als bewezen brengen) |

**Mag niet:** zeggen of laten lijken dat wij dit printten, `muziek_hol.ogg`, een korting of prijs in beeld, macOS of 3MF noemen.
**Haak:** binnen 10 seconden staan het figuur op het bureau en de kapotte jurk in beeld. Geen logo, geen begroeting.
