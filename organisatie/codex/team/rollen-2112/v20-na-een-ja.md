# V20 · Na een ja · do 24 dec 2026 · gekeurd door V21. GIDS: gebruik `v20-gids-klaar.txt`, niet deel 1 hieronder
**Uitslag: gids, twee antwoorden en controlelijst klaar; de proef is geschreven maar nog niet gedraaid.** Vervangt "Your first try" uit partner-pack.md. Register: geen nieuw product.
Eerst: `python -B -X utf8 organisatie/codex/team/rollen-2112/v20-eerste-proef/proef.py --alleen 5.3`. Pas bij "KLOPT MET DE TEKST" de gids versturen.

## 1. Gids, plakken onder "Antwoord na een ja" (v8-mails-klaar.md)
<!-- gids begin -->
YOUR FIRST TRY, WITH A CHARACTER THAT GOT ALL 9 JOINTS IN OUR BLENDER TESTS
You need Blender 4.5 or newer (free, blender.org). In 4.2 this character got only 2 joints.

1. Get the character. Open https://opengameart.org/content/vroid-studio-cc0-models and download avatarsample_d.zip (free, CC0; not the "darkness" one). Unzip it and rename AvatarSample_D.vrm to AvatarSample_D.glb.
2. Install Pro. In Blender: Edit > Preferences > Get Extensions > the small arrow at the top right > Install from Disk... Pick the Click Joints Pro zip, without unzipping it.
3. Import. File > New > General, click the cube, press Delete. Then File > Import > glTF 2.0. On the right, under Bones & Skin, set Bone Dir to Temperance. Pick AvatarSample_D.glb.
4. Make it 30 cm tall. Don't click anything first, the whole character is still selected. With the mouse over the 3D view, press S, type 0.1857, press Enter. It looks tiny now: choose View > Frame Selected.
5. Click the body, press N and open the Click Joints tab. It says "Rig found". Click Figure from rig. Blender looks frozen for about five minutes on our PC. Let it work.
6. Now you should see the character in 10 parts, and "9 joints" in the panel: neck, shoulders, elbows, hips and knees.
7. The fun part: turn off Exploded view, click a lower leg and drag Bend, under "Fit and export". The knee bends, up to 135 degrees.
8. Save your file, pick STL and click Export STL. You get 10 files in a folder called click_joints, next to your file.

IF SOMETHING GOES WRONG
- The file doesn't show up in the import window: its name probably still ends in .vrm. In Windows Explorer, turn on View > Show > File name extensions and rename it again.
- You see "Convert to mm": don't click it. The size in step 4 didn't work. Start again from step 3.
- You don't see "Rig found": click the body itself, not the bones.
- Fewer than 9 joints, or still busy after 20 minutes: send me your Blender version and a screenshot, and I'll look at it.

WHAT IT CAN'T DO
- It doesn't work on every character. Six other VRoid characters got 8, 6, 3, 3, 2 and 0 joints. Long coats, and trousers whose legs touch, usually lose the knees and hips. The neck and shoulders are often skipped too.
- Without a rig you place each joint by hand.
- How the joints fit depends on your printer and material. Print one joint first.
- Our pictures are 3D renders, so please don't call them prints.

Your own VRoid character next? See first which joints are likely, free, in your browser: https://dortus.com/click-joints/joint-check/?utm_source=partner-[NR]&utm_medium=email
<!-- gids eind -->

## 2. "What do you charge / what does a mention cost?"
> Hi [NAME],
>
> Thanks for asking straight away. We don't pay for mentions or videos, so I can't offer you a fee. What you can get is a share: 40% of each Gumroad sale through your own link, after fees.
>
> The free copy is still yours to try if you're curious, with nothing expected in return. If that doesn't fit how you work, I completely understand.
>
> Thijs, Dortus

Dringt iemand aan of noemt hij een bedrag: niet onderhandelen, naar Thijs.

## 3. "Does it work on my character?"
> Hi [NAME],
>
> Maybe, and you can get a good idea before you install anything. If it's a VRoid character, drop the .vrm file here: https://dortus.com/click-joints/joint-check/?utm_source=partner-[NR]&utm_medium=email
> It's free, your file stays on your computer, and it shows which of the nine joints are likely. It's an estimate: on ten VRoid characters it was right for 79 of 90 joints, and most misses were joints it called likely.
>
> A short skirt or shorts with a clear gap between the legs works best. Long coats, and trousers whose legs touch, usually lose the knees and hips. Below about 25 cm you lose joints too.
>
> Not from VRoid? Then it needs a rig, the bones inside the character. Without one you place each joint by hand. Send me a picture of it from the front, and I'll tell you honestly what I expect.
>
> Thijs, Dortus

## 4. "Is this made with AI?"
Geen tekst. Niet beantwoorden, die vraag gaat naar Thijs.

## 5. Van ja tot werkende link (hoofdchat)
1. Lees het hele antwoord. Geld, Studio of de AI-vraag: naar Thijs. Vraagt hij niets bijzonders: door, dezelfde dag.
2. Gumroad > Checkout > Discounts > New discount. Naam `Partner P01`, de code van Gumroad zelf laten staan.
3. 100%, alleen Click Joints Pro, alleen Personal, Limit quantity 1, einddatum over 60 dagen. Opslaan.
4. Open `https://duinhouwer8.gumroad.com/l/click-joints-pro/<CODE>` in een venster zonder inlog en kies Personal: $0? Niet afrekenen, dan is de code op.
5. Verstuur "Antwoord na een ja" uit v8 in zijn draad, met de gids eronder. Vul naam, code en [NR] in. Code en naam nooit in de repo.
6. Regel in `commercie/geplaatst.md`: datum, P01, soort maker, code verstuurd.
7. Vult hij het formulier in: Gumroad > Affiliates, aanvraag goedkeuren, Click Joints Pro op 40%, Destination URL leeg.
8. Gumroad mailt hem de link. Kwijt? Affiliates > Copy Link. Klik er een keer op: komt hij uit bij Click Joints Pro? Niet kopen.
9. Na 5 dagen: staat de code op 1 van 1? Zo niet, vraag een keer of het lukte.
10. Plaatst hij iets: staan "free" en "partner link" erbij? Zo niet, vriendelijk vragen.

## 6. Bewijs, gokken en de grootste winst
- **De route bestond al als toets:** `producten/blender-gewrichten/e2e/toetsen_reis_vroid.py` doet S met de rig, niets toepassen, en eist 9 van 9 op precies deze maat (lijf 296,6 mm). Groen in de CI (run 49632296952, volgens d26). Nieuw en ongemeten: niets aanklikken voor S, en Check mesh en Make watertight overslaan. Volgens de code doet Figure from rig dat samenvoegen zelf (`betaald/rig.py`).
- **Geeft de proef bij stap 5 of 6 FOUT:** draai hem met `--route lang`. Is die goed, zet dan in stap 5 voor Figure from rig: "Click Check mesh, then Make watertight, then Figure from rig."
- 2 van 9 in Blender 4.2.0 en 9 van 9 in 4.5.18: `click-joints-3mf-2212.md`. Er staat geen 4.5 op deze pc; de proef pakt nu 4.2.23 als tweede en telt die niet mee. "Five minutes": 264 s op 17 dec, de proef meet opnieuw. "20 minutes" is een GOK.
- OpenGameArt sluit onze agents uit (robots.txt, vandaag gezien na een keer openen). Bestandsnaam en 13,6 MB klopten; de zip niet opgehaald.
- **Sneller, na de proef:** hij bewaart `klaar.blend`, het figuur met de gewrichten er al in, en kijkt of Bend daarin meteen werkt. Zet dat bestand na keuring op dortus.com (CC0, doorgeven mag volgens het bestand zelf). Dan is de eerste proef: Pro installeren, openen, onderbeen aanklikken, Bend slepen. Geen vijf minuten wachten voor het eerste mooie moment.
- Niet gedaan: Blender, Gumroad openen, Japanse versie van de gids (partners in Japan krijgen nu de docs-link uit v8).
