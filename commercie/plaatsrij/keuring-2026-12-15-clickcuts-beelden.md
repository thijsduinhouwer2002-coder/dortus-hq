# Keuring Click Cuts-beelden ronde 1, 14 dec 2026, keurder-cuts-r1
Wat ik keurde: ontwerp/cuts-droom/beelden/ (held-1920x1080, held-2400x1200, held-vierkant-1200x1200, held-vierkant-600x600, held-vierkant-ja-1200x1200, held-ja-1920x1080, held-itch-630x500, g2-paneel-1920x1080, g5-delen-1920x1080), getoetst aan held.json, paneel.json, uitslag-split.json, LEESMIJ.md, galerij.md ("Niet beloven") en split_joints/in_een_klik.py.
Vergeleken met (met curl gehaald, met Read naast elkaar bekeken): Cleave hoofdbeeld (Superhive 264651), Split 3D Print (Superhive 260162), het huidige paardbeeld op Gumroad, het Click Joints-hoofdbeeld (marketing/wachtrij/2026-12-12-eerste-16x9-en-1920x1080.jpg) en de gesplitste helm op Printables (print 22864).
Akkoord: nee (eigen cijfers onder 8, en de blinde test loopt nog)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle getallen kloppen met de json: 303 mm (hoogte_mm 303.1), A1 mini 180 mm (bed_mm 180), 8 parts (stukken 8), 16 pins (pennen 16), every part fits the bed (alle_passen true, alle 8 groen). Japans: 高さ 303 mm, 8 パーツ、ピン 16 本, zelfde getallen. | feit | hoog | |
| A2 | Paneel: "16 pins (6 in inner bosses), 0.20 mm cl..." klopt met uitslagregel en speling 0.2. "9 notes" klopt: 13 meldingen min 4 info-regels over binnenblokjes (in_een_klik.py r.166 telt alleen niet-info). Print size 303 klopt. | feit | hoog | |
| A3 | g5 "checks each part: it fits the bed and it is watertight": klopt met alles_waterdicht true en status groen. | feit | hoog | |
| A4 | De helm leest niet als draagbare cosplay-helm. Links ziet hij eruit als een schedel of mummiekop (oogkassen, neusgat, geen vizier), rechts als een gekleurd ei of een bloemknop. Op de Printables-helm zie je in één tel "helm met vizieropening"; hier niet. De droom "full-size helmet" komt dus niet over. | feit (wat ik zie) | hoog | blinde test: noemt de proefpersoon "helm" of "schedel/hoofd/ei"? |
| A5 | Het oppervlak is bobbelig en gesmolten (voxel remesh 0,75 mm plus gladmaken). Platen, randen en het vizier van het originele model zijn weg. In het paneelbeeld (g2) is dezelfde helm juist scherp met platen en slangen: het hoofdbeeld ziet er slechter uit dan wat de koper in Blender ziet. | feit | hoog | naast elkaar: held-1920x1080 tegen g2-paneel |
| A6 | Is hij echt draagbaar (hoofd erin)? "open_onder_mm": 40,8 kan betekenen dat de opening onder maar ongeveer 4 cm is; in het beeld zie je onderaan een dichte nek met een slangstuk. "Full-size" zegt alleen iets over de maat, maar een koper leest "cosplay-helm die ik op kan zetten". | vermoeden | midden | in Blender van onder kijken: is er een opening van minstens circa 160 x 200 mm? |
| A7 | Rechts staan de gouden pennen alleen op gatenparen (LEESMIJ), dus niet op de drie lijmnaden. Dat is eerlijk. Ze zijn op 1920 px nauwelijks te zien (kleine streepjes); op 600 px niet. | feit | hoog | |
| A8 | Geen beloften buiten wat Click Cuts kan: geen klik, geen magneten, geen zwaluwstaart, nergens "we printed". De naam "Click Cuts" plus "1 click" is de productnaam en de knop, geen bewering dat het klikt. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elke render draagt "Render in Blender, not a photo of a print." (BOOTH: Blenderのレンダー画像です。造形物の写真ではありません。), paneel draagt "Screenshot of Blender with Click Cuts." Leesbaar op 1920, 1200 en 630; op 600 px klein maar nog leesbaar. | feit | hoog | regel 5 eerlijk |
| B2 | Model CC0 1.0 (KhronosGroup SciFiHelmet), bron in LEESMIJ. Geen AI-beeld, geen AI-persoon, geen foto. | feit | hoog | regel 5 |
| B3 | Geen persoonsgegevens op de beelden. | feit | hoog | regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het voor-en-na staat goed: grijs groot links, kleur in delen rechts, pijl "1 click". Indeling en typografie zijn netjes en volgen de formule. Maar het onderwerp zelf trekt niet: je ziet een bobbelige klomp, niet "mijn droomhelm". | Een helm die meteen helm is: het originele model scherp houden (geen voxel-remesh op de buitenkant, of veel fijner), vizier of vizieropening zichtbaar, camera schuin van voren zodat het gezicht van de helm leest. | groot |
| C2 | Het rechterbeeld leest als ei of bloem: delen staan te ver uit elkaar en van voren zie je vooral de bolle kap. | Minder ver uit elkaar (smalle naden, zoals de Printables-helm), zelfde camerahoek als links zodat je dezelfde helm herkent. | midden |
| C3 | Onderaan links in held-1920x1080 en held-2400x1200 (en de ja-versie) zit een lichte vloerrand/hoek (x ongeveer 130 tot 170, y 800 tot 950 bij 1920). Ziet eruit als een rand van een plank. | Vloer verlengen of camera/licht zo zetten dat er geen rand in beeld komt. | klein |
| C4 | Gouden doos: in 3D staat de helm erdoorheen en de bovenribben verdwijnen achter de helm, dat is goed. Maar de doos is dun en zacht geel, op 600 px zwak. | Iets dikkere lijn of iets meer gloed. | klein |
| C5 | g5 "All parts green": voor een koper zegt "green" niets (het is de kleurcode in de add-on, maar de delen in het beeld zijn juist alle kleuren). | Bijv. "Every part checked" of "All 8 parts pass the check". | klein |
| C6 | g5 delen: losse gekreukte schalen, de blauwe en rode delen zien er verfrommeld uit. Het leest niet als "één helm". | Opgelost met C1 (scherp model); exploded iets minder ver. | midden |
| C7 | g2 paneel: bovenaan het viewport staan afgesneden icoontjes van de kop van het venster (midden boven, y ongeveer 95). Het paneel dekt de helft van de helm af; de helm is daardoor rommelig. "0.20 mm cl..." is afgekapt. | Viewport iets lager bijsnijden zodat de kopbalk weg is; helm iets naar links in het viewport; zijbalk breder (dan past "clearance"). | klein |
| C8 | Japans is natuurlijk: 実物大のヘルメットも、小さなプリンターで。 en ワンクリックで、ベッドに収まるパーツに分割。 lopen goed. "レンダー画像" is minder gangbaar dan "レンダリング画像"; "造形物" mag, "プリント品の写真ではありません" is directer. "8 パーツ" zonder spatie is gebruikelijker ("8パーツ、ピン16本"). | Kleine tekstwijzigingen. | klein |
| C9 | itch-cover 630x500: helder, kop leesbaar, voor en na in één oogopslag als vorm. Wel zonder getallen, dat is prima. Render-regel rechtsonder staat tegen het roze deel aan. | Render-regel links onder zetten zoals op de andere formaten, of iets lager. | klein |

## Deel C: is het goed genoeg?
Blinde test: loopt nog, dus akkoord is sowieso nee.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | Opmaak is net zo strak als het paardbeeld en Split 3D Print. Maar het model zelf verliest van alles: Cleave en Split 3D Print tonen scherpe, meteen herkenbare figuren; de Printables-helm is direct een helm. Onze helm is bobbelig en leest als schedel of ei. Zelfs het huidige paard (https://public-files.gumroad.com/tlcfbojlwk76ujjh17za9tlpntao) leest beter, want je herkent het paard links en rechts. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 5 | De belofte "full-size helmet, small printer" is precies de droom, maar het beeld maakt hem niet waar: ik zie geen helm die ik zou willen dragen. |
| Zou Thijs er trots op zijn? | 5 | Kop, merkplaatje, getallen en eerlijkheidsregel zijn goed; het hart van het beeld (de helm) is niet mooi genoeg voor "top niveau". |

## Moet (blokkeert akkoord)
1. Helm herkenbaar als draagbare helm maken: scherp oppervlak (de bobbelige voxel-remesh-look moet weg, zoals in g2 waar hij wel scherp is), vizier/vizieropening of duidelijke helmvorm zichtbaar, camera schuin van voren. Geldt voor alle held-formaten en g5.
2. Rechterhelm moet als dezelfde helm lezen: zelfde hoek als links, delen minder ver uit elkaar zodat de helmvorm blijft.
3. Vloerrand linksonder weg in held-1920x1080, held-2400x1200 en held-ja-1920x1080.
4. Controleren en zo nodig rechtzetten dat de helm onder open genoeg is om op te zetten ("open_onder_mm" 40,8); is hij dat niet, dan "Full-size helmet" alleen houden als het echt een draagbare maat en opening heeft.
5. Blinde test GESLAAGD.

## Kan (mag later)
- g5 "All parts green" vervangen door iets wat een koper snapt.
- g2: afgesneden kopbalk-icoontjes weg, "clearance" niet afgekapt, helm minder achter het paneel.
- Gouden doos iets dikker voor 600 px.
- Japans: レンダリング画像, プリント品の写真ではありません, 8パーツ、ピン16本 zonder spaties.
- itch: render-regel los van het roze deel.
- Gouden pennen rechts iets groter of feller, zodat "16 pins" ook te zien is.
