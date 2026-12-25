# X23: de Japanse gidsen nagespeeld in Blender, 25 dec 2026, 12:21 tot 13:01
**Uitslag: nog niet live zetten. Drie stappen moeten anders (A, B, C), één zin is te krap (D). Met A en B klopt de gewrichtsgids, met C en D de VRM-gids.**
Blender 5.3.0 en 4.2.23 LTS, zonder scherm, `--factory-startup`, geen Click Joints. Alles GEZIEN, tenzij anders vermeld. Japanse zinnen zijn CONCEPT, eerst keuren.

## Moet anders
| | Waar | Wat er misgaat | Juiste stap |
|---|---|---|---|
| A | Gewricht, stap 1 en 3 | De balkant gaat stuk bij 3 van de 4 diktes, in beide versies. 16 mm (de oefening): 134 open of dubbele randen. 12 mm: 3 (in 5.3 is de bal ook weg). 20 mm: binnenstebuiten, deel weg. Alleen 10 mm lukt. Oorzaak: de punten van cilinder en bollen liggen precies op één lijn. | Cilinder 「元」 1 graad draaien, vóór het kopiëren. Daarna 12 van 12 goed (4 diktes, 3 maten kom) in beide versies. Concept, eind stap 1: 「続けて R キー、Z キー、1、Enter キーで1°だけ回します。円柱と球の点がぴったり重なって、計算が失敗するのを避けるためです。」 |
| B | Gewricht, stap 4 (en "eigen figuur", buigen) | De controle ziet nooit een botsing, ook niet bij 60 graden: de booleans rekenen opnieuw en het gereedschap draait niet mee. De lezer denkt dus altijd dat het goed is. | Eerst omzetten. Concept, begin stap 4: 「ボール側と受け側を選び、オブジェクト > 変換 > メッシュ（Object > Convert > Mesh）で形を確定します。」 Daarna met Ctrl + Z terug tot vóór het omzetten. Nagespeeld: 20 en 25 graden vrij, 27 raakt. |
| C | VRM, stap 5, haar | 「複雑」 met 1,5 mm geeft bij haar lange pieken: 5 van 6 VRoid-modellen, beide versies. AvatarSample_G: haar van 68 naar 650 mm (5.3) en 1.218 mm (4.2). Offset -1, 0 of 1 helpt niet. | Haar op 「シンプル」 (Simple, staat al zo) met 「幅」 1,5 mm en offset -1: 69 mm, geen pieken bij alle 6. Rok mag op 「複雑」. Concept: 「髪は、モードをシンプル（Simple）のままにします。複雑にすると、長いトゲが出ることがあります。」 De regel 「髪、そで、リボンも同じです」 aanpassen. Een truitje van een ander model kreeg ook pieken (88 naar 165 mm): zelfde uitweg noemen. |
| D | VRM, stap 4 | Vast 「S、200」 geeft alleen 300 mm bij 1,5 m. De zes modellen zijn 1,61 tot 1,92 m; G (1,737 m) wordt 347 mm. | 「300 ÷ 表示された高さ」 invullen, bij G 172,7. Nagespeeld: 300,0 mm. |

Klein: in "eigen figuur" eerst Alt + H, want verborgen gereedschap (stap 3) is niet te selecteren. Bij VRoid zit een stuk achterhaar (HairBack) in het lichaam; na 「マテリアルで」 is dat een los deel dat ook dikte nodig heeft.

## Klopt: gewricht (met A)
- Beide delen 1 stuk en 0 open randen, 4 diktes. Speling 0,200 mm rondom. Mond 84 tot 86% van de bal. Wand 1,8 tot 3,8 mm.
- Eerste botsing (stappen van 0,5 graad): 10 mm 24,0; 12 mm 26,5; 16 mm 26,0; 20 mm 25,5. Past bij "24 tot 27" op de pagina. Nek 2,3 mm: 21,5. Vlakke snede 0,2 / 1 / 2 mm: 1,5 / 7,25 / 14,5 graden.
- STL in mm: 16 x 16, balkant z -30 tot 4, ook met verborgen gereedschap. Snap naar cursor zet de bal precies goed, de rest schuift mee.

## Klopt: VRM (AvatarSample_G, .glb-import zonder add-on; hele route in 5.3, in 4.2 tot en met de remesh)
- Import, schaal 200 in de korte route, omzetten met gezichtsuitdrukkingen (de foutmelding bestaat echt), 0,0001 m (open randen haar 8.242 naar 148), Scene Unit aan geeft 0,3 in plaats van 300, modifiers uit geeft T-pose.
- Voxel 0,5 mm zonder dikte: 2.202 stukken, mouwen en rok in flarden. Met dikte (haar volgens C): 24 stukken (1 groot, de rest kruimels), 0 open randen, rok van onderen open, 300 mm, 62 MB.
- Haar verdween NIET zonder dikte: VRoid-lokken zijn bijna dicht (94% bleef binnen 1 mm). Wel is 72% van het haar bij 300 mm dunner dan 0,8 mm. Voor VRoid dus: de rok en mouwen verdwijnen, haar wordt te dun.
- De zin 「VRoidの髪では、同じ数字をまだ測っていません」 kan na C vervangen worden door deze meting.

## Menu's en standaardwaarden: goed in beide versies, ook in het Japans
Thickness = 「幅」, Exact = 「正確」 en standaard, STL-schaal 1, Scene Unit uit, modifiers aan, 0,0001 m. "Selection Only" in de broncode gezien (4.2 en main).
**Niet gedaan:** slicer, printen, echt klikken met een scherm, gewricht in een eigen figuur, kostengids (geen Blender-stappen).
