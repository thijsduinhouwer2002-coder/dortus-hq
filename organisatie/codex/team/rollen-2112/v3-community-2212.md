# V3 Bereik: YouTube-communitybericht en BOOTH-groepsbericht, di 22 dec 2026

Niets geplaatst, verstuurd of aangepast buiten deze map. Bronnen gelezen met curl op 22 dec, 00:15 tot 00:45 NL. De keuring staat onderaan.

## A. YouTube, @Dortusapps, vandaag 13:00 NL

### Plakken

Beeld: `organisatie/codex/team/rollen-2112/v3-community-2212/vierkant-labels.jpg` (1080 x 1080). Uitsnede van `pose-2112-kleur/Gumroad-r2.jpg` met vier labels (Neck, Shoulder, Elbow, Knee), "Render" staat erop. YouTube toont beelden in de feed vierkant (DERDEN, bron 2); van de liggende cover zou de kop deels buiten beeld kunnen vallen.

```
Which joint would you test first on a 3D printed figure?

Neck, shoulder, elbow or knee? Tell us in a comment.

And which character would you turn into a figure?

Click Joints Pro for Blender is 30% off through Dec 26: "Print your avatar" in our channel links.
```

### Stappen voor de hoofdchat (Chrome)
1. YouTube Studio, Customization, Profile, Links: link toevoegen. Bestaande drie links laten staan (GEZIEN: Click Joints Pro naar dortus.com/yt/, de gratis add-on, Dortus).
   - Titel: `Print your avatar`
   - URL: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=yt-community-2212&utm_medium=community&utm_campaign=pro-xmas-2212`
2. Openbare kanaalpagina openen, "more links", op de nieuwe link klikken: Personal staat gekozen, 30% korting zichtbaar.
3. youtube.com, Create, Create post, beeld kiezen, tekst plakken. Voorbeeld bekijken. Direct om 13:00 plaatsen, of eerder klaarzetten met het pijltje naast Post, Schedule Post.
4. Openbare link van het bericht op bord.md. Na 24 uur: vertoningen, reacties, Gumroad-bezoeken met deze bron, betaalde orders.

### Wat klopt over links
- Standaard zijn links in berichten **niet klikbaar**. Bron 1 zet Posts in de kolom "Non-clickable".
- Met **advanced features** kan het wel. Dat zegt het sterretje in bron 1, en bron 3 noemt "clickable links to your long-form video description and posts".

Codex heeft dus gelijk voor een kanaal zonder advanced features. Of het onze die heeft, is alleen ingelogd te zien: Studio, Settings, Channel, Feature eligibility. De tekst werkt in beide gevallen, want kanaallinks staan in bron 1 als klikbaar.

### Mag ons kanaal dit, en kan Metricool het?
- Ja. De Posts tab staat open voor elk kanaal, ook zonder telefoonverificatie (bron 3). Geen ondergrens voor abonnees genoemd. Actieve strikes kunnen de toegang beperken. Niet voor "Made for Kids" en niet zichtbaar in Duitsland (bron 2). Ons kanaal: 15 abonnees, 47 video's, 31.566 weergaven (GEZIEN).
- Metricool: niet gevonden. YouTube noemt "including Canva, Hootsuite, Repurpose.io, Sprinklr, and Sprout Social" (bron 2), Metricool staat er niet bij en de Metricool-hulp noemt voor YouTube alleen video's en Shorts (bron 4). Dus met de hand op YouTube.

### Meting
- De profiellink gaat rechtstreeks naar Gumroad met alle drie de utm-waarden. GEZIEN met curl: 200, waarden blijven staan, XMAS30 geldig voor de Personal-optie.
- dortus.com/yt/ geeft de waarden ook goed door: `utm-door.js` van live gedraaid in Node op de live pagina, alle 3 Gumroad-links kregen source, medium en campaign. De Superhive-link houdt zijn eigen waarden (zo gebouwd). Curl zelf voert geen script uit.
- `meters/bronnen.py` kent de bron nog niet; nu valt hij onder "andere bron". Regel voor in BRONNEN (niet toegepast):

```python
    "yt-community-2212": ("YouTube-communitybericht, kanaallink naar Gumroad Pro (22 dec)", "gumroad"),
```
- Lek: wie op de kanaalpagina de eerste link kiest (dortus.com/yt/) telt als `youtube`, niet als deze bron. En de kanaallink vangt ook gewone profielbezoekers. Het blijft dus een aanwijzing, geen bewijs.
- Verwachting: klein. 15 abonnees; het bericht kan ook op de startpagina en in de Shorts-feed komen (bron 2), hoe vaak weten we niet.

## B. BOOTH, 一斉送信メッセージ

| Vraag | Antwoord | Bron |
|---|---|---|
| Wie krijgt het? | Volgers van de winkel, of kopers van gekozen producten (hooguit 10 producten), ook wie het product cadeau kreeg. **Mensen met een hartje niet**: die keuze bestaat niet. De hartjes (31 nu, GEZIEN 22 dec: 19, 3, 2, 5 en 2; `meters/stand.md` telt 29 en mist Click Bind) zijn dus geen ontvangers | 5, 6, 7 |
| Hoe vaak? | 1 keer per maand gratis; met de betaalde app 10 keer per maand | 6 |
| Kosten? | Gratis voor dat ene bericht. De app kost ¥550 per maand; niet nemen | 6 |
| Wat mag er niet in? | Geen aparte regels voor dit bericht gevonden. BOOTH noemt als gebruik: nieuwe producten (volgers en kopers) en updates (eerdere kopers). Een update melden aan volgers staat er niet bij, maar is ook niet verboden. De algemene pixiv-regels verbieden reclame "behalve wat wij toestaan", massaal berichten sturen en dergelijke. Eigen product op BOOTH past daarbinnen (onze lezing); links naar buiten en korting elders laten we weg | 6, 8 |
| Afmelden? | Volgers kunnen ontvolgen; dat dit de berichten stopt, leiden wij af. Een afmeldknop voor kopers vonden we niet. De winkel verbergen houdt berichten **niet** tegen | 9, 10 |

Niet te zien zonder inloggen: hoeveel volgers we hebben, en of wie een gratis product downloadt als koper telt.

**Er is geen nieuwe cover op BOOTH Pro.** Het eerste beeld van 9296907 is nog het bureau met あなたのアバターを、その手に。 (GEZIEN 22 dec, zelfde beeld als in de kaart van 16 dec). De POSE-cover staat alleen op Gumroad en Superhive. "Nieuwe cover" schrijven zou dus niet kloppen. Het bericht noemt daarom alleen wat op de live BOOTH-pagina staat, met de rokken uit 1.2.25 als nieuws.

### Bericht (ontvangers: フォロワー)
BOOTH zet zelf 【一斉送信メッセージ】 bovenaan.

```
Dortusのショップをフォローしていただき、ありがとうございます。

自分のVRoidキャラを、ポーズを変えられるフィギュアに。

Blenderアドオン「Click Joints Pro」（¥3,000）は、リグ付きのキャラクターから、関節が動く3Dプリント用フィギュアのデータを作ります。

最近のアップデートで、スカートなどの薄い服にも少し厚みが付き、フィギュアのパーツとして残せるようになりました。

結果はモデルによって違います。警告が出ていなくても、プリントする前にすべての関節を確認してください。

▶ 商品ページ
https://dortus.booth.pm/items/9296907?utm_source=booth-message-2212

▶ 無料版（関節を1か所ずつ置いて試せます）
https://dortus.booth.pm/items/9296940?utm_source=booth-message-2212

お知らせが不要な場合は、ショップページの「フォロー中」からいつでもフォローを解除できます。

今後ともよろしくお願いいたします。
Dortus
```

Terugvertaling: Bedankt dat je de winkel van Dortus volgt. Maak van je eigen VRoid-personage een figuur waarvan je de pose kunt veranderen. De Blender-add-on Click Joints Pro (¥3.000) maakt van een personage met rig de data voor een 3D-printfiguur met bewegende gewrichten. Sinds een recente update krijgen ook dunne kleren zoals rokken wat dikte en kunnen ze als onderdeel van de figuur blijven. Resultaten verschillen per model. Controleer alle gewrichten voor je print, ook zonder waarschuwing. Productpagina. Gratis versie (gewrichten één voor één plaatsen en proberen). Geen berichten meer nodig? Ontvolgen kan altijd via "フォロー中" op de winkelpagina. Beleefde vaste slotgroet. Dortus.

### Advies
Toegestaan en gratis, maar klein. Eén keer sturen, alleen aan volgers, en alleen als het verzendscherm volgers laat zien. Niet aan kopers: die kunnen zich niet zichtbaar afmelden. Codex beslist over verzending. Komt er binnenkort een Japanse POSE-cover of een nieuwe Pro-versie, dan is dat een sterkere aanleiding voor de volgende maand. Meting: hartjes van 9296907 (nu 19, GEZIEN) en paginabezoek in het BOOTH-beheer, voor en 48 uur na.

## Bronnen
1. https://support.google.com/youtube/answer/13748639
2. https://support.google.com/youtube/answer/9409631 en https://support.google.com/youtube/answer/7124474
3. https://support.google.com/youtube/answer/9890437
4. https://help.metricool.com/en/article/schedule-and-publish-on-youtube-btmd1m
5. https://booth.pixiv.help/hc/ja/articles/900000121143
6. https://booth.pm/booth_apps/mass_message
7. https://booth.pixiv.help/hc/ja/articles/13803154145305
8. https://policies.pixiv.net/ (artikel 14) en https://booth.pm/guidelines
9. https://booth.pixiv.help/hc/ja/articles/230691147
10. https://booth.pixiv.help/hc/ja/articles/59821205116185

De BOOTH-hulppagina's geven curl een 403; de tekst van 5, 7, 9 en 10 is gelezen via de openbare artikel-API van dezelfde hulpsite (`/api/v2/help_center/...`).

## Keuring
[v3-community-2212-keuring.md](v3-community-2212-keuring.md), aparte keurder, 22 dec 00:33 NL. Eerste ronde beide nee; na herziening YouTube **ja** (8/8/8) en BOOTH **ja** (8/8/8), geen open moet-punten. Daarna alleen "for Blender" toegevoegd, op advies van de keurder zonder nieuwe keuring. De BOOTH-bron `booth-message-2212` is niet te meten in bronnen.py; kijk naar hartjes en het BOOTH-beheer.
