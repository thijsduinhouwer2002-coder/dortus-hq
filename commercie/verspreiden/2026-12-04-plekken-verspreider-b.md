# Plekken vr 4 dec, ronde b (Verspreider, #789): Nomad Sculpt-forum

Door de Verspreider, do 3 dec 2026 ±16:40 NL. Niets geplaatst. Keuring: Daan (issue "Keur: plekken 2026-12-04 Verspreider b"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen". Plaatsen doet de hoofdchat, vr 4 dec of later, plek 1 en 2 op dezelfde dag mag (één eigen topic plus één antwoord op een vraag).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Waarom dit forum, en waarom 2 en niet 3
Nomad naar Blender is een van onze doelgroepen: Nomad heeft geen gewrichten en geen rig, wie een figuur in Nomad boetseert en beweegbaar wil printen moet naar Blender. Het forum https://forum.nomadsculpt.com is Discourse en met curl doorzoekbaar; we stonden er nog nooit (`grep -rn nomadsculpt commercie/ berichten/`: niets, GEZIEN ±16:20 NL).

Vandaag ook doorzocht (Discourse `search.json`, verse topics sinds 15 nov): forum.bambulab.com, forum.creality.com, forum.snapmaker.com, forum.formlabs.com, forum.lulzbot.com, Prusa-RSS, polycount.com (zoek-API). Geen verse vraag over beweegbare of te grote modellen die nog niet van ons is (Bambu 263637 en 260698 zijn van ons). Een derde plek alleen om het aantal te halen zou op een draad zonder vraag of een jaar oude draad komen (Nomad 23201, nov 2025): dat oogt als spam, dus niet.

## Regels van het forum (GEZIEN ±16:30 NL)
- Richtlijnen https://forum.nomadsculpt.com/guidelines: standaard Discourse, "Don't post spam or otherwise vandalize the forum ... avoid even the appearance". Geen verbod op zelfpromotie, **geen AI-regel** (gezocht op AI, ChatGPT, generated, promot, advertis, commercial; ook in de topics zelf niets van de staf over AI-teksten).
- Rubriek Tips, Tutorials and Help (cat 10): "A place for sharing community Tips, Tutorials (free or paid) or asking help about Nomad Sculpt." Betaald genoemd mag dus.
- Makers delen er hun eigen gereedschap zonder bezwaar, bijvoorbeeld "A Live Link plugin for Nomad and Maya" https://forum.nomadsculpt.com/t/25302 (21 okt, 126 weergaven, DERDEN).
- **Account:** nog geen; inloggen met een eigen forumaccount of Google/Apple. Hoofdchat beslist (geen geld, geen voorwaarden zonder ja).
- **Links:** mag een nieuw account geen links, haal ze weg en schrijf "Click Joints on Blender Extensions", "a free ball joint tolerance test on Printables" en "Click Cuts on Gumroad".

## Nagekeken
- Productzinnen van de live pagina's (curl vandaag, GEZIEN): Extensions "Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres", "Range of motion: the measured bend of every ball joint, in degrees, before you print", "aim for 1.5 mm or more", "Export as STL or 3MF, one file per part"; Gumroad Pro "Press one button and your rigged character becomes a printable, poseable figure", "a hinge at every elbow and knee that stops where your rig stops"; Gumroad Click Cuts (±16:25 NL) "Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces", "Print the small fit test block first and you know which clearance fits your printer", "Made for busts, cosplay props, terrain and statues that are too big for one print".
- Geen prijs, geen korting, geen bewering dat wij printten of dat het klikt, geen "not print tested", geen AI. Twee verschillende teksten.

---

## Plek 1: eigen topic in Tips, Tutorials and Help (gids Nomad naar beweegbare print, gratis Click Joints, Pro in één zin)
- **Waar:** https://forum.nomadsculpt.com/c/tips-tutorials-and-help/10 (1.419 topics, GEZIEN categories.json). De vraag komt er echt voor: "Is there any way to make pre-made flexi joints and copy and paste them into models?" https://forum.nomadsculpt.com/t/23201 (286 weergaven, nooit beantwoord, DERDEN); en in 2022 "RAZUM POSEABLE FIGURES v3" (t/7707, 22 posts, DERDEN).
- **Beeld (mag, hoeft niet):** `ontwerp/printables-hoofdbeeld/beelden/printables-r2-2000x1500.jpg` (blinde test GESLAAGD, eerder gebruikt, Daan ja #682).
- **Titel:** `From a Nomad sculpt to a poseable print: a few tips for the joints`
- **Tekst (Engels):**

```
Nomad is great for sculpting the figure itself, but it has no joints or rigging, so if you want a figure that poses after printing, the joints usually happen somewhere else. I've been building a joint tool for Blender, and these are the things that keep coming up in threads about printed joints. Sharing them in case it helps someone here.

1. Keep the limbs as separate objects for as long as you can. It makes it much easier to decide later where each joint goes.

2. Export from Nomad as OBJ or glTF and check the size after import in Blender. A figure that comes in ten times too small or too big gives wrong joint sizes.

3. Clearance is per printer. The gap that turns smoothly without wobble is often somewhere between 0.1 and 0.3 mm and changes with nozzle and filament, so print a small test with a few gaps first.

4. Make joints a bit thicker than looks right, and leave around 1.5 mm of wall around every socket so it doesn't crack when you press the ball in.

5. Check how far each joint can bend before you print. An elbow that hits the upper arm halfway is a reprint you can avoid.

For the joint step in Blender I made a free add-on, Click Joints. Set the 3D cursor where the joint goes, click Place joint, and it cuts the mesh into two watertight parts with a ball and socket or a pin, at the clearance you set in millimetres. It shows the bend of every ball joint in degrees and warns when a wall is too thin. Export is STL or 3MF, one file per part.
https://extensions.blender.org/add-ons/click-joints/

If you also rig your character in Blender, there is a paid Pro version that turns the rigged figure into printable parts with one button, with hinges that stop where the rig stops.

Free clearance test with ball joints from 0.10 to 0.30 mm: https://www.printables.com/model/1929497

Happy to answer questions, and curious how others here handle joints after Nomad.
```

- **Herkomst:** "0.1 and 0.3 mm" van onze eigen teststrip (Printables 1929497). "1.5 mm", graden, "watertight", "STL or 3MF, one file per part" van de Extensions-pagina. Pro-zin van Gumroad Pro. "Nomad has no joints or rigging": Nomad heeft geen bones (forumtopic "Bones and rigging" t/18357, DERDEN). "OBJ or glTF": exportformaten van Nomad (algemene kennis, GOK; Daan mag "OBJ" alleen houden als hij twijfelt). "ten times too small" is een voorbeeld (GOK). "I've been building a joint tool" gaat over het ontwerpen, niet over printen (zelfde opening als Daan goedkeurde in #805).
- **Meten:** weergaven en reacties (hoofdchat), Extensions-downloads Click Joints.

---

## Plek 2: antwoord op "Bust for free STL" (tips voor printen, Click Cuts in één zin)
- **Waar:** https://forum.nomadsculpt.com/t/25447 (Artwork, 4 nov, 138 weergaven, 0 antwoorden, DERDEN). Ashot_Kirakosian: "I'm doing this guy to make a free stl, if anyone has tips on optimizing for 3D printing, I'll be glad to hear." Hij stapt over van ZBrush naar Nomad.
- **Waarom het mag:** hij vraagt zelf om printtips en niemand antwoordde. Click Cuts zegt op de live pagina "Made for busts". We noemen eerlijk dat Nomad zelf ook kan splitsen (Split-gereedschap, topic t/22900 "Cut and Key option for Split Tool", DERDEN), zodat het geen verkooppraatje is.
- **Tekst (Engels):**

```
Nice bust, the likeness is coming through well already. Since nobody answered yet, a few things that usually help when a sculpt becomes a free STL:

- Give it a flat base. Cutting the bottom flat makes it print without supports underneath and stand straight on a shelf.
- Hollow it if people will print it in resin, with a couple of drain holes near the base, so it uses less resin and is less likely to crack.
- Check the thin bits (ears, nose tip, hair strands). Anything under about 1 mm tends to break on small printers.
- Make sure it's one closed mesh with no holes before export, slicers handle that much better.
- If it's bigger than a typical printer bed, offer a version cut into parts with pins or keys so people can glue it straight. Nomad's split tool can do the cut; if you ever take it into Blender, I made an add-on for that, Click Cuts, which cuts the model into parts that fit the bed with pins and pin holes and a part number on each cut face.

Looking forward to the release.
```

- **Herkomst:** Click Cuts-zin van Gumroad ("pins, pin holes and an engraved part number on the cut faces", "Made for busts"). De printtips zijn algemene kennis, geen eigen printervaring; "about 1 mm" is een vuistregel (GOK). Geen prijs, geen link in de tekst (wie wil, vindt "Click Cuts" zelf; mag een link, dan https://duinhouwer8.gumroad.com/l/click-cuts achter "Click Cuts").
- **Meten:** reactie van Ashot, weergaven, Click Cuts-verkopen (Gumroad).
