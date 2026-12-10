# Keuring plakkaart hero Click Joints Pro en loop-GIF, do 10 dec 2026, aparte keurder (agent, niet de maker)
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-hero.md` en `winkel/beelden/click-joints-pro-hero-{en,ja}.gif`, `-{en,ja}.mp4`, `-{en,ja}-poster.jpg` (nog niet gecommit). Live tekst gelezen met curl op do 10 dec ±08:30 NL: itch, Gumroad, Superhive, BOOTH 9296907.
Akkoord: nee (tekst: ja; GIF: nee, deel C onder 8)

Kort: de tekst mag zo de winkels in. De GIF is eerlijk en vertelt het verhaal goed, maar ziet er nog niet uit als "de droom": grijs Blender-beeld, het eerste beeld is zwak en het einde ("Export STL") toont geen delen. Drie gerichte ingrepen in de montage en hij haalt de lat.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De kop staat letterlijk zoals gevraagd: "Turn any VRoid avatar or 3D character into a poseable, 3D-printed action figure. In 3 clicks." Daarna de droomzin met "Rig in. Joints out." en "Works with VRoid (.vrm), Blender rigs and models from tools like Meshy or Tripo.", dan "No Blender experience needed: import your character, click Figure from rig, export STL." | Feit (kaart regel 45 tot 49) | hoog | |
| A2 | De "te vervangen" twee Engelse alinea's staan letterlijk zo live op itch (1x), Superhive (1x) en Gumroad (5x in de html, zelfde tekst). "Free, Pro or Studio?" volgt er direct op. | Feit (curl, grep op de volle zinnen) | hoog | |
| A3 | Wat uit de opening verdwijnt staat echt lager: hinges aan ellebogen en knieën en ball joints aan schouders, heupen en nek ("From rig to a figure that moves."), de reden bij een overgeslagen gewricht (stap 4 van "From VRM to STL" en "Honest when it can not"), bend range in graden (regel Free en "Every range in one view"). | Feit (itch-beschrijving gelezen) | hoog | |
| A4 | BOOTH: de twee Japanse alinea's staan letterlijk zo in de JSON-"description"; daarna "■ 無料版・Pro・Studio のちがい". ストッパー付きのヒンジ en ボールジョイント staan lager in "■ VRoid・VRChatアバターを可動フィギュアに", de skip met reden in stap 4 van 手順. | Feit (curl, description uitgepakt) | hoog | |
| A5 | Japans leest natuurlijk, als reclametekst: "〜を、…可動フィギュアに。3クリックで。" en "自分のキャラクターが、好きなポーズで机の上に。" zijn goed. "（リグを読み込めば、関節はおまかせ。）" is een nette uitleg van "Rig in. Joints out.". Alleen "Blenderのリグ" is wat kaal; "Blenderでリグを入れたモデル" loopt beter (Kan). | Vermoeden (eigen lezing) | midden | Een Japanse lezer |
| A6 | De Nederlandse vertaling klopt. "Meer is het niet." is de vertaling van "…だけ" en voegt niets toe. | Feit | hoog | |
| A7 | Geen mm, speling of wanddikte in het openingsblok; geen standaard met pin, wisselgezichten of elastiekkanalen; geen "print tested", geen "wij printten". | Feit | hoog | |
| A8 | GIF: 960x540, 12 bps, 126 beelden, 10,5 s, 4,0 MB (en) en 3,9 MB (ja): onder 5 MB. Loopt, de vier stappen lichten op in de goede volgorde, Japanse kop "自分のキャラクターを動かせるフィギュアに" klopt. | Feit (ffprobe, contactblad, losse beelden) | hoog | |
| A9 | Opdracht: het beeld laat zien "personage in Blender, Figure from rig, gewrichten met de groene buigweergave, de delen". De eerste drie zitten erin (de klik op Figure from rig met gele rand rond 3,5 s, groene bogen "Right hip 0–60°" en "Left knee 0–135°"). **De delen** zie je maar ±1 s (gekleurd rond 5 tot 6 s) en stap 4 "Export STL" toont een draaiende avatar, geen delen en geen export. Het einde levert de droom niet af. | Feit (beelden 8,4 tot 10,5 s) | hoog | |
| A10 | De kaart beschrijft het beeld net anders dan het is: bij 0 tot 1,7 s staat geen "gekleurde avatar" maar een grijs-bruine in Solid-weergave, en het rode label is "+4° past limit", niet "+15°". Klein, maar de hoofdchat plaatst op deze beschrijving. | Feit (losse beelden 0,5 s en contactblad) | hoog | |
| A11 | Of Gumroad, Superhive en BOOTH een GIF laten bewegen staat eerlijk als GOK met een terugvaloptie. Goed. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens op de kaart of in beeld. | Feit | hoog | 2 |
| B2 | Cijfers op de kaart dragen GEZIEN of GOK (effect op verkoop GOK, Meshy/Tripo GOK, GIF beweegt GOK). | Feit | hoog | 5 |
| B3 | Geen AI-beeld: echte schermopname uit Blender (gesneden uit de gekeurde Short), voorbeeldavatar CC0. Geen print in beeld. | Feit (beelden bekeken; bron op de kaart) | hoog | 5 |
| B4 | "Models from tools like Meshy or Tripo": Meshy-figuren draaien mee in de e2e (knight_yellow, `e2e/proef_ai_model.py`, `proeven/betrouwbaar-rig-2026-11-23/uitslag.md`), wisselend 1 of 2 gewrichten in 4.2. Tripo: nergens gezien. Thijs vroeg de zin letterlijk en Meshy/Tripo staat als soort model van de klant, dus binnen regel 5, maar "Tripo" is niet getest. | Feit (grep in repo) | midden | 5 (beloof niet meer dan getest is) |
| B5 | "No Blender experience needed" en "In 3 clicks" staan naast "From VRM to STL: a little Blender, not much" (hernoemen naar .glb, glTF-import, Bone Dir, schalen met S). Door Thijs goedgekeurd en de kaart laat de eerlijke stappen lager staan; daarom geen Moet. Wel een spanning die een koper kan voelen. | Feit | midden | 5 |
| B6 | In het Blender-paneel in de GIF staan "Diameter (mm) 5.0" en "Clearance (mm) 0.20". Dat is echte UI, geen zin in het openingsblok, maar op itch staat de GIF wel bovenaan de beschrijving. Onleesbaar op winkelmaat, dus vooral rommel. | Feit | hoog | opdracht (geen techniek in de opening) |
| B7 | Kaart in gewone woorden, geen gedachtestreepjes. | Feit | hoog | 8 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het sterkste beeld zit in het midden (gekleurde delen met de groene boog, rond 6 s). Het eerste beeld (ook poster en blindtestbeeld) is een grijze avatar met zombie-armen, half buiten beeld, met een rode as erdoor. Daar beslist een koper. | Begin de loop (en de poster) op het beeld met de gekleurde delen en de groene boog. | klein |
| C2 | Stap 4 "Export STL" toont een draaiende avatar: geen beloning. De droom is "mijn personage als losse delen die bewegen". | Eindig op de uitgeklapte delen (Exploded view bestaat in het paneel) of een rij STL-delen, 2 s stil. | midden |
| C3 | Stap 1 en 2 (1,7 tot 4,8 s) zijn een smal grijs figuurtje naast een vol paneel met kleine letters en mm-waarden. Op 960 breed niet te lezen. | Zoom bij stap 2 in op alleen de knop Figure from rig; laat de rest van het paneel weg. | klein |
| C4 | De linkerhelft (kop en stappen) is rustig en goed leesbaar. Dat werkt. | Houden. | |
| C5 | De avatar staat steeds in Solid-weergave, grijs en vlak. Het voelt als "werk", niet als "mijn figuur op mijn bureau". | Waar het kan Material Preview of de gekleurde delen tonen; dat is ook echt. | midden |

## Deel C: is het goed genoeg?
Geen blindtestuitslag; de kaart zet de GIF daarom terecht niet als eerste beeld. Cijfers hieronder voor de GIF als tweede beeld en als beeld bovenaan de itch-beschrijving.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Naast NB Figure Joints (https://assets.superhivemarket.com/store/productimage/1402677/image/xlarge-3ed65939fcb82b756c3c2413b9e48521.png, beide met Read naast elkaar bekeken): dat is één strak beeld met een mooi hoofd en losse delen met pinnen, je ziet meteen het resultaat. Onze loop vertelt het verhaal beter (rig in, gewrichten eruit, bogen in graden), maar oogt grijs en druk, en de delen komen nauwelijks in beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Ik snap in 10 s wat het doet en dat het met een VRoid-avatar werkt. Ik zie niet wat ik aan het eind in handen heb. |
| Zou Thijs er trots op zijn? | 7 | Eerlijk, echt Blender, nette tekstkolom. Begin en eind zijn nog niet de droom waar hij om vroeg. |

## Moet (blokkeert akkoord)
1. GIF: laat het einde (stap 4) de delen zien, uitgeklapt of als rij losse delen, minstens 1,5 s stil, in plaats van de draaiende grijze avatar (A9, C2).
2. GIF: begin de loop en de poster op het sterkste beeld (gekleurde delen met groene boog), niet op de grijze avatar met de rode as; de poster gaat daarna opnieuw door de blinde test (C1).
3. GIF: zoom bij stap 1 en 2 zo in dat de mm-waarden en het volle paneel wegvallen, alleen de knop Figure from rig (B6, C3).
4. Kaart: maak de beschrijving van het beeld gelijk aan wat er staat (geen "gekleurde avatar" bij 0 s, "+4°" in plaats van "+15°"), en werk de tijden bij na de nieuwe montage (A10).
Na deze punten keur ik alleen de GIF opnieuw (één nakeuring). De tekst hoeft niet opnieuw.

## Kan (mag later)
1. BOOTH: "Blenderのリグ" wordt "Blenderでリグを入れたモデル" (A5).
2. Zet "Tripo" pas in de zin als een Tripo-model door de e2e is gegaan, of vraag Thijs of "Meshy" alleen genoeg is (B4).
3. Overweeg lager op de pagina bij "a little Blender, not much" een halve zin "the steps are below, no Blender experience needed beyond these", zodat kop en stappen elkaar niet lijken tegen te spreken (B5).
4. De GIF heeft vier genummerde stappen, de kop zegt "In 3 clicks". Klopt (stap 3 is geen klik), maar een koper telt. Eventueel stap 3 zonder nummer tonen.

---

# Nakeuring GIF versie 2, do 10 dec 2026, zelfde aparte keurder
Wat ik keurde: `winkel/beelden/click-joints-pro-hero-{en,ja}.gif` versie 2 (960x540, 113 beelden, 9,41 s, 3,4 en 3,3 MB op schijf), de posters, en sectie 1 en 2 van `plak-hero.md`. Bekeken met contactbladen (hele loop en 5 tot 7 s apart) en losse beelden op volle maat bij 0, 1,5, 3, 4, 7, 8,5 en 9,2 s (en), 8,5 s (ja) en de poster.
Akkoord: ja (tekst en GIF, als tweede beeld en bovenaan de itch-beschrijving; eerste beeld pas na GESLAAGD in de blinde test, zoals de kaart zegt)

| Moet | Nu | Opgelost? |
|---|---|---|
| 1. Einde op de delen, 1,5 s stil | Stap 4 toont de figuur in gekleurde losse delen van voren (armen, romp, benen elk een kleur, kogels aan de schouders, heuppennen zichtbaar), het laatste stuk staat stil. Het is geen echte uitgeklapte weergave: de delen staan op hun plek. Maar je ziet in één oogopslag dat het personage uit losse, bewegende delen bestaat. | ja |
| 2. Begin en poster op het sterkste beeld | Eerste beeld en poster: gekleurde delen met de groene boog "Right hip 0–60°". Geen rode as meer door het beeld, de figuur staat in het vak. | ja |
| 3. Stap 1 en 2 zonder vol paneel en mm | Stap 1: avatar met rig groot in beeld, het paneel is een smalle strook aan de rand. Stap 2: alleen "Figure from rig" groot, met de klik en de gele rand, blijft even staan. Geen mm-waarden in beeld bij stap 1 en 2. | ja |
| 4. Kaart gelijk aan het beeld | Tijden en beschrijving kloppen, het rode label staat zonder getal ("past limit"; in beeld staat "+15° past limit"). Alleen "de delen uitgeklapt" is te sterk: ze staan op hun plek (zie Kan 1). | ja, op één woord na |

Restjes ondertitel van de Short aan de randen: niet gezien in de losse beelden en contactbladen. Kan 1 uit de eerste keuring (BOOTH-tekst "Blenderでリグを入れたモデル") en de Tripo-regel op de kaart zijn verwerkt.

## Deel C: is het goed genoeg? (versie 2)
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast NB Figure Joints (https://assets.superhivemarket.com/store/productimage/1402677/image/xlarge-3ed65939fcb82b756c3c2413b9e48521.png): dat beeld is één mooi render van losse delen. Onze loop begint en eindigt nu ook op gekleurde losse delen, en voegt toe wat geen concurrent toont: de groene boog in graden en de klik die het doet. Nog wat Blender-rommel aan de rechterrand en zwarte botlijnen bij stap 1. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | In 3 s zie ik mijn soort personage als losse delen met een gewricht dat buigt; in 9 s het hele verhaal. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, echt Blender, en het begin en eind tonen nu het resultaat. |

## Moet
Geen.

## Kan
1. Kaart sectie 1 punt 5: schrijf "de losse delen in kleur" in plaats van "de delen uitgeklapt", want ze staan op hun plek. Of laat de maker een echte Exploded view-opname toevoegen; die zou het einde nog sterker maken.
2. De voetregel in de Japanse GIF zegt nog "Blenderのリグ"; in een volgende versie gelijk trekken met de tekst ("Blenderでリグを入れたモデル" is te lang, "リグ付きモデル" past).
3. De smalle paneelstrook rechts (stap 3 en 4) zou bij een volgende montage weg kunnen, zodat alleen de figuur in beeld staat.
