# Plekken van de Verspreider voor za 5 en zo 6 dec (#789)

Door de Verspreider, vr 4 dec 2026 ±01:10 NL. Niets geplaatst. Keuring: Daan (issue "Keur: plekken za 5 en zo 6 dec"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen". Plaatsen doet de hoofdchat met het bestaande Nomad-forumaccount **Thijs_Dortus** (daar staat al onze gids https://forum.nomadsculpt.com/t/25742, met links naar Extensions die gewoon werken, GEZIEN topic-JSON ±01:05 NL).

Beide plekken zijn **echte antwoorden op een bestaande vraag**, elk op een andere dag (hooguit 1 post per community per dag; vr 4 dec heeft het Nomad-forum al plek 2 uit `2026-12-04-plekken-verspreider-b.md`).

## Regels van het forum (zelfde als `2026-12-04-plekken-verspreider-b.md`, GEZIEN 3 dec)
Richtlijnen https://forum.nomadsculpt.com/guidelines: standaard Discourse, "Don't post spam ... avoid even the appearance". Geen verbod op zelfpromotie, **geen AI-regel**. Daarom: eerst echte hulp, het eigen product in één zin, open zeggen dat het van ons is.

## Productzinnen, alleen van live pagina's (curl vr 4 dec ±01:00 NL, GEZIEN)
- Click Cuts, Gumroad https://duinhouwer8.gumroad.com/l/click-cuts: "Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces"; "Draw cut: after Split to fit, click a part, press Draw cut and drag a line where you want it cut, for example under the chin or at the shoulder"; "Print the small fit test block first and you know which clearance fits your printer"; "Round pins, or holes for disc magnets ... No dovetails or snap keys"; "Made for busts, cosplay props, terrain and statues that are too big for one print"; "Intro price: $19 through December 14" (prijs noemen we niet in de post).
- Click Joints, Extensions https://extensions.blender.org/add-ons/click-joints/: "Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres"; "Clearance in mm (0.1 to 0.3 mm is typical)"; "a spot too thin for a ball joint ... is refused with a clear message"; "Export as STL or 3MF, one file per part"; gratis.
- Eerlijk: geen eigen print, geen "het klikt", geen AI, geen "not print tested". Wat we niet weten (of Nomad zelf ooit sleutels krijgt) beweren we niet.

## Plek 1 (za 5 dec): antwoord in "Cut and Key option for Split Tool" (Click Cuts in één zin)
- **Waar:** https://forum.nomadsculpt.com/t/22900 (Feature requests, 588 weergaven, DERDEN). mageKnight vroeg in sept 2025 om snijden met sleutels voor printen ("cut parts and add keys so they can be printed separately ... like Bambu Studio's planar cut with connectors"); vier mensen steunden het. Op **2 dec 2026** vroeg Steve_marshall: "I know this is a very old thread, but did anything ever come of it?" Nog geen antwoord (GEZIEN topic-JSON ±01:00 NL). Iemand noemde in de draad al "blender ... a payed addon" als enige andere route.
- **Waarom het past:** precies wat Click Cuts doet (pins en pin holes op de snijvlakken, op maat van je printer), en het is een levende vraag van deze week.
- **Tekst (Engels, klaar om te plakken):**

> I don't know of a built-in cut-and-key option in Nomad yet, so here is what people do in the meantime.
>
> Inside Nomad: split the part, then add a cylinder as the key on one side and use the same cylinder, made a little bigger, to cut the hole on the other side. The difference in size is the clearance. Somewhere between 0.1 and 0.3 mm is a common start, but every printer is different, so print a small test piece with a few hole sizes first.
>
> Outside Nomad: export as OBJ, do the cuts in Blender or in your slicer, and keep Nomad for the sculpting. Bambu Studio and Orca can add connectors, but only on straight planar cuts, one cut at a time, as mageKnight said.
>
> Full disclosure, I make a Blender add-on for this, Click Cuts (https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=nomadforum&utm_medium=reply). It plans all the cuts so every part fits your printer bed and puts round pins and pin holes on the cut faces, with a small fit test block to find your clearance. The cuts are still straight, so it won't follow the shape of a sculpt the way mageKnight described. A real cut-and-key brush in Nomad would still be the nicer answer for most people here.

- **Links:** één link. Mag het account geen link: weghalen en "Click Cuts on Gumroad" laten staan.
- **Na plaatsen:** reacties binnen een dag beantwoorden; niet bumpen.

## Plek 2 (zo 6 dec): antwoord in "Is there any way to make pre-made flexi joints...?" (gratis Click Joints)
- **Waar:** https://forum.nomadsculpt.com/t/23201 (Tips, Tutorials and Help, 286 weergaven, **nooit beantwoord**, DERDEN). jordanmotox maakt mini-flexidieren voor zijn vriendin en maakt elk gewricht met de hand: "Theres gotta be an easier way where I can just premake the joint, and import into each project". Vraag van nov 2025, maar zonder enig antwoord, en mensen vinden hem nog via zoeken (staat bovenaan bij "articulated" in de forumzoeker, GEZIEN).
- **Waarom het past:** het eerste deel is een echt antwoord binnen Nomad (een gewricht als los voorbeeldbestand bewaren en importeren); het gratis Click Joints is de route voor wie het per klik wil. Geen Pro: dit gaat over kleine dieren zonder rig.
- **Tekst (Engels, klaar om te plakken):**

> A late answer, but this question still comes up when you search the forum, so maybe it helps someone.
>
> In Nomad you can make the joint once and reuse it: sculpt one ball and one socket (or one pin and hole) as separate objects, save them in their own project, and import that file into each new animal. Then move and scale the joint into place and use boolean to join the ball to one part and cut the socket out of the other. Keep the gap between ball and socket the same when you scale, because the gap is what decides if it moves or fuses. 0.1 to 0.3 mm is a common start, but every printer is different, so print one test joint first.
>
> For very small flexi animals, check the wall around the socket too. Very thin walls tend to crack when you snap the parts together.
>
> If you don't mind a detour through Blender: I made a free add-on, Click Joints (https://extensions.blender.org/add-ons/click-joints/). You put the 3D cursor where the joint goes, click Place joint, and it cuts the mesh into two parts with a ball and socket or a pin, sized with the clearance you set in millimetres. If a spot is too thin for a ball joint it tells you instead of making a broken part. I wrote a few more tips about going from Nomad to a poseable print here: https://forum.nomadsculpt.com/t/25742

- **Links:** twee links (Extensions en onze eigen forumdraad). Mag het account er maar één: de forumdraad laten staan en "Click Joints on Blender Extensions" schrijven.

## Waarom 2 en niet 4 (eerlijk)
Ik zocht verse vragen (na 20 nov) over beweegbare figuren, gewrichten, splitsen en Blender naar print op: Bambu, Creality, Sovol, Nomad, Prusa-RSS, Formlabs, Lemmy (c/3dprinting, c/blender, c/cosplay, c/minipainting, zoeken op poseable en articulated). Alleen deze twee passen echt. Afgevallen:
- **forum.thingiverse.com** (nieuwe ingang: Discourse, 162 actief per maand, GEZIEN about.json): de richtlijnen hebben geen AI-regel, maar de community is fel tegen AI ("No to AI - Dare to be Human", t/42, 51 posts, DERDEN) en onze Dummy 13 heeft daar het AI-vakje aan. Een post zou daar de aandacht op trekken. Niet voorstellen.
- **itch.io board 3D Art** (10096): bijna alleen game-assets en vacatures; posters zetten er "AI-assisted, disclosed" bij. Past niet bij printers.
- **Bambu** 262958 (studio-showcase, geen vraag), 239842 (connectorgat in STL, al beantwoord), 263292 en 263746 (al beantwoord of geen productkans). **Lead Adventure Forum**: wargaming, alleen een commercieel bord voor fabrikanten. **McNeel (Rhino)**: geen Blender.
- Niet bereikbaar met curl: forums.daz3d.com, community.vroid.com, forum.makehumancommunity.org (502), 3dprintboard.com en printables.com (403).

## Meten
Gumroad-verwijzer `utm_source=nomadforum` (Click Cuts), downloads Click Joints op Extensions vóór en na (vr 4 dec ±01:00 NL: **619**, GEZIEN), weergaven en reacties in beide draden.
