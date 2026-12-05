# Avatarbundel (#865): makers van VRChat- en VRM-avatars, Pro

Door de Verspreider, vr 4 dec 2026 ±19:40 NL. Niets verstuurd. Keuring: Daan (issue "Keur: avatarbundel"). Versturen: de hoofdchat, vanaf thijs@dortus.com (vaste ja Thijs 28 nov 10:02), **hooguit 5 per dag** (besluit 3 dec 06:05). Za 5 tot ma 7 dec zijn vol (`bundel-2026-12-05.md`, 15 mails), dus A1 tot A3 en B1, B2 gaan **di 8 dec** en B3 tot B7 **wo 9 dec**. A1 tot A3: Daan ja 8 (#869), moet 1 en kan 1 en 2 hieronder al verwerkt (vr 4 dec ±21:55 NL). B1 tot B7: tweede run vr 4 dec ±21:25 tot 22:05 NL, keuring apart. Samen 10 van de 10 uit #865. Derde run vr 4 dec ±22:25 NL: moet 1 van Daan (#883, link met `utm_source=mail&utm_medium=avatar&utm_campaign=<maker>`) in alle mails gezet, B4 en B7 "Some of them", B3 en B5 afgevallen (Daan nee); B1, B2, B4, B6, B7 gekeurd (Daan ja 8). Vervangers C1 (Sam Dutter, Daro) en C2 (ViiPY, Emby), beide mensachtig, keuring apart. Vierde run vr 4 dec ±23:25 NL: Daan #889 C2 ja 8, C1 nee (afgevallen); kan 1 ("on avatars, so far we have only tried VRoid ones") in alle mails waar de oude zin stond; vervanger C3 (Kalasnokov, Alphagen), keuring apart.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

**Adressen staan hier niet** (openbare repo). Per maker staat de pagina en de zin vlak voor het adres; de hoofdchat leest het adres daar.

## Opbouw
Zoals de laatste gekeurde mails (`bundel-2026-12-04.md`, Daan #799; `bundel-2026-12-05.md`): geen codelink, maar "reply and I'll send you a free license" (de codelinks gaven 0 van ±55 verzilverd, besluiten 29 en 30 nov). Productzin letterlijk van de live Gumroad-pagina van Pro (curl vr 4 dec ±19:00 NL, GEZIEN): "Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print"; "Recognises common bone names: Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped and Daz"; "No rig? Put the 3D cursor on a knee and Click Joints Pro adds the joint right there"; "Print the Fit test strip first: every printer is different."

Wat we over avatars mogen zeggen (`producten/blender-gewrichten/proeven/vroid-avatarsample-d.md`, GEZIEN): op een VRoid-avatar van 30 cm, ingeladen met botten die naar hun kind wijzen (VRM Add-on for Blender, of glTF-import met Bone Dir "Temperance"), lukten ellebogen, knieën, schouders en nek met één klik; heupen niet; dunne stof zoals een rok valt weg bij Make watertight. Dat staat zo in de mails, zonder "werkt op elke avatar". De reparatie op main (Bram #859) is nog niet uitgebracht, dus de importtip blijft nodig.

Licentie: alle drie maken hun eigen avatars (eigen ontwerp, zelf verkocht), dus een figuur van hun eigen avatar is aan hen. Geen kopers van andermans avatars benaderd.

## Controle vlak voor versturen (hoofdchat)
1. curl https://duinhouwer8.gumroad.com/l/click-joints-pro : staat "Press one button and your rigged character becomes a printable, poseable figure" en "VRoid" in de botnamenlijst er nog. Zo niet: niet versturen, melden.
2. Het adres staat nog op de genoemde plek; niet in Verzonden, niet in `commercie/geplaatst.md`.
3. Antwoord met "yes": code "Outreach Pro" uit Gumroad, regel in `antwoorden.md`.

---

## Di 8 dec

### Mail A1: Mizzauro (Pro)
- **Waar:** https://mizzauro.gumroad.com , avatar Miaufi https://mizzauro.gumroad.com/l/miaufi ("[VRChat/VRM Avatar]", met VRM-voorbeeld op VRoid Hub en gratis demo in VRChat, GEZIEN). Verkoopt ook Waufy en een eigen Blender-add-on "Shape Key Smoother", dus werkt in Blender.
- **Waarom:** eigen avatar met een VRM-versie: precies het geval uit de proef.
- **Adres:** https://mizzauro.gumroad.com , bovenaan het profiel, zin "if you need to contact me, you can send me an email at".
- **Onderwerp:** `Miaufi as a poseable 3D print`

```
Hi Mizzauro,

I saw Miaufi on your Gumroad (https://mizzauro.gumroad.com/l/miaufi), with the VRM version next to the VRChat one. I make a Blender add-on that could give Miaufi one more form: a real, poseable figure on a desk.

Click Joints Pro: press one button and your rigged character becomes a printable, poseable figure, with a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=mizzauro

To be honest about avatars: on a VRoid avatar at 30 cm, elbows, knees, shoulders and neck worked in one click; hips did not, and thin cloth like a skirt is lost when the mesh is made watertight. Load the VRM in Blender with glTF import set to Bone Dir "Temperance". If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it on Miaufi, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail A2: Dani Periapsis (Pro)
- **Waar:** https://www.youtube.com/channel/UCYjxw7R7guTxImwZK0rgF9w (kanaal Dani Periapsis; abonnees niet uit te lezen). Video "How to Create ARKit Face Tracking for 3D VTubing - FULL Tutorial" https://www.youtube.com/watch?v=19H82IkEx9k en "VRChat「Rei」M3 Shotgun Showcase" https://www.youtube.com/watch?v=9MhzsBT3f_k (titels DERDEN, YouTube oEmbed). Eigen avatarlijn "Protagonist" voor VRChat op BOOTH (winkel nu op niet-openbaar, GEZIEN https://protagonist.booth.pm).
- **Waarom:** 3D-modelleur van eigen VRChat-avatars die zelf rigt en lesgeeft. Zwak punt: de BOOTH-winkel staat nu dicht.
- **Adres:** https://periapsis3d.carrd.co , knop "Email" met de zin "Please use my email for any business inquiries."
- **Onderwerp:** `Your avatars as poseable 3D prints`

```
Hi Dani,

I watched your full ARKit face tracking tutorial for 3D VTubing (https://www.youtube.com/watch?v=19H82IkEx9k). You clearly know your avatars down to the bone, so here is one more thing they could do: stand on a desk as a poseable figure.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=periapsis

To be honest about avatars: on a VRoid avatar at 30 cm, elbows, knees, shoulders and neck worked in one click; hips did not, and thin cloth like a skirt is lost when the mesh is made watertight. Load the VRM in Blender with glTF import set to Bone Dir "Temperance". If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it on one of your avatars, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail A3: dont_jinxit (Pro)
- **Waar:** https://dontjinxit.gumroad.com , avatars zoals "Jinxed Deer [VRChat avatar]" https://dontjinxit.gumroad.com/l/JinxedDeer (GEZIEN). Op https://jinxit3d.carrd.co : "I make avatars using blender for the sculpt and rig".
- **Waarom:** boetseert en rigt eigen VRChat-avatars in Blender, verkoopt ze zelf. Zwak punt: dierfiguren, niet getest; botnamen van zo'n rig staan misschien niet in de lijst van Pro, dan blijft de cursor-route (staat in de mail).
- **Adres:** https://jinxit3d.carrd.co , knop "Email" op de pagina "Jinxit 3D Commissions".
- **Onderwerp:** `Jinxed Deer as a poseable 3D print`

```
Hi,

I saw Jinxed Deer on your Gumroad (https://dontjinxit.gumroad.com/l/JinxedDeer), and on your commission page that you sculpt and rig your avatars in Blender yourself. That rig could do one more thing: turn the avatar into a poseable figure for your desk, or for your fans.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=dontjinxit

To be honest: on avatars, so far we have only tried VRoid ones, not yet an animal avatar like yours, so I can't promise every joint will fit.

If you'd like to try it, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

## Di 8 dec (aanvulling, samen met A1 tot A3 precies 5)

### Mail B1: 尖-togari- / BAKENOGAWA (ELEXY6) (Pro)
- **Waar:** https://bakenogawa.gumroad.com/l/Elexy6 : "ELEXY6 【Original 3D Model】", "This is a full-scratch 3D model intended for VRChat", "Quest standalone data and a VRM file are included", menu met "Guitar & Amp Toggle", "FBX (Created with Blender Ver5.0.0)" (GEZIEN, curl vr 4 dec ±21:35 NL). Auteursrecht ligt bij 尖-togari-, die ook als maker en contact staat.
- **Waarom:** eigen mensachtige anime-avatar, gemaakt in Blender, met VRM: het dichtst bij de proef van alle tien.
- **Adres:** https://bakenogawa.gumroad.com/l/Elexy6 , onderaan bij "【Contact Information】", regel "★Preferred :" (er staat ook een contactformulier boven).
- **Zwak punt:** maker schrijft Japans en Engels; mail blijft Engels en kort.
- **Onderwerp:** `ELEXY6 as a poseable 3D print`

```
Hi togari,

I saw ELEXY6 on Gumroad (https://bakenogawa.gumroad.com/l/Elexy6), the full-scratch rocker with the guitar and amp toggle, made in Blender and with a VRM included. That model could take one more form: a real, poseable figure on a desk.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=elexy6

To be honest: on a VRoid avatar at 30 cm, elbows, knees, shoulders and neck worked in one click; hips did not, and thin cloth like a skirt is lost when the mesh is made watertight. If you start from the VRM, load it in Blender with glTF import set to Bone Dir "Temperance". If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail B2: FreeFox Ragu (The Wallaby) (Pro)
- **Waar:** https://freefoxphoebe.gumroad.com/l/wallaby : "This avatar was created by editing my own personal character's avatar for public demand", inbegrepen "VRM project to prepare your custom Vtuber avatar", "original Blender and FBX files", "Blender file ready for Animation (With IK bones and rigged face)" (GEZIEN, curl vr 4 dec ±21:45 NL).
- **Waarom:** eigen personage, eigen Blender-rig, verkoopt het zelf.
- **Adres:** https://freefoxphoebe.gumroad.com/l/wallaby , zin "Got any questions? Feel free to contact me! Email :".
- **Zwak punt:** dieravatar (wallaby), niet getest; staat eerlijk in de mail.
- **Onderwerp:** `The Wallaby as a poseable 3D print`

```
Hi FreeFox,

I saw The Wallaby on your Gumroad (https://freefoxphoebe.gumroad.com/l/wallaby), made from your own personal character, with a Blender file that is already rigged with IK bones. That rig could do one more thing: turn the wallaby into a poseable figure for your desk, or for your fans.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=wallaby

To be honest: on avatars, so far we have only tried VRoid ones, not yet an animal avatar like yours, so I can't promise every joint will fit. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

## Wo 9 dec (5: B4, B6, B7, C2, C3), vervroegd naar za 5 dec (grens nu 20, besluit 5 dec 09:29)

Hoofdchat za 5 dec ±09:45: in C2 en C3 de avatarzin bijgewerkt naar Pro 1.2.15 (heupen werken nu, nek overgeslagen; GEZIEN in de opname van 5 dec ±03:30, Daan ja #895). Verder niets veranderd.

### Mail B4: Bento (VRChat animals) (Pro)
- **Waar:** https://bentobox.gumroad.com : "Hey! I'm Bento and I'm making 3d models for use with vrchat and other programs!", eigen avatars Kangaroo, Wolf, Mothdragon, Crocodile, Tanuki, Hyena, Goats, Bat, Capybara (GEZIEN, curl vr 4 dec ±21:50 NL).
- **Waarom:** maakt een hele reeks eigen dieravatars en verkoopt ze zelf.
- **Adres:** https://bentobox.gumroad.com , in de korte tekst bovenaan het profiel, direct na de zin hierboven.
- **Zwak punt:** alleen dieren, niet getest.
- **Onderwerp:** `Your VRChat animals as poseable 3D prints`

```
Hi Bento,

I saw your VRChat animals on Gumroad (https://bentobox.gumroad.com), from the capybara to the moth dragon. Some of them could also become a poseable figure for a desk.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=bento

To be honest: on avatars, so far we have only tried VRoid ones, not yet an animal avatar like yours, so I can't promise every joint will fit. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail B6: Appie (Goldhooves) (Pro)
- **Waar:** https://appiezorro.gumroad.com/l/Goldhooves : "Goldhooves (VR Chat avatar)", met face tracking en "Body customization", "Bones: 90", werkt met "Blender 4.5LTS or above" (GEZIEN, curl vr 4 dec ±21:50 NL). Vraagt kopers de maker te noemen.
- **Waarom:** eigen avatar, werkt in Blender.
- **Adres:** https://appiezorro.gumroad.com/l/Goldhooves , laatste zin van de voorwaarden: "if you got any questions, please contact me on my email,".
- **Zwak punt:** dieravatar met hoeven, niet getest.
- **Onderwerp:** `Goldhooves as a poseable 3D print`

```
Hi Appie,

I saw Goldhooves on your Gumroad (https://appiezorro.gumroad.com/l/Goldhooves), with face tracking and body customization, built to be edited in Blender. That rig could do one more thing: turn Goldhooves into a poseable figure for your desk.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=goldhooves

To be honest: on avatars, so far we have only tried VRoid ones, not yet an animal avatar like yours, so I can't promise every joint will fit. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail B7: Beetle / BubblegumBark (avatar bases) (Pro)
- **Waar:** https://bubblegumbark.gumroad.com : "Hiya! Im Beetle and I make epic VRChat things!", eigen bases zoals "BGB Plushy VRChat Avatar Base", "BGB Kobold VRChat Avatar Base", "BGB Horse VRChat Avatar Base" (GEZIEN, curl vr 4 dec ±21:30 NL).
- **Waarom:** maakt eigen avatarbases; Beetle is de maker, dus een figuur van die bases is aan hen.
- **Adres:** https://linktr.ee/bubblegumbark , de knop voor e-mail (linkpagina uit hun Gumroad-profiel).
- **Zwak punt:** wie een base koopt, maakt er een eigen personage van; we mailen alleen Beetle, geen kopers. Dieren, niet getest.
- **Onderwerp:** `Your avatar bases as poseable 3D prints`

```
Hi Beetle,

I saw your avatar bases on Gumroad (https://bubblegumbark.gumroad.com), from the Plushy to the Kobold. Some of them could also become a poseable figure for a desk.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=bubblegumbark

To be honest: on avatars, so far we have only tried VRoid ones, not yet an animal avatar like yours, so I can't promise every joint will fit. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail C2: ViiPY (Emby, the Dragon Knight) (Pro)
- **Waar:** https://viipy.gumroad.com/l/emby : "Meet Emby, the Dragon Knight. Unleash the power of a cursed warrior who walks the line between humanity and dragonkind", armor toggles, "Sword toggle", "Dragon Mode" met scales, tail en horns; "Do NOT resell/claim this model as your own" (eigen model, GEZIEN, curl vr 4 dec ±22:35 NL). Profiel: "ViiPY's Avatars, 2D&3D Artist".
- **Waarom:** eigen mensachtige avatar (ridder, met staart en hoorns als extra), door de maker zelf gemaakt en verkocht.
- **Adres:** https://viipy.gumroad.com , bovenaan het profiel: "2D&3D Artist Contact me through X: @ViiPYs" en dan het adres (algemeen contact). Staat ook onderaan de productpagina onder "Contact".
- **Zwak punt:** alleen een Unity-pakket genoemd, geen Blender-bestand of VRM; de maker heeft het bronbestand wel (GOK). Staart en losse pantserdelen: niet getest.
- **Onderwerp:** `Emby as a poseable 3D print`

```
Hi ViiPY,

I saw Emby on your Gumroad (https://viipy.gumroad.com/l/emby), the cursed knight halfway between human and dragon, with armor toggles and a Dragon Mode. A knight like that would also look good as a real, poseable figure on a desk.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=viipy

To be honest: on avatars, so far we have only tried VRoid ones. On one at 30 cm, shoulders, elbows, hips and knees worked in one click; the neck was skipped, and thin cloth is lost when the mesh is made watertight. I haven't tried it on a tail or loose armor pieces, so I can't promise every part will work. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it on Emby, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

### Mail C3: Kalasnokov (Alphagen) (Pro)
- **Waar:** https://kalasnokov.gumroad.com/l/wKeZp : "Alphagen by Kalasnokov", "A retro/industrial-styled model inspired by the Protogen species for VRChat. Started as a passion project at the start of 2021", "heavy emphasis of utilizing unity constraints to mimic how mechanical parts should move", "Six heads, six tails and seven backpacks", "Furred, scalie and full metal body types", 104 reviews, gemiddeld 5,0 (GEZIEN, curl vr 4 dec ±23:30 NL).
- **Waarom:** eigen model, jarenlang zelf gebouwd; het mechanische uiterlijk past bij een figuur met zichtbare scharnieren. Protogen is een open soort, de vorm en het model zijn van Kalasnokov.
- **Adres:** https://kalasnokov.gumroad.com/l/wKeZp , midden in de tekst: "For any inquiries, questions, bug reports or if you need help with the model you can reach me here:" (algemeen contact, "any inquiries" eerst; niet alleen support).
- **Zwak punt:** alleen VRChat/Unity genoemd, geen Blender-bestand (dat de maker de bron in Blender heeft is GOK). Geen mensachtige VRoid-vorm: staart, rugzak en digitigrade benen niet getest.
- **Onderwerp:** `Alphagen as a poseable 3D print`

```
Hi Kalasnokov,

I saw Alphagen on your Gumroad (https://kalasnokov.gumroad.com/l/wKeZp), the retro industrial Protogen you have been building since 2021, with constraints so the mechanical parts move the way they should. A model like that would also look great as a real, poseable figure on a desk.

Click Joints Pro is a Blender add-on I make. Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print. https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=mail&utm_medium=avatar&utm_campaign=kalasnokov

To be honest: on avatars, so far we have only tried VRoid ones. On one at 30 cm, shoulders, elbows, hips and knees worked in one click; the neck was skipped, and thin cloth is lost when the mesh is made watertight. I haven't tried it on a tail, a backpack or legs like Alphagen's, so I can't promise every part will work. If it doesn't recognise your bone names, put the 3D cursor on a knee and it adds the joint right there.

If you'd like to try it on Alphagen, just reply and I'll send you a free license. No obligation at all. Honest feedback is the most useful thing you could give me.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

## Afgevallen (niet opnieuw proberen)
- Keuring Daan #889 (vr 4 dec): C1 Sam Dutter / The VR Forge (Daro): adres alleen voor affiliates (spelleiders). Niet mailen; later alleen via een algemeen contactadres, als dat er komt.
- Vierde run (vr 4 dec ±23:25 NL): Verfall (vooral FNAF- en andere fanmodellen), Foxicon (adres alleen voor bezwaar tegen een ban), Veiled Thorn Blade (vooral kleding en losse delen).
- Keuring Daan #883 (vr 4 dec): B3 Irix (Taidum; adres onder "Please DM via Discord ... so we can discuss specific terms and agreements": plek voor licentievragen van kopers) en B5 Shiapra (The Shia Bunnia; adres onder "For commercial usage please contact": licensing-adres). Niet mailen.
- Derde run (vr 4 dec ±22:25 tot 22:40 NL): The Zorro Nebula (hoofdavatars "ZZZ Inspired", andermans ontwerp), Legacy/Astrawolf (site met 18+), V&R Studio Scarlet, Wuffwick, Shade the Bat, Reivene3d (adres alleen voor chargeback, refund of bugs), Okaeri Game Studio, MizuFox, Battle Bunny Mods, Hyeon, Kyderra, Motherlyra (geen openbaar adres, alleen Discord), HollowSheep, SaKuu, MoonBunnies, BeardieChan, HoloExe (bewerkingen van andermans bases, credits naar andere makers), Karisauria en ThreeDee (maken gerigde personages, geen avatars; eventueel later voor een gewone Pro-bundel).
- Tweede run (vr 4 dec avond), niet opnieuw proberen: AzoRyan en MarinoDev (adres alleen voor problemen of support), Lunar Eyes (18+ bij aankoop), The Lair (Spider-Man, andermans personage), Davysh (hoofd en haar van anderen), Skulli (namen van bekende personages, deels op andermans base), Minimoku (basismodellen en eten, geen avatars), DaSteel en HibikiVFX (texturen en effecten), Swiriko, Chubdog, Sm4mmy, Carls3D (adres alleen voor support), CatPin van alexsokol (geen avatarmaker; maakt een splitsadd-on).
- Adres alleen voor support of licentievragen van kopers (zelfde regel als in `bundel-2026-12-05.md`): akittu, CaptureXlokZ, LuvLee, Kapka, ironicsoap, Rezillo Ryker, cookipiece, anmeire.
- Haggets (Hexpie is "unofficial fan work": figuur van andermans personage), Kleymir (fanpersonages, 18+), Ghostly (18+ insteek), Sabresnout (adres op de pagina is van een gebruiker, niet van de maker).
- Geen openbaar adres (Discord, Twitter of VGen alleen): Kumo PolyWorks, Kokou, Neochroma, EZ Avatars, Liindy (maakt props), Nefuu, buwakuda, ArgamaWitch, Rynn (bewerkt BOOTH-avatars van anderen), Rainhet, Lucinda Beskins (maakt booth-modellen voor klanten).
- Al in `bundel-2026-12-05.md` (zo 6 dec): LYROID en KARIHA. **Voor de hoofdchat:** zet bij die twee mails de importtip uit de keuring van Daan (#869, moet 1): "Load the VRM in Blender with glTF import set to Bone Dir "Temperance"." ; zonder die tip buigen de ellebogen in de huidige Pro 1.2.12 niet goed op een VRoid-avatar (proef, GEZIEN).
- Unagi Agi en Yosua Thamrin: maken VRoid-modellen in opdracht, het personage is van de klant; geen eigen avatar te koop.

Zoekroute (curl en WebSearch, vr 4 dec ±18:55 tot 19:35 NL): Gumroad-zoek-API (10 zoekwoorden, 5 pagina's, 124 verkopers, profiel en 2 productpagina's per verkoper op een adres), itch.io-tags vroid, vrm, vrchat-avatar, vtuber-model (±90 makers), carrd-pagina's van avatarmakers (adressen met Cloudflare-beveiliging uitgelezen), YouTube-zoeken (4 zoekopdrachten, 42 kanalen, beschrijving en links).

Zoekroute derde run (curl, vr 4 dec ±22:25 tot 22:40 NL): Gumroad-zoek-API, ±55 zoekwoorden tot 31 pagina's diep, ±400 verkopers die nog niet in commercie/ stonden, productpagina en profiel automatisch nagezocht op een openbaar adres met de zin ervoor; itch.io game-assets met 8 tags (187 pagina's). Weinig avatarmakers op Gumroad zetten een adres neer (rond 15 van ±400, GOK uit de scan), de meeste alleen Discord.

Zoekroute tweede run (curl, vr 4 dec ±21:25 tot 22:00 NL): Gumroad-zoek-API, 30 zoekwoorden tot 22 pagina's diep, ±350 verkopers die nog niet bekeken waren; profiel, 2 productpagina's en carrd- of linktree-pagina per verkoper op een openbaar adres en op de zin ervoor.
