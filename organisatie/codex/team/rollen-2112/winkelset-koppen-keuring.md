# Keuring koppen, labels en alt-teksten winkelset, 22 dec 2026, 13:45 tot 13:50 NL, V1
Wat ik keurde: de tekst in `ontwerp/winkelset/reeks.json` en de alt-teksten in `winkelset-site.patch` (`winkelset-site.py` heeft zelf geen alt-teksten). Getoetst aan `claimlijst.md`, `KAART.md` en de renderlogs. Losse renders bekeken waar ze er waren; de beelden zelf keur ik niet. Ik ben geen Japanse, Koreaanse of Chinese lezer.

**Akkoord: nee, op vier moet-punten na.** Letterlijk overnemen is genoeg, zonder nieuwe keuring. Alleen de nieuwe render van beeld 8 moet iemand nog bekijken.

## Moet
1. **Beeld T, "One add-on. Very different figures.": nee.** Feitelijk klopt 9 keer: robot, hond en tekenpop staan met 9 in de renderlogs (Pro 1.2.30), VRoid D staat met 9 van 9 in `KAART.md`. Maar de kop belooft te veel:
   - drie van de vier zijn eigen modellen, gemaakt met botnamen die Pro kent;
   - bij de hond heten de voorpoten `upper_arm` en `forearm`. Een gewone hondenrig heet anders, en onze winkeltekst zegt "two arms, two legs";
   - de figuren met minder zijn eruit: VRoid F had 8, de ridder 4, en het bosmonster gaf vandaag 0.
   **Beter:** `Four sample figures. Nine joints each.` (goud: `Nine joints`)
   **Onderschrift in elke winkel:** `3D render. Our own robot, dog and wooden doll, plus a VRoid sample avatar. The dog's front legs use arm bone names. Results vary by model.`
2. **Beeld 8, pil "Free": nee, het beeld klopt niet bij het woord.** `8-free` is de robot uit Pro met één arm los. In de andere elleboog en de knieën zie je de gouden scharnieren. Die maakt de gratis versie niet (claimlijst B1, B2). Gebruik de figuur `robot-free`, zoals bij F1. De kop "Place joints manually. Or use your rig." is dan goed.
3. **Label "paint not included": nee.** Dat klinkt alsof er een figuur in een doos komt. Het staat ook niet op elk beeld met kleur: beeld 1 en 4 hebben alleen "3D render".
   **Beter, op elk gekleurd beeld van Pro en de gratis versie:** `3D render · STL files, no color`
   Bij `tegel-bind` alleen `3D render`, want Click Bind levert geen STL.
4. **Tegel "Free VRoid figure": nee.** Kan lezen als een gratis echt figuur (claimlijst D2). **Beter:** `Free VRoid\nfigure STL`

## Engelse koppen
| Beeld | Kop | Oordeel | Betere zin of opmerking |
|---|---|---|---|
| 1 | Your character, made to pose. | **ja** | Kort, natuurlijk, belooft geen elk model |
| 3 | A new pose every day. | ja | Zegt niet "any pose". De houding wordt in `atelier.py` begrensd op het bereik van Pro |
| 4 | Elbows and knees that bend. | ja | |
| 5 | Ball joints. Hinges. Built in. | ja | |
| 6 | One button: Figure from rig | ja | Label "Blender recording · sped up" is goed en nodig |
| 7 | 10 parts. Export as STL. | **ja, kan beter** | Klopt voor de robot. Los in een galerij leest het als "altijd 10". Beter: `One robot. Ten STL parts.` |
| 8 | Place joints manually. Or use your rig. | ja | Met een andere render, zie moet 2 |
| T | One add-on. Very different figures. | **nee** | Moet 1 |
| F1, F2, F3 | Add a ball joint. Free. / Pick a spot. Place a joint. / Place joints in Blender. | ja | Label "Ball joint" en pillen 1 en 2 ook |
| tegels Pro, Free, Bind | naam van het product | ja | "Before" en "After" alleen als het verschil echt te zien is |
| tegel bundel | Pro + Bind | ja, kan beter | Los onduidelijk. Beter: `Click Joints Pro\n+ Click Bind` |
| profiel | Your characters, made to pose. | ja | |

## Japanse regels
| Beeld | Nu | Oordeel | Beter |
|---|---|---|---|
| 1 | うちの子を、動くフィギュアに。 | ja, kan beter | うちの子を、可動フィギュアに。 "動く" kan klinken alsof hij vanzelf beweegt; 可動 is het vakwoord en staat al in onze BOOTH-titel |
| 3 | ポーズを変えて楽しめる。 | ja | Natuurlijk en eerlijk |
| 5 | ボール関節とヒンジ | ja, kan beter | ボールジョイントとヒンジ (zelfde woord als in onze BOOTH-tekst) |
| 6 | ボタンひとつで分割 | **nee** | ボタンひとつで、関節入りパーツに。 "分割" is alleen splitsen, en juist de gewrichten zijn ons verschil |
| 7 | 10パーツ STL書き出し | ja, kan beter | ロボット1体、STL 10パーツ |
| T | リグで結果は変わります | **nee bij dit beeld** | De zin is eerlijk, maar past niet bij vier figuren die alle vier 9 hebben. サンプル4体、関節は各9か所 en eronder in de tekst: 結果はモデルによって変わります。 |

Wijzigt beeld 1 in het Japans, pas dan ook de twee alt-teksten met die zin aan. Laat een Japanse lezer deze zes regels nalopen vóór BOOTH.

## Alt-teksten
| Groep | Oordeel | Opmerking |
|---|---|---|
| Deelbeeld: "Render: a robot as printable parts with joints, made with Click Joints Pro. Text: ..." | **ja** | Klopt met beeld 1. Iets natuurlijker: `a robot in printable parts with joints` |
| Makerspakket, Engels en Japans | ja | De Japanse alt volgt de kop van beeld 1 |
| VRoid-houding, Engels: "posed on its joints" | ja, kan beter | Zegt weinig. Komt de render zoals gepland: `with one arm raised and one knee bent`. Eerst het beeld zien |
| Zelfde, Japans, Koreaans en Chinees (twee soorten) | ja | Zelfde inhoud, geen nieuwe belofte. Niet door een moedertaallezer nagekeken |
| Oude deelbeeld-alt vergeten? | nee, alles is mee | De vier pagina's met zo'n alt staan in de patch. Duits, Spaans, Frans, Portugees en Indonesisch hebben er geen |

**Bij moet 1:** `landing.html` toont beeld T nu niet. Komt het terug, of staat het in een winkel, zet dan het onderschrift uit moet 1 eronder.

# Nakeuring 1d, 3 en het label van 6 (V1, 22 dec 14:40 NL)
Bekeken: `opmaak-proef/n4-1d/1d-en-1920x1080.jpg` en `630x500`, en `opmaak-proef/n4-T/6-en-1920x1080.jpg`. De VRoid-versie van 1d en beeld 3 bestaan nog niet; die twee dus alleen op tekst en op het plan in `reeks.json`.

| Punt | Oordeel | Betere zin of reden |
|---|---|---|
| Alt 1d, zonder VRoid | **ja** | Volgorde, figuren en kop kloppen met het beeld. |
| Alt 1d, met VRoid | **ja, op voorwaarde** | Volgorde klopt met `reeks.json`. Naast de render leggen zodra die er is. |
| Onderschrift 1d, zonder en met | **ja** | Beide zinnen kloppen. |
| Iets over de rig van de hond? | **ja, maar niet altijd in 1d zelf** | Landing en Gumroad: niet nodig, de zin staat daar al onder T. Valt T weg, of staat de hond op een plek zonder T (de teksten voor itch en Superhive hebben die zin nu niet), dan vóór "Results vary by model.": `The dog's front legs use arm bone names.` Anders denkt een koper dat elke dierenrig werkt. |
| Alt 3, "a VRoid sample avatar in a pose" | **ja** | Veilig bij elke houding. Komt de render zoals gepland, dan beter: `3D render: a VRoid sample avatar with one arm raised. Text: A new pose every day.` |
| Label 6, "processing time cut" | **ja** | Staat al zo in `reeks.json` en in het beeld: `Blender recording · processing time cut`. In het script `opname_blender.py` staat "sped up" nog in regel 6 en 74; ziet geen klant. |

**Let op bij de sitepatch:** wordt 1d ook het deelbeeld (`og-droom-1200.jpg`) of een makersbeeld, dan klopt "a robot as printable parts" daar niet meer, en mijn creators-zin "Our sample robot" ook niet. Dan:
- Deelbeeld zonder VRoid: `3D render: a dog, a robot and an artist's mannequin in printable parts with joints, made with Click Joints Pro. Text: Your character, made to pose.` Met VRoid: `a VRoid sample avatar` in plaats van `a robot`.
- Creators: `Free to post. Our sample figures as printable parts, made with Click Joints Pro and rendered in Blender. Every image is marked as a render.`
- De Japanse alt-teksten met "the same robot" worden dan `the same three figures`.

# Keuring YouTube-communitybericht met 1e, `v2-community-1e-2212.md` (V1, 22 dec 15:50 NL)
Beeld bekeken: `1e-en-1200x1200.jpg` van 15:20, de nieuwste die ik vond.

| Toets | A | B |
|---|---|---|
| Warm, geen reclame | **ja**: eerst een grapje over het beeld, dan een vraag; product en korting staan samen in een zin onderaan | **ja, iets minder**: twee vragen, en "We're a little proud" gaat over ons |
| Klopt met het beeld | **ja**: alle drie in stukken, en het VRoid-figuur zwaait met een losse onderarm | **ja**: robot, hond en VRoid |
| "3D render" eerlijk | **ja**, in tekst en beeld | **ja** |
| Korting | **ja**: XMAS30, 30%, tot en met 26 dec (GEZIEN op Gumroad) | **ja** |
| Link | **ja**: 200, geeft de bron door aan Gumroad via `utm-door.js` (code gelezen, niet geklikt) | **ja** |

**Akkoord: A ja, B ja als reserve. Plaats A, na twee controles:**
1. **Het beeld.** In het bestand van 15:20 zit de zwarte streep in het haar nog. De nieuwe versie zonder streep vond ik niet. Wacht daarop.
2. **De link.** YouTube zegt: links in berichten zijn alleen klikbaar met "advanced features" ([hulppagina](https://support.google.com/youtube/answer/13748639?hl=en), GEZIEN met curl). Kijk in Studio, Settings, Channel, Feature eligibility.

**Niet aan? Dan niet de lange link plakken:** niemand typt die over. Het voorstel met "Print your avatar" kan, maar dan moet die kanaallink er eerst staan; op de openbare kanaalpagina vond ik hem niet. Eenvoudiger, want `dortus.com/yt` staat al bovenaan ons kanaal:
```
It's a 3D render. The joints come from our Blender add-on, Click Joints Pro (30% off through Dec 26). The link is on our channel page: dortus.com/yt
```
Nadeel: die bezoeken tellen dan als gewoon `youtube`, niet als dit bericht.

**Kan, variant A:** `Which character of yours would you put next to them?` is al goed. Laat "There's room for a fourth." staan; dat maakt antwoorden makkelijk.
**B, als hij toch gebruikt wordt:** een vraag is genoeg: `Which character of your own would you love to see move?` De opsomming erachter mag weg.

# Pagina /yt/, alt van 1e en de tegels (V1, 22 dec 15:50 NL)
Bekeken: `bijlogo/1e-en-1920x1080.jpg` (15:43), `tegel-uit/tegel-pro` en `tegel-free` (15:42), groot en op 120 pixels, en de live pagina dortus.com/yt/.

| Punt | Oordeel | Betere zin of reden |
|---|---|---|
| 1. Onderschrift op /yt/ | **ja, met een zin erbij** | G staat ook hier in beeld, en deze pagina zegt nergens dat ogen en kleur niet in de STL zitten: `3D render. Our own dog and robot, with a VRoid sample avatar. Colors, eyes and clothing patterns are painted on. The dog's front legs use arm bone names. Results vary by model.` |
| 2. Alt van 1e eindigt op "Blender add-on." | **ja** | Staat zo in beeld. Neem het overal mee waar 1e met dit logo komt: winkels, deelbeeld en makersbeelden. Alt en beeld samen wisselen. |
| 3. Alleen "3D render" op de tegels | **ja** | Op 120 pixels is ook "3D render" niet te lezen. De regel over kleur staat in de tekst van Pro en Free op Gumroad, en bij itch en Superhive. Op de tegel staat alleen de robot, dus geen geschilderd gezicht dat iets belooft. Gebruik je een tegel op een pagina zonder die regel, dan hoort hij in het onderschrift. |

## De rest van /yt/, gelezen als iemand die net een Short zag
De tekst klopt met het beeld: "up to nine joints" past bij G met 8, en "some joints may be skipped" staat boven de knop.
- **Aanrader 1, het scherm verdwijnt.** 1e vervangt het enige beeld waarop je de add-on in Blender ziet (`pro-rig.jpg`). De bezoeker ziet dan drie mooie figuren maar niet hoe het werkt. Zet dat beeld lager, bij de lijst "Figure from rig", waar "a degree number at each joint" staat.
- **Aanrader 2, Blender-versie ontbreekt.** Bij de prijs: `Works in Blender 4.2 or newer. We recommend 4.5 or newer: in 4.2 Pro can skip many joints.`
- **Kan, de opening is techniek.** Iemand uit een Short wil eerst zijn eigen figuur zien. Boven "Select a character with a supported rig": `Your avatar, your game hero, your own design: in parts that move.`

**Nog open:** de zwarte streep in het haar van G staat ook in het beeld van 15:43.

# Nieuw stilbeeld 6 met twee stappen (V1, 22 dec 16:32 NL)
Bekeken: `winkelset-2212/winkel-6b/6-en-1920x1080.jpg`. De tien delen zijn te tellen. De kleuren zijn die van de Blender-weergave Random, één per deel (`opname_blender.py`, KLEUR=RANDOM); een koper ziet ze niet vanzelf.
**Akkoord: ja, dit beeld is duidelijker dan het vorige.**

| Punt | Oordeel | Tekst |
|---|---|---|
| Label | **ja** | `Stills from a Blender recording` |
| Kop | **ja** | `One button: Figure from rig`. Die knop maakt alle delen; de tweede stap laat ze alleen zien. |
| Pil 2 | **ja, "2 See the ten parts" is beter** | Met "2 Exploded view" lijkt het alsof je twee knoppen nodig hebt, en dat botst met de kop. De knop Exploded view blijft in beeld. In het Japans dezelfde wijziging: `2 10パーツを確認` (geen moedertaalcontrole). |
| Alt | **ja, met de nieuwe pil** | `Two stills from a Blender recording: a robot with its rig and the Figure from rig button, then the same robot in ten parts, each in its own color. Text: 1 Figure from rig. 2 See the ten parts. One button: Figure from rig.` |
| Onderschrift in de tekst | **ja, met een korte zin erbij** | `Stills from a Blender recording with our sample robot. Processing time cut. Colors only mark the parts.` |

**614 seconden:** klopt met stap 2 in de tekst ("a detailed one 10 minutes or more"). In het beeld zelf staat ook "Each joint can take minutes". Geen extra zin nodig.
