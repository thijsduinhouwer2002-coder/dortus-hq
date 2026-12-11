# Keuring eerlijkheidsronde Click Joints, vr 11 dec 2026, aparte keurder (Claude)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-eerlijkheid.md` (tabel, sitecorrecties, plakregels A tot E, punten voor Thijs) en de sitewijziging `scratchpad/eerlijk-diff.patch` (repo scratchpad/site-eerlijk, nog niet gepusht).
Akkoord: nee

Alles live gelezen met gewone curl op vr 11 dec (Superhive, Gumroad, itch Pro en gratis, BOOTH 9296907.json en 9296940.json, extensions.blender.org, /click-joints/, /docs/, /avatar/). Geen browser.

Kort: de tabel klopt in de rijen die ik naliep, de sitewijziging is waar en mag live. Plakregel A heeft een anker dat alleen in de changelog staat, en A en C noemen de Mixamo-proef zo dat het lijkt alsof hij op 2 m hoogte draaide. Die twee moeten eerst anders, daarna nakeuring van alleen A en C.

## Deel A: doet het wat beloofd is?
Steekproef van 11 rijen tegen code en proeven:

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Rij 1 klopt: de gratis map heeft pin (`eigenschappen.py` "Pin and hole"), Auto, speling, gesloten.py, waaier.py, kleur.py, exporteer.py en drie_mf.py. Geen testkaart in de gratis map. | feit | hoog | |
| A2 | Rij 2 en 3 kloppen: `scharnier_vorm.STANDEN = (90, 115, 135)`, `beeldje.maak(... magneet_mm=6.0, magneet_diep_mm=3.0)`, `betaald/testkaart.py` met de knoppen "Fit test: ball" en "Fit test: hinge". "Fit test buttons" (meervoud) in de sitecorrectie is dus juist. | feit | hoog | |
| A3 | Rij 4 en 5: de oplossing is goed. De STL op /click-joints/#fit-test is gratis (200, 2,99 MB) en de site zegt zelf "made with Click Joints Pro"; de knop in Blender zit in Pro. De oude gids zei "the free fit test strip" over de STL; dat was eigenlijk al waar, maar de regel onder de knoppen ("Pro: ... and the Fit test strip") maakte het verwarrend. Nu staat het er allebei goed. | feit | hoog | |
| A4 | Rij 6 en 7: `click_joints_direct-0.1.9.zip` heeft `direct.py` met drie LOCKED-knoppen ("Whole figure in one click", "Knees and elbows that stop", "Body-part buttons, no rig"). BOOTH gratis biedt live `click_joints_direct-0.1.4.zip` (json, GEZIEN). De Japanse zin "この3つのボタンは、パネルに鍵マーク付きで表示されます" blijft dus waar na de wissel naar 0.1.9. | feit | hoog | |
| A5 | Rij 8: Superhive Lite zegt live "same code as the free Click Joints 0.1.4 on extensions.blender.org"; extensions staat op 0.1.9 (GEZIEN). Klopt als "verouderd". | feit | hoog | |
| A6 | Rij 9: `e2e/toets_namen.py` heeft Unreal (upperarm_l), CC (CC_Base_), VRoid (J_Bip_), Biped (Bip01), Daz en MMD (腕.L, 左腕). Klopt. | feit | hoog | |
| A7 | Rij 10 en 11: architectuur.md (#1152, #1153): CATS en Unity humanoid 9 van 9 op de MakeHuman-mens en de skeletten in toets_namen, nooit op een gekochte avatar. Oordeel "te ruim" voor VRChat klopt. | feit | hoog | |
| A8 | Rij 12: bevindingen-mixamo punt 1: Pro 1.2.21, Blender 5.2.5, armature geschaald naar 0,3 m, alleen beide ellebogen; in 4.2.23 rechterelleboog en rechterknie (punt 10). Oordeel "te ruim" klopt. | feit | hoog | |
| A9 | Rij 14 en 17: KAART r. 31 (1.2.15, 9 van 9 op 300 mm) en #953 (D, E, F, Shino op 30 cm in 5.2.3, F van 6 naar 8). Klopt. | feit | hoog | |
| A10 | Rij 15: de nieuwe zin "made with a later version" op /avatar/ klopt: de gratis kit is #986 (6 dec), na 1.2.16 (#960). /avatar/free-kit/ geeft 200. | feit | hoog | git log gratis-kit |
| A11 | Rij 21 ("150 mm arms too thin"): de bron (ontwerp-1.1 run 18) is gemeten vóór de reparatie `scharnier_plekken` in diezelfde run. Of het nu nog zo is, is niet opnieuw gemeten. De winkelzin belooft minder dan misschien kan, dus geen gevaar voor de klant, maar het oordeel "ja" is te stellig; beter "niet opnieuw gemeten". | feit (bron), vermoeden (huidige uitslag) | midden | proef MakeHuman op 150 mm met 1.2.21 |
| A12 | **Plakregel A, anker.** De zin `Tested on a MakeHuman figure at 300 mm in Blender 4.2.` staat op Superhive, Gumroad en itch alleen in de **changelog**, als slot van de regel "1.2.19 (9 Dec 2026)". Plakt de hoofdchat de Mixamo/VRChat-zin daarachter, dan staat een algemene testregel midden in een oude versie-notitie, onderaan de pagina. Wel op alle drie letterlijk aanwezig, bovenaan: `Mixamo or VRChat FBX? Import it, scale it to about 30 cm tall, then click Figure from rig. It reads Mixamo, CATS and Unity humanoid bone names.` Dat is de plek waar een twijfelende koper kijkt. | feit | hoog | curl, regel 68 (SH), 9 (GR), 22 (IT) van de tekst |
| A13 | **Plakregel A en C, Mixamo-proef.** "(2 m tall with antennas)" en "（アンテナ付きで高さ2 m）" laten lezen alsof Pro op een figuur van 2 m draaide, terwijl dezelfde pagina zegt: schaal naar 30 cm. In de proef was de armature eerst naar 0,3 m geschaald (bevindingen punt 1), in Blender 5.2. Een koper denkt nu: zij deden het verkeerd, bij mij gaat het goed. Dat is niet eerlijk naar de goede kant en niet naar de slechte. | feit | hoog | bevindingen-mixamo punt 1 en 10 |
| A14 | Plakregel B en de Japanse stap 2 in C: ankers staan letterlijk live (SH, GR, IT, BOOTH JP). De nieuwe tekst klopt met de docs (regel 24: "select the mesh, press N and read Dimensions Z"). | feit | hoog | |
| A15 | Plakregel C, anker "テストした結果（正直に）": staat letterlijk; de alinea eindigt op "Pro が表示する一覧を確認してください。" Plakken aan het eind kan. | feit | hoog | |
| A16 | Plakregel D: "verander in de tekst 0.1.4 in 0.1.9 waar het staat": op BOOTH gratis staat 0.1.4 nergens in de tekst, alleen in de bestandsnaam. Geen kwaad, maar de hoofdchat gaat zoeken naar iets dat er niet is. | feit | hoog | |

Gemist door de bouwer (zelf gevonden op de pagina's):
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| G1 | /avatar/ bovenaan: "hinges at the elbows, knees and hips **that stop where your rig stops**". Een VRoid-avatar uit de glTF-import heeft geen Limit Rotation; `rig.py` r. 38 leest alleen LIMIT_ROTATION, dus bij VRoid komen alle stops uit de presets (heup vast 0 tot 60). Dezelfde zin zonder "or a preset" staat op extensions.blender.org ("Knees and elbows get hinges that stop where your rig stops"). Op dortus.com kan de bouwer het zelf rechtzetten. | feit (code), vermoeden (geen VRoid met limieten) | midden tot hoog | een .vrm na import op constraints nakijken |
| G2 | BOOTH Pro, tweede alinea: "肩と首にはボールジョイント、ひじ・ひざ・股関節にはストッパー付きヒンジ". Verderop op dezelfde pagina: 股関節はボールジョイント（入らないときはヒンジ）. Voor VRoid klopt de eerste, voor een gewone rig de tweede. Kleine tegenspraak. | feit | hoog | |
| G3 | /click-joints/ zegt "All Pro 1.x updates included **on Gumroad**", Gumroad zelf zegt "12 months of updates". Dus niet alleen dortus.com tegen de winkels, maar dortus.com tegen de Gumroad-pagina waar hij naar linkt. Hoort bij punt 23 voor Thijs; staat goed bij hem. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen gedachtestreepjes in kaart en diff (grep op em- en en-dash: 0). | feit | hoog | regel 8 |
| B2 | `check.py` op de kaart: "Controle openbare repo: OK". Mailadres thijs@dortus.com staat al op de live pagina's; geen persoonsgegevens van kopers (het Mixamo-model is niet genoemd of gelinkt). | feit | hoog | regel 2 |
| B3 | Cijfers in de kaart hebben een bron (KAART, architectuur, bevindingen); rij 15 noemt zijn GOK. Goed. | feit | hoog | regel 5 |
| B4 | Sitediff belooft niets nieuws: elke zin is gedekt door code (testkaart.py, STL live) of proef (#1152/#1153, #986). Geen AI-woorden. | feit | hoog | regel 5 |
| B5 | Prijs en updatebeleid laat de bouwer terecht bij Thijs. | feit | hoog | regel 1 en 4 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De Mixamo/VRChat-zin is eerlijk en sluit af met de gratis demo: dat geeft een twijfelaar iets te doen in plaats van alleen een waarschuwing. Goed. | Op de plek van A12 zetten, dan leest de koper hem precies waar hij twijfelt. | klein |
| C2 | Japans in C: "ひじだけでした" is kort en een beetje kaal. | "入ったのは両ひじだけでした" | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Sitezinnen zijn helder en kort, natuurlijk Engels. Plakregel A op de verkeerde plek zou de pagina rommelig maken (A12). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Eerlijk over wat getest is plus een gratis demo wekt vertrouwen. |
| Zou Thijs er trots op zijn? | 7 | Niet zolang de Mixamo-zin "2 m" zegt: dat leest als een slordige proef van ons. Na M2: 8. |

## Moet (blokkeert akkoord)
1. **Plakregel A: ander anker.** Zet de nieuwe zin direct na `It reads Mixamo, CATS and Unity humanoid bone names.` (staat letterlijk op Superhive, Gumroad en itch, in de alinea "Mixamo or VRChat FBX?"), niet na de changelogregel van 1.2.19.
2. **Plakregel A en C: de Mixamo-proef zoals hij was.** Weg met "2 m tall with antennas" / "アンテナ付きで高さ2 m". Bijvoorbeeld: "On one customer's Mixamo character, scaled to 30 cm in Blender 5.2, it placed only the elbows." en "お客様の Mixamo キャラクター1体（高さ30 cmにスケール、Blender 5.2）では、入ったのは両ひじだけでした。" (bron: bevindingen-mixamo punt 1).

De sitewijziging (diff) zelf keur ik goed: die mag live, los van de plakregels.

## Kan (mag later)
1. G1: op /avatar/ "that stop where your rig stops" vervangen door iets als "with an end stop (from a preset for each body part, or from your rig if it has limits)"; voor extensions.blender.org een plakregel.
2. G2: BOOTH Pro tweede alinea: 股関節 bij de ボールジョイント zetten, met "（VRoidでは前に振るヒンジ）".
3. A11: in de tabel rij 21 "ja" veranderen in "niet opnieuw gemeten sinds de reparatie".
4. A16: in plakregel D de zin over de tekst schrappen; alleen het bestand wisselen.
5. Plakregel E, als het bestand niet te wisselen is: "on extensions.blender.org" laten vallen, want daar staat nu 0.1.9.
6. Rij 15 /avatar/: de oude zin "8 joints in 9 parts ... neck skipped" en de nieuwe zin "9 joints in 10 parts" naast elkaar lezen als tegenspraak; als de maker van het filmpje bevestigt, één zin maken.

## Nakeuring ronde 2
Wat ik keurde: `commercie/plaatsrij/2026-12-11-eerlijkheid-2.md` (plakregel A nieuw, BOOTH Pro volledige tekst). Aparte keurder (Claude), vr 11 dec ±10:20 NL. Live gelezen met gewone curl: Superhive, itch en Gumroad Pro, BOOTH 9296907.json. Geen browser.
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Anker A staat letterlijk op alle drie (`It reads Mixamo, CATS and Unity humanoid bone names.`), in de alinea "Mixamo or VRChat FBX?" bovenaan. Moet 1 van ronde 1 is opgelost. | feit | hoog |
| N2 | A is waar: architectuur.md #1152/#1153, CATS en Unity-namen 9 van 9 op de MakeHuman-mens en de skeletten in toets_namen, nooit op een gekochte avatar. Moet 2 (geen "2 m") is opgelost: er staat geen Mixamo-zin meer in A. | feit | hoog |
| N3 | **De reden voor de nieuwe A klopt niet.** Het twijfelblok op Superhive, itch en Gumroad noemt GEEN Mixamo-uitslagen. Live staat daar punt 3 kort: "Still unsure? Email your rigged model ... Free." De zin "Results differ per model: ... 9 of 9 ..., on a standard Mixamo figure 7 ..., on one buyer's own Mixamo model only the two elbows" staat alleen op dortus.com (#will-it-work) en in het Japans op BOOTH. De winkelversie in `2026-12-11-twijfelblok.md` regel 45 had hem nooit. A leest dus niet dubbel, maar op de drie Engelse winkels blijft rij 12 (Mixamo "te ruim") open. | feit | hoog |
| N4 | BOOTH: de nieuwe tekst wijkt alleen af op de 6 genoemde plekken (difflib regel voor regel tegen het live veld description); niets anders weggevallen of veranderd. | feit | hoog |
| N5 | BOOTH lengte: live 5982, nieuw 5899 (zelf geteld, Python len, live zonder \r). Onder 6000. | feit | hoog |
| N6 | Wijziging 1 (intro): klopt met rig.py r. 1275 (kogel eerst; scharnier als terugval). De terugval geldt voor elke rig met voeten (`heeft_voeten`), niet alleen VRoid; bij VRoid is het in de proeven altijd het scharnier (#881). "（VRoidでは前に振るヒンジ）" is dus een vereenvoudiging, geen onwaarheid; "■ できること" verderop zegt het precies. | feit | hoog |
| N7 | Wijziging 2 (VRoid-alinea, heup scharnier met stop): klopt met #881 en de testalinea (0 tot 60, alleen naar voren). | feit | hoog |
| N8 | Wijziging 3 (Dimensions Z van de mesh): gelijk aan de docs en de Engelse winkels (A14 ronde 1). | feit | hoog |
| N9 | Wijziging 4 (VRChat-zin JP): waar en natuurlijk Japans. Kleine kanttekening: "自作のテスト用フィギュア" kan lezen als "zelf gemodelleerd"; het is een MakeHuman-figuur. | feit | midden |
| N10 | Wijziging 5 ("ひざは使えます" weg) en 6 (更新履歴 weg): minder beloven, geen nieuwe bewering. Versieregel 1.2.21 blijft. | feit | hoog |
| N11 | Geen gedachtestreepjes (em/en-dash 0 in de kaart en in de nieuwe BOOTH-tekst). `check.py`: OK. Geen nieuwe persoonsgegevens; thijs@dortus.com stond er al. | feit | hoog |

### Moet (in dezelfde plaatsronde, blokkeert A en BOOTH niet)
1. Superhive, itch en Gumroad Pro: in het twijfelblok, punt "Still unsure? ...", na "Free." de al gekeurde zin van dortus.com toevoegen (nakeuring twijfelblok, N1 daar): `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on a standard Mixamo figure 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. That is why we show you yours first.` Pas dan is rij 12 op de Engelse winkels eerlijk. Geen nieuwe keuring nodig, de zin is al gekeurd.

### Kan
1. BOOTH wijziging 4: "自作のテスト用フィギュア" vervangen door "手元のテスト用フィギュア（MakeHuman）" (zelfde lengte ongeveer, ruim onder 6000).
2. BOOTH intro: "股関節はボールジョイント（入らないときは前に振るヒンジ。VRoidではこちら）" sluit nog nauwer aan bij de code; mag ook zo blijven.
3. De kaart (regel 8 en 23) rechtzetten: het twijfelblok op de Engelse winkels noemt de Mixamo-uitslag niet.
