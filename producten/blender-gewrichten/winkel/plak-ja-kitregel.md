# Plakkaart: kit-dienst ook op /ja/avatar/ (hoofdchat, zo 6 dec 2026)

**Waarom (geld):** de Engelse avatarpagina wijst mensen zonder Blender naar de kit-dienst ($29, https://duinhouwer8.gumroad.com/l/yttrsb). De Japanse pagina doet dat niet, terwijl VRoid vooral Japanse makers heeft en de concurrentie daar volle-kleurbeeldjes voor 50.000 tot 80.000 yen verkoopt (Coconala, DERDEN via onderzoek `commercie/kansen/2026-12-05-avatar-dienst.md`). Effect op verkoop: GOK. Meetlabel: utm_source=dortus-ja, utm_campaign=kit-hero (Gumroad > Analytics > Links).

**Pas plakken na Daan ja.** Plaatsen doet de hoofdchat.

## Waar
dortus repo, `ja/avatar/index.html`, direct na de prijsregel (regel 79, `<p class="lede enter enter-3 price-line">BOOTH：¥3,000。...</p>`). Zelfde plek als de Engelse `kit-line` op `avatar/index.html` regel 74.

## De regel
```
          <p class="lede enter enter-3 kit-line">Blenderを使わない方へ：VRoid Studioでご自身が作ったアバターなら、<a href="https://duinhouwer8.gumroad.com/l/yttrsb?utm_source=dortus-ja&amp;utm_medium=avatar&amp;utm_campaign=kit-hero" data-umami-event="koop-gumroad-kit" data-umami-event-pagina="ja-avatar" data-umami-event-plek="hero">私たちがキットを作ります（$29、Gumroad・英語のページ）</a>。部品ごとのSTLを5日以内にお送りします（やりとりは英語です）。</p>
```
Terugvertaling: "Gebruik je geen Blender: is het een avatar die je zelf in VRoid Studio maakte, dan maken wij de kit (\$29, Gumroad, Engelse pagina). We sturen binnen 5 dagen de STL per onderdeel (we schrijven in het Engels)."

## Waar elke bewering vandaan komt
- Alleen zelfgemaakte VRoid-avatars, $29, binnen 5 dagen, STL per onderdeel: Gumroad yttrsb, beschrijving (GEZIEN curl zo 6 dec 04:5x NL).
- Engels als taal: zelfde als regel 156 van de JA-pagina (「英語で対応します」).
- Geen print, geen klik, geen AI, geen belofte buiten de Gumroad-pagina.

## Controle na plaatsen
`curl -sL https://dortus.com/ja/avatar/ | grep -c "私たちがキットを作ります"` geeft 1.
