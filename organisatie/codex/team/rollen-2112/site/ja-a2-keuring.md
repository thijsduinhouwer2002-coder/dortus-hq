# Keuring ja-a2.patch (5 Japanse pagina's, A1, A2, A6), ma 21 dec 2026, Claude-taalkeurder
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/ja-a2.patch`, toegepast in de scratchpad-kopie `jawt/ja/...`, tegen `claimlijst.md` (A1 tot A6, B, C).
Akkoord: nee

## Moet
1. **ja/click-joints/vroid/: FAQ en JSON-LD beloven nog "alle hoofdgewrichten" zonder beperking (A1, grens A5).** Zichtbare FAQ "無料版とProのちがいは？", dezelfde vraag in de FAQPage JSON-LD en de HowTo-stap "関節を入れる" zeggen: 「Pro は Figure from rig でスケルトンから主な関節をまとめて入れます」. Dat is de Japanse tweeling van "places the main joints in one click", precies wat de grens van A1 noemt voor FAQ en JSON-LD. Zet er in alle drie hetzelfde achter: 「結果はモデルによって違います。」 (zichtbare FAQ en FAQPage moeten daarna woord voor woord gelijk blijven).
2. **Stroeve herhaling in twee alinea's (taal).** Na de patch staat in één alinea twee keer 「プリントする前に」 en twee tot drie keer 「確認」:
   - ja/avatar/, stap 「各関節を確認します。」: 「各関節を確認します。プリントする前に、各関節がどこまで曲がるかを角度で確認できます。結果は…プリントする前にすべての関節を確認してください。」
   - ja/avatar/gids/vroid-figure-3d-print/, alinea #poseable: 「プリントする前に、各関節がどこまで曲がるかを角度で確認できます。結果は…プリントする前にすべての関節を確認してください。」
   Voorstel (raakt de slotzin niet): vervang in beide 「プリントする前に、各関節がどこまで曲がるかを角度で確認できます。」 door 「各関節がどこまで曲がるかは、角度で表示されます。」 (zelfde feit als op ja/click-joints/vroid: 「一覧に、各関節が何度まで曲がるかが表示されます」).

## Kan
1. ja/click-joints/vroid/, Pro-alinea: de A6-zin 「スキップされた関節は、自分で選んだ位置に手で入れてみることもできます。」 staat vóór de zin die zegt dat er gewrichten overgeslagen kunnen worden. Leest logischer als hij achteraan staat: 「…表示されます。結果はモデルによって違います。一部の関節がスキップされることがあるので、警告が出ていなくても、プリントする前にすべての関節を確認してください。スキップされた関節は、自分で選んだ位置に手で入れてみることもできます。」
2. ja/click-joints/merch/: 「各関節が何度曲がるかも表示されます」: het 「も」 hing aan de weggehaalde "reden"; 「各関節が何度曲がるかが表示されます」 is schoner.
3. A3 strikt: twee bijschriften noemen 9 van 9 op de VRoid-sample zonder "results vary" in hetzelfde bijschrift: ja/avatar/ r121 (hero-bijschrift) en ja/click-joints/merch/ r81. Verleden tijd en over het voorbeeld, dus geen belofte; de waarschuwing staat elders op de pagina. Wie het strak wil: 「アバターごとに結果は違います。」 erachter.
4. ja/avatar/: zichtbaar geen FAQ en geen FAQPage, merch: zichtbare FAQ maar geen FAQPage JSON-LD. Geen fout (niets dat afwijkt), wel gemiste vindbaarheid.
5. Buiten deze patch, voor de hoofdchat: de Engelse tweeling https://dortus.com/click-joints/vroid/ zegt nog "Figure from rig places the main joints in one click" en "places the main joints from the skeleton" zonder "Results vary by model" (GEZIEN met curl, 21 dec). De goedgekeurde vorm staat op /avatar/vroid-figure/: "tries the main joints in one click ... Results vary by model: check every joint before you print."

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Live is gelijk aan dortus-site: alle 5 pagina's met curl opgehaald en vergeleken (zonder \r), alle 5 GELIJK. De patch past dus op wat live staat. | Feit | hoog | curl-diff, 21 dec |
| 2 | Alle A2-beloftes ("理由が一覧に表示されます", "その場合はパネルに理由が表示されます", "理由付きでスキップされます", "Pro が表示する一覧を確認してください", "入らなかった関節の理由が一覧に出ます") zijn weg. Grep op 理由 in de 5 gepatchte bestanden: alleen nog de Mixamo-testuitslag in de verleden tijd op ja/avatar/ r158 (mag) en 「買う理由」 op merch (ander onderwerp). | Feit | hoog | grep 理由 |
| 3 | A6: 「その関節は手動で入れられます」, 「その関節は手で置けます」, 「どれを手で入れるか」, 「手で入れたほうがよい関節」, 「首の関節は手で入れる必要があります」 zijn weg of herschreven naar de toegestane vorm 「自分で選んだ位置に、手で入れてみることはできます」 (= "you can try that one by hand, at a spot you pick"). Grep op 手で/手動: alleen nog 「手での調整はしていません」 (testverslag) en 「手作業」 in uitleg zonder Pro-belofte. | Feit | hoog | grep |
| 4 | A1 op ja/click-joints/vroid/ slot: 「VRoidのキャラクターのスケルトンを読み取り、ワンクリックで関節を入れます。結果はモデルによって違います。」 = toegestane zin "Pro reads your character's rig and places the joints in one click. Results vary by model." Klopt. | Feit | hoog | claimlijst A1 |
| 5 | Vertaling slotzin A2 klopt in betekenis met "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." Alle drie de delen zitten erin (verschilt per model, kan overgeslagen worden, ook zonder waarschuwing alles nakijken voor het printen). 「違います」 past bij de pagina's zelf (「アバターごとに結果は違います」, 「プリンターごとに合う隙間は違います」); 「異なります」 uit de suuria-mail is net iets formeler, beide goed. | Feit | hoog | lezen naast claimlijst |
| 6 | Waar de pagina al 「アバターごとに結果は違います」 had, heeft de bouwer het eerste deel van de slotzin niet herhaald (figcaption 3d-print, li ja/avatar r161, pixiv 「結果はアバターごとに違います」). Goed, geen dubbeling. | Feit | hoog | lezen |
| 7 | Restclaim A1/A5 in vroid FAQ, FAQPage en HowTo, zie Moet 1. | Feit | hoog | claimlijst A1 grens, Engelse goedgekeurde vorm op /avatar/vroid-figure/ |
| 8 | Er is niets nieuws beloofd: de patch haalt alleen weg of voegt toegestane zinnen toe. Demo-tekst 「どれが入らなかったかの正直なメモ」 en 「入らなかった関節をお知らせします」 belooft alleen wat de demo echt levert. | Feit | hoog | diff |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | FAQ gelijk aan JSON-LD: pixivfactory (6 vragen) en click-joints/vroid (4 vragen) woord voor woord gelijk na de patch; de patch raakte geen FAQ met JSON-LD. Merch heeft alleen zichtbare FAQ (gepatcht), geen FAQPage. ja/avatar/ en 3d-print hebben geen FAQ; hun JSON-LD (SoftwareApplication, HowTo) bevat geen A1/A2/A6-zin. | Feit | hoog | FAQ = JSON-LD |
| 2 | C3: geen "klikt", "houdt een pose", "wij printten" of "niet print-getest" gevonden. Merch meta 「ポーズを付けられる」 = "kan geposeerd worden", geen "houdt een pose". Overal 「プリントした写真ではありません」 bij renders. | Feit | hoog | C3, harde regel 5 |
| 3 | C5 「どんなポーズ」/「自由なポーズ」 niet gevonden. B1/B2: gratis versie wordt correct beschreven (ball en pin, één tegelijk; hinges met eindstop zijn Pro). | Feit | hoog | B1, B2, C5 |
| 4 | Geen persoonsgegevens in de patch. | Feit | hoog | harde regel 2 |

## Deel C: is het goed genoeg? (tekst, kort)
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Natuurlijk, beleefd winkel-Japans? | 7 | Zinnen zijn correct en in de です/ます-stijl van de pagina; de herhaling van 「プリントする前に」 en 「確認」 in twee alinea's (Moet 2) leest als vertaalde tekst. Na Moet 2: 8. |
| Eerlijk naar de koper? | 9 | Belooft niets meer dan getest; de waarschuwing "ook zonder melding nakijken" is helder. |
| Zou Thijs er trots op zijn? | 7 | Ja na Moet 1 en 2; nu blijft één A1-rest in FAQ en Google-data staan. |

## Nakeuring (alleen de Moet- en Kan-punten hierboven), ma 21 dec 2026, Claude-taalkeurder
Akkoord: ja

| Punt | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| Moet 1 | ja/click-joints/vroid/: 「結果はモデルによって違います。」 staat nu achter de HowTo-stap 関節を入れる, achter de FAQPage-vraag 無料版とProのちがいは？ en achter dezelfde zichtbare FAQ. Zichtbare FAQ en FAQPage JSON-LD zijn woord voor woord gelijk (4 van 4 vragen, script-vergelijking). | Feit | hoog |
| Moet 2 | ja/avatar/ en 3d-print: 「各関節がどこまで曲がるかは、角度で表示されます。」 vervangt de zin met dubbel 「プリントする前に」. Nu nog één keer 「プリントする前に」 per alinea; leest vlot. In de ja/avatar-stap staat 「各関節」 twee keer kort na elkaar (kop en zin), dat is acceptabel. | Feit | hoog |
| Kan 1 | vroid Pro-alinea: de A6-zin staat nu achteraan, na de slotzin A2. Logische volgorde. | Feit | hoog |
| Kan 2 | merch: 「各関節が何度曲がるかが表示されます」. Goed. | Feit | hoog |
| Patch | De nieuwe ja-a2.patch bevat deze wijzigingen en past met `git apply --check` op dortus-site (gelijk aan live, zie Deel A 1). | Feit | hoog |

Geen nieuwe Moet-punten. Kan 3, 4 en 5 uit de eerste keuring blijven open (niet blokkerend).
