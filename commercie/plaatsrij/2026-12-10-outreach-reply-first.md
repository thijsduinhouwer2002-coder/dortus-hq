STATUS: GEKEURD (aparte keurder-agent 10 dec 2026, akkoord ja na één nakeuring; moet-punten verwerkt). Let op besluitpunt 5 (BOOTH-tempo) voor het versturen. Niets verstuurd.

# Click Joints: outreach reply-first, 10 dec 2026 (10 makers: 8 Japans, 2 Engels)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Bij: `organisatie/hoofdchat/koers-2026-12-09.md` punt 5 (eerste bericht zonder link; pas na een ja de link). Adressen en contactpagina's per handle staan buiten de repo, bij Thijs (`dortus-uitgaven/outreach/2026-12-10-adressen.md`).

## Voor het versturen (hoofdchat)
1. Eén bericht per maker, geen herinnering bij deze eerste ronde (wie niet antwoordt hoort niets meer). Telt mee in de 20 per dag.
2. Geen link, geen prijs, geen bijlage in het eerste bericht. Pas na een ja: de link en een Pro-code.
3. BOOTH-winkels: de knop メッセージ op de winkelpagina (inloggen met het BOOTH/pixiv-account van Dortus). Dat is de berichtenknop die de winkel zelf aanbiedt. Onderwerp is niet nodig.
4. Niet sturen naar wie al gevraagd is: niemand uit deze lijst staat in `commercie/outreach/reviews-in-winkels-2026-12-09.md` of in `commercie/plaatsrij/2026-12-09-clickjoints-makers.md` (die drie makers zijn hier bewust weggelaten).
5. **BESLUIT HOOFDCHAT nodig (keuring, moet 2):** de BOOTH/pixiv-voorwaarden (booth.pm/terms) verbieden berichten met commerciële reclame of werving zonder toestemming, en het in korte tijd sturen van veel berichten. Wij sturen vanaf het Dortus-account, dat zelf een verkoopkanaal is. Gaat het door: hooguit 3 BOOTH-berichten per dag, verspreid over de dag (bijv. 09:00, 13:00, 17:00), dus 3 dagen voor de 9. Lucky 13 (#10) is een gewone mail en valt hier niet onder.
6. Japanse teksten zijn door een Claude geschreven, niet door een moedertaalspreker; daarom staat er één zin in dat het Japans misschien niet natuurlijk is.

## Hoe gezocht
- BOOTH-zoekpagina's met curl: 球体関節 STL, 可動素体 STL, 3Dプリント 可動 フィギュア STL, 球体関節人形 3Dプリント, VRoid フィギュア 3Dプリント, action figure STL. Daarna per item de itempagina met curl: beschrijving (GEZIEN) en of de winkel de knop メッセージ heeft (GEZIEN bij alle 9).
- MakerWorld (zoek-API) en Printables (GraphQL) gaven veel BJD- en figuurmakers, maar bijna niemand met een eigen site, zakelijk mailadres of contactformulier (alleen Instagram, YouTube, Patreon of niets). Die vallen af volgens de opdracht. Profielpagina's van MakerWorld geven 403 aan curl; CGTrader, Etsy en Cults3D ook (202/403).
- Eigen sites gecontroleerd met curl; alleen Lucky 13 Toys heeft een openbare contactpagina en past.
- Geen enkele maker gevonden die openbaar zegt dat hij figuren uit Meshy of Tripo print én een zakelijk contact heeft. Ook geen VTuber-figuurmaker met eigen contact. Zie open punten.

## De makers

### 1. PuniNUKO Shop (BOOTH: puninuko)
- Werk: https://puninuko.booth.pm/items/4446211 (Jennifer, BJD, STL-data). Ook https://puninuko.booth.pm/items/4972254 (ALICE, figuur-STL).
- Waarom: maakt en verkoopt een eigen kogelgewrichtpop als STL om zelf te printen, 29 cm, met twee voorbeeldmodellen voor haar (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://puninuko.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで球体関節人形「Jennifer」のSTLデータを拝見しました。高さ約29cmで、髪パーツのサンプルが2種類付いているのがとても親切だと思いました。
> ひとつ質問させてください。関節部分（球体とソケット）は手作業でスカルプトされていますか？それとも何かツールを使われていますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> もしご興味がありましたら、このメッセージにご返信いただければ、有料版（Pro）の無料ライセンスをお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 2. amisDOLL (BOOTH: amis-bg)
- Werk: https://amis-bg.booth.pm/items/2488917 (amisDOLL 兎美ショーコ, data).
- Waarom: verkoopt een kogelgewrichtpop van ongeveer 25 cm als STL- en ZBrush-data, te rijgen met messingdraad en elastiek (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://amis-bg.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「amisDOLL 兎美ショーコ」のSTLデータを拝見しました。全高約25cmで、ZBrushデータまで付いていて、真鍮線とゴムテグスで組み立てる本格的な球体関節人形ですね。
> ひとつ質問させてください。関節部分はZBrushで一つずつ手作業で作られていますか？それとも何かツールを使われていますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> 試してみたいと思われましたら、ご返信ください。有料版（Pro）の無料ライセンスをお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 3. barnyard (BOOTH: barnyard)
- Werk: https://barnyard.booth.pm/items/5172094 (【データ版】フル可動ショーコさん ver1.5).
- Waarom: volledig beweegbare figuur van ongeveer 17,5 cm als STL; de maker schrijft dat de proefprint op een Mars 3 Pro in ABS-achtige hars is gedaan (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://barnyard.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「フル可動ショーコさん ver1.5」のデータを拝見しました。全高約17.5cmで、ジョイント受けのために靭性のあるレジンを勧められていて、Mars3Proで出力テストまでされているのが丁寧だと思いました。
> ひとつ質問させてください。関節パーツは手作業でモデリングされていますか？それとも何かツールを使われていますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> ご興味があれば、お気軽にご返信ください。有料版（Pro）のライセンスを無料でお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 4. zusa03 (BOOTH: zusa03)
- Werk: https://zusa03.booth.pm/items/4272353 (可動フィギュア アーマード兎美ショーコ).
- Waarom: beweegbare figuur op ongeveer 1/12 als STL, gebouwd rond losse gekochte gewrichtsdelen (関節技 球体ジョイント PPC-Tn38 en PPC-Tn23) (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://zusa03.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「可動フィギュア アーマード兎美ショーコ」のデータを拝見しました。市販の「関節技」の球体ジョイントに合わせて約1/12で設計されているのが面白いと思いました。
> ひとつ質問させてください。市販のジョイントを使うのは、関節をご自分で作るより確実だからですか？それとも別の理由がありますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> もしご興味がありましたら、このメッセージにご返信いただければ、有料版（Pro）の無料ライセンスをお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 5. みちのく工房 (BOOTH: michinoku-kobo)
- Werk: https://michinoku-kobo.booth.pm/items/8066176 (【1/12・約15cm】女性可動素体 STL).
- Waarom: verkoopt een beweegbaar anime-lichaam van ongeveer 150 mm als STL voor harsprinters, ook met losse gekochte gewrichtsdelen (関節技) (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://michinoku-kobo.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「女性可動素体（1/12・約15cm）」のSTLデータを拝見しました。光造形向けで、股関節には「関節技 球体ジョイントリンク」を使う構成なのですね。
> ひとつ質問させてください。関節は市販パーツを使う前提で設計されていますか？それともご自分で関節を作られることもありますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> 試してみたいと思われましたら、ご返信ください。有料版（Pro）の無料ライセンスをお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 6. 人形の蓮田 (BOOTH: render-shop)
- Werk: https://render-shop.booth.pm/items/7187192 (可動フィギュア『蓮田３号』3Dデータ). Ook 蓮田1号, 2号 en 4号 (nieuwste, gezien door de keurder in de winkellijst).
- Waarom: maakt een reeks eigen beweegbare figuren (1 tot en met 4) en verkoopt ze als STL om zelf te printen (GEZIEN, itembeschrijving en winkel).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://render-shop.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで可動フィギュア「蓮田３号」のSTLデータを拝見しました。1号から4号まで続けてシリーズにされているのがすごいと思いました。
> ひとつ質問させてください。各号の関節は毎回手作業で作られていますか？それとも何かツールや共通パーツを使われていますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> ご興味があれば、お気軽にご返信ください。有料版（Pro）のライセンスを無料でお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 7. セイジ開発部屋 (BOOTH: seiji53)
- Werk: https://seiji53.booth.pm/items/9222353 (エス可動ドール, alle onderdelen als STL plus data met steunen).
- Waarom: verkoopt een beweegbare pop als STL voor hars, met en zonder steunen, een Japanse handleiding en drie extra handen (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://seiji53.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「エス可動ドール」のSTLデータを拝見しました。サポート付きデータと日本語マニュアル、追加のハンド3種類まで入っていて、とても丁寧だと思いました。
> ひとつ質問させてください。関節部分は、CADで一から設計されていますか？それとも何かツールを使われていますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> もしご興味がありましたら、このメッセージにご返信いただければ、有料版（Pro）の無料ライセンスをお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 8. Bekko Stone Toys (BOOTH: bekkostonetoys)
- Werk: https://bekkostonetoys.booth.pm/items/4659860 (Lightning Economist Ver 1.0, STL-set).
- Waarom: verkoopt een actiefiguur van ongeveer 7 inch als STL-set voor thuisprinters, met delen die je spiegelt of dubbel print (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://bekkostonetoys.booth.pm/
- Bericht (Japans):
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「Lightning Economist (Ver 1.0)」のSTLデータを拝見しました。約7インチのアクションモデルを、左右反転や2個ずつの出力で組み立てる構成がシンプルでいいと思いました。
> ひとつ質問させてください。肩や太ももの関節は手作業でモデリングされていますか？それとも何かツールを使われていますか？
> 私は、リグ付きのキャラクターモデルに3Dプリント用の関節を入れられる、無料のBlenderアドオンを作っています。
> 試してみたいと思われましたら、ご返信ください。有料版（Pro）の無料ライセンスをお送りします。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 9. panzer craft (BOOTH: panzerbanana)
- Werk: https://panzerbanana.booth.pm/items/2135057 (Anime mecha girl).
- Waarom: eigen ontwerp, een beweegbare anime-mechafiguur als STL; de winkel schrijft in het Engels (GEZIEN, itembeschrijving).
- Kanaal: BOOTH-winkelbericht, knop メッセージ op https://panzerbanana.booth.pm/
- Bericht (Engels):
> Hi! I came across your Anime mecha girl on BOOTH, an original posable action figure you publish as STL files.
> I'm curious: do you sculpt the joints by hand, or do you use a tool for them?
> I make a free Blender add-on that cuts joints into rigged characters for printing.
> If you'd like to try it, just reply and I'll send you a free license for the Pro version.
> Thijs, Dortus

### 10. Lucky 13 Toys (eigen site)
- Werk: https://www.printables.com/model/593185-dummy-13-printable-jointed-figure-beta-files (Dummy 13) en https://www.lucky13toys.com/ (13-reeks: Lucky 13, Mini 13, Dummy 13, Carbon 13).
- Waarom: maakt de printbare gelede figuren van de 13-reeks; Carbon 13 heeft een "new hybrid joint system to simplify the assembly process" (GEZIEN, https://www.lucky13toys.com/13-series). Dat veel makers erop verder bouwen: hun site noemt "hundreds of community remixes" (GEZIEN, zelfde pagina).
- Kanaal: mail op eigen site, adres voor algemene vragen: staat bij Thijs (contactpagina https://www.lucky13toys.com/contact).
- Onderwerp: `A question about the joints on the 13 figures`
- Bericht (Engels):
> Hi,
>
> I was reading about Carbon 13 on your site, and its new hybrid joint system that makes assembly simpler.
>
> I'm curious: when you design a new joint like that, do you model it fully by hand, or do you use a tool for parts of it?
>
> I make a free Blender add-on that cuts joints into rigged characters for printing.
>
> If you'd like to try it, just reply and I'll send you a free license for the Pro version.
>
> Thijs
> Dortus

## Open punten
- Doel was hooguit 20; het zijn er 10, omdat de meeste figuurmakers op MakerWorld en Printables alleen Instagram, YouTube of Patreon noemen en geen zakelijk contact. Meer vinden kan via Etsy ("Contact shop owner") en Cults3D, maar die geven 403 aan curl; met Chrome (alleen de hoofdchat) wel te doen.
- Geen Meshy/Tripo- of VTuber-figuurmaker met openbaar zakelijk contact gevonden.

## Meten
Antwoorden binnen 7 dagen, aantal "ja", verstuurde codes, en daarna printfoto's. Na een ja krijgt de link `utm_source=outreach-booth` of `utm_source=outreach-mail` en `utm_content=<handle>`.
