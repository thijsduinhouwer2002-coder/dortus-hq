# Keuring Koreaanse avatarpagina en FAQ-blokken op drie Engelse gidsen, 14 dec 2026, aparte keurder (Claude)
Wat ik keurde:
1. dortus-site `ko/avatar/index.html` (nieuw, lokaal op http://127.0.0.1:8765/ko/avatar/), schermafdrukken ko_avatar.png en ko_avatar_m.png
2. dortus-site diff op `click-joints/vroid/index.html`, `avatar/gids/vrchat-avatar-figure/index.html`, `click-joints/gids/mixamo-character-3d-print/index.html`, `avatar/index.html`, `ja/avatar/index.html`, `sitemap.xml`

Akkoord:
- Onderdeel 1 (ko/avatar): **nee**, twee kleine Moet-punten (beide tekst, samen een paar minuten werk)
- Onderdeel 2 (Engelse FAQ, hreflang, sitemap): **ja**, op voorwaarde dat de nieuwe pagina's in dezelfde push live gaan (zie Moet 3)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | BOOTH-prijs 3.000 yen klopt: `booth.pm/ja/items/9296907.json` geeft "¥ 3,000", één variant 3000. | Feit (GEZIEN) | hoog | curl gedaan |
| A2 | Gumroad-link met `option=1mHrvgaPRTHFGYM4QWZSCA==` geeft 200 en is de variant "Personal" ("Selling what you make? Please choose Studio"). Pro 19 dollar persoonlijk, Studio 49 dollar commercieel klopt met /click-joints/. | Feit | hoog | curl gedaan |
| A3 | Stappen (Blender 4.2+, .vrm naar .glb, glTF 2.0, Bone Dir Temperance, 30 cm, N, Check mesh, Make watertight, Shift + rechtsklik, Place joint, Figure from rig, STL/3MF in mm, Fit test strip) en het testresultaat (AvatarSample_D CC0, 30 cm, Pro 1.2.25, 9 van 9) kloppen met /avatar/ en /click-joints/vroid/. | Feit | hoog | tekst naast elkaar gelegd |
| A4 | **Lede zegt dat "Click Joints" kogelgewrichten en scharnieren met aanslag plaatst**, direct onder een knop "무료 다운로드". De site zegt elders letterlijk: "Figure from rig and hinges with end stops are in Pro only". Een Koreaanse lezer denkt dat de gratis versie scharnieren met aanslag heeft. Ook de meta description: "구체관절과 힌지를 넣고 ... 무료 버전이 있습니다". | Feit | hoog | grep op click-joints/docs en gidsen |
| A5 | **FAQ "블렌더를 처음 써도 괜찮나요?" belooft "필요한 메뉴와 키는 이 페이지에 모두 적어 두었습니다"**, maar de Koreaanse pagina mist drie dingen die de Engelse /click-joints/vroid/ wel noemt: de add-on installeren (Edit > Preferences > Get Extensions, zoek joints, Install), hoe je schaalt (armature kiezen, S, controleren met N > Dimensions Z) en waar je exporteert (stap 3 van het paneel, Export). De belofte klopt dus niet. Staat ook zo in het FAQPage-schema. | Feit | hoog | Engelse pagina naast de Koreaanse gelegd |
| A6 | Alle links en beelden lokaal 200: /ko/avatar/, /zh-hans/avatar/, /zh-hant/avatar/, /ja/avatar/, /avatar/, /ja/click-joints/vroid/, /click-joints/docs/, stap3-avatar.png, vroid-pose.jpg, vroid-exploded.jpg, free-kit, vroid-vrm-gids, css/js. Live zijn /ko/, /zh-hans/, /zh-hant/avatar/ en /ja/click-joints/vroid/ nog 404 (untracked in git). | Feit | hoog | curl lokaal en live |
| A7 | JSON-LD op alle vier pagina's parseert (json.loads): ko 1 FAQPage (4 vragen), vroid HowTo + FAQPage (4), vrchat Article + FAQPage (5), mixamo HowTo + FAQPage (5). Zichtbare FAQ en schema komen overeen (ko toont een vijfde vraag over contact die niet in het schema staat; dat mag). | Feit | hoog | python-check gedaan |
| A8 | Engelse FAQ-antwoorden zijn geen nieuwe beweringen: "Pro is for personal use / Studio $49" (Gumroad-variant en /click-joints/), "ball or pin joint per click" (docs), "90, 115 or 135" (docs), CATS en Unity Humanoid, niet op een BOOTH-avatar getest (/avatar/), "paint the face" (vrchat- en mmd-gids), "300 mm, smaller not tested" en "legs touch / too close" (mixamo-gids zelf), Hip preset (docs #presets), Mixamo FAQ 3D print (mixamo-gids met bron). | Feit | hoog | grep over de site |
| A9 | Kleine vermenging in de Engelse FAQ "difference free and Pro": "Figure from rig places the main joints in one click, with hinges that stop at 90°, 115° or 135°". Figure from rig zet zelf 135° (of de rig-limiet); 90/115/135 kies je bij losse scharnieren. Niet onwaar, wel losjes. | Vermoeden | midden | docs #presets en /avatar/ ("135° is the preset") |
| A10 | hreflang: /click-joints/vroid/ en /ja/click-joints/vroid/ wijzen wederzijds naar elkaar plus x-default; /avatar/, /ja/avatar/, zh-hans en ko noemen elkaar wederzijds. Sitemap heeft de vier nieuwe url's. | Feit | hoog | grep op hreflang |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Overal "렌더 이미지이며, 출력물 사진이 아닙니다" / "renders, not prints". Nergens dat wij printten of dat het klikt, geen "not print tested". | Feit | hoog | regel 5 |
| B2 | Geen v1.3-functies (pin als standaard, dubbele knie, graden invullen, snedevoorbeeld, elastiek, wisselgezichten). 90/115/135 bestaat al in Pro. | Feit | hoog | regel 5, masterplan |
| B3 | Geen gedachtestreepjes (0 em/en-dashes in ko-pagina; geen in de diff). | Feit | hoog | regel 8 |
| B4 | `check.py` op ko/avatar: "Controle openbare repo: OK". thijs@dortus.com is het zakelijke adres dat al op /avatar/ staat. | Feit | hoog | regel 2 |
| B5 | Elke uitgaande link heeft utm_source=ko-avatar. | Feit | hoog | Meten |
| B6 | A4 is een eerlijkheidspunt (meer beloven dan de gratis versie doet). | Feit | hoog | regel 5 "beloof niet meer dan getest is" |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Koreaans gelezen als VRChat/VRoid-gebruiker met printer: het leest grotendeels natuurlijk, geen vertaalmachinegevoel in de kop en droomzin ("화면 속 내 캐릭터가 책상 위에 섭니다" is goed). Vakwoorden 피규어, 구체관절, 공차, 블렌더 애드온, 파츠, 스토퍼 kloppen met hoe Koreaanse makers praten. Wat stroef is:
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | H1 "아바타를 포즈를 바꿀 수 있는 관절 피규어로": twee keer 를 achter elkaar, en breekt lelijk af op "바꿀 / 수 있는". | "내 VRoid·VRChat 아바타, 포즈를 바꿀 수 있는 관절 피규어로" | klein |
| C2 | "팔꿈치 관절이 건너뛰어집니다" is geen gewoon Koreaans. | "팔꿈치 관절이 들어가지 않고 건너뜁니다" | klein |
| C3 | "애니메이션 캐릭터는 팔이 가늘어서": bedoeld is anime-stijl. | "애니풍 캐릭터는 팔이 가늘어서" | klein |
| C4 | Onderschrift "...를 실행: 관절 9곳 모두 들어갔습니다": dubbele punt na een werkwoord leest als een vertaling. | "...를 실행한 결과, 관절 9곳이 모두 들어갔습니다." | klein |
| C5 | "Mixamo나 VRChat의 FBX" klinkt alsof VRChat FBX levert. | "Mixamo 캐릭터나 FBX로 받은 VRChat 아바타" | klein |
| C6 | FAQ "한국어로 문의할 수 있나요?" geeft geen ja of nee. | "한국어로 보내셔도 괜찮습니다. 답변은 영어로 드립니다: ..." (alleen als de hoofdchat Koreaanse mails echt leest, anders laten) | klein |
| C7 | Eyebrow bovenaan is op de afdruk wit op lichtpaars, onleesbaar; volgens de opdracht hersteld met `guide-head` (regel `.guide-head .eyebrow` staat in styles.css r. 1888). Niet opnieuw gezien in een afdruk. | Na live zetten één nieuwe schermafdruk maken | klein |
| C8 | Engelse FAQ-blokken: kort, eerlijk, beantwoorden echte zoekvragen ("Can I 3D print my VRChat avatar?", "Can you 3D print a Mixamo character?"). Goed voor rich results. | | |

## Deel C: is het goed genoeg?
Geen hoofdbeeld van een winkelpagina, dus geen blinde test nodig. Vergeleken met de Engelse /avatar/ en de Japanse /ja/avatar/ (zelfde beelden, zelfde opbouw).
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde nette opmaak en echte beelden als de Engelse pagina; eyebrow op de afdruk onleesbaar maar hersteld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja voor de Koreaanse VRoid-gebruiker: droom eerst, prijs in won-loze maar duidelijke dollar/yen, eerlijk over renders. |
| Zou Thijs er trots op zijn? | 7 (ko) / 8 (FAQ) | ko: de twee beloftes die niet kloppen (A4, A5) zou hij niet willen; na de fix 8. |

## Moet (blokkeert akkoord)
1. **ko/avatar, lede (en meta description):** "Click Joints는 캐릭터에 구체관절과 멈춤 장치(스토퍼)가 있는 힌지를 넣고, 파츠마다 STL 또는 3MF(mm 단위)로 내보냅니다." Voorstel: "Click Joints는 캐릭터에 구체관절을 넣고(Pro는 멈춤 장치(스토퍼)가 있는 힌지까지), 파츠마다 STL 또는 3MF(mm 단위)로 내보냅니다." Meta description "구체관절과 힌지를 넣고" wordt "구체관절(Pro는 힌지까지)을 넣고".
2. **ko/avatar, FAQ (zichtbaar en in het JSON-LD):** "네. 필요한 메뉴와 키는 이 페이지에 모두 적어 두었습니다. 애드온 화면은 영어입니다." Dat klopt alleen als de drie ontbrekende stappen erbij komen. Voorstel: stap 2 aanvullen met "아마추어를 선택하고 S 키로 크기를 조절한 뒤, 메시를 선택하고 N 키를 눌러 Dimensions Z로 확인하세요."; stap 3 beginnen met "처음이라면 Edit > Preferences > Get Extensions에서 joints를 검색해 Install을 누릅니다."; stap 5 aanvullen met "패널의 3단계에서 STL 또는 3MF를 고르고 Export를 클릭하면". Of, als dat niet wil, het antwoord inkorten tot "네. 기본 단계는 이 페이지에, 모든 메뉴는 영어 Docs에 있습니다. 애드온 화면은 영어입니다."
3. **Live zetten (voorwaarde voor onderdeel 2):** /ko/avatar/, /zh-hans/avatar/, /zh-hant/avatar/ en /ja/click-joints/vroid/ zijn untracked en live 404. Ze moeten in dezelfde push mee als de hreflang-, link- en sitemapwijzigingen, anders wijzen hreflang, sitemap en de links op /click-joints/vroid/ naar 404. Na de push met curl op 200 controleren. (De zh- en ja-vroid-pagina's zelf heb ik niet gekeurd.)

## Kan (mag later)
- C1 tot C6 hierboven (Koreaanse zinnen gladder).
- A9: in de Engelse FAQ "with hinges that stop at 90°, 115° or 135°" vervangen door "with hinges that have an end stop (135° at elbows and knees by default; 90°, 115° or 135° when you place one by hand)".
- Na live zetten één nieuwe schermafdruk van de ko-pagina om de eyebrow te bevestigen.

## Nakeuring Moet 1 tot 3, 14 dec 2026, zelfde keurder
Akkoord: **ja** (onderdeel 1 en 2)
| Moet | Uitslag | Bewijs |
|---|---|---|
| 1 | Opgelost. Lede: "Click Joints는 캐릭터에 구체관절을 넣고(Pro는 멈춤 장치(스토퍼)가 있는 힌지도), ...". Meta description: "구체관절(Pro는 힌지까지)을 넣고". | ko/avatar r. 9 en 76 |
| 2 | Opgelost. Stap 2 noemt armature, S, N, Dimensions Z; stap 3 noemt Edit > Preferences > Get Extensions, joints, Install; stap 5 noemt 패널의 3단계 en Export. De FAQ-belofte "필요한 메뉴와 키는 이 페이지에 모두" klopt nu. Nieuwe link Fit test strip (/click-joints/fit-test-strip.stl) lokaal en live 200. | ko/avatar r. 92 tot 95, curl |
| 3 | Toegezegd door de bouwer (alles in één push). Niet te controleren voor de push: na de push /ko/avatar/, /zh-hans/avatar/, /zh-hant/avatar/ en /ja/click-joints/vroid/ met curl op 200 zetten. | bericht bouwer |
Kan-punten H1, 건너뜁니다, 애니풍, 실행한 결과, FBX로 받은 VRChat 아바타, contactantwoord ("네, 한국어로 보내셔도 됩니다") zijn verwerkt en lezen natuurlijk. JSON-LD parseert, 0 gedachtestreepjes, check.py OK.
Kan (blijft): in stap 3 staat de installatie na "N 키를 눌러 Click Joints 탭을 열고"; logischer vooraan. "whichever you pick" in de EN FAQ is nog wat los (Figure from rig kiest zelf 135° of de rig-limiet), niet onwaar.
