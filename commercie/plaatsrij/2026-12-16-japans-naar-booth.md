STATUS: GEPLAATST 16 dec (Lotte ja 8/8/8, kan-punt 2 meegenomen): 5 Japanse pagina's live, curl GEZIEN; YouTube-beschrijving 1BLOss691Z8 nog te doen (aparte keuring). Was: STATUS: NIET GEKEURD (keuring loopt: commercie/plaatsrij/keuring-2026-12-16-japans-naar-booth.md)

# Japans verkeer naar BOOTH in plaats van zip en Extensions (wo 16 dec 2026, 19:56 NL)

Uit `commercie/vindbaar/2026-12-16-booth-zoeken.md` stap 3. BOOTH 人気順 telt verkoop, recente bestellingen en スキ (DERDEN, BOOTH-hulp). Dat een download van een gratis item (¥0) als bestelling meetelt is een GOK. Doel: Japanse bezoekers van dortus.com komen op onze vier BOOTH-items (gratis 9296940, kit 9318023, Pro 9296907, Bind 9410457) en niet op een zip of een andere winkel.

Voor de hoofdchat: de diff is voor `C:\Users\thijs\Projects\dortus-site` (basis 6ab0cdc). Toepassen met `git apply <deze diff>`, daarna curl op de vijf pagina's. Niets is live gezet. Alle vier BOOTH-links en de zip gaven met curl 200 (GEZIEN 16 dec 19:50 NL).

## Japanse pagina's die ik vond (`<html lang="ja">`)

ja/index.html (alleen doorsturen naar /ja/avatar/), ja/avatar/, ja/avatar/free-kit/, ja/avatar/gids/vroid-figure-3d-print/, ja/avatar/gids/vroid-figure-after-pixivfactory/, ja/click-joints/vroid/, ja/click-joints/merch/, ja/click-cuts/, ja/click-cuts/gids/cosplay-prop-3d-print/. Andere pagina's met `lang="ja"` hebben dat alleen in een hreflang-link.

Niet aangeraakt: ja/click-cuts en de cosplay-gids (Click Cuts staat in de vriezer), ja/click-joints/merch (koopknop is Studio met commerciële licentie, die zit alleen op Gumroad; gratis link gaat al naar BOOTH 9296940). Gumroad-knoppen blijven staan als tweede knop naast BOOTH. Click Bind 9410457 heeft nog geen Japanse pagina op dortus.com, dus er is geen link om te verleggen.

## Links: oud en nieuw

| Pagina, plek | Oud | Nieuw |
|---|---|---|
| ja/avatar/free-kit, hoofdknop | github.com/.../AvatarSample_D_free_poseable_figure_30cm.zip ("キットをダウンロード") | dortus.booth.pm/items/9318023?utm_source=dortus-ja-free-kit-hero ("BOOTHで無料キットを受け取る（¥0）") |
| ja/avatar/free-kit, regel onder de knop | BOOTH 9318023 utm_source=dortus-free-kit-ja als bijzin | zip blijft als tweede optie: "BOOTHのアカウントがない方は、ZIPを直接ダウンロード（18 MB）できます"; Printables blijft |
| ja/avatar/free-kit, onderaan gratis | 9296940?utm_source=dortus-ja-free-kit | 9296940?utm_source=dortus-ja-free-kit-gratis |
| ja/avatar/free-kit, onderaan Pro | 9296907?utm_source=dortus-ja-free-kit&... | 9296907?utm_source=dortus-ja-free-kit-pro&... |
| ja/avatar, menu | 9296907?utm_source=dortus-ja&...campaign=menu | utm_source=dortus-ja-avatar-menu |
| ja/avatar, hero | 9296907?utm_source=dortus-ja&...campaign=hero | utm_source=dortus-ja-avatar-hero, plus スキ-zin onder de knoppen |
| ja/avatar, onder | 9296907?utm_source=dortus-ja&...campaign=onder | utm_source=dortus-ja-avatar-onder |
| ja/avatar, gratis (知っておいてほしいこと) | 9296940?utm_source=dortus-ja&...campaign=free | utm_source=dortus-ja-avatar-gratis |
| gids vroid-figure-3d-print, Pro | 9296907?utm_source=dortus-gids-ja-vroid | utm_source=dortus-gids-ja-vroid-pro |
| gids vroid-figure-3d-print, "無料版を試す" | extensions.blender.org/...?utm_source=dortus-gids-ja-vroid-gratis | dortus.booth.pm/items/9296940?utm_source=dortus-gids-ja-vroid-gratis ("無料版を試す（BOOTH、¥0）"), plus スキ-zin; Extensions als tweede optie met utm_source=dortus-gids-ja-vroid-extensions |
| gids after-pixivfactory, kit boven | 9318023?utm_source=ja-vroid-gids | utm_source=ja-pixivgids-kit-boven, plus スキ-zin |
| gids after-pixivfactory, Pro in de stappen | 9296907?utm_source=ja-vroid-gids (pro-stap) | utm_source=ja-pixivgids-pro-stap |
| gids after-pixivfactory, Pro onder | 9296907?utm_source=ja-vroid-gids (pro) | utm_source=ja-pixivgids-pro-onder |
| gids after-pixivfactory, kit onder | 9318023?utm_source=ja-vroid-gids (gratis-kit-onder) | utm_source=ja-pixivgids-kit-onder |
| gids after-pixivfactory, "無料版を試す" | extensions.blender.org/...?utm_source=ja-vroid-gids | dortus.booth.pm/items/9296940?utm_source=ja-pixivgids-gratis; daaronder Extensions (ja-pixivgids-extensions) en de kit-zip als tweede optie |
| ja/click-joints/vroid, header | booth.pm/ja/items/9296940?utm_source=ja-vroid-gids (header) | utm_source=ja-vroidstart-header |
| ja/click-joints/vroid, gratis | 9296940?utm_source=ja-vroid-gids | utm_source=ja-vroidstart-gratis, plus スキ-zin |
| ja/click-joints/vroid, Pro | 9296907?utm_source=ja-vroid-gids | utm_source=ja-vroidstart-pro |
| ja/click-joints/vroid, Extensions | extensions...?utm_source=ja-vroid-gids | utm_source=ja-vroidstart-extensions, zin begint nu met "BOOTHのアカウントがない方は" |

Waarom nieuwe utm_source: `ja-vroid-gids` stond op twee verschillende pagina's (pixivFACTORY-gids en VRoid-start) en `dortus-ja` op vier plekken. Nu heeft elke plek een eigen naam. Gumroad-links houden hun oude utm (utm-door.js zet daar toch de bron van de bezoeker in).

## Video's en Shorts (niet in de diff, voor de hoofdchat)

| Waar | Nu | Voorstel |
|---|---|---|
| YouTube JA droomvideo 1BLOss691Z8, beschrijving "無料版はこちら" | extensions.blender.org/...?utm_source=yt-droom-ja-gratis | https://dortus.booth.pm/items/9296940?utm_source=yt-droom-ja-gratis |
| zelfde video, "詳しくはこちら" | dortus.com/click-joints/?utm_source=yt-droom-ja-dortus (Engelse pagina) | https://dortus.com/ja/avatar/?utm_source=yt-droom-ja-dortus |
| zelfde video, nieuwe regel onder de BOOTH-link | (geen) | 気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。 |
| YouTube Short 3MZVuNhh-FA | dortus.com/ja/avatar/?utm_source=yt-droom1-ja | laten staan (komt op de Japanse pagina, die na deze diff naar BOOTH wijst) |
| YouTube Short droomclip, TikTok-bio | dortus.booth.pm/items/9296907 (youtube-clip-figuur-ja, tiktok-clip-figuur-ja) | goed, laten staan |

## De Japanse zin

> 気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。

(NL: Vind je het leuk, dan zouden we het fijn vinden als je op BOOTH op het hartje (スキ) drukt.) Er wordt niets voor teruggegeven. Staat onder de belangrijkste BOOTH-knop op vijf pagina's, één keer per pagina: free-kit, avatar, gids vroid-figure-3d-print, gids after-pixivfactory en VRoid-start.

## De diff

`git apply --check` op dortus-site 6ab0cdc: geslaagd (GEZIEN 16 dec 19:55 NL). HTML-tags in alle vijf pagina's sluiten (Python HTMLParser).

```diff
diff --git a/ja/avatar/free-kit/index.html b/ja/avatar/free-kit/index.html
index 771079e..0b477f3 100644
--- a/ja/avatar/free-kit/index.html
+++ b/ja/avatar/free-kit/index.html
@@ -50,9 +50,10 @@
         <h1>【無料・CC0】VRoidサンプルアバター 可動フィギュア</h1>
         <p class="lede">VRoidのサンプルアバター「AvatarSample_D」を、3Dプリントできる可動フィギュアにした無料データです。高さ30 cm、10パーツ、関節9か所。</p>
         <div class="btns">
-          <a class="btn btn-light" href="https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/printkit-d-30cm/AvatarSample_D_free_poseable_figure_30cm.zip" data-umami-event="download-gratis-kit" data-umami-event-pagina="ja-free-kit">キットをダウンロード（ZIP、18 MB） <span class="arrow" aria-hidden="true">&rarr;</span></a>
+          <a class="btn btn-light" href="https://dortus.booth.pm/items/9318023?utm_source=dortus-ja-free-kit-hero" data-umami-event="gratis-kit-booth" data-umami-event-pagina="ja-free-kit" data-umami-event-plek="hero">BOOTHで無料キットを受け取る（¥0） <span class="arrow" aria-hidden="true">&rarr;</span></a>
         </div>
-        <p class="honest" style="margin-top:.9rem"><a href="https://dortus.booth.pm/items/9318023?utm_source=dortus-free-kit-ja">BOOTH</a>・<a href="https://www.printables.com/model/1944474?utm_source=dortus-free-kit-ja">Printables</a>でも無料で配布しています。</p>
+        <p class="small" style="margin-top:.6rem">気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。</p>
+        <p class="honest" style="margin-top:.9rem">BOOTHのアカウントがない方は、<a href="https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/printkit-d-30cm/AvatarSample_D_free_poseable_figure_30cm.zip" data-umami-event="download-gratis-kit" data-umami-event-pagina="ja-free-kit">ZIPを直接ダウンロード（18 MB）</a>できます。<a href="https://www.printables.com/model/1944474?utm_source=dortus-free-kit-ja">Printables</a>でも無料で配布しています。</p>
         <figure class="kit-figure" style="margin-top:1.6rem">
           <img src="/avatar/free-kit/kit-d.jpg" width="1920" height="1080" style="display:block; width:100%; height:auto; border-radius:12px" alt="無料キット：ポーズを付けたフィギュアと、10パーツを分解した状態。Blenderでレンダリング。" />
         </figure>
@@ -83,8 +84,8 @@
         <p class="honest">ご自分のVRoidアバターでも作りたい方へ：<a href="/ja/avatar/" data-umami-event="naar-avatar" data-umami-event-pagina="ja-free-kit" data-umami-event-plek="tekst">dortus.com/ja/avatar/</a></p>
         <h2>ご自分のキャラクターでも作るには</h2>
         <ul class="joints">
-          <li><strong>無料版（¥0）：</strong>ボールジョイントとピンジョイントを1か所ずつ配置し、曲がる角度を表示します。<a href="https://dortus.booth.pm/items/9296940?utm_source=dortus-ja-free-kit" data-umami-event="naar-gratis" data-umami-event-pagina="ja-free-kit">BOOTHで無料ダウンロード</a></li>
-          <li><strong>Pro（¥3,000・個人利用）：</strong>このキットで使ったストッパー付きヒンジと Figure from rig。ご自分で楽しむフィギュアやプリントに。<a href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-free-kit">BOOTHで Pro を見る</a></li>
+          <li><strong>無料版（¥0）：</strong>ボールジョイントとピンジョイントを1か所ずつ配置し、曲がる角度を表示します。<a href="https://dortus.booth.pm/items/9296940?utm_source=dortus-ja-free-kit-gratis" data-umami-event="naar-gratis" data-umami-event-pagina="ja-free-kit">BOOTHで無料ダウンロード</a></li>
+          <li><strong>Pro（¥3,000・個人利用）：</strong>このキットで使ったストッパー付きヒンジと Figure from rig。ご自分で楽しむフィギュアやプリントに。<a href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja-free-kit-pro&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-free-kit">BOOTHで Pro を見る</a></li>
           <li><strong>Studio（$49・約¥7,800・商用利用、Gumroadで購入）：</strong>Pro と同じzipに商用ライセンスが付きます。作ったフィギュア・プリント・STLを販売できます（依頼制作・コミッションも可）。<a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&amp;utm_source=dortus-ja-free-kit&amp;utm_medium=free-kit&amp;utm_campaign=gratis-kit-d&amp;utm_content=studio" data-umami-event="koop-gumroad-studio" data-umami-event-pagina="ja-free-kit">Studio（Gumroad）</a></li>
         </ul>
       </div>
diff --git a/ja/avatar/gids/vroid-figure-3d-print/index.html b/ja/avatar/gids/vroid-figure-3d-print/index.html
index 6cadff8..9dee077 100644
--- a/ja/avatar/gids/vroid-figure-3d-print/index.html
+++ b/ja/avatar/gids/vroid-figure-3d-print/index.html
@@ -152,10 +152,12 @@
         </div>
         <div class="cta-row" style="display: flex; flex-wrap: wrap; gap: 0.8rem; margin-top: 1.2rem">
           <a class="btn btn-primary" href="/ja/avatar/?utm_source=dortus-gids-ja-vroid&amp;utm_medium=gids&amp;utm_campaign=demo#pro-demo" data-umami-event="gids-demo" data-umami-event-pagina="ja-gids-vroid-figure">無料の Pro デモを申し込む <span class="arrow" aria-hidden="true">&rarr;</span></a>
-          <a class="btn btn-line" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-gids-ja-vroid&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-gids-vroid-figure">BOOTHで Click Joints Pro（¥3,000）</a>
+          <a class="btn btn-line" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-gids-ja-vroid-pro&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-gids-vroid-figure">BOOTHで Click Joints Pro（¥3,000）</a>
           <a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-gids-ja-vroid&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="ja-gids-vroid-figure">Gumroadで購入（$19）</a>
-          <a class="btn btn-line" href="https://extensions.blender.org/add-ons/click-joints/?utm_source=dortus-gids-ja-vroid-gratis&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-extensions" data-umami-event-pagina="ja-gids-vroid-figure">無料版を試す</a>
+          <a class="btn btn-line" href="https://dortus.booth.pm/items/9296940?utm_source=dortus-gids-ja-vroid-gratis&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-booth-gratis" data-umami-event-pagina="ja-gids-vroid-figure">無料版を試す（BOOTH、¥0）</a>
         </div>
+        <p class="small" style="margin-top:.6rem">気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。</p>
+        <p class="small" style="margin-top:.3rem">BOOTHのアカウントがない方は、<a href="https://extensions.blender.org/add-ons/click-joints/?utm_source=dortus-gids-ja-vroid-extensions&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-extensions" data-umami-event-pagina="ja-gids-vroid-figure">Blender Extensions</a>からも無料版を入手できます。</p>
       </div>
     </section>
 
diff --git a/ja/avatar/gids/vroid-figure-after-pixivfactory/index.html b/ja/avatar/gids/vroid-figure-after-pixivfactory/index.html
index 27e6791..bbf4ac3 100644
--- a/ja/avatar/gids/vroid-figure-after-pixivfactory/index.html
+++ b/ja/avatar/gids/vroid-figure-after-pixivfactory/index.html
@@ -136,7 +136,8 @@
 
           <div class="kit-box">
             <p><strong>まずは無料で：</strong>VRoidのサンプルアバターを、3Dプリントできる可動フィギュアにしたデータです（CC0、高さ30 cm、10パーツ・関節9か所、STL）。お手持ちのプリンターで、どんな仕上がりになるか試せます。</p>
-            <p style="margin:0"><a class="btn btn-primary" href="https://dortus.booth.pm/items/9318023?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=gratis-kit" data-umami-event="gratis-kit-booth" data-umami-event-pagina="ja-gids-pixivfactory">BOOTHで無料キットを受け取る（¥0） <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
+            <p style="margin:0"><a class="btn btn-primary" href="https://dortus.booth.pm/items/9318023?utm_source=ja-pixivgids-kit-boven&amp;utm_medium=gids&amp;utm_campaign=gratis-kit" data-umami-event="gratis-kit-booth" data-umami-event-pagina="ja-gids-pixivfactory">BOOTHで無料キットを受け取る（¥0） <span class="arrow" aria-hidden="true">&rarr;</span></a></p>
+            <p class="small" style="margin:.6rem 0 0">気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。</p>
           </div>
         </div>
       </div>
@@ -165,7 +166,7 @@
             <li><strong>Blenderで開く（無料）。</strong>Blender 4.2以降を使います。拡張子を .vrm から .glb に変えて、File、Import、glTF 2.0 で開きます。Bone Dir は「Temperance」にします。</li>
             <li><strong>高さ約30 cmにする。</strong>アーマチュアを選んで S キーで拡大・縮小し、メッシュの高さを約0.3 mにします（N キーの Item タブ、Dimensions Z で確認）。</li>
             <li><strong>メッシュを閉じる。</strong>Click Joints タブ（N キー）で Check mesh を押し、not watertight と出たら Make watertight を押します。</li>
-            <li><strong>関節を入れる。</strong><a href="https://dortus.booth.pm/items/9296907?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=pro-stap" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-gids-pixivfactory">Click Joints Pro</a> の Figure from rig を押すと、VRoidのリグを読み取って関節を入れます。各関節の可動域と、入らなかった関節の理由が一覧に出ます。</li>
+            <li><strong>関節を入れる。</strong><a href="https://dortus.booth.pm/items/9296907?utm_source=ja-pixivgids-pro-stap&amp;utm_medium=gids&amp;utm_campaign=pro-stap" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-gids-pixivfactory">Click Joints Pro</a> の Figure from rig を押すと、VRoidのリグを読み取って関節を入れます。各関節の可動域と、入らなかった関節の理由が一覧に出ます。</li>
             <li><strong>書き出す。</strong>Export で、パーツごとに STL または 3MF（mm単位）を書き出します。</li>
             <li><strong>プリントする。</strong>最初に Fit test strip をプリントして、ちょうどよいすき間を選んでください。プリンターごとに合うすき間は違います。</li>
           </ol>
@@ -207,11 +208,12 @@
           <details><summary>BOOTHで買ったアバターもプリントしていいですか？</summary><p>利用規約を確認してください。自分で作ったアバターなら、自分用にプリントできます。購入したアバターやテクスチャは、3Dプリントやグッズ化についての記載があるか確認してください。</p></details>
         </div>
         <div class="cta-row" style="display: flex; flex-wrap: wrap; gap: 0.8rem; margin-top: 1.2rem">
-          <a class="btn btn-primary" href="https://dortus.booth.pm/items/9296907?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-gids-pixivfactory">BOOTHで Click Joints Pro（¥3,000） <span class="arrow" aria-hidden="true">&rarr;</span></a>
+          <a class="btn btn-primary" href="https://dortus.booth.pm/items/9296907?utm_source=ja-pixivgids-pro-onder&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-gids-pixivfactory">BOOTHで Click Joints Pro（¥3,000） <span class="arrow" aria-hidden="true">&rarr;</span></a>
           <a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="ja-gids-pixivfactory">Gumroadで購入（$19）</a>
-          <a class="btn btn-line" href="https://dortus.booth.pm/items/9318023?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=gratis-kit-onder" data-umami-event="gratis-kit-booth" data-umami-event-pagina="ja-gids-pixivfactory">無料キット（¥0）</a>
-          <a class="btn btn-line" href="https://extensions.blender.org/add-ons/click-joints/?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-extensions" data-umami-event-pagina="ja-gids-pixivfactory">無料版を試す</a>
+          <a class="btn btn-line" href="https://dortus.booth.pm/items/9318023?utm_source=ja-pixivgids-kit-onder&amp;utm_medium=gids&amp;utm_campaign=gratis-kit-onder" data-umami-event="gratis-kit-booth" data-umami-event-pagina="ja-gids-pixivfactory">無料キット（¥0）</a>
+          <a class="btn btn-line" href="https://dortus.booth.pm/items/9296940?utm_source=ja-pixivgids-gratis&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-booth-gratis" data-umami-event-pagina="ja-gids-pixivfactory">無料版を試す（BOOTH、¥0）</a>
         </div>
+        <p class="small" style="margin-top:.6rem">BOOTHのアカウントがない方は、<a href="https://extensions.blender.org/add-ons/click-joints/?utm_source=ja-pixivgids-extensions&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-extensions" data-umami-event-pagina="ja-gids-pixivfactory">Blender Extensions</a>から無料版を、<a href="https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/printkit-d-30cm/AvatarSample_D_free_poseable_figure_30cm.zip" data-umami-event="download-gratis-kit" data-umami-event-pagina="ja-gids-pixivfactory">無料キットはZIP（18 MB）</a>で直接ダウンロードできます。</p>
       </div>
     </section>
 
diff --git a/ja/avatar/index.html b/ja/avatar/index.html
index 32c3aee..3fd7c4f 100644
--- a/ja/avatar/index.html
+++ b/ja/avatar/index.html
@@ -91,7 +91,7 @@
         <a href="#how">手順</a>
         <a class="nav-hide-sm" href="#tested">テスト結果</a>
         <a class="nav-hide-sm lang-link" href="/avatar/" hreflang="en" lang="en">English</a>
-        <a class="btn btn-primary" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=menu" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="menu">BOOTHで見る <span class="arrow" aria-hidden="true">&rarr;</span></a>
+        <a class="btn btn-primary" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja-avatar-menu&amp;utm_medium=avatar&amp;utm_campaign=menu" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="menu">BOOTHで見る <span class="arrow" aria-hidden="true">&rarr;</span></a>
       </nav>
     </div>
   </header>
@@ -106,10 +106,11 @@
             VRoid Studioで作ったアバター（VRChatで使っているものも）は、すでにリグを持っています。Click Joints Pro はそのリグを読み取り、ひじとひざはストッパー付きのヒンジ、肩と首はボールジョイント、股関節は脚を前に振るヒンジ（ボールジョイントが入るモデルもあります）にして、3Dプリントできる可動フィギュアにします。
           </p>
           <div class="btns enter enter-2">
-            <a class="btn btn-light" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=hero" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="hero">BOOTHで購入（¥3,000） <span class="arrow" aria-hidden="true">&rarr;</span></a>
+            <a class="btn btn-light" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja-avatar-hero&amp;utm_medium=avatar&amp;utm_campaign=hero" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="hero">BOOTHで購入（¥3,000） <span class="arrow" aria-hidden="true">&rarr;</span></a>
             <a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=hero" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="hero">Gumroadで購入 <span class="arrow" aria-hidden="true">&rarr;</span></a>
             <a class="btn btn-line mail-link" data-umami-event="mail-link" data-umami-event-plek="ja-avatar-hero" href="mailto:?subject=Click%20Joints%20Pro&amp;body=https%3A%2F%2Fdortus.com%2Fja%2Favatar%2F">スマホの方：リンクを自分にメール</a>
           </div>
+          <p class="small enter enter-3" style="margin-top:.6rem">気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。</p>
           <p class="lede enter enter-3 price-line">BOOTH：¥3,000。Gumroad：<strong>$19</strong>（税抜、必要な地域では購入時に税が加算されます）。どちらも買い切りで、同じアドオンです。</p>
           <p class="lede enter enter-3 free-kit-line"><a href="/ja/avatar/free-kit/" data-umami-event="gratis-kit-link" data-umami-event-pagina="ja-avatar">VRoidサンプルアバターの無料プリントキット</a>もあります（CC0、10パーツ・9関節）。</p>
         </div>
@@ -171,7 +172,7 @@
           <li>腕と脚が分かれたフィギュアで最もよく機能します。テストは高さ約30 cmで行っています（それより小さいサイズは未テストです）。</li>
           <li>Blender 4.2以降。4.2 LTS、5.2 LTS、5.3でテスト済み。おすすめは Blender 4.5以降です。</li>
           <li>リグがないモデルでも、3Dカーソルを置いて部位をクリックすれば、その場所に関節を切り出せます。</li>
-          <li>まず試したい方は、無料版 Click Joints をどうぞ（<a href="https://dortus.booth.pm/items/9296940?utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=free">BOOTH</a>）。ストッパー付きヒンジ、Figure from rig、Fit test strip は Pro だけの機能です。</li>
+          <li>まず試したい方は、無料版 Click Joints をどうぞ（<a href="https://dortus.booth.pm/items/9296940?utm_source=dortus-ja-avatar-gratis&amp;utm_medium=avatar&amp;utm_campaign=free">BOOTH</a>）。ストッパー付きヒンジ、Figure from rig、Fit test strip は Pro だけの機能です。</li>
         </ul>
       </div>
     </section>
@@ -205,7 +206,7 @@
         <p class="honest">アバター制作者の方へ：ご自分のアバターの購入者に、プリントできる可動フィギュアを特典として用意できます。</p>
         <p class="fit-note">最初に Fit test strip をプリントしてください。プリンターごとに合う隙間は違います。</p>
         <div class="btns" style="margin-top: 1.4rem">
-          <a class="btn btn-primary" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=onder" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="onder">BOOTHで購入（¥3,000） <span class="arrow" aria-hidden="true">&rarr;</span></a>
+          <a class="btn btn-primary" href="https://dortus.booth.pm/items/9296907?utm_source=dortus-ja-avatar-onder&amp;utm_medium=avatar&amp;utm_campaign=onder" data-umami-event="koop-booth-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="onder">BOOTHで購入（¥3,000） <span class="arrow" aria-hidden="true">&rarr;</span></a>
           <a class="btn btn-line" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=onder" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="ja-avatar" data-umami-event-plek="onder">Gumroadで購入 <span class="arrow" aria-hidden="true">&rarr;</span></a>
           <a class="btn btn-line" href="/click-joints/fit-test-strip.stl" download>Fit test strip（STL、3 MB） <span class="arrow" aria-hidden="true">&darr;</span></a>
         </div>
diff --git a/ja/click-joints/vroid/index.html b/ja/click-joints/vroid/index.html
index 536c3da..071a134 100644
--- a/ja/click-joints/vroid/index.html
+++ b/ja/click-joints/vroid/index.html
@@ -89,7 +89,7 @@
       <nav class="nav" aria-label="メニュー">
         <a href="/ja/avatar/">Click Joints</a>
         <a class="nav-hide-sm lang-link" href="/click-joints/vroid/" hreflang="en" lang="en">English</a>
-        <a class="btn btn-primary" href="https://booth.pm/ja/items/9296940?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=gratis&amp;utm_content=header" data-umami-event="naar-booth-gratis" data-umami-event-pagina="ja-vroid-gids">無料版をダウンロード <span class="arrow" aria-hidden="true">&rarr;</span></a>
+        <a class="btn btn-primary" href="https://booth.pm/ja/items/9296940?utm_source=ja-vroidstart-header&amp;utm_medium=gids&amp;utm_campaign=gratis&amp;utm_content=header" data-umami-event="naar-booth-gratis" data-umami-event-pagina="ja-vroid-gids">無料版をダウンロード <span class="arrow" aria-hidden="true">&rarr;</span></a>
       </nav>
     </div>
   </header>
@@ -169,10 +169,11 @@
           <p>無料版は関節を1つずつ入れるので、今日から自分のキャラクターで試せます。Pro（BOOTH ¥3,000、買い切り）は、VRoidのキャラクター全体をスケルトンからワンクリックで仕上げます。自分のキャラクターで使えるか不安なら、<a href="/ja/avatar/#pro-demo" data-umami-event="gids-demo" data-umami-event-pagina="ja-vroid-gids">無料のProデモ</a>をどうぞ。Pro を実行した画像と、どの関節がうまくいったかの正直なメモをお送りします（返信は英語）。</p>
         </div>
         <div class="cta-row" style="display: flex; flex-wrap: wrap; gap: 0.8rem; margin-top: 1.2rem">
-          <a class="btn btn-primary" href="https://booth.pm/ja/items/9296940?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-booth-gratis" data-umami-event-pagina="ja-vroid-gids">無料の Click Joints（BOOTH） <span class="arrow" aria-hidden="true">&rarr;</span></a>
-          <a class="btn btn-line" href="https://booth.pm/ja/items/9296907?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="naar-booth-pro" data-umami-event-pagina="ja-vroid-gids">Click Joints Pro（BOOTH ¥3,000）</a>
+          <a class="btn btn-primary" href="https://booth.pm/ja/items/9296940?utm_source=ja-vroidstart-gratis&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-booth-gratis" data-umami-event-pagina="ja-vroid-gids">無料の Click Joints（BOOTH） <span class="arrow" aria-hidden="true">&rarr;</span></a>
+          <a class="btn btn-line" href="https://booth.pm/ja/items/9296907?utm_source=ja-vroidstart-pro&amp;utm_medium=gids&amp;utm_campaign=pro" data-umami-event="naar-booth-pro" data-umami-event-pagina="ja-vroid-gids">Click Joints Pro（BOOTH ¥3,000）</a>
         </div>
-        <p style="margin-top: 0.8rem; font-size: 0.9rem">Blender Extensions からも無料版を入手できます：<a href="https://extensions.blender.org/add-ons/click-joints/?utm_source=ja-vroid-gids&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-extensions" data-umami-event-pagina="ja-vroid-gids">extensions.blender.org</a>。先にプリンターを試したいなら、<a href="/ja/avatar/free-kit/" data-umami-event="gratis-kit-link" data-umami-event-pagina="ja-vroid-gids">VRoidサンプルフィギュアの無料プリントキット</a>。もう .vrm がある方、置物としてプリントしたい方は <a href="/ja/avatar/gids/vroid-figure-3d-print/">VRoidアバターをフィギュアにして3Dプリントする方法</a> へ。</p>
+        <p class="small" style="margin-top:.6rem">気に入ったら、BOOTHで♡（スキ）を押してもらえるとうれしいです。</p>
+        <p style="margin-top: 0.8rem; font-size: 0.9rem">BOOTHのアカウントがない方は、Blender Extensions からも無料版を入手できます：<a href="https://extensions.blender.org/add-ons/click-joints/?utm_source=ja-vroidstart-extensions&amp;utm_medium=gids&amp;utm_campaign=gratis" data-umami-event="naar-extensions" data-umami-event-pagina="ja-vroid-gids">extensions.blender.org</a>。先にプリンターを試したいなら、<a href="/ja/avatar/free-kit/" data-umami-event="gratis-kit-link" data-umami-event-pagina="ja-vroid-gids">VRoidサンプルフィギュアの無料プリントキット</a>。もう .vrm がある方、置物としてプリントしたい方は <a href="/ja/avatar/gids/vroid-figure-3d-print/">VRoidアバターをフィギュアにして3Dプリントする方法</a> へ。</p>
 
         <div class="prose faq" style="margin-top: 2.2rem">
           <h2 id="faq">よくある質問</h2>
```
