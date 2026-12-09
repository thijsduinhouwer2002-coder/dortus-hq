# Testprint figuur met onze gewrichten: offertes (9 dec)

Status: **OFFERTE OPGEHAALD, wacht op ja/nee van Thijs** (besluit 8 dec: hooguit 60 euro incl. verzending). Niets besteld.

## Echte offerte JLC3DP (GEZIEN, hoofdchat, wo 9 dec 02:50 NL)
Geupload op jlc3dp.com/3d-printing-quote (bestaand JLC-account, ingelogd): de 10 delen van `printkit-d-30cm` plus de 4 fit-test-delen van 0,20 mm. Maten kwamen goed binnen (hoofd 65 x 46 x 43 mm, 47,29 cm3).
| | |
|---|---|
| 14 delen, 9600 Resin wit, standaard 3 dagen | **$25,00** (hoofd $4,30, romp $11,06, de rest $0,32 tot $1,03 per deel) |
| Verzending NL, 0,5 kg (jlc3dp.com/shipping) | EuroPacket $15,83 (4 tot 8 werkdagen); FedEx Express DDP $22,20 (3 tot 6 dagen, invoerrechten en btw inbegrepen); Global Standard $12,19 (10 tot 12 dagen) |
| **Totaal** | **$40,83 met EuroPacket, of $47,20 met FedEx DDP (btw inbegrepen)**. In euro ongeveer 35 tot 41 euro (GOK, koers). Bij EuroPacket kan er nog btw bij komen (GOK) |
| Waarschuwing JLC | hoofd en romp: "Thin walls detected", risico op vervorming; bij bestellen moet je "Yes, I will take the risks" kiezen |

Advies hoofdchat: FedEx DDP, $47,20, onder de grens van 60 euro en geen verrassing bij de deur. Bestellen doet Thijs zelf (betaling), of zegt ja en laat het de hoofdchat in het winkelmandje klaarzetten.

Gemaakt di 8 dec 23:30 door de testprint-agent.

## 1. Het model

**De gratis VRoid-kit, 30 cm** (AvatarSample_D, CC0, Printables 1944474). Alle 9 gewrichten van Click Joints Pro: scharnieren in ellebogen, knieën en heupen, kogels in nek en schouders, speling 0,2 mm. De STL's staan niet in de repo maar in de GitHub-release `printkit-d-30cm`:
https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm

Gemeten met trimesh op de release-bestanden (GEZIEN, 8 dec 23:20):

| Bestand (release) | Volume | Maat (mm) |
|---|---|---|
| AvatarSample_D_Body_torso.stl | 121,6 cm3 | 73 x 46 x 111 |
| AvatarSample_D_Body_head.stl | 47,3 cm3 | 43 x 46 x 65 |
| AvatarSample_D_Body_left_thigh.stl / right | 16,4 cm3 elk | 27 x 28 x 65 |
| AvatarSample_D_Body_left_shin.stl / right | 11,3 cm3 elk | 17 x 40 x 97 |
| AvatarSample_D_Body_left_upper_arm.stl / right | 8,6 cm3 elk | 47 x 26 x 28 |
| AvatarSample_D_Body_left_forearm.stl / right | 3,3 cm3 elk | 70 x 25 x 11 |
| **10 delen samen** | **248 cm3 massief**, 692 cm2 oppervlak | grootste deel 111 mm hoog |
| uit AvatarSample_D_fit_test.zip: fit_ball_0_20_A + _B | 18,0 cm3 | 20 x 20 x 45 |
| uit AvatarSample_D_fit_test.zip: fit_hinge_0_20_A + _B | 8,1 cm3 | 14 x 14 x 34 |

Torso en hoofd zijn samen 68 procent van het volume. Let op: trimesh noemt 5 van de 10 delen "niet gesloten"; dat zagen we eerder ook bij Pro-delen van deze avatar (architectuur.md, toetsen snede) en Pro toetst ze zelf als gesloten. Een printdienst kan bij de upload een waarschuwing geven; dan niet laten "repareren" zonder te kijken.

**Kleiner (15 tot 20 cm) kan niet goed met deze kit.** Schalen naar 60 procent maakt de speling 0,12 mm, en de diensten beloven zelf maar ±0,2 mm (JLC3DP resin, DERDEN, zie onder): de gewrichten zitten dan vast (GOK). Opnieuw maken op 20 cm met `levering/maak_kit.sh ... 20` houdt de speling 0,2 mm, maar op 200 mm zijn de armen van deze avatar te dun voor een scharnier: ellebogen vielen af (GEZIEN in een eerdere proef, `producten/blender-gewrichten/proeven/vroid-avatarsample-d.md`). Een klein figuur met alle 9 gewrichten hebben we niet.

**Goedkopere variant op ware grootte (B):** alleen linkerarm en linkerbeen (left_upper_arm, left_forearm, left_thigh, left_shin: 39,6 cm3, 2 scharnieren) plus het 0,20-paar van de fit test (kogel en scharnier, 26,1 cm3). Samen 66 cm3. Laat zien dat elleboog, knie en kogel klikken, maar geen hele figuur op de foto.

**Materiaal:** resin (SLA). De gewrichten hebben 0,2 mm speling en klikneuzen van 0,25 mm; JLC3DP geeft voor resin ±0,2 mm en een minimale wand van 0,8 mm, voor PLA (FDM) ±0,3 mm en een wand van 1,6 mm (DERDEN, links onder). Onze wanden mogen tot 0,8 mm dun zijn (rood onder 0,8, oranje onder 1,5; architectuur.md), dus FDM bij een dienst valt buiten hun eigen wandregel. Resin is daarom de veiligere keus voor een test (GOK dat het klikt; we beloven niets).

## 2. Diensten en prijzen

Geen enkele dienst toont een echte prijs zonder upload van het model, en Craftcloud weigert curl (403). Daarom: wat GEZIEN is staat erbij, de rest is een schatting met label. Rekensom voor de schattingen: 248 cm3 resin is ongeveer 280 g (dichtheid 1,1 tot 1,2 g/cm3, GOK).

| Dienst | Materiaal | Geschatte prijs incl. verzending NL | Levertijd | Bron | Label |
|---|---|---|---|---|---|
| JLC3DP (China) | 9600 Resin of 8228 Resin (wit) | kit A: 45 tot 75 euro; variant B: 20 tot 35 euro | maken 48 uur, verzending 5 tot 10 werkdagen (GOK) | [9600](https://jlc3dp.com/help/article/photosensitive-9600-resin): "Price: From $0.3", "Build Time: 48H", "Tolerance: ±0.2mm", "Wall Thickness: > 0.8mm"; [8228](https://jlc3dp.com/help/article/photosensitive-8228-resin): zelfde, 48 uur | Startprijs en eisen DERDEN, totaalprijs GOK |
| JLC3DP | PLA (FDM) | niet aangeraden | maken vanaf 72 uur | [PLA](https://jlc3dp.com/help/article/PLA-Plastic): "From $1.00", "±0.3mm", "Wall Thickness: > 1.6mm" | DERDEN |
| JLC3DP | Imagine Black / JLC Black Resin | duurder: startprijs $2,00 en $1,00 per deel | 72 uur | [Imagine Black](https://jlc3dp.com/help/article/Imagine-Black---Photosensitive-Resin), [JLC Black](https://jlc3dp.com/help/article/jlc-black-resin); 40 procent korting op Imagine Black sinds 9 nov 2026 ([nieuws](https://jlc3dp.com/news/imagine-black-resin-3d-printing-discount2026), bedrag niet zichtbaar zonder JavaScript) | DERDEN, prijs GOK |
| Craftcloud (vergelijker, veel Europese printers) | resin en PLA | kit A resin: 50 tot 90 euro; PLA: 25 tot 45 euro | 5 tot 12 dagen (GOK) | craftcloud3d.com gaf 403 op curl | GOK |
| Protolabs Network / Hubs | SLA resin | boven 60 euro (GOK, industrieel tarief) | "ontvang onderdelen in slechts 2 dagen" volgens [hubs.com/nl](https://www.hubs.com/nl/3d-print-service/nederland/) | offerte na upload, prijs niet te zien | GOK |
| Shapeways | resin (o.a. "TGM-7 High Detail Resin") | onbekend | onbekend | [materialen](https://www.shapeways.com/materials) GEZIEN, prijzen alleen na upload | GOK |
| Particuliere printer via Marktplaats (NL) | PLA, laagdikte 0,12 | kit A: 35 tot 50 euro | 1 tot 3 dagen plus post (GOK) | voorbeeldtarief in een verlopen advertentie: "€ 0,04/gram, € 0,25/kwartier printtijd, € 5,00 opstartkosten", "Verzending door heel Nederland mogelijk" ([m2424691438](https://www.marktplaats.nl/v/computers-en-software/3d-printers/m2424691438-3d-printen-ontwerp-op-maat-snel-de-goedkoopste)) | tarief DERDEN, totaal GOK (ongeveer 150 g en 25 uur printtijd) |

Niet gelukt: JLC3DP verzendkosten naar NL (pagina `/shipping` laadt alleen met JavaScript), Treatstock (prijzen alleen na upload), Craftcloud (403).

## 3. Advies

**JLC3DP, 9600 Resin (of 8228, wat goedkoper is in de offerte), de hele kit van 30 cm plus het 0,20-paar van de fit test.** Goedkoopste dienst met resin die onze wand van 0,8 mm officieel aankan, en een hele figuur geeft de printfoto die we voor Bewijs willen. Verwachte prijs 45 tot 75 euro inclusief verzending en btw (GOK). **Valt de offerte boven 60 euro, dan variant B** (linkerarm, linkerbeen en de twee 0,20-proefjes, 20 tot 35 euro, GOK).

Wil Thijs liever binnen een week een print uit NL en is PLA goed genoeg: Craftcloud vergelijken, of een printer via Marktplaats (daar stuurt de hoofdchat het bericht, onder de naam van Thijs, na keuring).

## 4. Wat Thijs of de hoofdchat doet om te bestellen (JLC3DP)

1. Download uit de release `printkit-d-30cm` de 10 bestanden `AvatarSample_D_Body_*.stl`, en `AvatarSample_D_fit_test.zip`; haal uit die zip `fit_ball_0_20_A.stl`, `fit_ball_0_20_B.stl`, `fit_hinge_0_20_A.stl`, `fit_hinge_0_20_B.stl`. Totaal 14 bestanden, alle in mm.
2. Ga naar https://jlc3dp.com/3d-printing-quote (inloggen met een JLC-account; dat maakt Thijs zelf, wij niet) en upload de 14 STL's.
3. Per bestand: techniek SLA, materiaal 9600 Resin (vergelijk met 8228 Resin), aantal 1, geen schuren of verven (geen "sanding", "painting"), eenheid mm, schaal 100 procent.
4. In de opmerking: "Please do not repair, scale or hollow the models. The joints have 0.2 mm clearance; please keep the parts as they are and remove supports carefully from the joint areas."
5. Verzending naar NL: de goedkoopste met track and trace. Kijk naar het eindbedrag **met btw** (JLC rekent EU-btw bij de bestelling, GOK): boven 60 euro, haal dan torso, hoofd, rechterarm en rechterbeen weg (variant B).
6. Na aankomst: eerst de proefjes van 0,20 in elkaar klikken, dan de figuur volgens README (`AvatarSample_D_free_README.txt` in de release). Foto's van de echte print gaan naar Bewijs; eerlijk vermelden dat een dienst het printte en welk materiaal.

Bronnen (allemaal met curl gelezen op 8 dec 2026, 23:00 tot 23:30): jlc3dp.com help-artikelen 9600, 8228, PLA-Plastic, Imagine Black, JLC Black Resin, how-to-place-a-3d-printing-order ("Wall thickness > 1.2mm, Thinnest part ≥ 0.8mm"); jlc3dp.com nieuws juli en november 2026; shapeways.com/materials; marktplaats.nl advertentie m2424691438 (verlopen).
