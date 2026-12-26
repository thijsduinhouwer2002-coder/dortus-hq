# X78 · Blender Extensions: Click Together, per veld klaar om te plakken · vr 25 dec 2026
**Stand:** concept. Niet ingediend, tekst en beelden nog niet apart gekeurd. Eerst `controle.md` (stappen onderaan) en `vraag-thijs.md`. Vervangt `INSTUREN.md` en `description.md` op tak `pt/oo8zqi`: daar staan de oude figuren met onbekende licentie en een zin over hoe de code gemaakt is.

## Stap 1. https://extensions.blender.org/submit/
Inloggen met tweestapscode: Thijs. File: `click_together-0.1.6.zip` (niet 0.1.4 van dortus.com, die noemt een betaalde versie en breekt regel 6.1 en 6.3). Vinkje bij de voorwaarden: alleen Thijs, of na zijn uitdrukkelijke ja. Dan **Upload Extension**.

## Stap 2. Dit vult de zip zelf in, alleen nakijken
| Veld | Moet er staan |
|---|---|
| Name | `Click Together` |
| Tagline | `Pose two characters so that their hands really meet` (51 van 64 tekens, geen punt) |
| Version / Blender | `0.1.6` / 4.2.0 en nieuwer |
| Tags | Animation, Rigging (allebei op de toegestane lijst) |
| License | GPL-3.0-or-later |
| Permissions | geen |
| Website | `https://dortus.com/touch/help/` (geen betaalde versie op die pagina, GEZIEN 25 dec) |
| Support | `https://github.com/thijsduinhouwer2002-coder/dortus/issues` (openbaar, meldingen aan, GEZIEN 25 dec) |

## Stap 3. Zelf invullen
**Team:** leeg. **Description:**
```
A high five that lands. A handshake that closes. Two friends, hand in hand.

Click Together poses two rigged characters together. It moves both of them until the hands meet, so you don't have to close the gap one finger bone at a time. Pick two characters, pick a pose, press one button.

**Four poses**

- High five
- Handshake
- Holding hands
- Caught punch: one punches, the other catches the fist

There is no hug and no arm around the shoulder. We tried both, and too often the bodies still went through each other, so we left them out.

**How to use it**

1. Put two characters in one scene, roughly the same size.
2. In the 3D view, press N and open the Click Together tab.
3. Select both characters and press Use Selected. In a caught punch the first one throws the punch; Swap turns that around.
4. Pick a pose and press Make Them Touch. It takes 10 seconds to about a minute, depending on your computer. Esc stops it.
5. Not happy? Change the Variation number and press the button again. Ctrl+Z takes you back.

When the two bodies still overlap somewhere, the panel tells you.

**Will it work on your characters?**

- Yes: plain skeletons. We tested VRoid, Mixamo and Unreal-style characters, among others.
- VRoid tip: Blender does not open a .vrm file by itself. Copy the file, change .vrm to .glb and import it with File > Import > glTF 2.0.
- Often messy: long loose hair, wide sleeves, thick clothes and very big heads.
- Not yet: control rigs, such as a generated Rigify rig or a rig with IK, and pairs where one is more than twice as tall as the other.

**Good to know**

- It makes still poses, not animations. It replaces the pose your characters have now, so save your file first. Faces and hair stay as they are.
- If a character is animated, the pose is stored as keyframes on the current frame. An animation that only stands still, as in many Mixamo files, gets the new pose on all its keys. Turn off Keyframe if Animated if you don't want that.
- It needs no internet connection and no extra downloads.

The pictures are 3D renders with our own light and background. In the first one we added the smiles and turned the heads and eyes a little. The characters are not included.

[Help and common messages](https://dortus.com/touch/help/?utm_source=extensions-touch&utm_medium=description)
```
**Release notes:**
```
First release. Four poses for two characters: high five, handshake, holding hands and caught punch.
```
| Beeld | Bestand in `beelden/` | Onderschrift |
|---|---|---|
| Icon (256 x 256) | `0-icon-256.png` | geen |
| Featured image (1920 x 1080) | `1-featured-1920x1080.jpg` | geen |
| Preview 1 | `2-before-and-after.jpg` | `Before: two characters as imported, one moved to the side. After: a high five from the add-on, no bones fixed by hand.` |
| Preview 2 | `3-floating-and-meeting.jpg` | `Holding hands up close. The floating picture is recreated: we slid one character 7.5 cm to the side.` |
| Preview 3 | `4-handshake-and-caught-punch.jpg` | `Handshake and caught punch, straight from the add-on.` |

Dan **Submit for Approval** (niet Save Draft). Status wordt "Awaiting Review".

## Stap 4. Vraagt een moderator iets? Klaar om te plakken
- Timer: `The search takes 10 seconds to about a minute. The modal timer runs it in small steps, so Blender stays usable, shows progress and can be stopped with Esc. The timer only exists while it works.`
- Eigen zoekcode: `The hands have to meet without cutting into each other, on characters of any size. That is a small optimisation over about 10 numbers per pose. SciPy is not part of Blender, so it is written with NumPy.`
- Tijdelijk object: `Heavy meshes are reduced with Blender's own Decimate modifier, to measure distances faster. The temporary object is removed in the same step.`
- Vraag over hoe de code gemaakt is: **niet zelf beantwoorden, naar Thijs.** Niets onwaars schrijven.

Na het indienen: regel in `commercie/geplaatst.md`, `extensions-touch` in `meters/bronnen.py` (dortus). Meten op 8 jan: downloads (via de beheerpagina, niet met curl) en bezoek van `extensions-touch`.
