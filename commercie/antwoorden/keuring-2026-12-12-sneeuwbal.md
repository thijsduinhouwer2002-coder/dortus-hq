# Keuring sneeuwbal "jouw personage als figuur", 12 dec 2026, aparte keurder (agent)
Wat ik keurde: `producten/blender-gewrichten/sneeuwbal/figuur_beeld.py` en `.sh`; testuitvoer in dortus-uitgaven/klanten/proef-sneeuwbal (vroid en mixamo: beeld, clip, overgeslagen.txt, uitslag.json, beeld.log; beelden zelf bekeken, plus losse beelden 0, 24, 48 en 72 uit beide clips); `commercie/plaatsrij/2026-12-12-sneeuwbal-aanbod.md`; `commercie/antwoorden/2026-12-12-koper-sneeuwbal.md`; diff in dortus-site (click-joints/docs/index.html, ja/avatar/index.html).
Akkoord: nee (teksten bijna goed; het beeld zelf is nog niet iets dat iemand trots deelt)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Beide runs leveren een PNG van precies 1080 x 1350 en een clip van 4,0 s, 96 beelden, h264, 1080 x 1350. "Render" linksboven, klein "Made with Click Joints Pro" linksonder, ook in de clip stil in beeld. | Feit (ffprobe, file, Read) | hoog | |
| A2 | overgeslagen.txt is helder en eerlijk: VRoid 9 van 9, Mixamo 4 van 9 met de reden per gewricht. Klopt met de log ("KLAAR: 9 ... 0", "KLAAR: 4 ... 5"). | Feit | hoog | |
| A3 | uitslag.json van beide runs bevat in `fouten` nog "clip: enum FFMPEG not found", terwijl de clip nu wel gemaakt is. Oorzaak: bij een herhaalrun vanaf figuur.blend laadt het script de oude uitslag.json in UITSLAG en wist `fouten` niet. Wie uitslag.json leest, denkt dat de clip mislukt is. | Feit (log en json naast elkaar) | hoog | `UITSLAG["fouten"] = []` na het laden |
| A4 | De docstring belooft "ellebogen en knieën half gebogen". Bij VRoid zijn de knieën gebogen maar de armen staan kaarsrecht in T-pose (voor- en zijaanzicht). Bij Mixamo buigen de ellebogen wel. | Feit (beelden) | hoog | as van de elleboogbuiging bij VRoid nakijken in `pro_demo.render(buig=True)` |
| A5 | Bij VRoid is het gezicht een egale bruine vlakte met lege oogkassen (de texturen vallen weg door objectkleur in Workbench). Het personage is daardoor slecht herkenbaar als "mijn personage". | Feit (beeld) | hoog | |
| A6 | Mixamo-beeld: onderbenen hangen los onder de knie met een schijf zichtbaar, in de clip (beeld 24) een open snijvlak bij de schouder waar Pro de schouder oversloeg. Het ziet eruit als een kapot model, niet als een figuur. | Feit (beeld en clip) | hoog | |
| A7 | Headless Blender 5.3 klopt (log). Dat Pro 1.2.24 gebruikt is, staat niet in de log; het script krijgt alleen een zip-pad. | Vermoeden | midden | versie van de geïnstalleerde extensie loggen |
| A8 | Input: .vrm, .fbx, .glb/.gltf en .blend volgens de docstring; VRM en FBX getest. "VRoid" is een VRM-export, dus gedekt. | Feit voor VRM en FBX | hoog | |
| A9 | Site-diff: HTML klopt (entiteiten, mailto goed gecodeerd, umami-event aanwezig), tekst gelijk aan blok 2 en 2b van het aanbod. | Feit | hoog | |
| A10 | Kopersbedankje bevat alles wat gevraagd is: dank, aanbod tweede personage, foto als ze printen, review via de Gumroad-bibliotheek (link geeft 200), affiliate-link https://duinhouwer8.gumroad.com/affiliates (geeft 200), de toestemmingszin letterlijk. | Feit (curl) | hoog | |
| A11 | In bedankje A staat "May we show your picture on our store page?" terwijl de koper op dat moment nog geen beeld heeft. Dat leest raar. | Feit | hoog | zin koppelen aan de printfoto of het beeld dat ze terugkrijgen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `check.py`: "Controle openbare repo: OK". | Feit | hoog | 2 |
| B2 | In de repo staan alleen figuur_beeld.py (216 regels) en figuur_beeld.sh (20 regels); geen klantbestand. Uitvoer staat in dortus-uitgaven. | Feit | hoog | 2 |
| B3 | Geen "prints", "clicks", "snaps", "print tested" of "ready to print" in de klantteksten; overal "It's a render, not a print". | Feit (grep) | hoog | 5 |
| B4 | Geen functies van v1.3 genoemd. Geen AI in titels. "Meshy of Tripo" alleen als soort model op de bestaande JA-pagina, mag. | Feit | hoog | 5 |
| B5 | Cijfers in het aanbod (9 van 9, 4 van 9) staan als GEZIEN en kloppen met de testuitvoer. | Feit | hoog | 5 |
| B6 | architectuur.md heeft een sneeuwbal-paragraaf (regel 182). | Feit | hoog | bouwen |
| B7 | Het figuur.blend (83 MB) van de koper staat nog in dortus-uitgaven/klanten/proef-sneeuwbal/mixamo. Niet in de repo, maar de eigen regel is "wissen na het antwoord". | Feit | hoog | eigen werkwijze |
| B8 | JA-pagina zegt "画像はあなたの許可なしにどこにも載せません" maar niet dat de model gewist wordt; de EN docs wel. Kleine ongelijkheid, geen fout. | Feit | hoog | 5 |
| B9 | Japans is natuurlijk en beleefd. Twee plekken kunnen soepeler: "ご自分のリンクで売れるたびに売上の 40% を受け取れます" (beter: "ご自分の紹介リンクから売れるたびに、売上の 40% をお受け取りいただけます"), en "あなたの画像" in het bedankje (beter: "お送りいただいた写真や画像"). De JA-pagina zegt "返信は英語になります" terwijl er nu een JA-mailantwoord (1b) is: kies één. | Feit | midden | taal |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Gezicht zonder ogen en zonder huidkleur (VRoid). Voor een VTuber of VRoid-maker is het gezicht het personage; zo herkent hij het niet en deelt hij het niet. | Hoofddeel renderen met de eigen textuur (Workbench `color_type` per object kan niet, dus Eevee met de originele materialen en alleen een gekleurde rand of tint per deel), of het hoofd op TEXTURE en de rest op kleur in twee passes samengevoegd. | midden |
| C2 | Houding: T-pose met gestrekte armen en gebogen knieën zonder grond. Het ziet eruit alsof de figuur valt of zweeft, niet als een speelgoedfiguur die staat. | Armen omlaag of ellebogen 45 graden naar voren, benen recht of één knie licht gebogen, voeten op een vloer met contactschaduw of een ronde voet (sokkel). | midden |
| C3 | Kleuren: zes pastels door elkaar maken het druk en vaal, het lijkt op een foutweergave, niet op een "kit". | Lijf in één lichte kleur (wit of grijs, zoals een printkit) en alleen de gewrichtsdelen of de delen in twee accentkleuren. | klein |
| C4 | De sneeuwbal heeft geen weg terug: er staat geen adres in beeld. Wie het gedeelde beeld ziet, weet niet waar hij moet zijn. | Onder "Made with Click Joints Pro" klein "dortus.com/click-joints". | klein |
| C5 | Figuur vult door de gespreide armen maar ongeveer 60 procent van de hoogte; veel lege ruimte. | Na C2 strakker kaderen (ortho_scale lager), figuur 80 procent van de hoogte. | klein |
| C6 | Mixamo-uitslag (4 van 9) levert een beeld dat het merk schaadt. | Regel in het script of de werkwijze: onder 6 van 9 gewrichten, of bij een open snijvlak, geen deelbeeld sturen maar het eerlijke lijstje plus aanbod om ze met de hand te plaatsen. | klein |
| C7 | Clip: één rustige draai, tekst staat stil, goed. Met de T-pose oogt de rugkant leeg. | Komt mee met C2. | |

## Deel C: is het goed genoeg?
Geen winkelhoofdbeeld, dus geen blinde test. Vergeleken met de productrenders van Dummy 13 en andere poseerbare printfiguren op Printables en MakerWorld (staande pose, één of twee kleuren, sokkel); niet naast elkaar gelegd met een link, dus dat is een vermoeden uit ervaring.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 4 | Techniek klopt (formaat, labels, scharnieren zichtbaar), maar gezicht zonder ogen, zwevende T-pose en vale kleuren. Mixamo: 2, oogt kapot. |
| Zou ik het zelf delen als het mijn personage was? | 3 | Ik zou het laten zien om de scharnieren, niet trots delen als "kijk, mijn personage als figuur". |
| Zou Thijs er trots op zijn? | 4 | Het idee wel, dit beeld nog niet. |

## Moet (blokkeert akkoord)
1. Gezicht met eigen textuur of in elk geval herkenbaar (C1).
2. Staande pose op een vloer of sokkel, armen niet in T-pose; ellebogen buigen ook bij VRoid (A4, C2).
3. Geen deelbeeld sturen bij weinig gewrichten of een open snijvlak; dan alleen het lijstje (A6, C6).
4. `fouten` leegmaken bij een herhaalrun, zodat uitslag.json niet liegt over de clip (A3).
5. Bedankje A: de toestemmingszin koppelen aan iets wat de koper al heeft of gaat sturen, bijvoorbeeld na de foto-zin: "If you send a photo or a character, may we show your picture on our store page?" Zin "May we show your picture on our store page?" blijft letterlijk staan (A11).

## Kan (mag later)
1. "dortus.com/click-joints" klein in beeld (C4); eerlijk gezegd bijna een moet voor een sneeuwbal.
2. Rustiger kleuren (C3) en strakker kader (C5).
3. Pro-versie loggen in beeld.log (A7).
4. JA: affiliate-zin en "あなたの画像" soepeler; "返信は英語になります" gelijktrekken met het JA-mailantwoord; wissen van het model ook op de JA-pagina noemen (B8, B9).
5. Proefbestand figuur.blend van de koper wissen als de proef klaar is (B7).
6. De teksten (aanbod, docs-blok, JA-punt) mogen live zodra het beeld de moet-punten haalt; nu niet pushen, want de tekst belooft een beeld om te delen.

## Nakeuring 12 dec
Aparte keurder (agent), alleen de moet-punten en deel C. Zelf bekeken: beide PNG's, losse beelden 0, 30, 48 en 72 uit beide clips (ffmpeg), alleen-intern-niet-sturen.png, de drie uitslag.json, overgeslagen.txt en beeld.log, figuur_beeld.py (regels 30 tot 300), de twee teksten en de site-diff. `check.py`: "Controle openbare repo: OK".

| Moet | Opgelost | Bewijs |
|---|---|---|
| 1. Gezicht herkenbaar | ja | VRoid-beeld: ogen, huidkleur, haar, strik en kleding in de eigen kleuren (kleur_over.py, `gekleurde_punten` 324995). Het personage is nu duidelijk dat personage. |
| 2. Staande pose, ellebogen ook bij VRoid | ja, binnen het gemeten bereik | VRoid: benen recht, voeten plat naast elkaar, zweeft niet. Schouders 17,5 graden (bereik ±20, marge 3), ellebogen 67,7 van 135. Bij VRoid buigt de elleboog in het vlak naar voren (zijbeeld 72: onderarm voor de buik), dus van voren en van achteren lezen de armen nog als T-pose; met een schouderkogel van 20 graden kan het niet lager zonder meer te beloven dan gemeten. Mixamo-eigen: echte staande pose, hand op de heup, voeten op de grond. |
| 3. Geen deelbeeld bij weinig gewrichten | ja | Koper-Mixamo (4 van 9): geen figuur-1080x1350.png en geen clip, alleen alleen-intern-niet-sturen.png; log "GEEN DEELBEELD: 4 gewrichten geplaatst, minder dan 6"; `deelbaar: false`. Het proef-figuur.blend van de koper is weg. Een open snijvlak wordt niet apart getest; overgeslagen gewrichten maken geen snede, en in mixamo-eigen (heupen overgeslagen) zag ik geen open vlak in beeld 0, 30 en 48. |
| 4. `fouten` leeg bij herhaalrun | ja | Regel 259 `UITSLAG["fouten"] = []` na het laden; alle drie uitslag.json hebben `"fouten": []` en de clip bestaat (h264, 1080 x 1350, 96 beelden). Pro-versie 1.2.24 staat in uitslag.json en beeld.log. |
| 5. Toestemmingszin in bedankje A | ja | Regel 21: "If you print one of your figures, I'd love to see a photo. If you send a photo or a character: may we show your picture on our store page?" De zin staat erin, nu gekoppeld aan iets wat de koper stuurt (kleine m na de dubbele punt, prima). |

Ook gezien: adres "dortus.com/click-joints" staat in beeld en clip (kan 1 gedaan). Geen "prints", "clicks", "snaps", "print tested", "ready to print", geen v1.3, geen AI in de nieuwe teksten; overal "render, not a print".

Kan (blokkeert niet):
1. VRoid: de stilstaande PNG vanuit een hoek van ongeveer 30 graden renderen, dan ziet men de gebogen elleboog en oogt het minder als T-pose.
2. VRoid: groene vegen achter op de dijen en knieën (beeld 30 en 48) en dunne groene lijnen op de dijen; overgezette kleur rond de gewrichtsvlakken. Achterkant oogt daardoor wat vlekkerig.
3. VRoid: onder het vest zit alleen wit, het leest als ondergoed. Nakijken of een rok of broek van het model bij het samenvoegen wegvalt (vermoeden, niet gecontroleerd in het bronmodel).
4. Het interne beeld draagt ook "Made with Click Joints Pro · dortus.com"; omdat het nooit verstuurd wordt geen probleem, maar een label "intern" in beeld voorkomt vergissingen.
5. In de site-diff zit ook een vergelijkingstabel op click-joints/index.html; die hoort niet bij deze keuring en is hier niet gekeurd.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Herkenbaar personage in eigen kleuren, nette staande Mixamo-pose, adres in beeld. VRoid-armen nog in T-houding en vlekken op de achterkant houden het onder de beste productrenders. |
| Zou ik het zelf delen als het mijn personage was? | 6 | Ja, als VRoid-maker zie ik nu mijn eigen personage met gewrichten; dat is deelbaar. |
| Zou Thijs er trots op zijn? | 7 | Het idee werkt nu in beeld, eerlijk gemaakt, met poort voor slechte uitslagen. |

Akkoord: ja
