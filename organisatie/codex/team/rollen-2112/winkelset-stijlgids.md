# Winkelset Click Joints Pro: stijlgids en shotlijst, versie 2 · V4, 22 dec 2026, 12:42 NL
**De regel: één kamer, één draaischijf, één licht. Logo, letter en goud staan in elk beeld op dezelfde plek en betekenen hetzelfde. Alleen figuur en camera veranderen.** **Akkoord van Thijs op 22 dec, 13:08 NL** (via de hoofdchat). Uitvoering: `ontwerp/winkelset/reeks.json` (namen, camera, houding, koppen) en `opmaak.py`; wijkt dit stuk daarvan af, dan geldt de json.
Versie 2 volgt op de eerste render (`dortus-uitgaven/winkelset-2212/stijl1`, script `ontwerp/winkelset/atelier.py`), `winkelset-top5.md` (N4) en `winkelset-vervanglijst.md` (V5). Waarden zijn startwaarden (GOK); de metingen in deel 7 beslissen.
**Wat ik in de render zag:** de kamer klopt. Fout zijn:
1. Planken en strips zijn het felst in beeld: strip 196 en plankrand 126 van 255, een beeldje 120. Het oog gaat naar de kast.
2. Een beeldje staat recht achter het hoofd, en op tafel ligt een lichtvlek (gemiddeld 73 tot 79).
3. **Goud zit op de verkeerde plek:** hele snijvlakken zijn goud (onder het hoofd, rond de mouwen, onder de rok), terwijl de nekkogel turquoise en de elleboogkogels blauw zijn. In elkaar gezet lijken de gouden randen een fout.
4. D zonder gezicht is een paspop, en vijf effen kleuren maken er kinderspeelgoed van.
## 1. Het decor, nieuwe waarden voor atelier.py
| Onderdeel | Nu | Wordt |
|---|---|---|
| Houten voorrand (`HOUT`) | `#77402B` | **weg**; plank zelf `#1B232E`, ruwheid 0,6 |
| Lichtstrips (`WARM`) | `#FFBB73`, gloed 5,0 | `#FFD9B0`, gloed 2,0. Doel gemeten: hooguit 100 |
| Planklampen | 3,2 W, kleur (1 / 0,66 / 0,37) | 1,4 W, kleur (1 / 0,80 / 0,62) |
| Beeldjes (`GRIJS`) | 15 stuks, `#5F6670` | **5 stuks**, `#3A414B`, alleen in de vakken links en rechts, nooit achter het figuur. Doel: hooguit 55 |
| Kast en achterwand | y -0,53 en -0,62 | 0,27 m verder naar achteren, dus vanzelf waziger |
| Tafel | `#151C26`, ruwheid 0,33 | `#0E131B`, ruwheid 0,55. Doel: 25 tot 40, geen vlek |
| Rand in de schijf (`MINT`) | gloed 2,2 | gloed 1,4 |
| Hoofdlicht | 13 W, 0,40 m, (1 / 0,86 / 0,70) | 15 W, 0,30 m, (1 / 0,93 / 0,85): meer vorm, wit blijft wit |
| Invullicht / randlichten | 5 W / 11 W elk | 3,5 W / 16 W elk: het figuur komt los van de achtergrond |
| Scherpte | f/3,2 | **f/5,6**, scherp op het gezicht. Bij f/3,2 worden handen onscherp (uitgerekend) |
| Doorschijnen (`sss`) | 0,10 | 0 voor robot, hond en ridder; 0,05 voor huid |

**Camera, één figuur stil:** 98 mm, `sensor_fit` VERTICAL 36, afstand 0,97 m, hoogte 0,24, doel z 0,148. Schaal elk figuur naar 0,30 m hoog (de hond naar 0,23 m lang); dat vult dan **84%** van de hoogte. Open: afstand 1,07, doel z 0,18 en spreiding `uit` 0,6, dan past het net. De voorkant van de schijf mag onderin afgesneden zijn. Liggend beeld: figuur met het midden op x 1300 van 1920.
**Nooit in beeld:** houten bureau, snijmat, kopje, toetsenbord, schilderijen, daglichtkamer, printer, filamentrollen, hand, paars, oranje of wit als achtergrond, AI-beeld, tweede kopletter, prijs, merken of bekende personages.
## 2. Rollen
**Hoofdrol: de Dortus-robot** (10 delen, 9 gewrichten). Breed, vizier met lichtjes, gewrichten goed te zien. Neem het aantal altijd uit het verslag van de uitvoer die je rendert: in eerdere runs was het soms 8.
**Een model van V3 (`winkelset-modellen.md`, was er om 12:42 nog niet) neemt de hoofdrol over als het alles haalt:** licentie staat verkoopbeelden toe en is met link nagekeken; Pro maakt minstens 7 gewrichten; elk deel is één stuk zonder rafels; op 120 px herken je wat het is.
| Bijrol | Pro maakte | Kleur | Waarvoor |
|---|---|---|---|
| **VRoid D** | 10 delen, 9 gewrichten | **altijd eigen kleur met gezicht** | de VRoid-koper herkent zichzelf |
| Hond (`figuur_hond.py`) | 10, 9 | palet B | ander silhouet |
| Tekenpop (`figuur_tekenpop.py`) | 10, 9 | palet C | meteen "poseerbaar" |
| VRoid F, kattenoren | 9, 8 | eigen kleur | tweede avatar |
| Ridder `Knight0-320` | 5, 4 | palet C | fantasy; schouders en knieën bewegen niet |

Alleen in de lus: VRoid E en G (eigen kleur), robot B, mech Mike, Quaternius-ridder. Goede modellen van V3 vervangen deze vier als eerste. Niet gebruiken: Cat Pilot (rafels) en het aangeklede mensfiguur.
**Gezicht van D:** kleur van de bron op de Pro-delen, zoals in `pose-2112-kleur`. Niets bijtekenen, geen gaten verbergen. Op het beeld staat dan "3D render · STL files, no color" en in de tekst eronder: "Colors and faces are painted on for these renders. STL files carry no color." Zijn de spleten in de pony te zien op 1920 px, draai hem dan of maak eerst een nieuwe uitvoer.
## 3. Kleurtaal
**Goud `#FFB020` = gewricht.** Alleen kogel, pen, scharniertong en de binnenkant van de kom; ruwheid 0,22, metaal 0,35, gloed 0,15. Snijvlakken krijgen de kleur van hun deel, half zo licht. `GOUDVLAK` in atelier.py pakt nu elk vlak dat niet materiaal 0 is; kies in plaats daarvan de vlakken binnen de kogelstraal of rond de scharnieras. **Toets:** in elkaar gezet zie je bijna geen goud, open zie je bij elk gewricht goud.
| Deel | Robot | Palet B | Palet C |
|---|---|---|---|
| hoofd en romp | `#F3F1EA` | `#E8506A` | `#7A5CF0` |
| bovenarmen en dijen | `#2F62FF` | `#F4E6D2` | `#2BBFB0` |
| onderarmen en handen | `#FF5A6E` | `#3F7BFF` | `#FF7A9C` |
| onderbenen en voeten | `#2BBFB0` | `#2BBFB0` | `#F4E6D2` |

Drie kleuren plus wit of crème per figuur, niet zes. De robot houdt zijn donkere vizier, lichtblauwe ogen en antraciet buizen; alleen het pantser krijgt de deelkleur. Zijn oranje vervalt, dat lijkt op goud. Vóór = grijs `#AEB4BD`.
## 4. Vaste plekken (1920 x 1080; andere formaten naar hoogte omrekenen)
- **Logo** met "Click Joints Pro", Inter 700, 34 px: altijd linksboven, 96 / 72. **"3D render"**, Inter 600, 26 px, `#C9D1DC`: rechtsonder, 96 / 60 van de rand; naast panelen en op 630x500 onder de kop, zodat het nooit over een figuur valt. Op elk gekleurd beeld van Pro en Free: "3D render · STL files, no color"; Click Bind alleen "3D render" (V1, 22 dec).
- **Kop:** Bricolage Grotesque 800, 96 px, `#F7F4EE`, hooguit drie regels, altijd links tussen x 96 en 760, onderkant y 900. Eén woord goud, alleen als het over gewrichten gaat.
- **Pil:** Inter 600, 30 px, wit op `#0E131B` 85%, gouden lijn van 3 px. **Kop en pillen samen hooguit 8 woorden**, logo, renderlabel en de pillen "Free" en "Pro" niet meegeteld. Script: `ontwerp/winkelset/opmaak.py`. Uitleg hoort in de winkeltekst.
## 5. Acht beelden voor Gumroad (stil 1920 x 1080, bewegend 1280 x 720)
| # | Vraag | Wat je ziet | Tekst | Vorm |
|---|---|---|---|---|
| **1** | Wat is dit? | de robot alleen, open, op x 1300 (atelier.py toont één figuur per beeld; drie naast elkaar is beeld 1b voor onderaan de pagina) | **Your character, made to pose.** | **stil** |
| **2** | Ook voor mijn figuur? | de lus: drie vakken, vier drietallen | geen kop, alleen logo en label | GIF, 5,6 s |
| **3** | Wat heb ik straks? | D met gezicht, arm omhoog, knie op, 84% hoog | **A new pose every day.** | stil |
| **4** | Staat hij echt anders? | robot, camera vast, drie houdingen: elleboog 20, 60, 90 en knie 0, 40, 80 graden; 0,5 s bewegen, 0,9 s stil | **Elbows and knees that bend.** | GIF, 4,2 s |
| **5** | Welke gewrichten? | twee vakken, 135 mm, gewricht 45% hoog: knie buigt tot de stop, schouder draait hooguit 20 graden | **Ball joints. Hinges. Built in.** | GIF, 4 s |
| **6** | Hoeveel werk? | echte opname met de robot: rig kiezen, knop, delen. 3D-venster `#111924` | **One button: Figure from rig** (pil "sped up") | GIF, 6 s |
| **7** | Wat krijg ik? | de tien delen van de robot op tafel, van boven (40 graden, 70 mm), goud naar de camera | **10 parts. Export as STL.** | stil |
| **8** | Waarom niet gratis? | twee robots: links wijst een aanwijzer de plek van één gewricht aan, rechts de rig met alle negen; pillen "Free" en "Pro" | **Place joints manually. Or use your rig.** | stil |

De lus staat ook bovenaan de tekst. "Different rigs, different joints" (zes figuren met hun aantal: 9, 9, 9, 9, 8, 4) wordt beeld **T** in de tekst, met "Results vary by model". **Oude nummers in V2 en V5:** 1 = nu 1 en 2; 2 tot 6 = nu 3 tot 7; 7 = T; 8 = 8.
**De lus:** 20 beeldjes per seconde, 28 per drietal. 0 en 1 grijs en heel; 2 tot 9 kleur aan, snel open en zacht stil; 10 tot 18 open, draait 8 graden door; 19 tot 25 dicht **in een andere houding**; 26 en 27 vast, dan harde wissel. Vak 426 x 720, camera op 1,07 m, doel z 0,18, spreiding 0,5: open 90%, heel ongeveer 77%, schaal vast per figuur. Drietallen: (a) D / robot / hond · (b) tekenpop / F / Mike · (c) Knight0 / E / robot B · (d) Quaternius-ridder / G / hond in palet C.
**Houdingen:** alleen binnen het bereik in het Pro-verslag, om de eigen as, zonder dat delen elkaar snijden. Ook de hoeken van beeld 4 eerst nakijken.
## 6. Alle formaten (opnieuw renderen met die camera, niet afsnijden)
| Plek | Formaat | Beelden |
|---|---|---|
| Superhive | 2400 x 1200, **alleen stil** | 1, 3, 4, 5, 6, 7, 8 (van GIF's het beste beeldje); bewegend alleen als YouTube-film |
| BOOTH Pro | 1200 x 1200, stil, kop boven (92 px, Noto Sans JP 800), figuur 78% | 1 うちの子を、動くフィギュアに。 · 3 ポーズを変えて楽しめる。 · 5 ボール関節とヒンジ · 6 ボタンひとつで分割 · 7 10パーツ・STL書き出し · T リグで結果は変わります. Laten nalezen; pas na 29 dec |
| Tegels | 1200 x 1200 en **1920 x 1080** | Pro: robot open. Bundel: robot en D. Bind: D, zelfde houding, voor en na. Gratis figuur: D met gezicht. Productnaam 120 px, leesbaar op 120 px breed |
| itch | cover **630 x 500**, twee stuks (Pro, Free); **GIF hooguit 3 MB** | 2, 4, 5, 6 op 960 x 540, 15 per seconde, 96 kleuren; nog te zwaar: twee drietallen |
| Gumroad-profiel | **1920 x 800** | robot, D en hond, kop links |
| dortus.com deelbeeld | **1200 x 630**, ook Japans | 1, tegel Free, tegel Bind |
| dortus.com staand | **800 x 1000**, vier stuks van D | houding, dicht, open, knie gebogen; zonder kop |
| Makerspakket | **1080 x 1920**, Engels en Japans | 1, figuur in het midden, kop boven |

**Gratis versie, eigen beelden zonder Pro** (Extensions, BOOTH gratis, itch Free, Gumroad Free): zelfde kamer, logo "Click Joints", nergens het woord Pro, geen rig, geen scharnier, nooit meer dan één gewricht open. **F1** robot, één open kogel in de schouder: "Add a ball joint. Free." **F2** drie vakken: plek kiezen, gewricht staat erin, arm in een andere stand: "Pick a spot. Place a joint." **F3** echte opname daarvan, stil en als GIF. Beeld 8 alleen in onze eigen winkels, niet op Extensions. Extensions pas na 26 dec, samen met 0.1.15.
Bij Gumroad GIF's hooguit 5 MB. Verwijderen van oude beelden vraagt eerst een ja van Thijs (V5, deel 4).
## 7. Wanneer is het goed
- **Meten op 1920 x 1080:** figuur gemiddeld 120 tot 190, achtergrond links 15 tot 35 (nu 53 tot 56), niets in de achtergrond boven 110. Verschil in achtergrond tussen de beelden hooguit 8.
- **Kijken op 400 px:** figuur eerst, kast als laatste. Goud zichtbaar in elk open beeld. Kop leesbaar. Alles naast elkaar: één wereld.
- **Eerlijk:** nooit "geprint", "klikt vast", "past", "blijft staan" of "elk model". Altijd "3D render".
- **Naast Cleave** op gelijke grootte, dan één aparte keurder en de blinde test. Onder een 8: niet plaatsen.
- **Volgorde:** 1. robot open en dicht in de nieuwe kamer, plus D met gezicht. 2. Die drie aan Thijs. 3. Drietal (a) als proef van 1,4 s. 4. Beeld 1 en 2. 5. De rest.

## Vaste regel bij elk nieuw figuur (UUR-1405, Codex en Claude)
Eerst één proefbeeld, bekeken op volle grootte én op telefoonmaat: gezicht, kleding, gewrichten en labels. Pas na een ja alle formaten en animaties renderen. Reden: VRoid D ging in negen maten de rij in en viel daarna af op mond, rokzoom en mouwen.
