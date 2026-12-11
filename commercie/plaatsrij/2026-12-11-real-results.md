STATUS: GEKEURD (keuring-2026-12-11-real-results.md, akkoord, kan 2 tot 4 verwerkt). #results LIVE op dortus.com/click-joints 11 dec (site 6f1d7b6, curl GEZIEN, zes beelden 200). Winkels: hoofdchat plaatst. Hoofdchat 11 dec: BOOTH Mixamo-zin vervangen (5987 tekens); Gumroad, Superhive en itch hadden de oude zin niet (curl 0). VRoid-beeld achteraan in Superhive-galerij (2:1 aangevuld met achtergrondkleur, 2160x1080) en als laatste Gumroad-cover; hoofdbeeld onveranderd. Mixamo-rig-beeld alleen op dortus.com (keuze hoofdchat: winkelgalerij toont de sterke uitslag, de zwakke staat met uitleg op de site).

# "Real results": galerij met de uitslagen van de demostraat (11 dec 2026)

**Waarom (geld):** 0 reviews en 0 printfoto's (meter Bewijs, 11 dec). Wie twijfelt of Pro op zijn personage werkt, ziet nu nergens een echte uitslag, met wat wel en niet lukte. De demostraat-test van 11 dec is die uitslag. Effect: GOK.

## Licenties (nagegaan 11 dec)
- **VRoid AvatarSample_D:** CC0. OpenGameArt "VRoid Studio CC0 models": "These models come from the alpha versions of VRoid Studio and were explicitly released by VRoid under CC0" (DERDEN, https://opengameart.org/content/vroid-studio-cc0-models, curl 200). De meta in het VRM-bestand zelf: allowedUserName Everyone, commercialUssageName Allow, modification allow, credit unnecessary (GEZIEN, uit het bestand gelezen). De helppagina van VRoid waar OpenGameArt naar verwijst geeft 403 op curl (niet gezien).
- **"Mixamo"-testfiguur:** geen Adobe Mixamo-personage. Het is een MakeHuman-lichaam (CC0) met een rig met Mixamo-botnamen, door ons gemaakt (`maak_fbx.py` in de proefmap van de conversie-agent: "MakeHuman-mens 1,70 m met Mixamo-rig, eenheden cm"). Zo noemen we het ook: "test figure with a Mixamo rig", nooit "Mixamo character".

## Correctie twijfelblok (alle plekken)
"standard Mixamo figure" zei te veel (het is onze testfiguur, geen Mixamo-download). Op dortus.com wordt het in deze ronde: "on our test figure with a Mixamo rig 7". Plakregels voor de winkels:
- **Gumroad Pro, Superhive, itch Pro** (Engels): vervang `on a standard Mixamo figure 7` door `on our test figure with a Mixamo rig 7`.
- **BOOTH** (Japans): vervang `標準的な Mixamo のフィギュアでは7つ` door `Mixamo のリグを付けたテスト用フィギュアでは7つ` (+5 tekens, 5987 van 6000).

## 1. dortus.com/click-joints (conversie-agent zet live na keuring)
Nieuwe sectie `#results` tussen het Pro-blok en het Pro-demo-blok. Zes beelden (800x1000 jpg, 26 tot 33 kB) in `click-joints/media/results/`, uit de demostraat-test (Pro 1.2.21, Blender 5.2.5, 30 cm, Make watertight en Figure from rig, niets met de hand). Elk bijschrift eindigt op "Render."; de inleiding zegt "These are renders in Blender, not prints".
- VRoid: Placed (9): ellebogen en knieën scharnier 0 tot 135°, heupen scharnier dat het been naar voren zwaait 0 tot 60°, nek en schouders kogel ±20°. Skipped: none. (GEZIEN, joints.txt van de test.)
- Testfiguur met Mixamo-rig: Placed (7): ellebogen en knieën 0 tot 135°, nek en schouders ±20°. Skipped (2): beide heupen, reden van Pro "too close to another joint, keep 50 mm apart". (GEZIEN, joints.txt.)
- Plek voor klanten: kader "Your character here? Send it for a free Pro demo. We only show a customer's result on this page if they say yes." Event `results-demo`.

## 2. Winkelgalerijen (hoofdchat plaatst, alleen beelden)
Twee beelden van 1920x1080, bij Thijs in `dortus-uitgaven/winkelbeelden/real-results/`:
- `vroid-results-1920x1080.jpg`: kop "VRoid sample avatar: 9 of 9 joints placed by Pro", regel "Renders in Blender, not prints. AvatarSample_D (CC0), 30 cm, Click Joints Pro 1.2.21", drie beelden (voor, uit elkaar, zij met gebogen knieën).
- `mixamo-rig-results-1920x1080.jpg`: kop "Test figure with a Mixamo rig: 7 joints, hips skipped", regel "Renders in Blender, not prints. MakeHuman body (CC0) with Mixamo bone names, 30 cm, Pro 1.2.21".

| Winkel | Waar | Let op |
|---|---|---|
| Superhive Click Joints Pro | galerij, **achteraan** toevoegen | hoofdbeeld (eerste beeld) niet aanraken: dat beslissen Daan of Lotte |
| Gumroad Click Joints Pro | productbeelden (cover-reeks), **achteraan** toevoegen | eerste beeld blijft; geen omschrijving nodig, de tekst staat in het beeld |

Niet op extensions.blender.org (geen Pro). itch en BOOTH: niet gevraagd; kan later met dezelfde twee beelden.

## Meten
- Umami-event `results-demo` op dortus.com; Pro-demo-mails met "the results on your site" als antwoord op "waar zag je het aanbod?".
- Verkopen per week op Gumroad en Superhive tegen de week ervoor (klein aantal, GOK).

## Nagekeken na de keuring (kan C2)
De elleboogsnede van de VRoid-avatar lijkt dicht bij de schouder te zitten. Gemeten in figuur.blend: de kop van de bot J_Bip_L_LowerArm ligt op x = -60,8 mm, het onderarmdeel begint op x = -59,0 mm (GEZIEN). De snede zit dus op de elleboogbot; de korte bovenarm komt van de verhoudingen van dit model. Geen fout in Pro, geen tekstwijziging.
