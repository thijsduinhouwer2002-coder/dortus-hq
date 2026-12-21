# PRO-2112-K3: strip-verwijzing op itch gratis en BOOTH, onafhankelijke controle (rol 2)

Gemaakt ma 21 dec 18:40 NL (date -u 17:39 plus 1 uur). Alleen gelezen met curl. Niets gedownload, niets geplaatst, niet gecommit.
Opdracht: `organisatie/codex/aan-claude.md`, rijen "PRO-2112-K3" en "Tekstproef bij K3" (Codex). De lokale winkelkopieën van 17:49 die Codex noemt, heb ik niet gebruikt: ik heb de live pagina's zelf opnieuw gelezen.

## Uitslag in het kort
| Taal | Oordeel |
|---|---|
| EN (itch gratis) | **AKKOORD van mijn kant.** De zin klopt met de claimlijst en met de live tekst op dortus.com. De vervanging dekt de enige verwijzing exact. Terugdraaien kan exact (zie §3). |
| JA (BOOTH) | **GEBLOKKEERD tot een aparte taalkeuring** (Daan of Lotte, of een Japanse keurder). De inhoud is gelijk aan de EN-zin, de dekking is exact en terugdraaien kan exact. Het Japans zelf heb ik niet gekeurd. |
| Buiten K3 | Gumroad gratis heeft dezelfde strip-regel nog (§4). K3 dekt die niet. |

## 1. Wat er live staat (curl ma 21 dec 17:3x UTC)
**itch gratis**, https://thijs-dortus.itch.io/click-joints (200, 32437 bytes). Precies 1 verwijzing: `Fit test` 1, `strip` 1, `#fit` 1, `click-joints/#` 1. De HTML-regel (één `<p>`, met `<br>` erna):
```
<p>Print the Fit test strip first, every printer is different: <a href="https://dortus.com/click-joints/#fit-test" rel="nofollow noopener" referrerpolicy="origin">https://dortus.com/click-joints/#fit-test</a><br>Works best on figures with separate arms and legs. Slim anime figures work best at about 250 mm (10 in) tall or more. ...
```
De `rel` en `referrerpolicy` zet itch er zelf bij. In het bewerkveld staat het als zichtbare tekst plus de link.
Andere fit-regels op die pagina gaan niet over de strip en blijven staan: "Fit ring on the cut: green good, yellow tight, red too thin", "Auto size: the largest ball with a good fit, ...", "Clearance in mm (0.1 to 0.3 mm is typical)".

**BOOTH**, https://dortus.booth.pm/items/9296940 (200, 130890 bytes) en `https://booth.pm/ja/items/9296940.json` (200, 17389 bytes). Naam "【無料】Click Joints｜可動フィギュアの3Dプリント用ボールジョイント【Blenderアドオン】", ¥ 0. In de beschrijving (39 regels) precies 1 verwijzing, regel 25 (index 24):
```
プリンターごとに差があるので、まず Fit test strip をプリントしてください：https://dortus.com/click-joints/#fit-test
```
In de HTML staat dezelfde beschrijving 3 keer (`#fit` 3). De vierde treffer op `strip` is CSS (`progress-bar-stripe`), geen tekst. Regel 24 is leeg, regel 26 begint met "腕と脚が分かれたフィギュアで最もよく機能します。". `factory_description` is leeg.

**Bestemming van de oude link**, https://dortus.com/click-joints/#fit-test: de sectie bestaat nog en zegt nu letterlijk "The free fit test strip is being updated to the current joint shape. Until then, test one joint from your own model before printing the whole figure." Er staat geen download meer in die sectie (alleen links naar #install, #pro-demo, Gumroad Pro en docs). De winkelregel "Print the Fit test strip first" stuurt de klant dus naar iets wat er nu niet is.

## 2. Toets EN-zin aan claimlijst.md
Zin: "Before printing the whole figure, print one joint from your model and check how it fits."
- B3 ("Fit test" als gratis functie): de zin noemt geen Fit test meer. OK.
- C2 (vasthouden beloven): de zin belooft niet dat het vastzit, alleen dat de klant het controleert. OK.
- C3 (we printed, it clicks, holds a pose, snap): geen van deze woorden. De goedgekeurde C3-vervanging verwijst naar de strip ("print the fit test strip first..."). Die mag nu niet meer, zoals Codex zegt; de nieuwe zin vervangt precies die aanbeveling. OK.
- C5 (any pose): niet genoemd. OK.
- De zin klopt met de live dortus.com-sectie ("test one joint from your own model before printing the whole figure") en met de gekeurde forumtekst "print one joint at your clearance first and adjust before you print the whole figure" (`PRO-2112-K-keuring.md` r70, `forum-kopers.md` r81).
- Kanttekening, geen blokkade: met de gratis versie maakt één gewricht twee delen (bijvoorbeeld onderarm en de rest). "print one joint" zegt niet hoe je alleen dat stukje print. De zin belooft niets wat niet kan, dus niet onwaar.
- Wat wegvalt: "every printer is different", het enige "waarom". Mag eventueel blijven als het nodig is, maar dat is geen keurpunt.

## 3. Dekking en terugdraaien
**itch (EN).** In het bewerkveld van de beschrijving alleen het stuk vóór de regelbreuk vervangen:
- Oud: `Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test` (de URL is de link).
- Nieuw: `Before printing the whole figure, print one joint from your model and check how it fits.` (geen link).
- `<br>Works best on figures ...` blijft op dezelfde regel staan.
- Controle na plaatsen: `curl -sL https://thijs-dortus.itch.io/click-joints` geeft voor `grep -c 'fit-test'` 0, voor `grep -c 'Fit test strip'` 0, voor `grep -c 'print one joint from your model'` 1 en voor `grep -c 'Works best on figures with separate arms and legs'` 1. Nu: 1, 1, 0, 1.
- Terugdraaien: de oude tekst plus link precies zo terugzetten. Dan geldt weer 1, 1, 0, 1, en `grep -o 'Print the Fit test strip first, every printer is different: <a href="https://dortus.com/click-joints/#fit-test"'` geeft 1 treffer.

**BOOTH (JA).** In de beschrijving alleen regel 25 vervangen, lege regel 24 en regel 26 blijven:
- Oud: `プリンターごとに差があるので、まず Fit test strip をプリントしてください：https://dortus.com/click-joints/#fit-test`
- Nieuw: `フィギュア全体を印刷する前に、ご自身のモデルの関節を一つだけ印刷して、はめ合いを確認してください。`
- Controle na plaatsen: `curl -s https://booth.pm/ja/items/9296940.json` geeft voor `grep -c 'fit-test'` 0, voor `grep -c 'Fit test strip'` 0 en voor `grep -c 'はめ合いを確認してください'` 1. Nu: 1, 1, 0. Het aantal regels in de beschrijving blijft 39. `"price":"¥ 0"` is ongewijzigd.
- Terugdraaien: de oude regel 25 letterlijk terugzetten. Dan zijn de tellingen weer 1, 1, 0 en zijn er nog steeds 39 regels.

## 4. Buiten K3, wel gevonden
- **Gumroad gratis** (https://duinhouwer8.gumroad.com/l/click-joints-free, 200): dezelfde regel "Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test" (`grep -c 'fit-test'` 2, tekst en pagina-JSON). K3 noemt alleen itch en BOOTH. Met dezelfde EN-zin is ook dit een kleine wijziging, maar die moet apart worden gevraagd en geplaatst.
- itch Pro: geen `fit-test`-link (0). Daar is "Print the Fit test strip first" de Pro-knop Fit test, en die bestaat. Laten staan.
- extensions.blender.org: noemt "a Fit test strip" als functie van de add-on, zonder link naar de download. Buiten K3.

## Japans: taalkeuring nodig
Inhoud: gelijk aan de EN-zin (eerst één gewricht van je eigen model printen en de passing controleren, voordat je de hele figuur print). Beleefdheidsvorm ください, zoals de andere regels op de pagina. Geen link. Of het natuurlijk Japans is, en of はめ合い het juiste woord is voor een kogelgewricht naast de rest van de pagina, laat ik aan een aparte taalkeurder. Tot die akkoord geeft, blijft BOOTH geblokkeerd.

## Gumroad gratis (click-joints-free)
Toegevoegd ma 21 dec 18:41 NL (date -u 17:41 plus 1 uur), op verzoek van de hoofdchat. Dezelfde EN-zin als op itch, dus hetzelfde oordeel als in §2: AKKOORD van mijn kant.

**Live** (curl https://duinhouwer8.gumroad.com/l/click-joints-free, 200, 39873 bytes): precies 1 verwijzing, een eigen alinea tussen de installatieregel ("Install: drag the zip into Blender, or Edit > Preferences > Add-ons > Install from Disk.") en "Works best on figures with separate arms and legs. ...". In de pagina staat hij twee keer: één keer als platte tekst en één keer in de pagina-JSON, als link.
```
<p>Print the Fit test strip first, every printer is different: <a href="https://dortus.com/click-joints/#fit-test" target="_blank" rel="noopener noreferrer nofollow">https://dortus.com/click-joints/#fit-test</a></p>
```

**Wijziging** in de producteditor van Gumroad (Click Joints free, Description). Alleen deze alinea vervangen, de alinea's ervoor en erna blijven:
- Oud: `Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test` (de URL is de link).
- Nieuw: `Before printing the whole figure, print one joint from your model and check how it fits.` (geen link).

**Tellingen** (`curl -sL https://duinhouwer8.gumroad.com/l/click-joints-free | grep -c '<patroon>'`, telt regels):

| Patroon | Nu | Na plaatsen |
|---|---|---|
| `fit-test` | 2 | 0 |
| `Fit test strip` | 2 | 0 |
| `every printer is different` | 2 | 0 |
| `print one joint from your model` | 0 | 2 |
| `Works best on figures with separate arms and legs` | 2 | 2 |

**Terugdraaien:** dezelfde alinea weer vervangen door de oude tekst, met de URL als link naar `https://dortus.com/click-joints/#fit-test`. Dan zijn de tellingen weer 2, 2, 2, 0, 2.
Opslaan op de Share-tab kan andere velden terugzetten (geplaatst.md 16 dec 19:10, Pro-titel). Na opslaan daarom ook kijken of de titel en de prijs gelijk zijn gebleven aan vóór het opslaan.

## Taalkeuring JA (onafhankelijke keurder, Claude, ma 21 dec 2026)

Gekeurd: de vervanging van regel 25 van 39 in de BOOTH-beschrijving (9296940) door
`フィギュア全体を印刷する前に、ご自身のモデルの関節を一つだけ印刷して、はめ合いを確認してください。`
De pagina heb ik zelf gelezen met curl (`https://booth.pm/ja/items/9296940.json`, 39 regels; regel 25 is nog de strip-regel). Ik heb niets gedownload, niets geplaatst en niets gecommit.

| Punt | Oordeel | Toelichting |
|---|---|---|
| Natuurlijk en beleefd Japans | JA | Grammaticaal juist en gewoon winkel-Japans. 「〜する前に、〜して、〜を確認してください」 is een normale instructievorm. ください past bij de andere regels (r18, r34). 「ご自身のモデル」 is beleefd en natuurlijk voor een koper. 「はめ合い」 is het gangbare woord voor passing en speling in 3D-printen en techniek (bijvoorbeeld はめ合い公差), dus goed voor een kogelgewricht. |
| Betekenis gelijk aan EN | JA | "Before printing the whole figure" wordt フィギュア全体を印刷する前に, "print one joint from your model" wordt ご自身のモデルの関節を一つだけ印刷して, en "check how it fits" wordt はめ合いを確認してください. 「だけ」 (alleen één) maakt de bedoeling iets duidelijker, maar verandert de betekenis niet. |
| Past bij de omliggende regels | JA, met één kanttekening | Regel 24 is leeg en regel 26 (「腕と脚が分かれたフィギュアで…」) loopt er goed op door. Kanttekening: de rest van de pagina zegt steeds 「プリント」 (r3 3Dプリント, r4 プリントする前に, oude r25). De nieuwe zin zegt twee keer 「印刷」. Beide zijn juist en worden voor 3D-printen gebruikt, maar 「プリント」 is consequenter. Ook telt de pagina met cijfers (r1 「関節を1か所ずつ」, r6 「2つのパーツ」); 「1か所だけ」 sluit daar beter bij aan dan 「一つだけ」. |
| Claimlijst B3 en C3 | JA | Geen "Fit test" en geen strip (B3). Geen "we printed", "it clicks", "holds a pose", "snap" of "not print tested" (C3). De zin belooft niet dat het past, alleen dat de koper het controleert, en hij volgt de toegestane zin uit B3 en C3 ("test one joint from your own model before printing the whole figure"). Geen link meer naar de gepauzeerde strip. |

**Mag (aanbevolen, geen moet):** voor eenheid met de pagina deze zin gebruiken. Betekenis en claims zijn gelijk:
`フィギュア全体をプリントする前に、ご自身のモデルの関節を1か所だけプリントして、はめ合いを確認してください。`
Wordt dit de zin, pas dan de controle-grep uit §3 niet aan: `はめ合いを確認してください` blijft 1.

Grens van deze keuring: de keurder is een Claude-keurder, geen moedertaalspreker. Mocht de hoofdchat voor tekst onder de naam van Thijs ook Daan of Lotte willen, dan staat dat los van dit oordeel.

**Eindoordeel taalkeuring JA: AKKOORD.** Codex' zin mag zo geplaatst worden. De variant met 「プリント」 en 「1か所」 is iets beter en mag in plaats ervan, zonder nieuwe keuring.

## Taalkeuring JA gidsen (PRO-2112-K3-JA, onafhankelijke keurder, Claude, ma 21 dec 2026)

Gekeurd: `organisatie/codex/samenwerking/groei/k3-ja.patch` (Codex 9eb5805003). De patch heeft 7 vermeldingen op 4 pagina's. Ik heb verse kopieën van de vier live pagina's met curl in de kladmap gehaald (alle 200, LF, geen CR). Niets gedownload, niets geplaatst, niets gecommit.

**Toepassen en terugdraaien.** De patch heeft hunks zonder context (`@@ -101 +101 @@`).
- Gewoon `git apply --check` faalt daarom ("patch does not apply"), terwijl de oude regels bytegelijk aan de live regels zijn (zelf vergeleken).
- `git -c core.autocrlf=false apply --unidiff-zero --check` gaat goed voor alle vier de bestanden. `patch -p1 --fuzz=0 --dry-run` ook.
- Toepassen gaat goed en er komen geen CR's bij. Daarna gaat `apply --unidiff-zero -R --check` goed, en `-R` geeft alle vier de bestanden bytegelijk terug aan de curl-kopie.
- Let op: zonder `core.autocrlf=false` zet git op deze machine CRLF in de bestanden (zelf gezien).

**Dekking.** Na toepassen staat er op de vier pagina's 0 keer "strip" en 0 keer "fit-test". 「はめ合いを確認してください」 staat er 1+1+2+3 = 7 keer. Ik heb ook de 8 JA-pagina's uit de sitemap nagelopen (curl). Er blijven twee soorten vermeldingen over die geen gratis strip aanbevelen:
- /ja/avatar/ zegt 「Fit test strip は Pro だけの機能です」. Dat mag volgens B3, want de knop Fit test blijft Pro.
- Click Cuts (/ja/click-cuts/ en de cosplay-gids) heeft een eigen fit test van een ander product.

De 7 vermeldingen zijn dus alle aanbevelingen van de gratis strip in het Japans.

| # | Pagina, regel | Past in de context? | Opmerking |
|---|---|---|---|
| 1 | merch r101 (stap "自分でプリント、またはプリントサービスで") | JA | Volgt goed op 「…データを送ってプリント。」. De link naar #fit-test valt weg. |
| 2 | merch r173 (FAQ "画像は実際のプリントですか？") | JA | Antwoord: render, en dan eerst één gewricht testen. Het verband ("de printer verschilt") is weggevallen, waardoor de overgang wat kort is. Niet onjuist. merch heeft geen JSON-LD, dus er is niets gelijk te houden. |
| 3 | vroid-figure-3d-print r142 (「隙間は0.20 mmから。」) | JA | Beginwaarde, dan één gewricht testen, dan 「プリンターごとに合う隙間は違います。」: logische volgorde. |
| 4 | vroid-figure-after-pixivfactory r171 (stap 「プリントする。」) | JA | Past als stap; de zin over すき間 daarna blijft kloppen. |
| 5 | vroid r75 (JSON-LD FAQ) | JA | Gelijk aan de zichtbare tekst (punt 7). |
| 6 | vroid r155 (met de extra zin) | JA | 「必要に応じて<a href="/click-joints/docs/#clearance">クリアランス</a>を調整してください。」 klopt: de clearance is ook in de gratis versie in mm in te stellen (BOOTH r13 「クリアランスをmmで指定」), en het anker `id="clearance"` bestaat op /click-joints/docs/ (curl). De zin belooft niets. Hij komt overeen met de gekeurde forumzin "print one joint at your clearance first and adjust before you print the whole figure", en de bestaande link blijft behouden. |
| 7 | vroid r182 (zichtbare FAQ) | JA | Zelf nagekeken met python: alle 4 de FAQ-antwoorden in de JSON-LD van /ja/click-joints/vroid/ zijn tekstgelijk aan de zichtbare `<details>`, ook deze vraag. |

**Taal.** Het is dezelfde zin als de BOOTH-variant die ik eerder voor BOOTH heb goedgekeurd (プリント, 1か所), en die past hier ook. De pagina's gebruiken プリント en tellen met cijfers, dus het past bij hun stijl. Kanttekening: op merch staat elders 「自分のモデルで確認できます」, nu staat er ook 「ご自身のモデル」. Dat mengen van 自分 en ご自身 is een stijlkwestie, geen fout.

**Claimlijst.** B3: geen gratis strip meer aanbevolen; alleen "test one joint from your own model before printing the whole figure", plus bij vroid r155 het bijstellen van de clearance, wat geen belofte is. C3: geen "we printed", "it clicks", "holds a pose", "snap" of "not print tested". Overal blijft staan dat de beelden renders zijn.

**Moet (voor wie toepast, geen inhoudsfout):** toepassen met `git -c core.autocrlf=false apply --unidiff-zero k3-ja.patch` of met `patch -p1 --fuzz=0`. Gewone `git apply` weigert de patch, en zonder autocrlf=false komen er CRLF-regeleinden in.

**Mag:** in de FAQ van merch r173 en vroid r182 het verband terugzetten, bijvoorbeeld 「いいえ。Blenderのレンダーです。仕上がりはプリンターごとに違うので、フィギュア全体をプリントする前に、…」. Dan wel ook de JSON-LD op vroid r75 gelijk houden.

Grens: Claude-keurder, geen moedertaalspreker.

**Eindoordeel taalkeuring JA gidsen: AKKOORD.** Alle 7 vervangingen passen in hun context. De extra zin over de clearance klopt en belooft niets. B3 en C3 zijn in orde. FAQ en JSON-LD zijn gelijk. Toepassen en terugdraaien gaan bytegelijk met de genoemde opdracht.
