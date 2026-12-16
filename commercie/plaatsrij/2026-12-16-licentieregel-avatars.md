STATUS: GEPLAATST 16 dec (Lotte ja 8/8/8, kan-punten 1 tot 4 meegenomen): dortus.com, Gumroad Pro, Superhive Pro, BOOTH Pro, curl GEZIEN (oude zin 0x). Was: STATUS: NIET GEKEURD (keurder Lotte, agent keurder-licentieregel, loopt nog; keuring komt in 2026-12-16-licentieregel-avatars-keuring.md)

# Licentieregel avatars voor Click Joints Pro (wo 16 dec 2026)

Waarom: kopers van VRChat- en BOOTH-avatars twijfelen of ze hun avatar mogen printen. De regel helpt ze vóór het printen en zegt eerlijk dat Studio alleen onze add-on dekt. Bron: `commercie/vindbaar/2026-12-16-vrchat-avatars-kans.md`.

Voorbeelden nagekeken op 16 dec met curl plus pdftotext op de licentie-PDF die op de BOOTH-pagina staat (DERDEN):
- Kikyo 桔梗, https://booth.pm/ja/items/3681787 : VN3, "Q. 有体物（グッズ）への利用 許可します"; 権利者 ぽんでろ (X @ponderogen). Bijzonder: bij commercieel gebruik graag een bericht op X.
- Shinano しなの, https://booth.pm/ja/items/6106863 : VN3, Q 許可します; 権利者 ぽんでろ. Zelfde verzoek om een bericht op X.
- Milltina ミルティナ, https://booth.pm/ja/items/6538026 : VN3, Q 許可します; 権利者 ドロス (DOLOS, X @DOLOS_VRChat).

Wat er nu staat (GEZIEN met curl, 16 dec): alle drie de winkels hebben al één zin "You still need the right to print and sell the character itself." (BOOTH: "キャラクター自体をプリント・販売する権利は別に必要です。購入したアバターは、その利用規約を確認してください。"). dortus.com/click-joints zegt niets over de licentie van je avatar. De nieuwe regel **vervangt** die ene zin; de rest van het licentieblok blijft.

## Gumroad (EN), https://duinhouwer8.gumroad.com/l/click-joints-pro

Plek: in de beschrijving, blok met Free / Pro Personal / Studio, de alinea "The code is GPL-3.0-or-later. You still need the right to print and sell the character itself." Vervang alleen de tweede zin door:

> Check this before you print an avatar you bought: its own licence decides whether you may print it and sell the prints. For a Japanese VN3 licence, look at item Q, グッズ (merchandise); Kikyo and Shinano by Ponderogen and Milltina by DOLOS, for example, allow it there (checked 16 Dec 2026). Studio covers our add-on, not your avatar.

## Superhive (EN), https://superhivemarket.com/products/click-joints-pro

Plek: tabblad met de beschrijving, kop "Licence", zin "You still need the right to print and sell the character itself." (tussen "Studio: up to 5 people, sell what you make, also on commission." en "Have Personal and want to sell?"). Vervang die zin door dezelfde tekst als Gumroad:

> Check this before you print an avatar you bought: its own licence decides whether you may print it and sell the prints. For a Japanese VN3 licence, look at item Q, グッズ (merchandise); Kikyo and Shinano by Ponderogen and Milltina by DOLOS, for example, allow it there (checked 16 Dec 2026). Studio covers our add-on, not your avatar.

## BOOTH (JA), https://booth.pm/ja/items/9296907

Plek: sectie "利用規約｜License｜이용약관". Vervang het punt "・キャラクター自体をプリント・販売する権利は別に必要です。購入したアバターは、その利用規約を確認してください。" door deze drie punten:

> ・アバターをプリントしてよいか、プリントを販売してよいかは、そのアバターの利用規約で決まります。プリントする前に確認してください。VN3ライセンスなら「Q. 有体物（グッズ）への利用」を見てください。
> ・たとえば「桔梗」「しなの」（ぽんでろさん）と「ミルティナ」（ドロスさん）は、Qが「許可します」になっています（2026年12月16日に確認）。
> ・Studio の商用ライセンスは、このアドオンについてのものです。アバターの権利は含まれません。

## dortus.com/click-joints (EN), repo dortus-site

Plek: vragenblok "Install and questions", nieuwe vraag direct onder "Will Pro work on my character?". Diff (`git apply --check` geslaagd op dortus-site commit 6d74276):

```diff
diff --git a/click-joints/index.html b/click-joints/index.html
index 3fa16ac..e6e06f2 100644
--- a/click-joints/index.html
+++ b/click-joints/index.html
@@ -276,6 +276,10 @@
           <summary>Will Pro work on my character?</summary>
           <p><a href="#install" data-umami-event="twijfel-gratis" data-umami-event-pagina="click-joints">Try free first</a>: scale your figure to about 30 cm and place one ball joint at a shoulder. Green is a good fit. Pro reads Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, Biped and Daz rigs. Still unsure? <a href="#pro-demo" data-umami-event="twijfel-demo" data-umami-event-pagina="click-joints">Send us your character</a>.</p>
         </details>
+        <details id="avatar-licence">
+          <summary>Can I print my avatar, or sell the prints?</summary>
+          <p>Check this before you print an avatar you bought: its own licence decides whether you may print it and sell the prints. For a Japanese VN3 licence, look at item Q, <span lang="ja">グッズ</span> (merchandise); Kikyo and Shinano by Ponderogen and Milltina by DOLOS, for example, allow it there (checked 16 Dec 2026). Studio covers our add-on, not your avatar.</p>
+        </details>
         <details>
           <summary>I already have the free version. Do I lose anything?</summary>
           <p>No. Enable Pro: it turns the free one off and removes nothing. <a href="https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=dortus-already-free&amp;utm_medium=conversie&amp;utm_campaign=pro" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="already-free">See Click Joints Pro</a>.</p>
```

Na live zetten: `curl -s https://dortus.com/click-joints/ | grep -c avatar-licence` moet 1 geven.
