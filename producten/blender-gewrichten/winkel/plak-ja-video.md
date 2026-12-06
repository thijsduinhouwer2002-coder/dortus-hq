# Plakkaart: Japanse avatar-Short op /ja/avatar/ (hoofdchat, zo 6 dec 2026)

**Waarom (geld):** de Engelse avatarpagina laat in 38 seconden zien wat de add-on doet (sectie `#video`). De Japanse pagina heeft geen enkele video, terwijl de Japanse Short al gekeurd en live is (https://youtube.com/shorts/eJWIkexKB4w, Daan ja en Lotte ja #955). Zien dat het werkt is voor een koper het sterkste bewijs. Effect op verkoop: GOK. Meten: Umami-event `ja-avatar-video` (klik op de sectie telt niet als afspelen; GOK hoe goed dat meet).

**Pas plakken na Daan ja.** Plaatsen doet de hoofdchat.

## Waar
dortus repo, `ja/avatar/index.html`, als nieuwe sectie direct vóór `<section class="band" id="how">` (regel 91). Zelfde plek als de Engelse pagina (`avatar/index.html` regel 84 tot 94).

## De sectie (nieuw)
```
    <section class="band" id="video">
      <div class="wrap">
        <div class="head">
          <h2>動画で見る（43秒）</h2>
        </div>
        <figure style="max-width:360px; margin:0">
          <div style="position:relative; width:100%; aspect-ratio:9/16; border-radius:12px; overflow:hidden">
            <iframe src="https://www.youtube-nocookie.com/embed/eJWIkexKB4w" title="VRoidアバターを動かせるフィギュアに？" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen style="position:absolute; inset:0; width:100%; height:100%; border:0" data-umami-event="ja-avatar-video"></iframe>
          </div>
          <figcaption class="small" style="margin-top:0.5rem">Blender 5.3 と Click Joints Pro 1.2.15 の画面録画です。初期のVRoid Studioの無料サンプルアバターを使っています。音声は英語、字幕は日本語です。</figcaption>
        </figure>
      </div>
    </section>

```
Terugvertaling: kop "Bekijk de video (43 seconden)". Onderschrift: "Schermopname van Blender 5.3 met Click Joints Pro 1.2.15. We gebruiken een gratis voorbeeldavatar uit een vroege VRoid Studio. Stem in het Engels, ondertitels in het Japans."

## Waar elke bewering vandaan komt
- 43 seconden, Engelse stem, Japanse ondertitels, gratis voorbeeldavatar uit een vroege VRoid Studio: `marketing/wachtrij/yt-short-pro-avatar-ja.md` (43,30 s, stem van Max ongewijzigd, ondertitel 4,1 tot 8,5 s) en ffprobe 43.3 s (GEZIEN).
- Blender 5.3 en Pro 1.2.15: zelfde opname als de Engelse video, onderschrift `avatar/index.html` regel 92 (GEZIEN).
- Titel = gekeurde YouTube-titel zonder hashtags.
- Let op voor de keurder: de film toont 1.2.15 (9 delen, 8 gewrichten, nek overgeslagen); de pagina noemt daarboven 1.2.16. Het onderschrift zegt 1.2.15, dus geen tegenspraak. Eindbeeld zegt $19, de pagina noemt BOOTH ¥3,000 en Gumroad $19 vanaf ma: klopt.

## Controle na plaatsen
`curl -sL https://dortus.com/ja/avatar/ | grep -c "embed/eJWIkexKB4w"` geeft 1, en zelf kijken op telefoonbreedte (390 px) of de video niet buiten de kolom valt.
