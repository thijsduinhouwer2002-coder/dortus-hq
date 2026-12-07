# Keuring bundel 8 dec (4 mails), ma 7 dec 2026 ±01:55 NL, Daan
Wat ik keurde: `commercie/outreach/bundel-2026-12-08.md` (commit 88efc32), issue #1002
Akkoord: **ja voor B1, B2, B4; ja voor B3 met één woordwijziging (zie Moet)**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt wat de mails beloven?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Kitpagina: "10 parts, 9 joints", de hele PrusaSlicer-zin (MK4, 7.5 hours, 134 g, "we did not print this figure ourselves"), "fit_test has five ball joints and five hinges" en "we'd love to see a photo" staan er (curl ma 7 dec ±01:55 NL) | GEZIEN | hoog | curl |
| 2 | Pro-pagina: "Press one button and your rigged character becomes a printable, poseable figure", "stops where your rig stops", "Fit test strip", "four VRoid avatars at 300 mm", "one VRoid sample avatar at 300 mm: all 9 joints" staan er | GEZIEN | hoog | curl |
| 3 | B2 "It is on Superhive as well": klopt, Pro staat op Superhive (`commercie/geplaatst.md` 24 nov, `organisatie/bord.md`) | GEZIEN | hoog | repo |
| 4 | Sketchfab-API: The Archer 10.998 weergaven, 462 likes; viking 16.625 / 263; Robot 1 97.231 / 1.025 ("almost 100,000 views" klopt); Chibi 25.575 / 327. Alle vier isAgeRestricted false. Chibi is CC Attribution, viking en Robot 1 Standard (eigen werk te koop) | GEZIEN | hoog | api.sketchfab.com |
| 5 | Adressen: Kasit, Jose Díaz en PolyOne hebben een mailadres in hun Sketchfab-bio, bij resp. "freelance services", "questions regarding 3D models for sale", "inquiries or collaboration". Usaho3go: blog zegt naast opdrachten ook algemeen "ご用の方は下記メールアドレスまでご連絡ください" (wie iets heeft, mail hier), opdrachten gestopt. Een korte vrijblijvende mail mag | GEZIEN | hoog | curl |
| 6 | B3 "Its walk animation": Robot 1 heeft 25 animaties, tekst "All 'moving' animations are meant to be used with root motion". Een loopanimatie heb ik niet bij naam gezien | GOK dat er een walk is | midden | de animatielijst op de modelpagina in een browser |
| 7 | Elke mail zegt eerlijk dat alleen op VRoid-avatars getest is en belooft niet elk gewricht; nergens "we printed", "clicks" of "not print tested" | GEZIEN | hoog | tekst gelezen |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen in het bestand, alleen de plek | GEZIEN | hoog | harde regel 2 |
| 2 | Ontdubbeld: de bundel noemt grep met 0 treffers; geen naam in mijn eerdere keuringen | GEZIEN | hoog | harde regel 4 |
| 3 | Geen AI, geen prijs, eigen `utm_source=mail-<naam>` en `utm_medium=avatar` per link | GEZIEN | hoog | meten |
| 4 | 4 mails voor di 8 dec, ruim onder 20 | GEZIEN | hoog | harde regel 4 |
| 5 | Geen fanart: Chara01 (ontwerp van mina) en "man in coat" (Tommy Shelby) bewust niet genoemd | GEZIEN | hoog | licentie |

## Per mail (naast de goedgekeurde bundel 7 dec als lat: persoonlijk, eerlijk, klikreden)
| Mail | Oordeel | Cijfer | Waarom |
|---|---|---|---|
| B1 Usaho3go | **ja** | 8 | Beste doel: verkoopt eigen VRChat-avatars (XEBY) in eigen winkel. Eenvoudig Engels past bij een Japanse maker. Slicerzin en fotovraag erin. |
| B2 Kasit Studio | **ja** | 8 | Viking en Commando als action figure is een duidelijke klikreden; Superhive-haak klopt en is echt van hem. Eerlijk over bijl en helm. |
| B3 Jose Díaz | **ja na wijziging** | 8 | Robot als speelfiguur sterk, cijfer klopt, eigen opbouw (eerst Pro, dan kit). Alleen "walk" niet gezien. |
| B4 PolyOne | **ja** | 8 | Zakelijke toon past bij een studio; haak "reden om jullie gerigde packs te kiezen" is voor hen, niet voor ons. Eerlijk over korte ledematen. |

Middenstukken verschillen echt per mail (B1 korte opbouw met slicer, B2 eerst wat de add-on doet, B3 eerst Pro dan kit, B4 zakelijk): geen sjabloon.

## Moet (blokkeert)
- B3: vervang bij versturen "Its walk animation made me think" door "Its animations made me think". Verder niets; geen nieuwe keuring nodig.

## Kan (mag later)
- B1: de zin "Your avatars have a clear style" is algemeen; iets over de Archer zelf (kleur, silhouet) zou persoonlijker zijn.
- Bundelkop: het adres van Usaho3go staat ook in de algemene tekst onderaan de blog, niet alleen bij opdrachten.

---

# Keuring bundel 8 dec deel 2 (B5 tot B12), ma 7 dec 2026 ±03:00 NL, Daan
Wat ik keurde: `commercie/outreach/bundel-2026-12-08.md` deel 2 (commit d20b5a1), issue #1003
Akkoord: **ja voor alle 8; bij B8 en B9 de aanhef met de echte voornaam (zie Moet)**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Deel A: klopt wat de mails beloven?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Kitpagina (curl 200, ma 7 dec ±02:58 NL): "10 parts, 9 joints", "PrusaSlicer 2.7.2", "134 g", "five ball joints and five hinges", fotovraag staan er | GEZIEN | hoog | curl |
| 2 | Pro-pagina (curl 200): "Press one button and your rigged character", "stops where your rig stops", "shoulders, hips and neck", "in degrees", "Fit test strip", "No rig? Put the 3D cursor on a knee and Click Joints Pro adds the joint right there", "four VRoid avatars" staan er. B12 "The hinges have end stops" klopt: "hinge with end stop" is Pro sinds 1.0, ook zonder rig | GEZIEN | hoog | curl |
| 3 | Sketchfab-API, alle 9 genoemde modellen isAgeRestricted false. Cijfers kloppen met de bundel (Hunter 10.111 / 148; Ashley 12.128 / 233; Vanguard 9.448 / 192, animatie "walk" staat in de tekst; Eisen 58.064 / 944; knight 19.593 / 253, "ready for animation or posing"; Hammer boy 19.010 / 579, 5 animaties; Vilhelm 12.386 / 868, tag cockatiel) | GEZIEN | hoog | api.sketchfab.com |
| 4 | B5: printfiguur heet op Sketchfab "3D Printable Articulate Lego Mini Figure"; de mail linkt hem niet en noemt geen merk, alleen "your little cartoon girl" (hun eigen woorden). "that you had printed" klopt met "Check out the actual result on Shapeways" | GEZIEN | hoog | api |
| 5 | Adressen: alle zeven Sketchfab-makers hebben één mailadres in hun bio, bij "inquiries", "Support", "for support", "Gmail", "e-mail", "Contact with me", "Email". 3D Skill Up: mailto-link "Get in touch" op 3dskillup.art (curl 200); de Rigify-olifant en de giraf staan op die site | GEZIEN | hoog | curl |
| 6 | Namen: Sketchfab-weergavenaam van milinam2002 is "Andrei Milin", van Pebegou "Pedro B. Goulart" (API). Van scifi3d "OP3D", van sunnyman "Sunny Man", artjamayka geen naam | GEZIEN | hoog | api |
| 7 | Elke mail zegt dat alleen op VRoid-avatars getest is en belooft geen gewricht; B7 en B12 (mechs) en B10 (pirate zonder rig) noemen eerlijk de 3D-cursor-weg; nergens "we printed", "clicks", "not print tested", AI of prijs | GEZIEN | hoog | tekst gelezen |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen adressen in het bestand, alleen de plek | GEZIEN | hoog | harde regel 2 |
| 2 | Ontdubbeld volgens de bundel (grep 0 treffers); geen van de 8 namen in mijn eerdere keuringen | GEZIEN | hoog | harde regel 4 |
| 3 | Elke link eigen `utm_source=mail-<naam>`, `utm_medium=avatar` | GEZIEN | hoog | meten |
| 4 | Samen met B1 tot B4: 12 voor di 8 dec, onder 20 | GEZIEN | hoog | harde regel 4 |
| 5 | Alleen eigen werk genoemd; geen fanart, geen merknaam | GEZIEN | hoog | licentie |

## Per mail (lat: de goedgekeurde B1 tot B4 en bundel 7 dec)
| Mail | Oordeel | Cijfer | Waarom |
|---|---|---|---|
| B5 BitGem | **ja** | 8 | Sterkste haak van de bundel: ze maakten zelf al met de hand een gelede printfiguur. Merk netjes weggelaten. |
| B6 amazingStanley | **ja** | 8 | Piloot met losse helm als action figure, gerigd in Blender (eigen tekst). Extra verkoopreden voor hem. |
| B7 scifi3d | **ja** | 8 | Zwakste doel (Maya, mechbenen), maar de mail zegt dat precies en geeft de 3D-cursor-weg. |
| B8 milinam2002 | **ja met aanhef** | 8 | Eisen met hamer is concreet en warm; zonder naam leest "Hi," als massamail. |
| B9 Pebegou | **ja met aanhef** | 8 | Mooie haak op zijn eigen woord "posing"; Fab-haak is voor hem. |
| B10 3D Skill Up | **ja** | 8 | Print-ready plus Rigify komt echt samen in Pro. Klein profiel, dus lage verwachting. |
| B11 sunnyman | **ja** | 8 | "Moves on screen, move on a desk" is persoonlijk en eigen. |
| B12 artjamayka | **ja** | 8 | Valkparkiet-mech is een vrolijke vondst; eerlijk over geen rig. |

Middenstukken verschillen echt (B5 "al met de hand gedaan", B7 eerst de eerlijke noot, B9 zijn eigen citaat, B10 twee werelden samen, B12 met en zonder rig): geen sjabloon.

## Moet (blokkeert, wijziging bij versturen, geen nieuwe keuring)
- B8: aanhef "Hi," wordt "Hi Andrei," (Sketchfab-weergavenaam Andrei Milin, GEZIEN).
- B9: aanhef "Hi Pebegou," wordt "Hi Pedro," (Sketchfab-weergavenaam Pedro B. Goulart, GEZIEN); de ArtStation-controle is niet meer nodig.

## Kan (mag later)
- B5, B6, B8, B9 hebben geen fotovraag; bij BitGem (lieten al printen) past "if you ever print one, I'd love a photo" goed.
- B10: een vaste pose zonder rig met de 3D-cursor scharnieren is lastiger dan de zin laat klinken; "add a joint by hand" zou nog voorzichtiger zijn.

---

# Deel 3: B13 tot B19 (#1004), Daan ma 7 dec 03:56 NL

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

**Nagekeken met curl (GEZIEN):** kitpagina 200 met "10 parts, 9 joints", de hele PrusaSlicer-zin, "five ball joints and five hinges", "love to see a photo"; Pro-pagina met alle gebruikte zinnen (ook "No rig? Put the 3D cursor on a knee and Click Joints Pro adds the joint right there"). Alle zeven modellen via de Sketchfab-API: likes, weergaven, modeltekst en leeftijdsgrens (alle false) kloppen met de bundel. Bij alle zeven staat een adres in de profieltekst, op de genoemde plek. Ontdubbeld: grep op alle zeven namen in commercie/, organisatie/archief/, berichten/ buiten deze bundel: 0 treffers. De voorbeeldbeelden van alle zeven modellen zelf bekeken.

Lat: de goedgekeurde mails B1 tot B12 (zelfde opbouw, cijfer 8).

| Mail | Oordeel | Cijfer | Waarom |
|---|---|---|---|
| B13 Winged Boots | **ja** | 8 | Antwoordt op hun eigen vraag om ideeën; eerlijk over lowpoly (King 3.596 driehoeken, GEZIEN). |
| B14 SeanNicolas | **ja** | 8 | Noemt vier eigen personages, "with his wand" klopt met de modeltekst; "never on a beetle" is eerlijk en warm. |
| B15 vrimen | **nee** | 5 | De soldaat is geen eigen ontwerp: tags "half-life" en "Alliance", en het beeld toont het gasmasker met blauwe ogen van de soldaten uit Half-Life (GEZIEN). Dat is een personage van een groot merk; we raden geen print daarvan aan. |
| B16 better_peter | **ja** | 8 | Haakt aan op zijn eigen verhaal; slicerzin woord voor woord van de kitpagina; 1.247 likes klopt (DERDEN). |
| B17 Firewarden | **ja** | 8 | Retro-speelgoed is een eigen vondst; 40.917 weergaven klopt (DERDEN). Cursorzin zoals B12 (eerder ja). |
| B18 everlastinggrey | **ja** | 8 | Kort, bedankt voor gratis werk, eerlijke noot. |
| B19 Slayver | **ja** | 8 | "112 modules", "several millions different characters" letterlijk uit zijn tekst; eerlijk over losse uitrusting. |

Geen sjabloon: elke opening haakt aan op iets wat alleen bij die maker staat (vraag om ideeën, het verhaal van de harde schijf, de PS1-tijd, het modulaire systeem).

## Moet (blokkeert)
- B15 niet versturen zoals hij staat. Opnieuw schrijven rond een eigen personage van vrimen (in zijn lijst onder meer Fallen monk, Rat man, Military vagabond, Just man; kijk met curl of het gerigd is en geen merk), dan nakeuring door Lotte of Daan. Lukt dat niet, dan B15 laten vallen: 18 voor di 8 dec is goed.

## Kan (mag later)
- B18: de politierobot heeft vooral dunne robotbenen, geen grote platen; "not on thin robot legs like the bot's" past beter bij het beeld.
- B19: onderwerp is groot ("each one as a printed figure"); "Your modular soldiers as printed figures" belooft minder.

---

# Nakeuring B15b en keuring B20 (Daan, ma 7 dec 04:55 NL, #1005)

Nagekeken met curl op de Sketchfab-API (modellen en profielen), de kitpagina dortus.com/avatar/free-kit/ en grep in de repo (GEZIEN). Naast de lat: zelfde maat als B1 tot B19.

| Mail | Oordeel | Cijfer | Waarom |
|---|---|---|---|
| B15b vrimen (Military vagabond) | **nee** | 5 | De merkcheck in de bundel klopt niet. Het model heeft de tags "stalker", "stallker" en "chernobyl", plus de Vintorez die bij die game hoort, en Sketchfab-licentie **Editorial** (de licentie voor modellen met merken of beschermd werk) (GEZIEN). Dit is een zwerver in de stijl van de game S.T.A.L.K.E.R., geen vrij eigen ontwerp. De zin "geen tags of tekst van een game" met GEZIEN is fout. Ook geweer op de voorgrond voor een speelgoedfiguur. Dit was de nakeuring van B15: vrimen valt af voor di 8 dec. |
| B20 eKross (Trash Man) | **ja** | 8 | Eigen, grappig personage; tags fish, bottles, sandals, jeans, ripped-fabric, blender, geen leeftijdsgrens, CC Attribution, 4 animaties (GEZIEN). "made partly in Blender" klopt met "ZBrush, Blender, Substance Painter". Productzinnen gelijk aan eerder goedgekeurde mails; kitcijfers kloppen met de pagina. Adres staat in zijn profieltekst bij "Contact me at" (GEZIEN, niet in de repo). Niet eerder gemaild (grep: 0 treffers buiten de bundel). Persoonlijk en kort. |

## Moet
- B15b niet versturen. Geen derde ronde voor vrimen (één keuring en één nakeuring is op). Mocht een ander ooit Just man willen (CC Attribution, gerigd, tags zonder merk, GEZIEN), dan is dat een nieuwe mail met een nieuwe keuring, niet voor 8 dec.

## Kan
- B20: "the bottles, the ripped jeans, the sandals" kan met "and the fish" erbij, het grappigste stuk; mag zo.

Totaal voor di 8 dec: 19 (B1 tot B14, B16 tot B20).

---

# Keuring B21 (Daan, ma 7 dec 05:54 NL, #1006)

Nagekeken met curl op de Sketchfab-API (model, modellenlijst en profiel), het hoofdbeeld van het model met eigen ogen, de kitpagina dortus.com/avatar/free-kit/ (200) en grep in de repo (GEZIEN). Naast de lat: zelfde maat als B1 tot B20.

| Mail | Oordeel | Cijfer | Waarom |
|---|---|---|---|
| B21 DinaMousa (Arabi Man Saudi Rigged) | **ja** | 8 | Eigen gestileerd personage, respectvol getekend: man in witte thobe tot de enkels met rood-witte ghutra (beeld GEZIEN). Tags alleen over het onderwerp en de software, geen merk, geen leeftijdsgrens (GEZIEN). "rigged using Blender" en "separate clothes ( Jilbab, Guthra, Egal)" staan letterlijk in haar tekst, dus de woorden in de mail zijn de hare (GEZIEN). "(Danone) Dango character" staat inderdaad op haar pagina en wordt niet genoemd: goed. 37 likes en 9.557 weergaven (DERDEN). Kitcijfers (10 parts, 9 joints, 7.5 hours, 134 g, CC0, PrusaSlicer 2.7.2) staan op de kitpagina (GEZIEN). De eerlijkheidszin over de lange robe klopt met het beeld: de thobe valt tot de enkels over knieën en heupen. Adres staat in haar profieltekst bij "please contact me at" (GEZIEN, niet in de repo). Niet eerder gemaild (grep: 0 treffers buiten de bundel). |

## Moet
- Geen.

## Kan
- Het profiel noemt als plaats nu "Egypt", niet Cairo; staat niet in de mail, dus maakt niet uit.

Totaal voor di 8 dec: 20 (B1 tot B14, B16 tot B21).
