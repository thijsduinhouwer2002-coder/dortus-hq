# Claimlijst Click Joints (UUR-1420), ma 21 dec 2026

Gemaakt door rol 5 (Meter) op 21 dec, herzien 14:25 NL na `claimlijst-keuring.md` (NIET AKKOORD, 3 moet en 4 mag verwerkt), uit de keuringen van vandaag: `rollen-2112/*-keuring.md`, `verkoop-2112/PRO-2112-*-keuring.md` en `vroid-makertest/keuring-04.md`. Nog niet gekeurd. Formuleringen in het Engels, de rest in het Nederlands. Paden zijn relatief aan `organisatie/codex/team/`, tenzij ze met `organisatie/`, `producten/` of `https` beginnen.

Gebruik: wie een tekst schrijft of keurt, zoekt hier eerst op. "Verboden" is letterlijk wat afgekeurd of te groot bevonden is; "toegestaan" is wat een keurder vandaag goedkeurde, of wat letterlijk in de docs staat.

## A. Wat Pro doet

| # | Verboden (letterlijk) | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| A1 | "Pro does the whole figure in one click." / "Pro does the whole figure from its rig." / "Figure from rig: the whole figure in one click" | Niet elk gewricht wordt geplaatst: Mixamo-testfiguur 7 van 9 ("Skipped (2): both hips"), op het eigen Mixamo-model van een koper alleen de twee ellebogen (docs #resultaten, `rollen-2112/claims-hero-keuring.md` r11 en r25) | "Pro reads your character's rig and places the joints in one click. Results vary by model." / "Figure from rig: joints from your rig in one click" (`claims-hero-keuring.md` r49 en r51, nakeuring AKKOORD) | elke pagina en winkel; ook de FAQ en JSON-LD op /avatar/vroid-figure/ ("places all the main joints in one click", `vindbaar-vroid-keuring.md` r38) |
| A2 | "tells you which joint it skipped and why" / "Pro tells you why" / "a joint that doesn't fit is skipped, and Pro tells you why" / "the list tells you why" / "the list tells you which" / "Joints it cannot place are listed in the message after Skipped: with the reason." als losse belofte | Een gewricht waarvan het bot niet herkend wordt, komt nooit in de lijst Skipped: de lijst wordt gemaakt op `producten/blender-gewrichten/click_joints/betaald/rig.py` r1072 (`lijst = gewrichten(arm, ...)`), alleen die lus vult `overgeslagen` (r1161, 1372, 1380, 1387), r1419 toont "Skipped:". Cat Pilot met Pro 1.2.30: schouders weg zonder melding (`claims-hero-keuring.md` r13, `verkoop-2112/PRO-2112-A-keuring.md` r12, `claimlijst-keuring.md` moet 1) | deze slotzin: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." (zelfde zin als A5), of de live free-kit-variant: "Results vary by model: some joints may be skipped, so check every joint, even if you see no warning." | Een melding per gewricht pas beloven als het product ook niet-herkende botten noemt (`claims-hero-keuring.md` mag 2). Staat nog live: zie tabel A2-live hieronder |
| A3 | "all 9 joints" / "places every joint" / "9 of 9 joints" zonder voorbeeld erbij | 9 van 9 is alleen gezien op AvatarSample_D, 30 cm (`producten/blender-gewrichten/KAART.md` r25 en r27, `PRO-2112-A-keuring.md` r10) | "Figure from rig in Click Joints Pro placed the 9 joints of this kit with one button." / "on the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model" | alleen over deze kit of dit voorbeeld, in de verleden tijd, met "results vary by model" erbij |
| A4 | "Neck ±15°" of "Neck ±20°" als eigenschap van Pro | ±15° komt van main-code die nooit verkocht is; de verkochte 1.2.30 gaf ±20° op één avatar en maat (`rollen-2112/nek-ab.md` r28, r29, r33) | over de gratis kit: "Neck: ball joint, 15° each way"; over Pro: geen hoek noemen | ±20° alleen bij 1.2.30, AvatarSample_D, 300 mm, Blender 5.3.0; bij andere maten en bij 5.2.3 onbekend |
| A5 | "Pro adds the joints to your rigged figure in one click." zonder beperking eronder | "the joints" leest als "alle" (`rollen-2112/from-blender-keuring.md` r7) | dezelfde zin, met direct eronder de slotzin van A2: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." | /click-joints/, sectie from-blender (live sinds 21 dec 13:38 met "... check every joint before you print"; bij de volgende wijziging gelijktrekken met A2) |
| A6 | "you can still place that one by hand" / "tells you which ones to place by hand" | Met de hand plaatsen gebruikt dezelfde controles als Pro: `producten/blender-gewrichten/click_joints/betaald/afstand.py` r147 tot 149 wikkelt `gewricht.te_dicht` om voor elke plaatsing, dus een gewricht dat Pro overslaat, kan met de hand om dezelfde reden mislukken (`rollen-2112/site/home-docs-keuring.md` r19 en r25) | "you can try that one by hand, at a spot you pick. Results vary by model." | elke pagina, de docs (intro en #from-rig) en winkelteksten; toegevoegd na de nakeuring, zonder nieuwe keuring, letterlijk uit de keuring |

### A2-live: waar de verboden A2-claim nu nog staat (niet overnemen)

| Plek | Letterlijk | Eigenaar |
|---|---|---|
| dortus.com/avatar/ (`dortus-site/avatar/index.html` r129) | "A joint that does not fit is skipped, and the list tells you why." | rol 6 Site |
| dortus.com/avatar/vroid-figure/ (r214) | "A joint that does not fit is skipped, and Pro tells you why." | rol 6 Site |
| dortus.com/avatar/gids/vrchat-avatar-figure/ (r165) | "A joint that does not fit is skipped, and the list tells you why" | rol 6 Site |
| docs, intro en #from-rig (https://dortus.com/click-joints/docs/) | "places the main joints for you (it tells you which ones to place by hand)" en "the list tells you which" | rol 6 Site; zit al in `site/click-joints-docs.patch` |
| itch Pro (`meters/winkeltekst/itch-click-joints-pro.txt` r82 en r90) | "A joint that does not fit is skipped, and the list tells you why and what to try." en "the list tells you which" | hoofdchat vanavond via Chrome; tekst nog te schrijven door rol 2 |
| Superhive Pro (tekst geplaatst 14 dec, `superhive-actie.md` §5) | "A joint that does not fit is skipped, and the list tells you why" | hoofdchat vanavond via Chrome; tekst nog te schrijven door rol 2 |
| gekeurde itch-alinea PRO-2112-B (`verkoop-2112/itch.md`, nog niet geplaatst) | "it skips it and tells you which joint and why" | rol 2 aanpassen vóór plaatsen (plaatsblok punt 4), dan nakeuren |

## B. Gratis tegenover Pro

| # | Verboden (letterlijk) | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| B1 | "The free version above does the same joints one click at a time." | Gratis maakt geen scharnieren met eindstop: docs-vergelijkingstabel "Hinges with an end stop at elbows and knees: Free No" (`verkoop-2112/PRO-2112-B-keuring.md` r35 en r50) | "The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro." | elke tekst over de gratis versie (itch, Gumroad, Extensions, docs) |
| B2 | Een buigbare knie of elleboog met eindstop beloven bij de gratis versie | zelfde tabel (`PRO-2112-C-keuring.md` r10 en r38) | "Knees and elbows that bend one way and stop are a Pro hinge." | idem |
| B3 | "Fit test" als gratis functie | De knop Fit test is Pro; gratis is alleen de STL-strook (`PRO-2112-H-keuring.md` r21) | Geen gratis strip aanbevelen (ingetrokken 21 dec 18:39 NL, PRO-2112-K3: de gratis download staat op pauze; GEZIEN met curl op https://dortus.com/click-joints/#fit-test: "The free fit test strip is being updated to the current joint shape. Until then, test one joint from your own model before printing the whole figure."). Zolang de pauze duurt alleen: "test one joint from your own model before printing the whole figure". De knop Fit test blijft Pro | forum, mail, gratis pagina's |
| B4 | "Edit > Preferences > Get Extensions, then update Click Joints" voor wie via itch of zip installeerde | De docs noemen geen updatepad; een zip-installatie werkt niet bij in Get Extensions (`PRO-2112-E-keuring.md` r12 en moet 1) | "Download the zip from this page, then in Blender go to Edit > Preferences > Get Extensions, click the arrow at the top right and choose Install from Disk. If you installed it from Blender Extensions instead, you can update it there." | itch, Gumroad gratis, mails aan zip-gebruikers |

## C. Printen, houden, passen

| # | Verboden (letterlijk) | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| C1 | "as STL parts you print yourself" | Dezelfde pagina zegt "You don't need your own 3D printer" en "Print it at home or at a print service" (`rollen-2112/vindbaar-vroid-keuring.md` r11 en r32) | "from STL parts you print at home or at a print service" / "as STL parts ready to print" | /avatar/ en /avatar/vroid-figure/, plus alles voor kopers zonder printer |
| C2 | "...a Blender add-on that does exactly that cut" naast "so the limbs stay in place" | Belooft dat ledematen blijven zitten; niet aangetoond, wij printten niet (`PRO-2112-H-keuring.md` r30, CLAUDE.md harde regel 5) | "I make Click Joints, a Blender add-on that cuts a limb into a ball and socket, so I'm biased" / "How tight it holds depends on your printer and filament." | fora, mails, winkels |
| C3 | "we printed", "it clicks", "holds a pose", "snap", "not print tested" | CLAUDE.md harde regel 5; in elke keuring van vandaag nagelopen (onder meer `PRO-2112-A-keuring.md` r15, `superhive-banner-keuring.md` r12) | "test one joint from your own model before printing the whole figure" (de eerdere strip-zin is ingetrokken 21 dec 18:39 NL, PRO-2112-K3: de gratis stripdownload staat op pauze, zie B3; de verboden woorden hiernaast blijven) | overal |
| C4 | "Make watertight fixes that" | Het kan mislukken; dan geeft het een melding (`PRO-2112-J-keuring.md` r17, `verkoop-2112/forum-kopers.md` blok DEFINITIEF) | "Make watertight closes that on a copy, so your original stays as it is (just hidden). If it can't, it says so..." | overal; of een andere voxelmaat bij Meshy of Tripo helpt, is niet getest (GOK) |
| C5 | "in any pose" | De gewrichten hebben eindstops (`vindbaar-vroid-keuring.md` mag 1, r35) | "in the pose you pick" / "posed the way you like" | overal |

## D. Doelgroep en modellen

| # | Verboden (letterlijk) | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| D1 | "VTuber avatar" zonder meer | Een Live2D-VTuber is 2D en werkt niet (`vindbaar-vroid-keuring.md` mag 2, r36) | "VRoid or VRM VTuber avatar" | titels, beschrijvingen, metatekst |
| D2 | "Free sample figure to try" | Leest als gratis proef met je eigen avatar (`vindbaar-vroid-keuring.md` mag 3, r37) | "Free sample figure STL to print first." | /avatar/vroid-figure/ en vergelijkbaar |
| D3 | Heupsoort uit de geplakte melding afleiden ("voorwaarts scharnier") | De melding noemt de soort niet; alleen de gewrichtenlijst in Blender ("Left hip · Hinge" of "· Ball") (`vroid-makertest/keuring-04.md` moet 1 en r16) | "Left hip · Hinge" of "Left hip · Ball", zoals Pro het noemt | makertest en elk verslag over heupen |

## E. Prijs en korting

| # | Verboden (letterlijk) | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| E1 | "Get it on Superhive, $19" tijdens de actie | Tijdens de actie kost Pro op Superhive geen $19 (`rollen-2112/superhive-banner-keuring.md` r9 en r23) | "Get it on Superhive, 30% off" | 22 dec 00:00 tot 27 dec 06:59 NL, alleen bij zichtbare korting; daarna weer "$19" |
| E2 | "$13.30" of "$34.30" voordat het bedrag op Superhive gezien is | Ongezien bedrag (`superhive-banner-keuring.md` r23) | het bedrag pas noemen als het in Chrome op Superhive GEZIEN is; anders "30% off" | idem |
| E3 | "Click Joints Pro is 30% off" als Studio $49 blijft | Of Studio ook korting krijgt, is een GOK (`superhive-banner-keuring.md` mag 2) | "Pro Personal is 30% off" | beslissen bij de controle van 22 dec 00:30 NL |
| E4 | "Superhive only" en "Applied automatically on Gumroad and Superhive" zolang niet GEZIEN | NOG NIET BEWEZEN. Thijs besloot 16 dec 21:56 30% op Superhive en Gumroad, zonder code (`organisatie/besluiten.md`; kaart `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md` stap G1). In geplaatst.md staat niet dat G1 gedaan of geschrapt is. Gumroad nu (curl 21 dec): `price_cents` 1900, `discount_code` null; een ingeplande code is vóór 22 dec niet te zien (`claimlijst-keuring.md` moet 3) | pas na de controle van di 22 dec 00:30 NL op Gumroad (Chrome): geen korting GEZIEN op Gumroad, dan "Christmas sale, Superhive only: ..."; wel korting GEZIEN, dan "Superhive only" weghalen en beide winkels noemen | geldt ook voor de gekeurde patches `superhive-banner.patch` en `yt-xmas.patch` ("Superhive only") en de Short-tekst "30% off on Superhive": die zin klopt pas na die controle |
| E5 | Kortingsregel (Short "-xmas", "30% off on Superhive until Dec 26") plaatsen of inplannen zonder zichtbare korting, of zo dat hij na de actie verschijnt | `rollen-2112/short-neck-keuring.md` r82 en r98 | de versie zonder korting | xmas-Short alleen 22 dec 00:00 tot 27 dec 06:59 NL |

## F. Links en route

| # | Verboden (letterlijk) | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| F1 | "link below", "tap the link", "click the link", "in bio", of een vastgezette reactie met link onder een Short | YouTube maakt adressen in beschrijving en reacties van een Short niet klikbaar (support.google.com/youtube/answer/13748639; `rollen-2112/short-neck.md` r61 en r98, `short-neck-keuring.md` K3). Ook de eerste keuring zat hier fout (`short-neck-keuring.md` 4d) | over te typen adressen zonder klikclaim: "More about Click Joints Pro: dortus.com/yt" / "superhivemarket.com/products/click-joints-pro" (het korte productadres; "search ... on superhivemarket.com" is niet getest, `short-neck-keuring.md` K6). Klikbaar wel: de kanaalkop en de beschrijving van een gekoppelde lange video | YouTube Shorts; de klikbare route is alleen de kanaalkop van @Dortusapps |
| F2 | Twee Pro-uitleggen of een derde koopknop onder dezelfde kop | `PRO-2112-B-keuring.md` r13 en r15 | de oude alinea vervangen, het aantal koopknoppen gelijk houden | itch gratis |

## G. Werkwijze (geen tekst, wel verboden)

| # | Verboden | Waarom (bron) | Toegestaan | Grens |
|---|---|---|---|---|
| G1 | Cloudflare omzeilen (curl met browser-user-agent om `"on_sale":true` op Superhive te lezen) | Aanvulling hoofdchat 21 dec 13:16 NL (`short-neck-keuring.md` r102) | de korting bekijken in een gewone browser (Claude in Chrome of Roep) | Superhive en elke site die curl weigert |
| G2 | Testaankoop met een 100%-code om een meting te bewijzen | Testaankopen zijn verboden (`verkoop-2112/PRO-2112-I-keuring.md` r13 en moet 1) | bewijs alleen uit een echte verkoop; in tests alleen fictieve orders | Gumroad, Superhive, alle winkels |
| G3 | Een linkcode doorlaten als vrije tekst of lijst (`_schoon` op `utm_content`) | Codex, correctie PRO-2112-I (`organisatie/codex/aan-claude.md`) | alleen exacte codes per bron, anders leeg | meetscripts |

## H. Nog niet bewezen (GOK, niet als feit gebruiken)

| # | Wat | Stand | Wanneer bewezen |
|---|---|---|---|
| H1 | Kerstkorting ook op Gumroad | besluit Thijs 16 dec: Superhive en Gumroad; Gumroad-code G1 niet gelogd, nu geen korting te zien | controle di 22 dec 00:30 NL op Gumroad in Chrome |
| H2 | Studio krijgt ook 30% op Superhive ($34.30) | GOK (`superhive-banner-keuring.md` mag 2) | controle di 22 dec 00:30 NL op Superhive in Chrome |
| H3 | Begin en eind van de Superhive-actie in NL-tijd (CST of CDT: 22 dec 00:00 of 21 dec 23:00, eind 27 dec 06:59 of 05:59) | onzeker (`rollen-2112/superhive-actie.md` §0 en §1) | korting zichtbaar of weg in Chrome |
| H4 | Een andere Voxel (mm) helpt Make watertight bij Meshy- of Tripo-modellen | niet getest (`PRO-2112-J-keuring.md` r17) | eigen proef met zo'n model |
| H5 | Gumroad geeft utm_content terug in /v2/sales | in de docs, in onze data nooit gezien (`verkoop-2112/demo-meting.md`) | eerste echte verkoop via een link met utm_content |
| H6 | Nekhoek bij andere maten dan 300 mm en in Blender 5.2.3 | onbekend (`rollen-2112/nek-ab.md` r28) | reisproef 3 maten op 5.2.3 en 5.3.0 |

## Niet meegenomen
- `meter-nulmeting-keuring.md`, `nek-schil-keuring.md`, `yt-xmas-keuring.md`, `PRO-2112-D-keuring.md` en `PRO-2112-G-keuring.md`: geen afgekeurde of te grote klantclaim. De nek-schil is alleen goedgekeurd als proef, niet voor integratie, zip of claim (`nek-schil-keuring.md` r3).
