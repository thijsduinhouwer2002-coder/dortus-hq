# Keuring A1/A2-ronde V5 (11 pagina's, 21 regels), 21 dec 2026, aparte keurder
Akkoord: nee (eerste ronde; na de nakeuring onderaan: ja)

Wat ik keurde: `site/a1a2-ronde-v5.patch`. De worktree v5-site geeft exact dezelfde diff; basis is 0f861c5, gelijk aan origin/main. Vier pagina's met curl vergeleken (21:17 UTC): live is gelijk aan die basis.

Kort: elke gewijzigde regel is beter dan wat er live staat en geen nieuwe zin is een vertaalfout. Twee moet-punten: de FAQ op KO en ZH mist de beperking die bij A1 hoort, en op de Meshy/Tripo-pagina staat nog een belofte over negen gewrichten. Neem je de vervangzinnen onderaan letterlijk over, dan zijn beide punten voor mij opgelost.

## Deel A: doet het wat beloofd is?

### A.1 Tegen de code en de claimlijst
Code gelezen, niet in Blender gedraaid. `rig.py` r1072 maakt de lijst met `gewrichten(arm, ...)`; `kern/botten.py` `gewrichten()` slaat een onbekend bot over met `continue`, zonder melding. Alleen de lus over die lijst vult `overgeslagen`, en alleen dat komt in "Skipped:". Wordt geen enkel bot herkend, dan komt er wel een melding ("No shoulders, elbows, ... found").

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | MMD, VRChat, VRM en VTuber: "Pro may skip that joint without a warning, so check every joint" klopt. "may" is goed: soms levert een ander bot hetzelfde gewricht, en bij nul herkende botten komt er wel een melding. | Feit | hoog | Run met één hernoemd bot |
| 2 | Zelfde vier: "You can try a missing one by hand" volgt A6 (proberen, geen belofte). Duidelijk voor een koper. | Feit | hoog | |
| 3 | ai-3d r138: "it may skip that joint without a warning, so check every joint before you print" klopt. | Feit | hoog | |
| 4 | gids-index: "joints from your rig" en "reads your character's rig and places the joints in one click. Results vary by model" zijn de toegestane A1-zinnen. | Feit | hoog | |
| 5 | JA creators en JA pixivFACTORY: gewrichten uit de rig plus "results vary by model". Klopt met A1. | Feit | hoog | |
| 6 | KO, ZH-Hans en ZH-Hant, stap 4: reden-belofte weg, A2-slotzin erbij. Klopt. De vijf gewrichten staan er nog, maar de beperking volgt direct. | Feit | hoog | |
| 7 | KO, ZH-Hans en ZH-Hant, alinea "eerst gratis": klopt met A1. | Feit | hoog | |
| 8 | **Nog te groot:** KO, ZH-Hans en ZH-Hant, FAQ en JSON-LD: "places the main joints at once", zonder beperking. In A1 hoort "Results vary by model" bij de toegestane zin, en A1 noemt FAQ en JSON-LD apart. JSON-LD wordt los van de pagina gelezen. De Engelse zuster /avatar/vroid-figure/ zegt al "tries the main joints ... Results vary by model: check every joint before you print." Bij een koper met Mixamo kwamen alleen de ellebogen. | Feit (zin en vergelijking), oordeel (te groot) | hoog | |

Onnodig klein vind ik niets. Het gemak ("in one click", "at once") staat er overal nog.

### A.2 Terugvertaling (ik ben geen moedertaallezer; oordeel over natuurlijkheid: midden)
| Taal en plek | Letterlijk terug naar het Engels | Oordeel |
|---|---|---|
| JA creators | "Click Joints Pro reads VRoid, Mixamo and Rigify rigs, inserts joints with one click and divides [it] into parts for 3D printing. Results differ by model." | Natuurlijk, です/ます zoals de rest, zelfde woorden (関節, パーツ, リグ). |
| JA pixivFACTORY | "Pro, with the single button Figure from rig, inserts joints from the rig. Results differ by model." | Begrijpelijk, zelfde vorm. 「リグから関節を入れます」 is wat kort; zie kan 3. |
| KO stap 4 | "In the list you can see up to how many degrees each joint bends. Some joints can skip / be skipped without a warning, so check all joints before printing." | Zelfde vorm (하세요, 습니다), 출력 klopt met de pagina. 「건너뛸 수 있으니」 kan ook "je mag ze overslaan" betekenen; de rest van de zin maakt het duidelijk. Zie kan 1. |
| KO gratis-alinea | "Pro (one payment, personal) reads the skeleton and inserts joints with one click. Results differ depending on the model." | Natuurlijk. |
| KO FAQ en JSON-LD | "Pro ... reads the skeleton with Figure from rig, inserts the main joints at once, and hinges that stop at one of 90/115/135° can also be used." | Natuurlijk, maar zonder beperking (moet 1). |
| ZH-Hans stap 4 | "... places the shoulder, neck, hip, elbow and knee joints at once according to the skeleton. The list shows how many degrees each joint can bend. Some joints may be skipped without a prompt; before printing please check every joint." | Natuurlijk, 跳过 zoals in stap 2. |
| ZH-Hans gratis-alinea | "Pro ... places joints with one click according to the skeleton; results vary by model." | Natuurlijk. |
| ZH-Hans FAQ en JSON-LD | "Pro ... uses Figure from rig to place the main joints at once according to the skeleton, and also has hinges with a limit ..." | Natuurlijk, zonder beperking (moet 1). |
| ZH-Hant stap 4, alinea, FAQ | Zelfde betekenis als ZH-Hans, met eigen termen (依照, 略過, 清單, 列印, 鉸鏈). | Natuurlijk, geen vereenvoudigde woorden gezien. FAQ: moet 1. |

放置 in plaats van 放好 is een goede keuze: "plaatsen" in plaats van "allemaal klaargezet".

### A.3 Overgebleven beloftes (zichtbare tekst, title, description, og, alt, JSON-LD van alle 11)
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 9 | **Gemist (A1 en A3):** ai-3d-model-poseable r86: "For a full figure that is nine joints. ... With a rig, a tool can read where those nine joints are and place them for you." De pagina verkoopt maar één zo'n tool, Pro. Verderop staat 7 van 9 op het Mixamo-testfiguur en alleen ellebogen bij een koper: de pagina spreekt zichzelf tegen. Stond ook niet in de N3-tabel. | Feit (zin), oordeel (belofte) | hoog |
| 10 | "On a smaller figure the elbows may be skipped; the list says so" (MMD r140, VRChat r136, VRM r144, VTuber r141): waar, want een geprobeerde elleboog krijgt een reden. Naast het nieuwe "without a warning" leest het wel als tegenspraak (kan 2). | Feit | hoog |
| 11 | "Hips are then skipped with a reason" (MMD), "Every joint is listed with its type and its range" (ai-3d, met beperking er direct achter), "9 of 9" en 「9 个关节全部放好」 bij AvatarSample_D: mag blijven. | Feit | hoog |
| 12 | creators, korte teksten voor X (EN en JA): "with joints at the elbows, knees, shoulders, hips and neck" zonder beperking. Grensgeval; de TikTok-tekst zegt wel "up to 9 joints" (kan 4). | Oordeel | midden |
| 13 | Title, description, og en alt van de 11 pagina's: geen A1- of A2-belofte. twitter heeft alleen de kaartsoort. | Feit | hoog |
| 14 | JSON-LD op alle pagina's die het hebben is geldig. FAQ op JA (6 van 6), KO, ZH-Hans en ZH-Hant (elk 4 van 4) is woordelijk gelijk aan de zichtbare tekst. | Feit (script) | hoog |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen onjuiste ingreep: alle 21 regels raken alleen een A1- of A2-zin. De titel "every joint from your rig" volgt nu de kop van de gids zelf. | Feit | hoog | alleen onjuiste zinnen |
| 2 | Geen HTML-fout: op alle 11 pagina's sluiten de tags. | Feit (script) | hoog | |
| 3 | Geen gedachtestreepjes in nieuwe regels (0) en op geen van de 11 pagina's. | Feit | hoog | regel 8 |
| 4 | Geen persoonsgegevens, geen printclaim, prijzen ongewijzigd. | Feit | hoog | regels 2 en 5 |

## Deel C: leesbaarheid van de gewijzigde zinnen in hun alinea
Vier pagina's in Chrome gerenderd (KO, ZH-Hant en gids-index bekeken): geen verschoven opmaak. Beeld en ontwerp zijn niet beoordeeld, want niet gewijzigd.
| Onderdeel | Cijfer | Waarom |
|---|---|---|
| EN, vier gidsen en ai-3d | 8 | Kort en eerlijk, met meteen wat je kunt doen |
| EN gids-index | 8 | "Results vary by model: see Pro" loopt iets stroef |
| JA | 8 | Past in de toon van de pagina |
| KO | 8 | Goed, op de dubbelzinnigheid in stap 4 na |
| ZH-Hans en ZH-Hant | 8 | Vlot en consequent |

## Moet (blokkeert akkoord)
1. **FAQ op KO, ZH-Hans en ZH-Hant: beperking toevoegen**, in de JSON-LD (KO r46, ZH r45) en woordelijk gelijk in het zichtbare antwoord. Alleen achter de laatste zin plakken:
   - KO: `... 90°·115°·135° 중 하나에서 멈추는 힌지도 쓸 수 있습니다. 결과는 모델에 따라 다르니 출력하기 전에 모든 관절을 확인하세요.`
   - ZH-Hans: `... 可选在 90°、115° 或 135° 停住。结果因模型而异，打印前请检查每个关节。`
   - ZH-Hant: `... 可選在 90°、115° 或 135° 停住。結果因模型而異，列印前請檢查每個關節。`
2. **/click-joints/gids/ai-3d-model-poseable/ r86.** Vervang "With a rig, a tool can read where those nine joints are and place them for you." door:
   - `With a rig, a tool can read where the joints belong and try to place them for you. Results vary by model.`

## Kan (mag later)
1. KO stap 4, eenduidiger: `일부 관절은 경고 없이 빠질 수 있으니 출력하기 전에 모든 관절을 확인하세요.` Handig om meteen mee te nemen.
2. De vier Engelse gidsen: haal "; the list says so" (MMD: ", and the list says so") weg, dan botst het niet met "without a warning".
3. JA pixivFACTORY: `Pro は Figure from rig のボタンひとつで、リグを読み取って関節を入れます。` Zo staat het ook in de stappen op die pagina.
4. creators, X-tekst EN: "with joints at the elbows, ..." wordt "with up to 9 joints at the elbows, ..."; JA idem met 最大9か所.
5. gids-index: "Results vary by model. <a>See Pro</a>." met een punt in plaats van een dubbele punt.
6. Buiten deze ronde: de Engelse FAQ op /click-joints/gids/mixamo-character-3d-print/ (r86 en r224) zegt ook "places the main joints in one click" zonder beperking. Zelfde punt als moet 1. (Gecorrigeerd bij de nakeuring: ik noemde hier ook /click-joints/vroid/, maar daar stond "Results vary by model." al.)

## Nakeuring
Akkoord: ja

21 dec 2026, 22:21 NL, zelfde keurder. Vernieuwde patch: 12 pagina's, 24 regels, gelijk aan de worktree, basis nog steeds 0f861c5 (origin/main). Vergeleken met de patch uit de eerste ronde.

| # | Punt | Uitslag |
|---|---|---|
| 1 | Moet 1: beperking in de FAQ op KO, ZH-Hans en ZH-Hant | Opgelost. Letterlijk overgenomen, in JSON-LD en zichtbaar antwoord. |
| 2 | Moet 2: ai-3d-model-poseable r86 | Opgelost. Letterlijk overgenomen, de rest van de alinea is gelijk gebleven. |
| 3 | Kan 1 (KO 「빠질 수 있으니」) en kan 5 ("Results vary by model. See Pro.") | Goed overgenomen, de link werkt nog. |
| 4 | Kan 6: mixamo-character-3d-print r86 en r224 | Goed. "Results vary by model." staat in JSON-LD en zichtbaar. |
| 5 | /click-joints/vroid/ r82 en r204 | De maker heeft gelijk: de zin stond er al, ook in de basis. Mijn eerste keuring had dit fout; hierboven gecorrigeerd. |
| 6 | JSON-LD en FAQ | Alle JSON-LD geldig op de 12 pagina's en op /click-joints/vroid/. Elke FAQ is woordelijk gelijk aan de zichtbare tekst (script). |
| 7 | Verder | Buiten deze punten is niets gewijzigd. Geen HTML-fouten, geen gedachtestreepjes in nieuwe regels. |

Kan 2, 3 en 4 zijn niet gedaan en blokkeren niet. Bij kan 2 klopt de zin inderdaad met de code; het ging alleen om hoe hij naast "without a warning" leest.
