# Keuring buigen en rood (Japans en Engels) plus herstelkaart kit, di 22 dec 2026 01:50 NL, aparte keurder
Wat ik keurde: vier beelden in `booth-ja-beelden/`, de volgorde in `booth-ja-beelden.md` (ronde 2) en `kit-booth-herstel.md`. Niets geplaatst, niets aangepast.

| Onderdeel | Akkoord | Cijfers (top / kopen / trots) |
|---|---|---|
| gratis-buigen-ja | **ja** | 8 / 8 / 8 |
| gratis-buigen-en | **ja** | 8 / 8 / 8 |
| gratis-rood-ja | **nee** | 7 / 7 / 7 |
| gratis-rood-en | **nee** | 7 / 7 / 7 |
| volgorde ronde 2 | **nee** | geen |
| kit-booth-herstel.md | **nee** | geen |

Het Japans is overal goed en alle hoeken kloppen. Buigen kan live. Rood heeft een duidelijker rood nodig. De kaart heeft drie aanvullingen nodig. Voor geen van beide is een nieuwe render nodig.

## Moet (blokkeert akkoord)

**gratis-rood, ja en en**
1. Zoom in de cirkel dichter op de rode lijn in. Nu vult de gele kogel de cirkel en is het rood een dun trapje van ongeveer 10 px. Dat leest als een barst of een pixelfout, en op 320 px zie je het bijna niet. Op de uitsnede (720, 340, 1170, 790) van `pv-zoom-render.png` is het duidelijk groter (zelf bekeken).
2. Geef de rand van de grote cirkel, de verbindingslijn en het kleine ringetje een andere kleur dan rood, bijvoorbeeld crème. Nu is bijna al het rood in beeld door ons getekend, en valt het echte rood van de add-on weg. De boog en "15°オーバー" mogen rood blijven.
3. Pas het bijschrift aan op wat je ziet: een rode lijn, geen rode vlakken. Japans: `ぶつかる部分を` / `赤で表示`. Engels: `red marks where` / `the parts collide`.

**volgorde ronde 2**
4. Zet `9958cb45` naar achteren. In het voorstel staan vier bijna gelijke robotbenen achter elkaar, waarvan twee in het Engels met de oude hals.
   Nu, met alleen buigen: `348b20a8`, `cf4f76e0`, `bde90820`, gratis-buigen, `9de41755`, `0cfdb1cf`, `6c74c524`, `9958cb45`, `3153a043` (9 beelden).
   Zodra rood akkoord is: `348b20a8`, `cf4f76e0`, `bde90820`, gratis-buigen, gratis-rood, `0cfdb1cf`, `6c74c524`, `9958cb45`, `9de41755`, `3153a043` (10 beelden).

**kit-booth-herstel.md**
5. Stap 1: verander in dezelfde README ook de twee elleboogregels: `- Left elbow · Hinge · 0–135°` en `- Right elbow · Hinge · 0–135°` worden `0 to about 130°`. De pagina zegt sinds 17 dec ひじ 0°〜約130°. De keuring van 17 dec zei al dat de README bij de volgende uitgave gelijk moest worden.
6. Stap 2 en 5: zet de groottes in de maat van BOOTH. De json rekent met 1.048.576 bytes per MB; de kaart met een miljoen. De nieuwe zips worden dus 2,01 / 2,88 / 1,77 / 3,01 / 2,14 MB, niet 2,10 / 3,02 / 1,86 / 3,16 / 2,25. Met de getallen van nu lijkt een goede upload mislukt. De README verandert dit hooguit in de laatste cijfers.
7. Stap 3: zet een regel over de beelden bij de zin `画像は色付きのレンダーです。`, zolang de drie oude beelden blijven staan. Die tonen een korte broek, terwijl de nieuwe tekst en de download een rok hebben. Voorstel: `画像ではショートパンツですが、現在のSTLはスカート付きです。形はzip 5のexploded.jpgで確認できます。` (Op de beelden is het een korte broek, maar de huidige STL heeft een rok. De vorm zie je in exploded.jpg in zip 5.) Weghalen zodra alle beelden een rok tonen.

## Kan (mag later)
- Buigen: 20° staat er twee keer, groot in het kader en klein bij de voet. In het lege midden past een grotere figuur. De robot loopt boven uit beeld en heeft geen hoofd; dat is minder mooi dan gratis-vs-pro.
- Rood: de verbindingslijn loopt door het draaipunt van de boog. Laat hem van onderen of van rechts komen.
- Kaart stap 1: de zin over exploded.jpg mag blijven. Ik heb het beeld naast de mesh gelegd: zelfde rok, zelfde twee happen uit de zoom.
- Kaart stap 1: preciezer Engels is `Small pieces of its front hem are missing above the legs.` Japans: `前側のすその一部が、脚の付け根の上で欠けています`. De zin van nu klopt ook.
- Kaart stap 1: controleer na het inpakken dat `parts/` en `fit_test/` byte voor byte gelijk zijn, en dat elke zip dezelfde README heeft.
- Kaart stap 3: noem het opslaan (Save to publish, wachten op "Successfully saved!") en de regel in `commercie/geplaatst.md`.
- Kaart, terugvertaling: 修正しました is "gecorrigeerd", niet "verbeterd".
- Kaart, oude rokzin elders: GEZIEN op dortus.com/ja/avatar/free-kit/, dortus.com/avatar/free-kit/ en Gumroad free-vroid-figure. De tekst van de GitHub-release zegt het ook (volgens de lokale `release.json`). Printables niet nagekeken.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Boog klopt. Nagerekend vanaf het draaipunt: grenslijn 20,1°, poselijn 20,1° en 35,15°, streepjes 0, 5, 10, 15 en 20°. De voet in de render staat op 20,11° en 35,16°. | feit | hoog | `previews.json` |
| A2 | Het rode vlak loopt van 20,1° tot 35,2°, dus 15° te ver klopt. | feit | hoog | `previews.json` |
| A3 | ±20° klopt: 20,4° in alle acht richtingen gemeten, 0 rode vlakken bij 20° en 138 bij 35°. | feit | hoog | `previews.json` |
| A4 | Het rood in de cirkel staat al in de render en is niet bijgekleurd. Het ringetje staat op het midden van de 138 rode punten. | feit | hoog | render naast het beeld |
| A5 | "Vlakken die botsen zijn rood" is technisch waar, maar een kijker ziet alleen een lijn langs de rand van de botsing. | feit | hoog | uitsnede vergroot |
| A6 | Op 320 px zijn koppen, ±20° en 15° leesbaar. Op 180 px alleen de koppen en ±20°. | feit | hoog | 1280, 320 en 180 px |
| A7 | De romp van 16 dec is één geheel (1 schil, 344.204 driehoeken) met een plooirok. De zoom mist vooraan stukjes boven de benen, aan de linkerkant van de figuur het meest. De nieuwe rokzin klopt dus. | feit | hoog | mesh zelf getekend uit zip 2 |
| A8 | In alle vijf de zips zit dezelfde README met de oude rokzin. Nek ±15° en heupen 0 tot 60° staan er goed in, ellebogen niet. | feit | hoog | README in de zips |
| A9 | De oude Japanse rokzin staat letterlijk zo live en is dus te vinden. De oude zips staan er nog: de groottes in de json passen precies bij de map van 15 dec. | feit | hoog | json en bytes; live zips niet gedownload |
| A10 | De updateregel klopt met `2026-12-16-kit-d-uploads.md`: haar, kraag en strik dicht, nek 15°, heupen 0 tot 60°. | feit | hoog | dat bestand |
| A11 | De volgorde van de stappen is goed: README, zips, tekst, beelden, controle. Zips en tekst in één beurt is nodig. | oordeel | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `claimzinnen.json` op `buigen.py` en de kaart: 0 treffers. Geen gedachtestreepjes. | feit | hoog | A1, A2, regel 8 |
| B2 | "レンダー画像" en "Render" staan op elk beeld. De hoek staat er als voorbeeld dat per model verschilt. | feit | hoog | regel 5 |
| B3 | Geen suggestie dat er geprint is. "プリント前に" gaat over het moment van meten. | feit | hoog | regel 5 |
| B4 | De kaart verwijdert niets zonder ja van Thijs. | feit | hoog | regel 6 |
| B5 | Tien beelden mag: 5823775 heeft er 15. | feit | hoog | json |

## Terugvertaling
Eigen terugvertaling, gemaakt voor ik die van de maker las. Ze komen overeen.

| Waar | Regel | Terugvertaling | Natuurlijk? |
|---|---|---|---|
| buigen | どこまで曲がるか、角度でわかる | Hoe ver het buigt, zie je in graden | ja |
| | プリント前に、自分のモデルで計測 | Voor het printen gemeten op je eigen model | ja |
| | このボールジョイントの可動域 ±20° | Bereik van dit kogelgewricht ±20° | ja |
| beide | レンダー画像。角度はこのサンプルの例で、モデルによって違います。 | Renderbeeld. De hoek is een voorbeeld van dit model en verschilt per model. | ja |
| rood | 曲げすぎると赤くなる | Buig je te ver, dan wordt het rood | ja |
| | 何度オーバーしたかも表示 / 15°オーバー | Toont ook hoeveel graden te ver / 15° te ver | ja |
| | 分解表示（Exploded view）ぶつかる面が赤で表示されます | Uit elkaar: botsende vlakken worden rood getoond | ja, maar zie moet 3 |
| kaart | スカートは胴体パーツと一体になっています。 | De rok vormt één geheel met het rompdeel. | ja |
| | 股関節のまわりでは、すその一部が欠けています。 | Rond de heupgewrichten ontbreekt een deel van de zoom. | ja |
| | とても細い髪や服の小さな部分は入っていません。 | Heel dunne haren en kleine stukjes kleding zitten er niet in. | ja |
| | 髪・襟・リボンのメッシュの穴をふさぎ、スカートの説明を修正しました。 | Gaten in de mesh van haar, kraag en strik gedicht en de uitleg over de rok gecorrigeerd. | ja |

Het Engels op beide beelden klopt en leest goed. "+15° past limit" is ook de tekst die `previews.json` uit de add-on geeft.

## Deel C: is het goed genoeg?
Vergeleken met live `9958cb45` en `9de41755`, met gratis-vs-pro (8 in ronde 1) en met het hoofdbeeld van Cleave (https://v4ss3ur.gumroad.com/l/cleave).

| Vraag | Buigen ja / en | Rood ja / en | Waarom |
|---|---|---|---|
| Ziet het er top uit? | 8 / 8 | 7 / 7 | Buigen is veel leesbaarder dan het live beeld en heeft één duidelijke boodschap. Cleave heeft een rijker plaatje, maar dat is een hoofdbeeld. Bij rood is het bewijs in de cirkel het zwakste deel. |
| Zou ik het kopen of bekijken? | 8 / 8 | 7 / 7 | Buigen helpt: je weet vooraf wat je krijgt. ±20° is niet veel, maar de voetregel legt het eerlijk uit en het schrikt niet af. Bij rood denk ik eerst dat het model een barst heeft. |
| Zou Thijs er trots op zijn? | 8 / 8 | 7 / 7 | Buigen is rustig en strak. Bij rood was het oude live beeld op dit punt duidelijker, met een vol rood blok; dat toont wel de oude hals. |

# Nakeuring, di 22 dec 2026 01:52 NL, zelfde keurder
Alleen moet 1 tot en met 7. De tabellen hierboven gaan over de vorige versie. Bestanden opnieuw geopend; rood ook bekeken op 1280, 320 en 180 px.

| Onderdeel | Akkoord | Cijfers (top / kopen / trots) |
|---|---|---|
| gratis-buigen-ja en en | **ja**, niet veranderd | 8 / 8 / 8 |
| gratis-rood-ja | **ja** | 8 / 8 / 8 |
| gratis-rood-en | **ja** | 8 / 8 / 8 |
| volgorde ronde 2 | **ja** | geen |
| kit-booth-herstel.md | **ja** | geen |

| Moet | Opgelost | Wat ik zag |
|---|---|---|
| 1. Dichter op het rood | ja | De rode lijn loopt nu over de hele breedte van de cirkel. Op 320 px goed te zien, op 180 px nog net. |
| 2. Rand, lijn en ringetje niet rood | ja | Alle drie crème. In de cirkel is nu alleen het echte rood van de add-on rood. |
| 3. Bijschrift | ja | ぶつかる部分を赤で表示 en "red marks where the parts collide". Klopt met het beeld. |
| 4. Volgorde | ja | De tien beelden staan zoals gevraagd, de Engelse benen met de oude hals achteraan. |
| 5. Ellebogen in de README | ja | Staat in stap 1, knieën blijven gelijk. |
| 6. Groottes | ja | 2,01 / 2,88 / 1,77 / 3,01 / 2,14 MB, met de rekenmaat erbij. |
| 7. Regel over de beelden | ja | Tekst en terugvertaling kloppen, en stap 5 controleert hem. |

Waarom rood nu een 8 is: kop, rode lijn en bijschrift vertellen hetzelfde, en je hoeft niet meer te raden waar je moet kijken. Het is geen 9: de lijn blijft een trapje, en de robot is net als bij buigen boven afgesneden.

**Kan:** zet de regel over de korte broek na de hele alinea, dus na （単色で印刷されます）。 Direct na de eerste zin knipt hij de uitleg over kleur in tweeën.

Dit akkoord geldt voor de beelden en de kaart, niet voor het plaatsen zelf. De zips met de nieuwe README bestaan nog niet; kijk die na volgens stap 5.
