# Winkelset Click Joints Pro: stijlgids en shotlijst · V4, 22 dec 2026, 12:12 tot 12:25 NL
**De regel: één kamer, één draaischijf, één licht, één kleurtaal. Alleen het figuur en de camera veranderen.** Dit vervangt alle losse stijlen (paars, oranje, wit, bureau). Concept, niets geplaatst.
**Gezien bij Cleave (27 beelden bekeken):** elk verkoopbeeld speelt in dezelfde donkere kamer met grijze beeldjes op planken en warme lichtstrepen; delen in felle kleuren; grote figuren van heel verschillende soort; witte koppen met één accent; schermopnames met steeds hetzelfde label linksonder. De openingslus is 6,4 s met ongeveer tien drietallen.
**Gezien bij ons (14 beelden):** vijf stijlen door elkaar. Van `trio.mp4` houden we kamer, draaischijf en beweging. Beter moet: gewrichten zichtbaar, figuren groter, meer soorten, sneller.
Maten komen uit `animatiestudio/studio.py` of zijn een startwaarde (GOK); de toets in deel 7 beslist. Past op de tekst van V2 (`winkelset-tekst.md`): blok 1 = beeld 1, blok 2 = drietal (d) stil, blok 3 = beeld 6 naast D heel, blok 4 = beeld 4, blok 6 = beeld 5.
## 1. Het decor: "de avondwerkplaats"
Begin met `organisatie/codex/winkelbeelden/animatiestudio/studio.py` (Blender 5.3, Cycles, maten in meters). Schaal elk figuur in beeld naar 0,30 m hoog, de hond naar 0,23 m lang; toon dus geen maten. Wijzig alleen dit:
| Onderdeel | Waarde |
|---|---|
| Achterwand en kast | wand `#111924`, staanders en planken `#222C3A`; smal houten randje aan de planken `#77402B` |
| Op de planken | alleen grijze beeldjes `#5F6670`, zes stuks, eigen uitvoer: robot, hond, tekenpop, F, G, ridder. Hoogte 0,11 m, onscherp. **Weg: de gekleurde schijven en verfpotten** |
| Tafel | effen, donker `#151C26`, ruwheid 0,35, zodat de schijf er zacht in spiegelt. **Weg: de groene mat en het houten blad** |
| Sokkel | de ronde draaischijf uit studio.py: straal 0,12 m, `#222C3A`, dun mintlijntje `#49EDCF` in de rand. Altijd dezelfde, ook leeg |
| Hoofdlicht | links voor (-0,38 / -0,40 / 0,51), vlak 0,43 m, 10 W, warm (1 / 0,82 / 0,63) |
| Invullicht | rechts (0,40 / -0,14 / 0,36), vlak 0,35 m, 6 W, koel (0,57 / 0,82 / 1) |
| Randlicht, nieuw | twee smalle vlakken achter het figuur (±0,34 / 0,20 / 0,42), 0,10 x 0,45 m, 8 W elk, `#CFE2FF`. Geeft een lichte rand om haar en schouders |
| Planklicht | drie warme strips `#FFBB73`, zoals in studio.py |
| Wereld | (0,06 / 0,08 / 0,105); weergave AgX Punchy |
| Camera | 98 mm, `sensor_fit` VERTICAL, sensorhoogte 36, op 1,16 m, hoogte 0,33, gericht op z 0,15. Zo is het beeld in elk formaat 0,43 m hoog en blijft de schaal gelijk |
| Scherpte | figuur volledig scherp, planken duidelijk onscherp (begin bij f/2,8 met focus op de borst; wordt een hand onscherp, dan f/4) |

**Nooit in beeld:** houten bureau, groene of blauwe snijmat, kopje, toetsenbord, schilderijen, daglichtkamer, printer, filamentrollen, een hand, paarse of oranje achtergrond, witte achtergrond, AI-beeld, een tweede lettertype, klikgeluid, merken of bekende personages.
## 2. De rolverdeling (aantallen uit onze eigen Pro-verslagen)
| Rol | Figuur | Pro maakte | Waarom |
|---|---|---|---|
| **Hoofdrol** | **VRoid D** | 10 delen, 9 gewrichten | onze koper herkent zijn eigen avatar. Delen: `dortus-lokaal/hoofdbeeld-pro/stl/D`; eigen kleuren: `pose-2112-kleur` |
| Bijrol 1 | Dortus-robot | 10 delen, 9 gewrichten | sterkste model, gewrichten goed te zien |
| Bijrol 2 | Hond (`figuur_hond.py`) | 10 delen, 9 gewrichten | heel ander silhouet |
| Bijrol 3 | Tekenpop (`figuur_tekenpop.py`) | 10 delen, 9 gewrichten | iedereen snapt meteen "poseerbaar" |
| Bijrol 4 | VRoid F (kattenoren) | 9 delen, 8 gewrichten | tweede avatar, hoofd zit vast aan de romp |
| Bijrol 5 | Ridder `Knight0-320` | 5 delen, 4 gewrichten | pantser, fantasy; schouders en knieën bewegen **niet** |

**Alleen in de lus:** VRoid E en G, robot B (`STIJL_B`), mech Mike (7 delen, dunne benen, nooit dichtbij) en de Quaternius-ridder (6 delen, altijd driekwart). **Niet gebruiken:** Cat Pilot (rafels bij de schouders, zie `sjabloon/held/cat-heel.jpg`) en het aangeklede mensfiguur (door Thijs afgekeurd). E staat niet lokaal: ophalen uit release `voorbeeldfiguur-E`.
D heeft bekende foutjes in pony en kraag (`animatiestudio/avatar.md`). Niet wegpoetsen: draai hem zo dat ze niet vooraan staan. Blijven ze zichtbaar op 1920 px, dan eerst een nieuwe uitvoer.
## 3. De kleurtaal
**Goud `#FFB020` = gewricht, en niets anders.** Kogel, pen, scharniertong en binnenkant van de kom, op elk figuur in elk beeld (ruwheid 0,28, metaal 0,35, gloed 0,15). Geen geel of oranje op andere delen.
| Deel | Palet A (hoofdrol en links) | Palet B (midden) | Palet C (rechts) |
|---|---|---|---|
| hoofd | `#F4E6D2` | `#F4E6D2` | `#F4E6D2` |
| romp | `#2BBFB0` | `#E8506A` | `#7A5CF0` |
| bovenarmen | `#3F7BFF` | `#56C271` | `#FF7A9C` |
| onderarmen en handen | `#FF7A9C` | `#3F7BFF` | `#2BBFB0` |
| dijen | `#7A5CF0` | `#2BBFB0` | `#3F7BFF` |
| onderbenen en voeten | `#56C271` | `#7A5CF0` | `#E8506A` |

Zit een deel vast aan de romp, dan krijgt het de rompkleur. Snijvlakken: zelfde kleur, half zo licht. Plastic: ruwheid 0,48, geen textuur. Er zijn maar drie toestanden: **grijs** `#AEB4BD` (vóór), **delen** (palet) en **eigen kleur** (alleen D, alleen in beeld 2 en 3, met gouden gewrichten).
## 4. Letters en labels (maten bij 1920 x 1080; andere formaten naar hoogte omrekenen)
- **Kop:** Bricolage Grotesque 800 (`dortus-site/assets/fonts`), 104 px, regelhoogte 1,0, `#F7F4EE`, hooguit twee regels, links op x 96, onderkant op y 900. Eén woord mag goud zijn, alleen als het over het gewricht gaat. Geen omlijning, geen gloed, geen vak.
- **Merk:** logo plus "Click Joints Pro", Inter 700, 34 px, linksboven op 96 / 72. **Renderlabel:** "3D render", Inter 600, 26 px, `#C9D1DC`, rechtsonder op 96 / 60 van de rand. Zijn de delen gekleurd: "3D render · colors show parts".
- **Deellabel:** Inter 600, 30 px, wit in een pil `#0E131B` op 85%, met gouden lijn van 3 px naar het gewricht. Hooguit drie per beeld. Alles onder de 26 px vervalt. Zet uitleg in de winkeltekst.
## 5. Acht beelden voor Gumroad (1920 x 1080, bewegend 1280 x 720)
| # | Vraag van de koper | Wat je ziet | Camera | Tekst in beeld | Vorm |
|---|---|---|---|---|---|
| **1** | Is dit iets voor mijn figuur? | drie vakken naast elkaar, vier drietallen, zie onder | standaard, figuur 20 graden gedraaid | **Your character, made to pose.** | GIF, 5,6 s, lus |
| **2** | Wat heb ik straks? | D in eigen kleur, speelse houding: arm omhoog, knie op, gouden elleboog en knie zichtbaar. Figuur rechts, 85% hoog | laag: z 0,20, 85 mm, afstand 0,83 m | **A new pose every day.** | stil |
| **3** | Kan hij echt anders staan? | zelfde beeld als 2, camera vast. Drie houdingen: elleboog 84, 50, 16 graden, knie 62 naar 0. Steeds 0,5 s bewegen, 0,9 s stil | als 2 | **Elbows and knees that bend.** | GIF, 4,2 s, lus |
| **4** | Wat voor gewrichten zijn het? | twee vakken. Links knie van de robot: scharnier schuift in elkaar en buigt tot de stop. Rechts schouder van D: kogel in de kom, rondje van hooguit 20 graden | dichtbij: 135 mm, gewricht 45% van de hoogte | **Ball joints. Hinges. Built in.** | GIF, 4 s, lus |
| **5** | Hoeveel werk is het? | echte opname in Blender met de robot: rig kiezen, knop Figure from rig, delen in kleur. Achtergrond van het 3D-venster `#111924`, rand van de kamer eromheen | schermopname, muis vergroot | **One button: Figure from rig** | GIF, 6 s, wachttijd geknipt met label "sped up" |
| **6** | Wat krijg ik eruit? | de tien delen van D netjes op de donkere tafel, gewrichten naar de camera | van boven, 40 graden, 70 mm | **10 parts. Export as STL.** | stil |
| **7** | Werkt het met mijn rig? | raster van 3 x 2 vakken zoals de lus, in elk vak één rol, open, met pil: 9, 9, 9, 9, 8 en 4 joints | standaard per vak | **Different rigs, different joints.** | stil |
| **8** | Waarom Pro en niet gratis? | twee vakken met de robot. Links één open gewricht, rechts alle negen. Pillen "Free" en "Pro" | standaard | **One joint. Or all nine.** | stil |

**Beeld 1, per beeldje (20 per seconde, 112 beeldjes, 28 per drietal):**
| Beeldjes | Wat gebeurt er |
|---|---|
| 0 en 1 | grijs en heel, in houding 1 |
| 2 tot 9 | kleur springt aan, delen schieten langs hun eigen gewrichtsas open: snel weg, zacht stil. Goud komt vrij |
| 10 tot 18 | open, het geheel draait 8 graden door. Nooit helemaal stil |
| 19 tot 25 | delen schuiven terug, maar **in een andere houding** (houding 2). Dit doet Cleave niet en is onze hele belofte |
| 26 en 27 | even vast, dan harde wissel naar het volgende drietal |

Drietallen, links / midden / rechts: **(a)** F / robot / hond · **(b)** tekenpop / G / Mike · **(c)** Knight0 / E / robot B · **(d)** Quaternius-ridder / **D** / hond in andere houding en palet. Elk vak is 426 px breed met 1 px donkere lijn ertussen. Schaal per figuur vast tijdens de hele beweging: heel 70%, open 88% van de hoogte, hooguit 92% van de breedte (armen omlaag). De tekst staat onderin over de volle breedte, 56 px, op een donker verloop van 100 px dat de voeten vrij laat; lukt dat niet, dan zonder kop. GIF hooguit 5 MB. Lichte versies: delen boven 150.000 vlakken eerst terugbrengen, gewrichten niet.
**Houdingen:** alleen binnen het bereik dat Pro voor dat figuur opschreef (json of README). Delen draaien om hun eigen as en mogen elkaar niet doorsnijden; anders een andere houding.
**Superhive (2400 x 1200):** dezelfde acht, zelfde volgorde. Plek 1 stil: beeldje 14 van drietal (a) met kop. Plek 2: de lus als video. Of een GIF daar beweegt, is niet nagekeken. Extra breedte is alleen meer kamer links, het figuur wordt niet kleiner.
## 6. Vierkant: BOOTH (1200 x 1200) en tegels
Opnieuw renderen met een vierkante camera, niet afsnijden. Kop bovenaan (92 px, Japans Noto Sans JP 800), figuur eronder, 78% hoog. Alles stil; de lus via de YouTube-link.
| Plek | Beeld | Japanse kop (concept, laten nalezen) |
|---|---|---|
| 1 | D open, palet A, goud goed zichtbaar | うちの子を、動くフィギュアに。("van mijn avatar een beweegbaar figuur") |
| 2 | beeld 2 | ポーズは、自由に変えられる。(alleen bij de twee getoonde houdingen) |
| 3 | beeld 4, boven en onder in plaats van naast elkaar | ボール関節とヒンジ |
| 4 / 5 / 6 | beeld 5 / 6 / 7 | ボタンひとつで分割 / 10パーツ・STL書き出し / リグで結果は変わります |

**Tegels (alle producten, 1200 x 1200):** zelfde kamer, zelfde schijf, één figuur 85% hoog, alleen de productnaam (120 px, hooguit drie woorden) en "3D render". Pro: D open. Free: robot met één open gewricht. Bind: D met gebogen arm, delen dicht. Bundel: D en robot. Gratis figuur: D in eigen kleur. Moet leesbaar zijn op 120 px.
## 7. Eerlijk, en wanneer is het goed
- Op elk beeld "3D render". Nooit: geprint, klikt vast, past, blijft staan, elk model. Kleur zit niet in de STL; dat staat in de tekst eronder. Bij beeld 7 in de tekst: "Results vary by model."
- **Meten:** helderheid van het figuur gemiddeld 120 tot 190 (van 255), achtergrond 15 tot 40. Verschil tussen de acht beelden in achtergrond hooguit 8.
- **Kijken op 400 px breed:** zie je in elk beeld goud? In één tel welk figuur? Kop leesbaar? Leg de acht naast elkaar: één wereld, geen uitschieter.
- **Naast Cleave leggen** op gelijke grootte, daarna één aparte keurder en de blinde test. Onder een 8: niet plaatsen.
- **Volgorde van werken:** 1. leeg decor met D, stil, laten zien aan Thijs. 2. Drietal (a) als proef van 1,4 s. 3. Pas dan de rest. Zo gaat er geen middag verloren aan een decor dat Thijs niet mooi vindt.
