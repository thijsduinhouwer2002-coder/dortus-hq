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

## Ronde 2
# Keuring Click Cuts-beelden ronde 2 (ridderschild), 14 dec 2026, keurder-cuts-r2
Wat ik keurde: commit 5935a1a8a, ontwerp/cuts-droom/beelden/ (held-1920x1080, held-2400x1200, held-vierkant-1200x1200, held-vierkant-600x600, held-ja-1920x1080, held-vierkant-ja-1200x1200, held-itch-630x500, g2-paneel, g3-vlak, g4-bed in 1920x1080), getoetst aan held.json, bed.json, vlak.json, paneel.json en LEESMIJ.md. Uitsneden op ware grootte bekeken (rechterschild, gouden doos, kop van g2).
Vergeleken met (met curl gehaald, met Read naast elkaar): huidig eerste Gumroad-beeld (paard, https://public-files.gumroad.com/tlcfbojlwk76ujjh17za9tlpntao), Cleave (Superhive 264651), Split 3D Print (Superhive 260162).
Akkoord: nee (vakwerk onder 8, opmaakfouten in drie formaten, blinde test zonder uitslag)

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Getallen op de hoofdbeelden kloppen met held.json: 1394 mm (hoogte_mm 1394.0), Bambu Lab A1 256 mm (bed_mm 256), 18 parts (stukken 18), 77 pins (pennen 77), every part fits (alle_passen true, 18 keer groen). Japans zelfde getallen. | feit | hoog | |
| A2 | Gouden doos klopt in verhouding: doos ongeveer 125 px hoog tegen schild ongeveer 700 px in held-1920 (0,18; 256/1394 = 0,18). | feit | hoog | |
| A3 | g4: 18 parts op 6 beds klopt met bed.json (bedden 6, stukken 18, alle_binnen_bed true, 3MF, pennenplaten 1 + 76 = 77). 3MF-export bestaat in de add-on (split_joints/drie_mf.py). | feit | hoog | |
| A4 | g2 paneel: "18 parts, all fit the bed", "77 pins, 0.20 mm clearance" kloppen. Maar "Print size (mm) 1393" tegen "1394 mm tall" op het hoofdbeeld: afronding van dezelfde maat, voor een koper oogt het als een tegenspraak. | feit | hoog | paneel.json model_mm 1394.0 tegen veld in het paneel |
| A5 | vlak.json zegt "model": "Horse Statue 01, Poly Haven, CC0", terwijl g3 een schilddeel (17-18) toont. Het beeld zelf lijkt het schild (vorm van de onderpunt), maar de feitenbron klopt niet; dan is niet na te gaan dat het label, 4 gaten en 3 pennen van dit model komen. | feit (json), vermoeden (oorzaak: oude sleutel in de code) | hoog | bron/splits_helm.py of render.py: waar komt "model" vandaan |
| A6 | g3 toont 3 pennen; vlak.json zegt gaten_op_vlak 4. Mag (één gat kan achter liggen), maar de tekst zegt niets over aantallen, dus geen tegenspraak. | feit | midden | |
| A7 | Geen beloften buiten wat Click Cuts kan: geen klik, geen magneten, nergens "we printed", nergens "not print tested". | feit | hoog | |
| A8 | Moet-punten ronde 1: herkenbaar model OPGELOST (links staat meteen een ridderschild met textuur, kruis en beslag). Zelfde model links en rechts GROTENDEELS OPGELOST (zelfde silhouet en hoek; rechts mist wel de textuur, dus het kruis verdwijnt). Scherp oppervlak HALF: links scherp, rechts zijn de delen gekreukt als plasticfolie (voxel remesh 1,2 mm), terwijl dezelfde delen in g2 wel strak zijn met beslag. Vloerrand weg. Draagbaarheid niet meer van toepassing. | feit | hoog | uitsnede rechterschild 2400x1200 tegen g2 |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elke render draagt "Render in Blender, not a photo of a print." (Japans: Blenderのレンダー画像です。造形物の写真ではありません。), g2 draagt "Screenshot of Blender with Click Cuts." | feit | hoog | regel 5 |
| B2 | Model CC0, bron in LEESMIJ en json. Geen AI-beeld, geen AI-persoon, geen foto-nep. | feit | hoog | regel 5 |
| B3 | Maten kloppen met de winkels: 1920x1080 (Gumroad 1280x720+), 2400x1200 (2:1, Superhive), 1200x1200 en 600x600 vierkant (BOOTH, Gumroad-thumbnail), 630x500 (itch). | feit | hoog | |
| B4 | Geen persoonsgegevens. | feit | hoog | regel 2 |

### Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | held-1920x1080 en held-ja-1920x1080 zijn netjes: kop links, groot schild met kleine gouden doos, pijl, schild in delen, onderschriften vrij. In 2 tellen snap je: te groot, 1 klik, past wel. Beter dan de helm. | | |
| C2 | held-2400x1200 (Superhive uitgelicht): het onderschrift "1394 mm tall / gold box: Bambu Lab A1, 256 mm" staat dwars door de gouden doos en de punt van het schild; de lijnen lopen door de letters. Bovenaan raakt het roze bovendeel de rand van het beeld. | Schilden iets kleiner en hoger zetten, onderschrift onder de doos, ruimte boven. | klein |
| C3 | held-vierkant-1200x1200 en -600x600: punt van het schild en de gouden doos zitten onder de onderschriften en onder de render-regel; de doos is het bewijs van "past niet" en valt nu weg. Ook de onderkant van het rechterschild wordt door de tekst afgedekt. | Beide schilden kleiner of kop compacter, zodat doos en punt vrij staan. | klein |
| C4 | held-vierkant-ja-1200x1200: het merkplaatje Click Cuts ligt over de bovenkant van het rechterschild, en "ワンクリック" loopt over het witte deel. Zelfde probleem onderaan als C3. | Kop kleiner of schilden lager/kleiner. | klein |
| C5 | Rechterschild: de delen zijn gekreukt en glanzend als folie of zakjes, niet als strak geprint plastic. Naast Cleave en Split 3D Print (strakke, scherpe delen) oogt dit goedkoop als je inzoomt. In g2 zijn dezelfde delen wel strak met beslag. | Delen renderen van de strakke versie zoals in g2, of fijnere voxel, of minder glans zodat het kreuken niet opvalt. | midden |
| C6 | Rechterschild leest als kleurenkaart of glas-in-lood: 18 bijna gelijke rechthoeken in een raster. Bij het paard en bij de concurrenten zie je het model in elk deel terug (kop, been, vleugel); hier is het "schild" alleen nog het silhouet. Werkt, maar de droom is minder sterk dan een figuur. | Delen minder ver uit elkaar zodat het één schild blijft, of de textuur (kruis) ook rechts houden met dunne gekleurde naden. | midden |
| C7 | g4-bed: links snijdt het oranje kader bed 1 en bed 5 af (de linkerrand van die bedden en de delen erop vallen weg), terwijl de kop "Every part fits your bed" zegt. Het beeld is donker, de delen lijken half doorzichtig en wazig, en de helft van het kader is leeg. | Bedden binnen het kader centreren, beter licht, inzoomen op de 6 bedden. | klein |
| C8 | g3-vlak: het deel staat rechts in de hoek, bovenkant afgesneden, tweederde van het kader is leeg en donker. Nummer 17-18 en drie pennen zijn wel te zien. Je ziet niet dat het een stuk van het schild is. | Camera dichter op het snijvlak, buurdeel 18 erbij zodat je ziet hoe pen in gat gaat. | midden |
| C9 | g2-paneel: bovenaan het viewport weer afgesneden icoontjes van de kopbalk (zelfde als ronde 1 C7). Het schild in het viewport is afgesneden boven en onder en leest als losse platen. | Bijsnijden onder de kopbalk, camera verder weg zodat het hele schild in beeld is. | klein |
| C10 | itch 630x500: helder, kop leesbaar, render-regel staat nu los rechts onder. Doos en punt links zichtbaar. Goed. | | |
| C11 | Japans: natuurlijk (実物大の盾も、家庭用プリンターで。). Kan-punten uit ronde 1 staan nog open: レンダリング画像, プリント品の写真ではありません, 18パーツ、ピン77本 zonder spaties. | Kleine tekstwijziging. | klein |

### Deel C: is het goed genoeg?
Blinde test: set organisatie/blindtest/sets/click-cuts-droom-held-r2.json bestaat, maar ik vind geen uitslag (wachtrij noemt alleen de set van ronde 1). Zonder GESLAAGD is het akkoord sowieso nee.
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Droom (spreekt het meteen aan) | 7 | "Life-size shield. Home printer." met een echt ridderschild naast een piepklein bed is een sterke, duidelijke droom en een flinke stap na de helm. Maar rechts wordt het een raster van gekreukte gekleurde platen; Cleave en Split 3D Print (en ons eigen paard) laten een figuur zien die in delen nog mooi is. |
| Duidelijkheid (snap je het in 2 tellen) | 8 | Te groot, gouden doos, 1 click, past: in 1920 en 630x500 meteen te lezen, beter dan het paardbeeld (minder tekst). In de vierkante formaten valt de doos weg onder de tekst, dat kost duidelijkheid. |
| Vakwerk (kwaliteit, opmaak, eerlijkheid) | 6 | Eerlijkheid en getallen in orde. Maar tekst door de doos (2400), doos en punt onder tekst (vierkant), merkplaatje over het schild (ja-vierkant), gekreukte delen rechts, g4 afgesneden en donker, g3 leeg, g2 kopbalk-resten, 1393 tegen 1394, vlak.json met verkeerd model. |

### Moet (blokkeert akkoord)
1. held-2400x1200: onderschrift links niet door de gouden doos en de schildpunt; rechterschild niet tegen de bovenrand.
2. held-vierkant-1200x1200, held-vierkant-600x600, held-vierkant-ja-1200x1200: gouden doos en schildpunt volledig vrij van onderschrift en render-regel; in ja-vierkant merkplaatje en "ワンクリック" niet over het schild.
3. Rechterschild strak in plaats van gekreukt (zoals de delen in g2), in alle held-formaten.
4. g4-bed: alle 6 bedden volledig binnen het kader, beter belicht, delen scherp.
5. vlak.json: juist model (schild) en nagaan dat g3 echt uit de schildsnede komt.
6. Blinde test ronde 2 GESLAAGD.

### Kan (mag later)
- g2: "Print size" en hoofdbeeld dezelfde maat laten tonen (1394), kopbalk-resten weg, heel schild in het viewport.
- g3: dichter op het snijvlak, buurdeel 18 erbij.
- Rechts het schild als één geheel laten lezen (minder uit elkaar of textuur behouden).
- Japans: レンダリング画像, プリント品の写真ではありません, 18パーツ、ピン77本.

## Ronde 3
# Keuring Click Cuts-beelden ronde 3 (ridderschild, strakke delen met textuur), 14 dec 2026, keurder-cuts-r3
Wat ik keurde: commit ca28bdc8d, ontwerp/cuts-droom/beelden/ (held-1920x1080, held-2400x1200, held-vierkant-1200x1200, held-vierkant-600x600, held-ja-1920x1080, held-vierkant-ja-1200x1200, held-itch-630x500, g2-paneel, g3-vlak, g4-bed in 1920x1080 en 2400x1200), getoetst aan held.json, bed.json, vlak.json, paneel.json en LEESMIJ.md. Uitsneden op ware grootte bekeken met PIL (rechterschild boven en onder in 2400, gouden doos, "1 click" en "ワンクリック" in drie formaten, bedden in g4-2400).
Vergeleken met (met curl gehaald, met Read naast elkaar): huidig eerste Gumroad-beeld (paard, https://public-files.gumroad.com/tlcfbojlwk76ujjh17za9tlpntao), Cleave (https://assets.superhivemarket.com/store/product/264651/image/xlarge-40fa5c2d6ae39125cd932fe28b2ddab2.jpeg), Split 3D Print (https://assets.superhivemarket.com/store/product/260162/image/xlarge-cbce8fe22af80b8910cefc7fa2b42080.png).
Akkoord: nee (pijltekst over het schild in drie formaten; blinde test ronde 3 nog zonder uitslag). held-1920x1080, held-2400x1200, held-itch-630x500 en g2, g3, g4 zijn zelf in orde.

### Moet-punten ronde 2: opgelost?
| Moet r2 | Stand r3 |
|---|---|
| 1. 2400: onderschrift niet door doos en punt, schild niet tegen bovenrand | OPGELOST. Eigen kader: onderschrift staat onder de doos, rechterschild begint op ongeveer y 120. |
| 2. Vierkant en ja-vierkant: doos en punt vrij; ja: merkplaatje en ワンクリック niet over het schild | DEELS. Doos en punt staan nu vrij en het merkplaatje ligt los boven de schilden. Maar in held-vierkant-ja-1200x1200 loopt "ワンクリック" over het linkerschild en raakt het rechterschild, en in held-vierkant-1200x1200 en -600x600 staat de "1" van "1 click" op de rand van het linkerschild. |
| 3. Rechterschild strak in plaats van gekreukt | OPGELOST. Uitsnede 2400: strakke delen met houtnerf, beslag, gespen en het rode kruis; naden donker met kleine gouden pennen. Leest nu als één schild in delen, niet meer als folie of kleurenkaart. |
| 4. g4: alle 6 bedden binnen het kader, beter licht, delen scherp | GROTENDEELS. Alle 6 bedden volledig binnen het kader, lichter, nummers en pengaten zichtbaar. Twee delen in bed 2 (wit en rood) hebben een zachte vage band langs de lange kant (schuine rand van het beslag van boven gezien); oogt een beetje wazig. Geen blokkade. |
| 5. vlak.json juist model | OPGELOST. "Kite Shield, Poly Haven", stuk 17, buur 18, label 17-18, model_log 1394 mm. |
| 6. Blinde test ronde 2 GESLAAGD | OPGELOST (Gemini gemiddelde plek 1,5). Ronde 3 (set click-cuts-droom-held-r3.json): nog geen uitslag op origin/main. |

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Getallen kloppen met held.json: 1.39 m (hoogte_mm 1394.0), Bambu Lab A1 256 mm, 18 parts (stukken 18), 77 pins, every part fits (alle_passen true, 18 keer groen). Japans zelfde getallen. Rechts tel ik 6 rijen van 3 = 18 delen. | feit | hoog | |
| A2 | "1.39 m" op het hoofdbeeld en "Print size (mm) 1393" in g2 spreken elkaar niet meer zichtbaar tegen (kan-punt r2 vervallen). | feit | hoog | |
| A3 | g4: 18 parts op 6 bedden, ik tel 5+3+3+4+2+1 = 18, pennenplaat in bed 6; klopt met bed.json (bedden 6, alle_binnen_bed true, 3MF). | feit | hoog | |
| A4 | g3: label 17-18, 3 pennen zichtbaar, buurdeel 18 (groen) ernaast; klopt met vlak.json. "5 mm pins, 0.20 mm clearance" klopt (pen_d_mm 5, speling 0.2). | feit | hoog | |
| A5 | Eerlijkheid van het rechterschild (LEESMIJ, render 10): aantal, grenzen, plek en pennen komen van de echte delen; alleen het oppervlak is dat van het origineel in plaats van de voxel-remesh van 1,2 mm. Dat vind ik eerlijk: de vorm van de echte delen in g2 is dezelfde (beslag en gespen zitten erop), een remesh van 1,2 mm op een schild van 1394 mm verschilt in het beeld alleen in fijne kreukels, en het beeld draagt "Render in Blender, not a photo of a print." De textuur rechts suggereert niet dat de add-on kleur print: links staat dezelfde textuur als "jouw model", de kleuren per deel zijn de kleurcode van de add-on. | feit (bron), oordeel | midden | Een koper die het schild zelf splitst ziet in Blender gekleurde delen zonder textuur (zoals g2); dat is te zien in g2, dus geen verrassing. |
| A6 | Geen beloften buiten Click Cuts: geen klik, geen magneten, nergens "we printed", nergens "not print tested". | feit | hoog | |
| A7 | g2 "1 note: see More settings": paneel.json noemt het aantal meldingen niet, dus niet na te gaan. Is wel echte uitvoer van de add-on (echte schermafbeelding). | feit | midden | paneel.json uitbreiden met meldingen |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Elke render draagt "Render in Blender, not a photo of a print."; Japans nu "Blenderのレンダリング画像です。プリント品の写真ではありません。" (kan-punt r1/r2 opgelost); g2 "Screenshot of Blender with Click Cuts." | feit | hoog | regel 5 |
| B2 | Model CC0 (Poly Haven), bron in LEESMIJ en alle json. Geen AI-beeld, geen AI-persoon, geen foto-nep. | feit | hoog | regel 5 |
| B3 | Maten: 1920x1080 (Gumroad), 2400x1200 (Superhive 2:1), 1200x1200 en 600x600 (BOOTH), 630x500 (itch). | feit | hoog | |
| B4 | Geen persoonsgegevens. | feit | hoog | regel 2 |

### Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | held-1920 en held-2400: nu echt sterk. Links een herkenbaar ridderschild met een piepklein goud bed aan zijn voet, rechts hetzelfde schild met kruis en beslag, alleen in gekleurde vakken met pennen in de naden. Je ziet in één tel "te groot, één klik, past". Naast het paard is dit een grotere droom (1,39 m tegen 520 mm). | | |
| C2 | held-vierkant-1200 en -600: de "1" van "1 click" staat op de metalen rand van het linkerschild. Op 600 px valt het minder op, maar het oogt slordig. | Pijl en tekst in het midden tussen de schilden, of de schilden iets verder uit elkaar. | klein |
| C3 | held-vierkant-ja-1200: "ワンクリック" is breder dan de ruimte tussen de schilden; "ワン" ligt over het linkerschild, "ク" raakt het rechterschild. | Pijltekst kleiner, op twee regels, of onder de pijl; of schilden verder uit elkaar. | klein |
| C4 | held-ja-1920: "ワ" raakt net de rand van het linkerschild. | Tekst 20 tot 30 px naar rechts of iets kleiner. | klein |
| C5 | Vierkante formaten: de schilden zijn klein (ongeveer 40 procent van de hoogte), met een lege donkere band tussen merkplaatje en schilden. Op 600 px is het rechterschild nog als schild in vakken te lezen, maar de pennen zijn weg. | Schilden 15 tot 20 procent groter en iets hoger; daarmee ontstaat ook ruimte voor de pijltekst (C2, C3). | klein |
| C6 | itch 630x500: helder, kop groot, render-regel los. Goed. | | |
| C7 | g2: kopbalk-resten weg, heel schild in beeld. De delen staan in de verkenningsweergave ver uit elkaar en van achteren gezien (andere kleurvolgorde dan het hoofdbeeld: groen links boven tegen paars). Een koper zal dat niet merken. | Eventueel dezelfde kant als het hoofdbeeld. | klein |
| C8 | g3: veel beter dan r2. Label 17-18 en drie pennen duidelijk, buurdeel erbij. Linksonder is nog een groot donker vlak; je ziet niet dat het een stuk van het schild is (een roze plank). | Camera iets dichter, of een klein inzetje van het hele schild met deel 17 gemarkeerd. | midden |
| C9 | g4: overzichtelijk, 6 bedden in een raster, pennenplaat in bed 6 is een mooi detail. Twee delen in bed 2 zien wat wazig uit (C-tabel r2 punt 4). | Licht iets harder van opzij zodat de schuine rand niet als vage band leest. | klein |
| C10 | Japans: natuurlijk; kan-punten r1/r2 (レンダリング画像, プリント品, 18パーツ、ピン77本) zijn verwerkt. | | |

### Deel C: is het goed genoeg?
Blinde test: ronde 2 GESLAAGD (Gemini plek 1,5, alleen Gemini deed mee); ronde 3 heeft nog geen uitslag op origin/main. De opbouw is gelijk aan ronde 2, alleen het rechterschild is beter; ik verwacht geen achteruitgang, maar volgens de regel telt pas een uitslag.
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Droom (spreekt het meteen aan) | 8 | Een levensgroot ridderschild naast een bed dat tot zijn knie komt, en rechts hetzelfde schild met textuur in delen: dat is "dat wil ik ook maken". Cleave en Split 3D Print tonen een figuur met meer karakter (gezicht, vleugels), maar geen van beide laat de schaal zien; wij wel. Ruim beter dan het paard op Gumroad. |
| Duidelijkheid (snap je het in 2 tellen) | 8 | Kop, doos, pijl, delen: in 1920, 2400 en 630x500 meteen te lezen, met minder tekst dan het paard. In de vierkante formaten zijn de schilden klein en botst de pijltekst. |
| Vakwerk (kwaliteit, opmaak, eerlijkheid) | 7 | 1920, 2400, itch, g2, g3 en g4 zijn netjes (die zou ik elk een 8 geven). Het cijfer zakt door de pijltekst over het schild in drie formaten (vierkant en ja-vierkant zijn de BOOTH-beelden, de Japanse markt ziet die als eerste). |

### Moet (blokkeert akkoord)
1. held-vierkant-1200x1200, held-vierkant-600x600, held-vierkant-ja-1200x1200 en held-ja-1920x1080: "1 click" en "ワンクリック" volledig vrij van beide schilden.
2. Blinde test ronde 3 (click-cuts-droom-held-r3) GESLAAGD.

### Kan (mag later)
- Vierkant: schilden 15 tot 20 procent groter en hoger, minder lege band onder het merkplaatje.
- g3: duidelijker dat het een stuk van het schild is (inzetje of dichterbij).
- g4: harder zijlicht zodat de schuine randen in bed 2 niet wazig ogen.
- g2: zelfde kant als het hoofdbeeld; paneel.json ook het aantal meldingen laten bewaren.

## Ronde 4 (nakeuring)
# Nakeuring Click Cuts-beelden ronde 4 (pijl en pijltekst), 14 dec 2026 20:11, aparte nakeurder
Wat ik keurde: commit fb61544b2, de zeven hoofdbeelden in ontwerp/cuts-droom/beelden/ (held-1920x1080, held-2400x1200, held-ja-1920x1080, held-vierkant-1200x1200, held-vierkant-600x600, held-vierkant-ja-1200x1200, held-itch-630x500), met Read bekeken, plus uitsneden rond de pijl op 2 tot 4 keer vergroot (PIL) en pixelmetingen langs de pijlpunt.
Akkoord: nee (pijlpunt raakt het merkplaatje in held-vierkant-ja-1200x1200 en held-itch-630x500; blinde test ronde 3 nog zonder uitslag op origin/main).

### Moet-punt ronde 3: opgelost?
| Beeld | Pijltekst vrij van de schilden? | Pijl vrij van het merkplaatje? |
|---|---|---|
| held-1920x1080 | ja, "1 click" midden in de opening | ja |
| held-2400x1200 | ja | ja |
| held-ja-1920x1080 | ja, "ワンクリック" kleiner en past met ruimte aan beide kanten in de opening (uitsnede 2x) | ja |
| held-vierkant-1200x1200 | ja, "1 click" en pijl lopen boven de schilden langs, ruim vrij | ja, ruim 30 px tussen plaatje en tekst |
| held-vierkant-600x600 | ja (uitsnede 4x) | ja |
| held-vierkant-ja-1200x1200 | ja, "ワンクリック" staat links van de pijl in leeg vlak | NEE. De bovenpunt van de pijlpunt (x ongeveer 705 tot 720) loopt 2 tot 4 px in de onderrand van het merkplaatje (gemeten: geel op y 446 tot 450, plaatje loopt tot y 450). Op ware grootte zie je de pijlpunt onder het plaatje geklemd. |
| held-itch-630x500 | ja, "1 click" links van de pijl | NEE, rakelings. Bovenpunt van de pijlpunt op y 165, onderrand plaatje op y 161 tot 163: 1 tot 2 px donker ertussen; oogt vastgeplakt. |

Het moet-punt uit ronde 3 (tekst over de schilden) is dus opgelost in alle vier genoemde beelden. Maar de nieuwe opmaak voor vierkant-ja en itch zet de pijl zo hoog dat de pijlpunt tegen het merkplaatje komt. Dat is nieuw kapot, en held-vierkant-ja is het eerste BOOTH-beeld voor de Japanse markt.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Getallen ongewijzigd en kloppen met held.json: 1.39 m (hoogte_mm 1394.0), Bambu Lab A1 256 mm, 18 parts (stukken 18), 77 pins (pennen 77), every part fits (alle_passen true). Japans gelijk. | feit | hoog | |
| A2 | Renders niet veranderd; alleen opmaak.py en de jpg's (git show --stat). Oordelen A5 tot A7 uit ronde 3 blijven gelden. | feit | hoog | |
| A3 | Geen klik-, magneet- of printclaim; nergens "we printed" of "not print tested". "1 click" slaat op het splitsen, zoals in ronde 3. | feit | hoog | |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Render-regel op elk beeld, Engels en Japans, los van de schilden. | feit | hoog | regel 5 |
| B2 | Maten ongewijzigd (1920x1080, 2400x1200, 1200x1200, 600x600, 630x500). | feit | hoog | |
| B3 | Geen persoonsgegevens, geen AI-beeld. | feit | hoog | regel 2, 5 |

### Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Engels vierkant (1200 en 600): de oplossing is netjes. Plaatje, "1 click", pijl, schilden: een rustige stapel van boven naar beneden. Beter dan ronde 3. | | |
| C2 | Japans vierkant en itch: de pijl hangt aan het merkplaatje, de pijlpunt zit eronder geklemd. Daardoor oogt de bovenkant propvol, terwijl er tussen plaatje en schilden wel ruimte is. | Pijl 15 tot 25 px (1200) of 8 px (itch) lager zetten, of het plaatje iets hoger; de pijlpunt moet duidelijk lucht hebben, net als in het Engelse vierkant. | klein |
| C3 | Japans vierkant: de pijl begint in leeg vlak rechts van "ワンクリック" en niet bij het linkerschild; de richting links naar rechts leest wel. | Mag zo. | |
| C4 | held-ja-1920: tekst nu kleiner dan "1 click" in het Engels, maar nog goed leesbaar en vrij. Goed. | | |

### Deel C: is het goed genoeg?
Blinde test: ronde 3 (set click-cuts-droom-held) staat in wachtrij.txt en heeft nog geen uitslag op origin/main (laatste Click Cuts-uitslag is click-cuts-droom-held-r2). Volgens de regel geen akkoord zonder uitslag GESLAAGD.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Droom | 8 | Ongewijzigd ten opzichte van ronde 3: levensgroot schild naast een bed tot zijn knie, rechts in gekleurde delen. |
| Duidelijkheid | 8 | Pijl en tekst lezen nu in elk formaat zonder botsing met de schilden; Engels vierkant duidelijk beter. |
| Vakwerk | 7 | 1920, 2400, ja-1920 en beide Engelse vierkanten zijn nu netjes (8). Het cijfer blijft 7 door de pijlpunt die het merkplaatje raakt in het Japanse BOOTH-vierkant en het itch-beeld. |

### Moet (blokkeert akkoord)
1. held-vierkant-ja-1200x1200 en held-itch-630x500: pijlpunt duidelijk los van het merkplaatje (minstens zo veel lucht als in held-vierkant-1200x1200), zonder dat pijl of "ワンクリック" / "1 click" een schild raakt.
2. Blinde test ronde 3 (of een nieuwe ronde met deze beelden) GESLAAGD.

### Kan (mag later)
- Kan-punten uit ronde 3 blijven staan (vierkant: schilden groter, g3 inzetje, g4 zijlicht, g2 zelfde kant).

## Daan, 14 dec 20:14
Wat ik keurde: `ontwerp/cuts-droom/beelden/held-1920x1080.jpg` (commit fb61544b2, ronde 4; met Read groot bekeken en met PIL verkleind naar 400x225), ter samenhang held-2400x1200, held-vierkant-600x600, held-vierkant-ja-1200x1200, held-itch-630x500, g2-paneel, g3-vlak en g4-bed (1920). Getoetst aan held.json, LEESMIJ.md (model Kite Shield, Poly Haven, CC0; `knip_echt`) en de blinde test r3 (GESLAAGD, Gemini plek 1,0, Mistral deed niet mee). Naast het tegeltje gelegd (met curl gehaald): het huidige og:image van https://duinhouwer8.gumroad.com/l/click-cuts (paard, https://public-files.gumroad.com/tlcfbojlwk76ujjh17za9tlpntao), en de hoofdbeelden van twee vaste toppers op Superhive: BoxCutter (https://assets.superhivemarket.com/store/product/112542/image/xlarge-0f95a3f206efc281fcff3c2140bd8786.png) en FLIP Fluids (https://assets.superhivemarket.com/store/product/152315/image/xlarge-c9f955c778bbb4d4db2223fc1fb33749.jpeg). De lijst op verkoop sorteren lukte met curl niet; dat het toppers zijn is GOK op naam.
Akkoord: **ja**

| Vraag | Cijfer | Waarom |
|---|---|---|
| Leesbaar als klein tegeltje | 8 | Op 400x225 lees je "Life-size shield. Home printer." en het merkplaatje meteen; de twee schilden en de pijl "1 click" zijn duidelijk. Minder tekst dan het paard (geen drie opsommingen meer), dus rustiger. De bijschriften onder de schilden ("1.39 m tall", "18 parts, 77 pins") en de render-regel zijn op tegelgrootte te klein om te lezen; op de productpagina zelf zijn ze goed leesbaar. BoxCutter en FLIP Fluids zijn sfeerbeelden zonder uitleg; wij zeggen in één regel wat het doet. |
| Droom in één oogopslag | 9 | Een levensgroot ridderschild waarvan het hele bouwvolume van de printer maar tot de punt reikt, en ernaast hetzelfde schild in vakken: "dat kan ik ook maken" zonder te lezen. Veel sterker dan het paard (520 mm, oogt als beeldje). Het enige wat de droom nog groter maakt is iets draagbaars (helm, harnas), zoals Gemini ook noemde. |
| Eerlijkheid | 9 | "Render in Blender, not a photo of a print." staat op alle renders (Japans ook), g2 draagt "Screenshot of Blender with Click Cuts." Getallen kloppen met held.json: 1394 mm = 1.39 m, A1 256 mm, 18 stukken (rechts 6 rijen van 3), 77 pennen, alle_passen true; g2 toont 1393 en 18 parts, 77 pins. Rechts is het origineel geknipt langs de echte snijvlakken (LEESMIJ, render 10); dat is eerlijk zolang de galerij (g2, g4) de echte delen van de add-on laat zien, en dat doet hij. Geen merk of inhoud van anderen: het schild is CC0, het zwaard en kruis horen bij die textuur, Bambu Lab A1 staat er alleen als printermaat. Eén puntje: de textuur rechts kan doen denken dat de delen in kleur uit de printer komen; links staat dezelfde textuur als "jouw model", dus ik laat het staan. |

De reeks hoort bij elkaar: zelfde paarse achtergrond, letter, merkplaatje en onderregel. De pijltekst staat in alle formaten nu vrij van de schilden (moet-punt r3 opgelost).

Kan (blokkeert niet):
- held-vierkant-ja-1200x1200: de pijlpunt raakt de onderrand van het merkplaatje "Click Cuts"; 10 tot 15 px lager zetten.
- Op het tegeltje zijn de bijschriften onleesbaar; "1.39 m" eventueel groter of dichter bij de kop, want dat getal is de droom.
- Volgende ronde: een draagbaar stuk (helm of schouderstuk) als tweede beeld, en zodra er een echte printfoto is die vooraan.

## Ronde 5 (nakeuring)
# Nakeuring Click Cuts-beelden ronde 5 (pijl tussen merkplaatje en schilden), 14 dec 2026 20:15, aparte nakeurder
Wat ik keurde: commit 803f5c191. De vier gewijzigde beelden (held-vierkant-1200x1200, held-vierkant-600x600, held-vierkant-ja-1200x1200, held-itch-630x500) met Read op ware grootte bekeken, uitsneden rond plaatje, pijl en schilden 2 tot 5 keer vergroot (PIL), en per kolom de pixels gemeten van onderrand plaatje, pijl met punt en bovenkant rechterschild. Daarna held-1920x1080, held-2400x1200, held-ja-1920x1080, g2-paneel, g3-vlak en g4-bed (1920) met Read bekeken. git show --stat: alleen de vier beelden, opmaak.py en dit bestand veranderd.
Akkoord: ja

### Moet-punten ronde 4: opgelost?
| Beeld | Onderrand plaatje | Pijl met punt (bovenkant tot onderkant) | Lucht tot plaatje | Bovenkant rechterschild onder de punt | Lucht tot schild |
|---|---|---|---|---|---|
| held-vierkant-1200x1200 | y 392 | y 426 tot 470 | 33 px | y 504 | ongeveer 33 px |
| held-vierkant-600x600 | y 195 | y 214 tot 235 | 18 px | y 252 | ongeveer 16 px |
| held-vierkant-ja-1200x1200 | y 450 | y 474 tot 487 (kleinere punt) | 23 px | y 504 | ongeveer 16 px |
| held-itch-630x500 | y 162 | y 172 tot 183 (kleinere punt) | 9 px | y 190 | ongeveer 6 px |

1. Pijlpunt los van het merkplaatje in vierkant-ja en itch: opgelost. Vierkant-ja ging van 2 tot 4 px overlap naar 23 px lucht, itch van 1 tot 2 px naar 9 px. Op ware grootte en vergroot zie je overal een duidelijke donkere strook boven en onder de pijl. Pijl en "ワンクリック" / "1 click" raken geen schild; de tekst staat links van de pijl in leeg vlak, boven het linkerschild (dat begint pas rond y 565 in 1200).
2. Blinde test ronde 3: GESLAAGD (organisatie/blindtest/uitslag/click-cuts-droom-held-r3-2026-12-14-2007.md, regel 9).

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Getallen ongewijzigd: 1.39 m, 18 parts, 77 pins, Bambu Lab A1 256 mm, Japans gelijk. | feit | hoog | |
| A2 | Alleen de pijl is verplaatst; renders, koppen en bijschriften gelijk aan ronde 4. | feit | hoog | git show --stat |
| A3 | Geen klik-, magneet- of printclaim. | feit | hoog | |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Render-regel op elk beeld (Engels en Japans; g2 zegt eerlijk "Screenshot of Blender"). | feit | hoog | regel 5 |
| B2 | Maten kloppen, geen persoonsgegevens, geen AI-beeld. | feit | hoog | regel 2, 5 |

### Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De bovenkant van vierkant-ja en itch oogt nu rustig: plaatje, pijl, schilden als drie losse lagen, net als het Engelse vierkant. | | |
| C2 | In vierkant-ja en itch is de pijl dunner en de punt kleiner dan in het Engelse vierkant (punt ongeveer 13 px tegen 44 px hoog). Leest goed, maar het Engelse vierkant heeft meer kracht. | Mag zo; kan later bij een nieuwe opmaak gelijk getrokken worden. | klein |
| C3 | Itch: 6 px tot de bovenrand van het rechterschild is krap maar vrij; op 630x500 valt het niet op. | | |
| C4 | Rest (1920, 2400, ja-1920, g2, g3, g4) ongewijzigd en heel; niets verschoven of afgesneden. | | |

### Deel C: is het goed genoeg?
Blinde test ronde 3 GESLAAGD.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Droom | 8 | Ongewijzigd: levensgroot schild naast het gouden bedkader, rechts in 18 gekleurde delen. |
| Duidelijkheid | 8 | Kop, merk, "1 click" met pijl van heel naar delen, getallen eronder; in elk formaat zonder botsing. |
| Vakwerk | 8 | Het enige moet-punt uit ronde 4 is weg, met gemeten lucht in alle vier beelden; de rest van de set is netjes. |

### Moet (blokkeert akkoord)
Geen.

### Kan (mag later)
- Pijl in vierkant-ja en itch even dik maken als in het Engelse vierkant (C2).
- Kan-punten uit ronde 3 blijven staan (vierkant: schilden groter, g3 inzetje, g4 zijlicht, g2 zelfde kant).
