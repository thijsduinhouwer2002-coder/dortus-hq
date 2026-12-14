# Keuring Chinese landingspagina's avatar (zh-hans en zh-hant), 14 dec 2026, aparte keurder (Claude)
Wat ik keurde: dortus-site/zh-hans/avatar/index.html en dortus-site/zh-hant/avatar/index.html (nog niet gecommit), lokaal op http://127.0.0.1:8765/, plus de schermafdrukken in de scratchpad (gids/zh-hans_avatar*.png, zh-hant_avatar*.png, zh-hant_top.png). Bron: https://dortus.com/avatar/, /click-joints/vroid/, /click-joints/docs/ (met curl gelezen).
Akkoord: nee (zh-hans), nee (zh-hant). Er zijn twee kleine Moet-punten op allebei; na die twee zinnen is het voor mij ja.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Prijzen kloppen: Pro 19 美元 eenmalig, persoonlijk gebruik; Studio 49 美元, commercieel. Gelijk aan docs ("Click Joints Pro, $19", "Studio, $49"). | feit | hoog | curl docs |
| A2 | Gratis versie: één bal- of pengewricht per klik (球形关节或销钉关节 / 球形關節或插銷關節), Shift + rechtsklik voor de 3D-cursor, dan Place joint. Klopt met docs ("Free: Shift + right click ... then click Place joint"). | feit | hoog | curl docs |
| A3 | Figure from rig alleen in Pro, plaatst schouders, nek, heupen, ellebogen, knieën; lijst toont buiggraden en reden van overslaan. Klopt met /avatar/ en /click-joints/vroid/. | feit | hoog | curl |
| A4 | Scharnieren 90/115/135°: de zin "还有在 90°、115°、135° 停住的铰链" / "還有在 90°、115°、135° 停住的鉸鏈" leest in het Chinees als een scharnier dat op alle drie de hoeken stopt (zoals een klikscharnier met standen). Docs: "A hinge with an end stop at 90, 115 or 135 degrees": je kiest één eindstop. Dit belooft een functie die er niet is (regel 5). | feit (tekst), vermoeden (hoe lezers het opvatten) | midden tot hoog | een Chinese lezer de zin laten uitleggen |
| A5 | De lede zegt "Click Joints 在角色上加上球形关节和带限位的铰链" (zh-hant: "有限位的鉸鏈") en de grote knop is de gratis versie. Scharnieren met eindstop zijn alleen Pro (docs: "Hinges PRO"). Een gratis gebruiker verwacht dan scharnieren die hij niet krijgt. | feit | hoog | docs, tabel Hinges PRO |
| A6 | AvatarSample_D (CC0), 30 cm, Pro 1.2.25, Make watertight + Figure from rig, 9 van 9 gewrichten: klopt met /avatar/ en /click-joints/vroid/. | feit | hoog | curl |
| A7 | Blender 4.2 of nieuwer: klopt. Docs zeggen er ook bij "Pro works best in 4.5 or newer"; die zin ontbreekt. | feit | hoog | docs |
| A8 | VRM importeren (.vrm naar .glb, glTF 2.0, Bone Dir Temperance), FBX voor Mixamo/VRChat, schaal naar ~30 cm, dunne armen anders overgeslagen: klopt met de Engelse pagina's. | feit | hoog | curl |
| A9 | "建议先打印 Fit test strip": in de docs is de Fit test strip een Pro-knop. Een gratis gebruiker kan hem niet maken; de Engelse /avatar/ geeft daarom een STL-download (/click-joints/fit-test-strip.stl). De Chinese pagina's hebben geen link. | feit | hoog | docs "Fit test strip PRO", href op /avatar/ |
| A10 | "适用于 ... VRChat 角色" / "適用於 ... VRChat 角色": de Engelse pagina is voorzichtiger (botnamen van CATS en Unity humanoid getest op een eigen testfiguur, nog niet op een BOOTH-avatar; Mixamo-testfiguur 7 gewrichten, heupen overgeslagen). Stap 4 zegt wel dat een gewricht overgeslagen kan worden met reden. Licht te stellig, geen leugen. | feit | midden | /avatar/ "What we tested" |
| A11 | Links lokaal allemaal 200: beide pagina's, ja/avatar, ko/avatar, avatar, docs, drie beelden, iconen, css, js. Extern 200: extensions.blender.org, Gumroad Pro-link, dortus.com/avatar/ en /ja/avatar/. **https://dortus.com/ko/avatar/ geeft live 404** (ko/ is nog untracked in dortus-site). Hreflang en de taalrij wijzen ernaar. | feit | hoog | curl |
| A12 | JSON-LD (FAQPage, 4 vragen) parseert in beide pagina's met json.loads; vragen en antwoorden zijn gelijk aan de zichtbare FAQ. | feit | hoog | python json.loads |
| A13 | utm_source zh-hans-avatar / zh-hant-avatar op alle uitgaande koop- en downloadlinks, eigen umami-pagina. | feit | hoog | broncode |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens beweerd dat wij printten of dat het klikt; "渲染图，不是打印照片" / "這是算圖，不是列印的照片" staat direct onder de beelden, en de FAQ zegt het nog eens. Geen "not print tested". | feit | hoog | regel 5 |
| B2 | Geen v1.3-functies (standaard pin, dubbele knie, graden invullen, voorbeeld snede, elastiek, wisselgezichten). Wel A4: de 90/115/135-zin kan als meer standen gelezen worden. | feit | hoog | regel 5 |
| B3 | Geen AI in titel, geen AI-beelden; beelden zijn renders van een CC0-avatar en een echte Blender-schermafdruk. | feit | hoog | regel 5 |
| B4 | Persoonsgegevens: alleen thijs@dortus.com, dat ook op de Engelse pagina staat als bedrijfsadres. Geen adres, telefoon, bank. | feit | hoog | regel 2 |
| B5 | Bestanden 135 regels elk. | feit | hoog | ±400 regels |
| B6 | Merkdisclaimer (Blender Foundation, pixiv, VRChat, Adobe) aanwezig. | feit | hoog | eerlijk |

### Taal (de kern van deze keuring)
**zh-hans (vasteland):** natuurlijk, leest niet als machinevertaling. Goede woordkeus voor de doelgroep: 可动手办, 插件, 渲染图, 间隙, 封闭网格, 3D 游标, 骨架, 带限位的铰链, "角色本身的版权另当别论". De droomzin "你的角色，从屏幕里走出来，站在你的桌上" is goed. Kleine stijlpunten: "由你自己的 3D 打印机打印" (打印机打印 dubbel) kan "用你自己的 3D 打印机打出来"; "销钉关节" is begrijpelijk, in de figuurwereld zegt men ook vaak "转轴关节"; "Fit test strip" zonder uitleg kan "间隙测试条（Fit test strip）".

**zh-hant (Taiwan):** echt Taiwanees, niet alleen omgezette karakters. Taiwanese termen goed gekozen: 附加元件 (zoals Blender zh-TW), 算圖, 列印, 印表機, 匯出, 公釐, 副檔名, 游標, 清單, 選單, 檔案, 螢幕, 略過, 一次付清, 販售, 插銷關節, 沒有關聯. 可動公仔 is gangbaar in Taiwan; "（手辦）" in de description helpt zoeken. Ook "動漫角色" is in Taiwan gewoon. Klein: "附加元件的介面是英文的" mag korter als "介面是英文的".

Beide: de FAQ-zin over contact "可以用中文联系吗？我们用英文回复" ontwijkt de vraag een beetje; beter "可以用中文写信，我们会用英文回复".

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De droom staat bovenaan en de twee renders (pose op snijmat, uit elkaar getrokken onderdelen) verkopen het direct. | niets | - |
| C2 | Stap 1 vertelt niet hoe je de add-on installeert; wie van de knop terugkomt weet niet wat te doen met extensions.blender.org. | één zin: Edit > Preferences > Get Extensions, zoek "joints", Install | klein |
| C3 | Fit test strip zonder link (zie A9). | link naar /click-joints/fit-test-strip.stl | klein |
| C4 | De Engelse pagina noemt de gratis printkit van de VRoid-voorbeeldfiguur en de gratis Pro-demo; die twee lokkertjes ontbreken. Voor iemand zonder Blender-ervaring zijn dat sterke drempelverlagers. | één regel met link naar beide | klein |
| C5 | Groot wit vlak tussen de schermafdruk en "先试免费版" op desktop (schermafdruk zh-hans_avatar.png). | marge iets kleiner | klein |
| C6 | Schermafdruk van het paneel toont ook de knop "Load sample character"; die wordt niet genoemd, terwijl hij voor een beginner zonder eigen model handig is. Alleen noemen als hij in de gratis versie zit. | één zin | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld van een winkel, dus geen blinde test nodig; de beelden zijn dezelfde als op de goedgekeurde Engelse /avatar/. Vergeleken met https://dortus.com/avatar/ (Engels, onze beste) en de Japanse /ja/avatar/.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Zelfde nette opmaak en renders als de Engelse pagina; eyebrow-kleur hersteld (zh-hant_top.png). Iets kaal tegenover de Engelse pagina (geen "wat we testten"-blok, geen gidsen). |
| Zou ik het kopen of bekijken? | 8 | Als Chinese VRoid-gebruiker: ja, ik zou de gratis versie proberen; taal voelt eigen. |
| Zou Thijs er trots op zijn? | 8 | Ja, na de twee feitzinnen. |

## Moet (blokkeert akkoord)
1. **Scharnierhoeken (beide pagina's, FAQ in HTML en in JSON-LD).**
   - zh-hans: "还有在 90°、115°、135° 停住的铰链。" wordt "还有带限位的铰链，可选在 90°、115° 或 135° 停住。"
   - zh-hant: "還有在 90°、115°、135° 停住的鉸鏈。" wordt "還有附限位的鉸鏈，可選在 90°、115° 或 135° 停住。"
2. **Lede belooft scharnieren aan gratis gebruikers (beide pagina's).**
   - zh-hans: "Click Joints 在角色上加上球形关节和带限位的铰链，然后导出" wordt "Click Joints 在角色上加上球形关节（Pro 还有带限位的铰链），然后导出"
   - zh-hant: "Click Joints 在角色上加上球形關節和有限位的鉸鏈，然後把" wordt "Click Joints 在角色上加上球形關節（Pro 還有附限位的鉸鏈），然後把"
3. **ko/avatar/ moet tegelijk live gaan** (nu 404 op dortus.com), of de ko-hreflang en de 한국어-link weglaten tot die pagina live is. Na plaatsen met curl controleren.

## Kan (mag later)
- Fit test strip linken: "建议先打印 Fit test strip" wordt "建议先打印<a href="/click-joints/fit-test-strip.stl">间隙测试条（Fit test strip，STL）</a>" (zh-hant: "建議先列印<a ...>間隙測試條（Fit test strip，STL）</a>").
- Installatiezin bij stap 1 (C2).
- Gratis printkit en gratis Pro-demo noemen (C4).
- "Pro 在 Blender 4.5 或更新版本效果最好" toevoegen.
- "适用于 VRChat 角色" iets voorzichtiger, bijv. "VRChat 角色（大多数骨架可直接识别，跳过的关节会说明原因）".
- Contact-FAQ: "可以用中文写信，我们会用英文回复" / "可以用中文寫信，我們會以英文回覆".
- zh-hans: "由你自己的 3D 打印机打印" wordt "用你自己的 3D 打印机打出来".
- Prijs: "(不含税)" toevoegen zoals de Engelse "Price excl. tax".

## Nakeuring Moet 1 tot 3, 14 dec 2026, dezelfde keurder
Gelezen: de bestanden zelf (untracked in dortus-site), lokaal 200 voor zh-hans/avatar/, zh-hant/avatar/, ko/avatar/ en /click-joints/fit-test-strip.stl. JSON-LD parseert op beide pagina's (4 vragen).
| # | Moet | Uitslag |
|---|---|---|
| 1 | Scharnierhoeken | Opgelost in HTML en JSON-LD op beide: "还有带限位的铰链，可选在 90°、115° 或 135° 停住" / "還有附限位的鉸鏈，可選在 90°、115° 或 135° 停住". |
| 2 | Lede scharnieren alleen Pro | Opgelost op beide: "（Pro 还有带限位的铰链）" / "（Pro 還有附限位的鉸鏈）". |
| 3 | ko/avatar/ live | Lokaal 200; de maker zegt dat ko, zh, ja en de hreflang in dezelfde push gaan. Voorwaarde: na de push `curl -s -o /dev/null -w '%{http_code}' https://dortus.com/ko/avatar/` moet 200 geven, anders de ko-hreflang en de link 한국어 weghalen. |
Ook gezien: Fit test strip-link (免费 STL) en het contactantwoord zijn verwerkt; installatie, S en N Dimensions Z en "面板第 3 步 ... Export" kloppen met de docs, en het Chinees blijft natuurlijk.
Kan (nieuw, klein): de installatiezin staat nu tussen haakjes midden in stap 3 na "按 N 键"; logischer als eigen zin aan het eind van stap 1. De meta description zegt nog "球形关节和铰链" zonder Pro; mag, het is de productbeschrijving.
Akkoord: ja (zh-hans), ja (zh-hant), op voorwaarde dat ko/avatar/ na de push 200 geeft.
