# E14 · Concept voor de MakeHuman-site (niet insturen; wacht op ja van Thijs, naloop in Blender en keuring)
Drie bestanden voor hun repo `makehumancommunity/makehuman-static-website`, map `content/RelatedSystems/`. Regels met `<!-- N1 -->` tot `<!-- N8 -->` moeten nog nagedaan worden: N1 tot N7 door `e14-mpfb-naloop.py`, N8 met de hand. Haal alle merktekens weg vóór insturen. Bron per stap staat onderaan.

## 1. Regel erbij in `RelatedSystems/_index.md`
```markdown
* [3D printing]({{% relref "Printing" %}})
```

## 2. Nieuw: `RelatedSystems/Printing/_index.md` (zelfde vorm als de Unity-pagina van 22 dec)
```markdown
---
title: "3D printing"
draft: false
weight: 15
alwaysopen: false
---

These are notes regarding the use of MakeHuman and MPFB characters for 3D printing.

So far, there is one entry:

* [Click Joints](https://dortus.com/click-joints/?utm_source=makehuman) is a third-party, open-source Blender extension
  (GPL-3.0-or-later, free; there is also a paid Pro version). It cuts a character into separate parts with ball joints, so
  the printed figure can be posed. See [Making an MPFB character with a moving elbow]({{% relref "click_joints" %}}).
  It is not affiliated with the MakeHuman team; questions about it go to
  [its issue tracker](https://github.com/thijsduinhouwer2002-coder/click-joints/issues).
```

## 3. Nieuw: `RelatedSystems/Printing/click_joints.md`
```markdown
---
title: "Making an MPFB character with a moving elbow"
draft: false
weight: 5
description: "How to turn an MPFB character into 3D print parts with a ball joint at the elbow, using the free Click Joints extension for Blender."
---

This tutorial takes an MPFB character and cuts it into parts for 3D printing, with a ball joint at each elbow. The same
steps work for other joints, such as the knees.

It was written by Dortus, the makers of Click Joints. Everything below uses the free version. The sizes and angles on this
page were measured in Blender. Every printer is different, so print one joint first.

The core assets of MPFB are CC0, so you can print your character and
[sell the result]({{% relref "../../MPFB/FAQ/can_i_sell_models" %}}). If you use clothes or hair made by someone else, check their license.

## What you need

* Blender 4.2 or newer
* MPFB, with the makehuman system assets installed
* [Click Joints](https://extensions.blender.org/add-ons/click-joints/): in the preferences, open "Get Extensions", search for
  "Click Joints" and click "install"

## 1. Create the character

Create a human and add a standard rig, as described in [Getting started]({{% relref "../../MPFB/Docs/getting_started" %}}). The
"default" rig is fine. Then add clothes, if you want them.

Thin arms often leave too little room for a joint. A muscular character, or a shirt with long sleeves, leaves more room
for a joint in the elbow. Leave out eyelashes: they are too thin to print.

## 2. Create an export copy <!-- N1 -->

You are going to scale and cut the character, so work on a copy. Go to "operations" -> "export copy", leave the settings as they
are and click "Create export copy". See [Export copy]({{% relref "../../MPFB/Docs/exporting/export_copy" %}}) for details.

The copy is placed on top of the original. Hide the original character, so that you only see the copy.

## 3. Scale it to the size of the print <!-- N2 -->

Select the rig of the copy, press S, type 0.2 and press enter. A character of 1.7 meters is now 34 centimeters tall. You can read the
height by selecting the body and looking at "Dimensions" in the "Item" tab of the N shelf.

Size matters here. The elbow of the plain base mesh is only about 12 mm thick when the figure is 30 cm tall. In our test at that
size, with an earlier version, the knees, hips, shoulders and neck got a joint, but both elbows were refused as too thin. <!-- N7: test met 0.1.8 op de kale basis. Vul de eerste hoogte in waarop beide ellebogen lukken en pas 0.2 en 34 cm daarop aan. Lukt geen enkele hoogte: maak van deze pagina de knie. -->

## 4. Make it watertight <!-- N3 -->

Select the body of the copy. Open the "Click Joints" tab on the N shelf and click "Check mesh". An MPFB character is open at places
such as the mouth and the eyes, so it will say that the mesh is not watertight.

Set "Voxel (mm)" to 0.8 and click "Make watertight". You get one closed mesh, made from the body and everything else that is visible on
the same rig, such as clothes and hair. The parts it was made from are kept, but hidden. Details thinner than the voxel size are lost.
A smaller voxel keeps more detail, but makes every next step slower.

## 5. Place a joint in the elbow

1. Turn off "Exploded view" in the Click Joints tab. This keeps the parts in place while you add more than one joint.
2. Press numpad 1 to look at the character from the front. <!-- N4 -->
3. Hold shift and right click on the elbow. This places the 3D cursor.
4. Click "Place joint". This can take a while. <!-- N5 -->

The arm is now cut in two parts. One has a ball and the other has a socket. Click Joints picks the size of the ball, and shows how well it fits:

* "Good fit": there is enough material around the ball.
* "Tight": the wall around the ball is thin. Undo and try another spot, or make the figure larger.
* "Too thin": nothing was cut. Undo, and click a little further down the forearm.

The panel also shows how far the joint bends. A ball joint made this way tilts about 20 to 30 degrees in every direction, starting from
the pose the arm had when you cut it. It is not a hinge, so do not expect the forearm to fold all the way up.

For the other elbow, first select the part with the rest of the body, and repeat steps 3 and 4.

## 6. Export the parts <!-- N6 -->

Save your blend file. Then click "Export STL". Every part becomes a separate STL file in millimeters, in a folder called
"click_joints" next to your blend file.

Before you print the whole figure, use the cut tool of your slicer to print only a small piece around one joint, and test the fit. If the ball is stuck, increase
"Clearance (mm)" and place the joint again. If it is too loose, decrease it.

## What may not work

* Shoulders and hips can be refused too, because the arm is close to the chest and the legs are close to each other. If no spot
  works, leave that joint out. The figure then has fewer moving parts.
* Long hair that touches the back connects the head to the body. The neck can then not be cut.
* Fingers are too thin for joints.

There is also a paid version, Click Joints Pro, which reads the rig and places the joints in one go; on the MakeHuman characters we
tried, it placed between 4 and 9 of the 9 main joints, so check the result there too.
```

## Tekst bij de pull request (concept; de vorm volgt die van 21 dec)
> This adds a short "3D printing" page to Related Systems, next to Godot and Unity, with a tutorial, and links it from the section index.
> Disclosure: the tutorial uses Click Joints, a free GPL extension I make. There is a paid Pro version too; it is mentioned in one sentence, which you can remove. Please edit the wording as you like, or close this if it does not fit the site.

Hier hoort nog een eerlijke zin over hoe de tekst gemaakt is, als hun beleid daarom vraagt. Dat beslist Thijs (zie `e14-mpfb-2412.md`).

## Waar elke stap op steunt
| Stap | Bron | Nog nadoen |
|---|---|---|
| 1, 2 | hun pagina's `getting_started`, `rig` en `export_copy`; knoppen en standaardkeuzes in hun broncode 2.0.18 | N1 |
| 3 | onze docs, stap 2 (rig schalen met S); 12 mm berekend uit `makehuman-base.obj`; 7 van 9 gewrichten zonder ellebogen uit `measurements.json` van 10 dec (gratis 0.1.8, 300 mm, Blender 4.2.23) | N2, N7 |
| 4 | `gesloten.py` in 0.1.14; open mond en ogen gezien op een MPFB-mens (`KAART.md`, #675) | N3 |
| 5 | `gewricht.py`, `cursor_lid.py`, `maat.py`, `paneel.py` in 0.1.14 | N4, N5 |
| 6 | `exporteer.py`; onze docs bij Clearance | N6 |
| Links | paden bestaan in hun repo (GEZIEN); of `relref` ze vindt, blijkt pas met `hugo server` | N8 |
