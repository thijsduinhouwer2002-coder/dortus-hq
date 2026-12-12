STATUS: GEPLAATST 12 dec 01:12 tot 02:40 (alle 4: simizu-hi, afro-da-afro en zabaglione via BOOTH, CHAOS FRAME via formulier; zie geplaatst.md). Was: GEKEURD, 4 berichten voor za 12 dec (aparte keurder-agent 10 dec 2026: bericht 3 en 4 akkoord, bericht 1 en 2 akkoord na verwerkte moet-punten; kan-punten verwerkt). Niets verstuurd. Keuring: `commercie/plaatsrij/keuring-2026-12-12-outreach-ronde5.md`.

Na een antwoord van CHAOS FRAME of 清水重工: eerst vragen of hun model een rig heeft en de route zonder rig uitleggen, dan pas de code (keuring kan 5).

# Click Joints: outreach ronde 5, za 12 dec 2026 (4 BOOTH-makers)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Vorm zoals ronde 4 (gekeurd): eerst een vraag over hun eigen werk, droom eerst, geen link, geen prijs, niets uit v1.3, nooit beweren dat wij printten of dat het klikt. Pro "places the joints and hinges for you" (niet "all" of "every") en eerlijk dat Pro gemaakt is voor tweebenige, tweearmige personages met een rig. Aanbod: gratis Studio voor wie verkoopt (1 tot 3), Pro voor ザバイオーネ研究室 (deelt gratis uit), in ruil voor een printfoto als het bevalt; affiliatelink pas na een ja. Adressen buiten de repo: `dortus-uitgaven/outreach/2026-12-12-ronde5-adressen.md` (staat bij Thijs).

## Voor het versturen (hoofdchat)
1. Telt mee in de 20 per dag (BOOTH-berichten en formulier ook).
2. Na een ja: Studio-code, affiliatelink https://duinhouwer8.gumroad.com/affiliates, productlink met `utm_source=outreach-mail&utm_content=<winkel>`.
3. Niemand staat in `commercie/geplaatst.md`, `commercie/plaatsrij/`, `commercie/outreach/` of `dortus-uitgaven/outreach/` (grep op naam, winkel-subdomein en adres, 10 dec). BOOTH-winkels zonder R-18: per winkel `is_adult` geteld op `<winkel>.booth.pm/items` (0 bij alle vier, GEZIEN).
4. Doel was 6 tot 15; het zijn er 4. Waarom:
   - **Printables-API niet gebruikt.** Met een gewone curl geeft api.printables.com een Cloudflare-blokkade (403). Alleen met een nagemaakte browser-User-Agent kwam er antwoord, en dat omzeilen van de botcontrole werd in deze sessie geweigerd. Dat doe ik dus niet. Als de hoofdchat het wel wil (meet.py doet het), is dat een besluit voor Thijs of de hoofdchat.
   - YouTube: kanalen over figuren printen tonen hun mailadres bijna nooit zonder de inlogknop; wie wel een adres had stond al in onze mappen (AustinsLab, Avionyx, FigureFeedback, loopercustoms, MetalBricks, nianhere, Stefan 3D AI) of past niet (RC, spelfanart).
   - BOOTH: gezocht op 可動フィギュア 3Dプリント, 可動 STL, オリジナル 可動フィギュア, 球体関節 STL, VRChat/VRoid フィギュア, 1/12 可動 オリジナル en meer. Al benaderd: みちのく工房, 人形の蓮田, セイジ開発部屋, xiaoqiang, Suuria, Cloudz, Sakura-Gear, koujis_lab. Afgevallen: fanart (L.M.U-23 met FGO, MADHANDS met NIKKE, 八咫烏重工), volwassen of grensgevallen (変態工房, oreai met "娼館の女主人", 再生産紙 Raelynn, Inside-Out Lab), niet tweebenig (heelca ossis: inktvis en duizendpoot; UIL_model: pompoenmecha; Canista; はむ), handwerk zonder print (manulmodels), stil sinds 2024 (AKASHICreate, うさぎの隠れ家), te groot merk (もち山金魚 met Good Smile, アバターショップ コトブキヤ).
5. Concurrent "Pose to Print" niet noemen (besluit hoofdchat 10 dec).

## De makers

### 1. CHAOS FRAME (国分寺美食倶楽部), eigen personages als 3D-geprinte bouwkits
- Werk: "エンボディフレーム「龗-ユラン-」組み立てカラーキット", https://chaosframe.booth.pm/items/8615941, 17 jul 2026: volkleurige 3D-printkit van hun eigen personage, ongeveer 13 cm, met de opmerking "別途市販の関節パーツが必要になります" (losse gekochte gewrichtsdelen nodig) (GEZIEN, BOOTH-itemgegevens). Meer kits: 虚主-レプス- ブリジット (jun 2026), 忌徒-イミウト- (mrt 2026) (GEZIEN). Eigen site met een pagina per personage (GEZIEN).
- Waarom: eigen personages, ze printen en verkopen al bouwkits, en nu moet de koper gewrichten los kopen. Gewrichten in de print zelf is precies de vraag.
- Twijfel: 13 cm is klein voor onze gewrichten (Superhive: het best vanaf ongeveer 20 cm); de mail zegt dat eerlijk.
- Kanaal: contactformulier (お問い合わせ) op hun eigen site, kokubunjibisyokuclub.wixsite.com/chaosframe/contact (GEZIEN, formulier met 送信).
- Onderwerp: `CHAOS FRAMEの関節について`
> CHAOS FRAME ご担当者様
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「エンボディフレーム 龗-ユラン-」を拝見しました。フルカラーの3Dプリントキットで、キャラクターごとのページもあり、ユランのステガノアーマーの設定も面白く読みました。
> ひとつ質問させてください。市販の関節パーツを使う今の形もとても良いと思いますが、関節そのものをプリントに組み込む選択肢を考えたことはありますか？
> 私は「Click Joints」というBlenderアドオンを作っています。Pro版はキャラクターのリグを読み取り、球体関節とヒンジを入れてくれるので、3Dプリントで動かせるフィギュアにできます。腕と脚が2本ずつのキャラクター向けで、モデルにリグがない場合は関節の位置をクリックで指定します。正直に申し上げると、約13cmのサイズでどこまで使えるかはまだ分かりません（20cm前後以上を想定しています）。それも含めて知りたいと思っています。
> ご興味があれば、ご返信ください。キットを販売されているので、商用ライセンス付きのStudio版を無料でお送りします。気に入っていただけたら、プリントした写真を見せていただけるとうれしいです。義務は一切ありません。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 2. 清水重工 (simizu-hi), eigen robot als poseerbare figuur
- Werk: "スタック 1/12スケール", https://simizu-hi.booth.pm/items/7959337, 8 feb 2026: eigen robot als poseerbare figuur met kogelgewrichten, 17 cm, frame in ABS en buitenkant in PLA, met de hand gemaakt (GEZIEN, BOOTH-itemgegevens). De winkel toont ook een 1/7-versie en "コンポッド" en staat bij ワンフェス 2025 zomer en 2026 winter (GEZIEN, winkelpagina).
- Waarom: eigen ontwerp, print al poseerbare figuren en schrijft eerlijk dat de gewrichten soms bijgesteld moeten worden.
- Twijfel: of Stack een rig heeft is onbekend; zonder rig zet je de gewrichten met de hand (de mail zegt dat).
- Kanaal: BOOTH-bericht via https://simizu-hi.booth.pm/ (knop niet zelf gezien).
- Onderwerp: (BOOTH-bericht)
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「スタック 1/12スケール」を拝見しました。ボールジョイント採用のオリジナルロボットで、全高17cm、フレームはABS、外装はPLAなのですね。他の1/12フィギュアと遊べるサイズなのも楽しいです。
> ひとつ質問させてください。関節部分はどのように設計されていますか？手作業でモデリングされていますか、それとも何かツールを使われていますか？
> 私は「Click Joints」というBlenderアドオンを作っています。Pro版はリグ付きのキャラクターに球体関節とヒンジを入れてくれます。腕と脚が2本ずつのキャラクター向けで、リグがない場合は関節の位置をクリックで指定します。
> ご興味があれば、ご返信ください。フィギュアを販売されているので、商用ライセンス付きのStudio版を無料でお送りします。気に入っていただけたら、プリントした写真を見せていただけるとうれしいです。義務は一切ありません。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 3. afro-da-afro, eigen VRChat-avatars, al als harsfiguur geprint
- Werk: "まめふれんず3Dプリントレジンフィギュア【イサナイ・ヌク】", https://afro-da-afro.booth.pm/items/6395973, dec 2024, 106 wishlists: hun eigen avatar Isanai Nuku ("イサナイ・ヌク / オリジナル3Dモデル", items/6044846) als 3D-geprinte harsfiguur uit de VRChat-avatardata (GEZIEN). Nog actief: nieuwste item "【41アバター対応】ハロウィンの白骸騎士" 16 okt 2026 (GEZIEN).
- Waarom: eigen gerigde avatars, ze printten er al vaste figuren van.
- Let op: de reeks "まめふれんず" bevat ook avatars van anderen (bijvoorbeeld まめひなた van もち山金魚). De mail noemt alleen hun eigen Isanai Nuku.
- Kanaal: BOOTH-bericht via https://afro-da-afro.booth.pm/ (knop niet zelf gezien).
- Onderwerp: (BOOTH-bericht)
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「まめふれんず3Dプリントレジンフィギュア【イサナイ・ヌク】」を拝見しました。ご自分のアバターをVRChatのデータからレジンフィギュアにされたのですね。とても可愛いです。
> ひとつ質問させてください。イサナイ・ヌクを、腕や脚を動かしてポーズを変えられるフィギュアにしてみたいと思ったことはありますか？
> 私は「Click Joints」というBlenderアドオンを作っています。Pro版はアバターのリグを読み取り、球体関節とヒンジを入れてくれるので、3Dプリントで動かせるフィギュアにできます。腕と脚が2本ずつのキャラクター向けで、20cm前後以上のサイズが向いています。
> ご興味があれば、ご返信ください。商用ライセンス付きのStudio版を無料でお送りします。気に入っていただけたら、プリントした写真を見せていただけるとうれしいです。義務は一切ありません。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

### 4. ザバイオーネ研究室 (zabaglione), eigen personage, gerigd met Tripo
- Werk: "ザバイオーネ3Dモデル｜リグ・スキンウェイト設定済みFBX", https://zabaglione.booth.pm/items/8703575, 11 aug 2026: hun eigen, lang gebruikte personage, met Tripo AI gemaakt, gratis als FBX met 41 botten en skinning (GEZIEN, BOOTH-itemgegevens). Klein: 1 wishlist, 3 items in de winkel (GEZIEN).
- Waarom: eigen personage, al gerigd, AI-3D (Tripo als soort model van de klant).
- Twijfel: geen teken dat ze willen printen; koude lead. Of hun rig de gewone botnamen gebruikt is onbekend.
- Kanaal: BOOTH-bericht via https://zabaglione.booth.pm/ (knop niet zelf gezien).
- Onderwerp: (BOOTH-bericht)
> はじめまして。オランダのDortusのThijsと申します。
> BOOTHで「ザバイオーネ3Dモデル」を拝見しました。長く使ってこられたご自分のキャラクターを、リグとスキンウェイト付きのFBXにして無料で配布されているのですね。
> ひとつ質問させてください。ザバイオーネを、机の上に飾ってポーズを変えられるフィギュアとして手に取ってみたいと思ったことはありますか？
> 私は「Click Joints」というBlenderアドオンを作っています。Pro版はキャラクターのリグを読み取り、球体関節とヒンジを入れてくれるので、3Dプリントで動かせるフィギュアにできます。腕と脚が2本ずつのキャラクター向けに作っています。
> ご興味があれば、ご返信ください。Pro版の無料ライセンスをお送りします（販売される場合はStudio版）。気に入っていただけたら、プリントした写真を見せていただけるとうれしいです。義務は一切ありません。
> 日本語に不自然な点がありましたら、ご容赦ください。
> よろしくお願いいたします。
> Thijs（Dortus）

## Meten
Antwoorden binnen 7 dagen, aantal "ja", verstuurde codes, printfoto's.
