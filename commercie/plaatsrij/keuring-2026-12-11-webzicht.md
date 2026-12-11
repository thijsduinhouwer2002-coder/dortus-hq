# Keuring webzicht Click Joints (vermeldingen buiten de winkels en basis-SEO), vr 11 dec 2026, keurder (losse Claude, niet de maker)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-webzicht.md` (ongecommit, stand vr 11 dec)
Akkoord: nee (vier kleine moet-punten, allemaal tekst; daarna één nakeuring op alleen die punten)

Webpagina's gelezen met `curl` in Bash, nooit met WebFetch. Gecontroleerd vr 11 dec rond de middag NL.

## Deel A: doet het wat beloofd is?
Opdracht: plekken zonder captcha, per plek hoe insturen, regels, dofollow ja/nee, tekst met eigen `utm_source=web-<plek>`, gesorteerd op verkeer van kopers; plus basis-SEO van /click-joints/, /click-joints/docs/ en /ja/avatar/.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle gevraagde onderdelen staan erin: per plek insturen, regels met citaat, dofollow-kolom, tekst, utm, volgorde met reden. Afgevallen plekken met reden (dode awesome-lijsten, ledenwiki's) is nuttig. | feit | hoog | gelezen |
| A2 | CGDive klopt: FAQ "Can you add an addon I developed to the site? A: Absolutely! ... make me an affiliate" en "regardless of price, download location, or affiliation". Toolpagina's linken met `rel="sponsored noopener"` en plakken `?ref=356&utm_source=addons.cgdive.com` achter Superhive (GEZIEN op /tools/any-rig-to-rigify). Formulier is Tally; het woord CAPTCHA staat in de broncode, zoals de kaart eerlijk meldt. `superhivemarket.com/products/click-joints-pro` geeft 200. | feit | hoog | curl |
| A3 | SEO-tabel klopt: /click-joints/ heeft SoftwareApplication met 2 offers ($0, $19) en `"softwareVersion": "0.1.5"`; extensions.blender.org toont `Version=0.1.9`. /docs/, /ja/avatar/ en /avatar/ hebben geen JSON-LD. hreflang ja/en/x-default op beide avatar-pagina's. 0 links naar /ja/avatar/ op /click-joints/ en /docs/. Titles en canonicals zoals beschreven. | feit | hoog | curl |
| A4 | awesome-3d-printing: contributing.md eist 4 maanden, 100 sterren of onafhankelijke dekking, melden dat je de maker bent, eigen woorden "and explain how you have used the project". Kaart klopt. Digital Production-artikel bestaat (200, BlogPosting, eigen redactie na een nieuwstip), telt als dekking van derden. | feit | hoog | curl |
| A5 | Zenn- en Qiita-regels letterlijk juist geciteerd (宣伝 alleen als 固定メッセージ aan het eind; Qiita: 自作の技術的な解説 is geen reclame; generatieve AI mag als de inhoud is nagekeken). | feit | hoog | curl |
| A6 | Zenn-opzet technisch juist tegen `architectuur.md` regel 20 (beweeg.py): B draait om het kogelmidden, 8 richtingen, grof 2,5 graad tot 60, bisectie tot 0,1 graad, naar beneden afgerond, BVH-overlap plus binnen/buiten-toets met find_nearest en normaal van A, eerst kleine uitsnede dan controle met grote. beweeg.py zit in het gratis deel (niet onder `betaald/`), dus "無料アドオン ... に入っています" klopt. Qiita-feiten tegen regel 31 (drie_mf.py): eigen 3MF-schrijver, unit millimeter, `loop_triangles` en `bmesh.ops.triangulate` gaven 8 tot 216 dubbele randen. Klopt. | feit | hoog | architectuur.md |
| A7 | Stack Exchange 109488: 324 keer bekeken, 0 antwoorden, 2018 (GEZIEN, API). Klopt. | feit | hoog | API |
| A8 | De gratis versie doet "ball and socket or a pin" (GEZIEN, extensions-pagina), maar meet de buiging **alleen bij een kogel** ("For a ball joint it then measures how far the joint bends"). De AlternativeTo-tekst ("shows how far each joint bends") en de awesome-regel ("shows how far each joint bends") beloven dat ook voor pinnen. | feit | hoog | extensions.blender.org en /click-joints/ zeggen beide "each ball joint" |
| A9 | Stack Exchange-antwoord, punt 2: "add a few loop cuts around the socket first, so the hole has enough faces to stay round". Hoe rond het gat wordt hangt af van het aantal segmenten van de snijder (de bol), niet van loop cuts in het been; loop cuts helpen tegen lange dunne driehoeken. Het advies is ook niet in Blender getest. | vermoeden | midden | in Blender een bol met 16 en 64 segmenten van een laag-poly cilinder aftrekken met Exact, met en zonder loop cuts |
| A10 | Sortering op verkeer van kopers is beredeneerd maar GOK; GitHub-repo op plek 2 haalt weinig kopers, staat er vooral omdat het nu kan. Geen bezwaar, wel goed om te weten. | vermoeden | midden | kliks per `utm_source=web-*` na twee weken |
| A11 | Japanse plekken: alleen Zenn en Qiita. note.com (groot, veel VRoid- en BOOTH-makers) ontbreekt. | feit | midden | zoeken op note.com naar VRoid フィギュア |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `check.py` op de kaart: "Controle openbare repo: OK". Alleen thijs@dortus.com (bedrijfsadres, staat op de site) en de GitHub-gebruikersnaam (staat al openbaar). | feit | hoog | regel 2 |
| B2 | Geen "not print tested", geen bewering dat het klikt of dat wij printten, geen v1.3-functies, geen AI in titels. AlternativeTo zegt "The pictures are renders, not photos of a print." Zenn-opzet: "実物の印刷での確認ではない". Goed. | feit | hoog | regel 5 |
| B3 | VRChat-zin voor Zenn: "CATS と Unity の名前で、私たちのテスト用モデルで確認" wijkt af van de goedgekeurde zin en mist de helft (niet op een BOOTH-avatar getest) en het woord ボーン名. Goedgekeurd en op BOOTH geplaatst: `VRChatアバター：CATS と Unity Humanoid のボーン名は、手元のテスト用フィギュア（MakeHuman）で確認しました。BOOTHで購入したアバターでは、まだテストしていません。` | feit | hoog | regel 5, `2026-12-11-eerlijkheid-2.md` |
| B4 | Stack Exchange-antwoord gaat onder de naam van Thijs, maar is door een agent geschreven. Blender SE meta 3018 ("Should posts generated with the help of AI be marked") : de lijn op de site is markeren; de kaart zegt daar niets over. Rule 5: eerlijk over AI. | feit (meta-vraag gezien), regelduiding vermoeden | midden | regel 4 en 5 |
| B5 | Alle links naar buiten hebben een eigen `utm_source=web-*`, of de kaart zegt waarom het niet kan (AlternativeTo, extensions.blender.org, CGDive plakt zijn eigen). Goed. | feit | hoog | Meten |
| B6 | Niets geplaatst, alles via de hoofdchat, geen geld. Goed. | feit | hoog | regel 1 en 4 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | AlternativeTo-tekst opent goed met de droom ("turns your character into a poseable 3D print figure"), daarna veel techniek. Masterplan: droom eerst, "No Blender experience needed" mag (voor Pro). | Na de eerste zin: "No Blender experience needed with Pro: one button reads the rig of your VRoid or Mixamo character." | klein |
| C2 | Japans Zenn-titel en slotregel lezen natuurlijk. Opzet is goed Japans maar hier en daar stroef: "ボールの中心で回し" (beter "ボールの中心を軸に回し"), "ぶつかった所から二分探索で" (beter "ぶつからない角度とぶつかる角度の間を二分探索で"), "大きい切り出しで確かめる" (beter "大きく切り出したメッシュで確かめる"), "レンダーと計算での確認で、実物の印刷での確認ではない" (beter "計算とレンダーで確かめた結果で、実際に印刷して確かめたものではありません"). Het is een opzet; de echte tekst keurt Daan of Lotte. | Bij het uitschrijven deze vormen nemen | klein |
| C3 | Qiita-titel "Blenderには3MF書き出しがないので、Pythonで書いた話" is pakkend; maar er bestaan losse 3MF-add-ons, en lezers wijzen daar meteen op. | "Blenderには標準の3MF書き出しがないので、Pythonで書いた話" en in de tekst kort zeggen waarom geen bestaande add-on | klein |
| C4 | CGDive betaalt via Superhive-affiliate (ref=356). Kaart zegt niet of Click Joints Pro op Superhive affiliate aan heeft. Staat het uit, dan verdient hij niets en is zijn reden om ons op te nemen weg. | Hoofdchat checkt de affiliate-instelling op Superhive voor insturen | klein |
| C5 | SEO-fix 1: één SoftwareApplication met offers $0 (gratis 0.1.9) en $19 (Pro 1.2.x) en één softwareVersion is dubbelzinnig. | softwareVersion = gratis versie, en Pro als eigen SoftwareApplication op /avatar/ (fix 3) met eigen versie | klein |

## Deel C: is het goed genoeg?
Geen hoofdbeeld, dus geen blinde test nodig. Vergeleken met hoe CGDive zelf betaalde rig-add-ons toont (Auto-Rig Pro, Puppet Studio: één zin wat het doet, dan de link) en met de awesome-3d-printing-regel voor Blender ("3D modeling and sculpting app. (open source)").

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Grondig, elk feit met bron, ik vond bij steekproef geen fout cijfer. Teksten kort en in de vorm die elke plek vraagt. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | AlternativeTo en awesome beloven buiging voor elke soort gewricht (A8); het SE-antwoord bevat een twijfelachtig advies (A9). Een lezer die dat probeert, verliest vertrouwen. Na M1 en M3: 8. |
| Zou Thijs er trots op zijn? | 8 | Ja, eerlijk en zonder spam; afgewezen plekken met reden. |

Cijfer 7 = Akkoord nee tot M1 en M3 weg zijn.

## Moet (blokkeert akkoord)
- **M1 (A8):** AlternativeTo-beschrijving en awesome-3d-printing-regel: "how far each joint bends" wordt "how far each ball joint bends" (zoals op extensions.blender.org en dortus.com).
- **M2 (B3):** Zenn: de VRChat-zin vervangen door de goedgekeurde BOOTH-zin, letterlijk: `VRChatアバター：CATS と Unity Humanoid のボーン名は、手元のテスト用フィギュア（MakeHuman）で確認しました。BOOTHで購入したアバターでは、まだテストしていません。`
- **M3 (A9):** Stack Exchange-antwoord punt 2: de rondheid van het gat komt van de segmenten van de snijder ("use a UV sphere with enough segments, e.g. 32 or more, as the cutter"); loop cuts alleen noemen tegen lange dunne driehoeken. Elk advies in het antwoord eerst één keer in Blender nadoen (Beloof niet meer dan getest is).
- **M4 (B4):** Stack Exchange-antwoord: of Thijs schrijft en test het zelf, of het antwoord krijgt een korte eerlijke regel dat het met hulp van AI is geschreven en in Blender is nagekeken (lijn van Blender SE meta 3018, regel 5).

## Kan (mag later)
- C1: AlternativeTo met "No Blender experience needed" voor Pro, droom iets meer voorop.
- C2: de Japanse formuleringen hierboven bij het uitschrijven van Zenn.
- C3: Qiita-titel met 標準の.
- C4: Superhive-affiliate voor Click Joints Pro controleren voor CGDive-inzending.
- C5: softwareVersion per product scheiden.
- A11: note.com toevoegen als Japanse plek (zelfde technische opzet, of een makersverhaal).
- Zenn/Qiita: overweeg onderaan een regel dat AI hielp en de inhoud tegen de code is nagekeken; Zenn vraagt om 実体験, dus een echte schermafbeelding of meting uit Blender erbij.

## Nakeuring (vr 11 dec 2026, zelfde keurder, alleen M1 tot M4)
| Punt | Opgelost | Waar gezien |
|---|---|---|
| M1 | ja | AlternativeTo (regel 108) en awesome-regel (regel 132): "how far each ball joint bends" |
| M2 | ja | Zenn (regel 84): goedgekeurde BOOTH-zin letterlijk, met ボーン名 en "BOOTHで購入したアバターでは、まだテストしていません" |
| M3 | ja | SE punt 2: UV sphere met 32 of meer segmenten zodat de kom rond blijft; loop cuts alleen tegen lange dunne driehoeken. Blendertest staat als blokkerende stap "Voor plaatsen" (regel 124) |
| M4 | ja, met voorwaarde | AI-regel staat in de disclosure. Voorwaarde: "then checked in Blender" is pas waar na de test van regel 124. Wordt die test niet gedaan, dan gaat "then checked in Blender" eruit of wordt het antwoord niet geplaatst |

Kan (niet blokkerend): de disclosure-zin loopt stroef door het tussenzinnetje; bijvoorbeeld "Disclosure: I make a free Blender add-on that does this cut for you. This answer was written with help from AI and checked in Blender." De verwerkte C1 tot C5 en note.com heb ik niet opnieuw gekeurd.

Akkoord: ja (onder de voorwaarde bij M4)
