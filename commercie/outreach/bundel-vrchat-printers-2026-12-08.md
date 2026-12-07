# Bundel VRChat-printers (#1063): makers die een VRChat-avatar al printten, als testers

Verspreider 2, ma 7 dec 2026 18:53 tot ±19:15 NL. Niets verstuurd. Keuring: Daan. Versturen: de hoofdchat, vanaf thijs@dortus.com, binnen de grens van 20 per dag (CLAUDE.md harde regel 4).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

**Eerlijk over de omvang: 1 mail en 1 DM van de gevraagde 10.** De groep "heeft een VRChat-avatar geprint én een openbaar zakelijk adres" is vanuit de cloud bijna leeg gezocht:
- **Niet te bereiken met curl** (deze run, GEZIEN): Reddit (403), Printables (Cloudflare-blokkade), Bluesky-zoeken (geen JSON), MakerWorld-profielen (lege pagina). TikTok-zoeken en X werken alleen met een echte browser. Juist daar zitten de meeste "I printed my VRChat avatar"-makers (zoals in het issue).
- **YouTube is al leeg:** de echte VRChat-printvideo's zijn van NemoDingo (al gemaild 6 dec, `commercie/geplaatst.md`), 20nik en ShortQuickTech (geen adres, afgevallen in `bundel-printfoto-2026-12-05.md`), nianhere (al gemaild). 13 nieuwe zoekopdrachten (Engels en Japans) gaven geen nieuwe maker met adres.
- **Advies (GOK):** de overige 8 alleen via de hoofdchat met Chrome op TikTok ("3D printed my VRChat avatar") en X, of het issue hierbij sluiten. Nog een cloudrun hierop levert waarschijnlijk niets op.

Adressen staan niet in de repo. Per maker staat de pagina en de zin rond het adres.

## Waar elke productzin vandaan komt (curl ma 7 dec ±19:02 NL, GEZIEN)
- Live Pro-pagina https://duinhouwer8.gumroad.com/l/click-joints-pro: "Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres."; "Tested on four VRoid avatars at 300 mm in Blender 5.2"; "VRoid sample figure (CC0, 10 parts, 9 joints)" met link naar https://duinhouwer8.gumroad.com/l/free-vroid-figure (200); "Print the Fit test strip first: every printer is different."
- https://dortus.com/avatar/ (200): "Made in VRoid Studio, also the one you wear in VRChat."
- Nooit in deze teksten: dat wij printten, dat het klikt, hoeveel gewrichten hun avatar krijgt, of dat hun printer of materiaal werkt.

## Controle vlak voor versturen (hoofdchat)
1. curl de Pro-pagina: staan "Press one button and your rigged character becomes a printable, poseable figure" en "Tested on four VRoid avatars" er nog? Zo niet: zin aanpassen of niet versturen.
2. `[CODE]`: Gumroad-code "Outreach Pro (15)". Op: niet versturen, melden.
3. Naam niet in Verzonden (Gmail in:anywhere) en niet in `commercie/geplaatst.md`.
4. Regel uit het sjabloon (Iris #528) erbij na de codelink: `On that page, pick Personal: the price drops to $0. Then press "I want this!" and enter your email. You can skip the Subscribe box at the top.`

---

## Mail T1: TREND 3D (Japan, printbedrijf dat VRChat-avatars als figuur print)
- **Waar:** video "We tried turning a popular VRChat avatar into a figure using a 20 million yen 3D printer." op https://www.youtube.com/watch?v=jfbq5uqt7Dk (kanaal @trend3d, 609 abonnees, 208 weergaven, 6 maanden oud, GEZIEN). In de beschrijving: de gratis VRChat-avatar Haoran (https://booth.pm/ja/items/3818504), printer "MIMAKI Full-Color 3D Printer 3DUJ-553", software ZBrush en Substance 3D Painter (GEZIEN). Hun site heeft een eigen rubriek "VRChat" bij de voorbeelden (https://trend-3d.com/contact/, menu, GEZIEN).
- **Waarom:** ze printen VRChat-avatars al voor klanten en maken er video's over. Een beweegbare versie is een nieuw soort figuur voor hun klanten, en zij hebben de printer om onze gratis kit echt te printen. Een foto of filmpje van hen is precies het bewijs dat we missen.
- **Zwak punt:** het is een bedrijf, geen hobbyist; ze kunnen het zien als gratis werk. Hun printer maakt harde, volkleurige delen; of scharnieren met speling daarop werken, weten we niet (niet in de mail beloofd). Ze werken met ZBrush, niet per se met Blender. Japans bedrijf: een Engelse mail kan blijven liggen (GOK).
- **Contact op** https://trend-3d.com/contact/ , onderaan de zin "万が一フォームを送信できない場合は ... 宛にお問い合わせいただけますと幸いです" (algemeen bedrijfsadres, GEZIEN). Let op: kantoor dicht van za 26 dec tot zo 3 jan (zelfde pagina).
- **Ontdubbeld:** "trend3d", "trend-3d", "TREND 3D" niet in `commercie/`, `organisatie/`, `berichten/` (grep, GEZIEN).
- **Onderwerp:** `Your Haoran figure video: a poseable VRChat avatar kit to test`

```
Hello TREND 3D team,

I watched your video where you turned the free VRChat avatar Haoran into a full-color figure on the Mimaki printer (https://www.youtube.com/watch?v=jfbq5uqt7Dk). Seeing a VRChat avatar become a real object is exactly what I work on too, but from another side: figures that can move.

I make Click Joints Pro, a Blender add-on. Press one button and a rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where the rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. VRChat avatars made in VRoid Studio already have that rig.

Two offers, no obligation:
1. A free print kit of a CC0 VRoid sample figure (10 parts, 9 joints): https://duinhouwer8.gumroad.com/l/free-vroid-figure
2. A free license to try it on your own models: https://duinhouwer8.gumroad.com/l/click-joints-pro/[CODE]

To be honest: we have tested it on four VRoid avatars in Blender, and we don't print ourselves. I don't know how the joints behave on your printer and material. That is what I would love to learn. If you print the kit, an honest opinion and a photo would help us a lot, also if something does not fit. If you show it, please say you got it for free.

Print the Fit test strip first: every printer is different.

Thijs
Dortus, dortus.com
```

---

## DM D1: AbaKat (VRChat-avatarmaker met een printversie bij elk model)
- **Waar:** "Megumin 2.0 (VRChat Avatar w/ Facetracking) ... (And a Bonus Rig for 3D Printing)" op https://abakatvt.gumroad.com/l/megumin2, met de zinnen "blend file containing a rigged Megumin model that can be used for 3D printing", "You can pose the mesh and export it as an STL" en "Half the work of 3D printing is already done" (GEZIEN). Ook "Sameko Saba ... + Bonus 3D Print Model" op https://abakatvt.gumroad.com/l/saba ("Comes with bonus pre supported 3D printable model of Saba", GEZIEN).
- **Waarom:** de beste match die we vonden. AbaKat levert al een geriggd Blender-model om te printen; dat is precies waar Pro mee begint. Een beweegbare printversie bij een avatar is iets wat hij zijn kopers erbij kan geven.
- **Zwak punt:** **geen openbaar mailadres.** Zijn linktree (https://linktr.ee/abakat.vt) zegt: "Looking to commission me for your VRChat Avatar? DM on Twitter" (https://x.com/AbaKat_VT) of Fiverr. Er staat in de repo geen X-account van Dortus (grep, GEZIEN). **Alleen versturen als de hoofdchat een X-account van Dortus heeft; anders vervalt D1.** Of AbaKat zelf print, staat nergens (GOK: nee, hij maakt het bestand).
- **Ontdubbeld:** "abakat" niet in `commercie/`, `organisatie/`, `berichten/` (grep, GEZIEN).

```
Hi Aba! I saw that Megumin 2.0 comes with a rigged Blender file for 3D printing, so buyers can pose her and export an STL. Really nice extra.

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure: a hinge at every elbow and knee and a ball joint at the shoulders, hips and neck, with the clearance you set in mm. So the figure keeps moving after printing.

Would you like a free license to try it on one of your models? https://duinhouwer8.gumroad.com/l/click-joints-pro/[CODE]
No obligation. Honest note: we tested it on four VRoid avatars, never on your models, and we don't print ourselves. If you or a buyer prints one, I'd love to see a photo. If you show it, please mention you got it free.

Thijs, Dortus (dortus.com)
```

---

## Afgevallen deze run (niet opnieuw proberen)
- Al gemaild of al afgevallen: NemoDingo, nianhere, 20nik, ShortQuickTech, Prisma Sinclair, KawaKit, Sakika (al in `bundel-2026-11-29-codes.md`), Ullaiin (al gemaild), Keelan Jon, Ace Gamer.
- Geen openbaar adres: Local Floof (Novabeast-beeld op MakerWorld; bovendien de soort van een ander), draconvrc, Memorest, Finn_128 (alleen MakerWorld), welbot (alleen Bluesky), SaltSculpt (alleen Patreon), limona echo, vroid2502 (liet zijn figuur printen bij pixivFACTORY, heeft zelf geen printer).
- Past niet: PrintedOnSmile (maakt opblaasbare VRChat-avatars, geen prints), Stallion Studio Limited (opdrachtbedrijf, kanaal 3 jaar stil), NikkiRei (VTuber onder een management, geen eigen adres), FurryGon (fanmodellen van andermans personages, deels 18+), trend3d-achtige printdiensten buiten Japan niet gevonden.

Zoekroute (curl, ma 7 dec 18:55 tot 19:10 NL): YouTube-zoeken 25 zoekopdrachten (Engels en Japans), MakerWorld-zoek-API 14 zoektermen, Gumroad-zoek-API 14 zoektermen, kanaal-, linktree- en Gumroad-profielen per kandidaat.
