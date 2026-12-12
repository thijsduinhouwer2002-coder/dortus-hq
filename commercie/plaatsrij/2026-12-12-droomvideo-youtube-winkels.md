# Liggende droomvideo als winkelvideo via YouTube (Superhive, itch, BOOTH), 12 dec

STATUS: GEPLAATST 11 dec avond (hoofdchat): YouTube EN aSZYpGMjmio, JA 1BLOss691Z8; itch, Superhive (beide plekken) en BOOTH vervangen, curl GEZIEN. 12 dec 08:30: categorie Wetenschap en technologie en vastgezette reactie met kooplink op beide gezet (GEZIEN). Was: GEKEURD (Daan 8/9/9)

Masterplan stap 1, laatste stuk. Superhive, itch (trailer) en BOOTH nemen alleen YouTube-links. Twee openbare uploads op @Dortusapps: Engels (Superhive, itch) en Japans (BOOTH). Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

## Bestanden (marketing/wachtrij/)
| Bestand | Maat | Voor |
|---|---|---|
| 2026-12-12-droom-16x9-en-1080p.mp4 | 1920x1080, 10,7 s, 4,6 MB, met geluid | YouTube EN, daarna Superhive en itch |
| 2026-12-12-droom-16x9-ja-1080p.mp4 | 1920x1080, 10,7 s, 4,8 MB, met geluid | YouTube JA, daarna BOOTH |
| 2026-12-12-eerste-16x9-en-1920x1080.jpg / -ja- | 1920x1080 | thumbnail (eindbeeld met tekst, label Render / レンダー) |

## YouTube EN
Titel: Turn your avatar into a 3D printable poseable figure | Click Joints Pro for Blender

Beschrijving:
> Get Click Joints Pro ($19): https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=yt-droom-en-gumroad
>
> Your VRoid or Mixamo avatar as a figure you can 3D print and pose. Click Joints Pro reads the rig and turns the whole figure into parts ready for 3D printing in one click, with up to 9 joints, and shows the bend range of every joint in degrees. No Blender experience needed.
>
> This video is a render in Blender, not a print. The avatar is the free VRoid sample model (CC0).
>
> Click Joints Pro: $19 (Studio, with a commercial licence: $49)
> Superhive: https://superhivemarket.com/products/click-joints-pro?utm_source=yt-droom-en-superhive
> itch.io: https://thijs-dortus.itch.io/click-joints-pro?utm_source=yt-droom-en-itch
> Try the free version first: https://extensions.blender.org/add-ons/click-joints/?utm_source=yt-droom-en-gratis
> More: https://dortus.com/click-joints/?utm_source=yt-droom-en-dortus

Tags: VRoid, VRoid to 3D print, poseable figure, ball joint, Blender add-on, 3D printing, action figure, Click Joints, VTuber, Mixamo

## YouTube JA
タイトル: あなたのアバターを、可動フィギュアに｜Click Joints Pro（Blenderアドオン）

概要欄:
> ▼BOOTHで販売中（Pro ¥3,000〜）https://dortus.booth.pm/items/9296907?utm_source=yt-droom-ja-booth
>
> 自分で作ったVRoidアバターやMixamoのキャラクターを、3Dプリントしてポーズを変えられるフィギュアに。Click Joints Proはリグを読み取って、ワンクリックで全身を3Dプリント用のパーツにします。関節は最大9か所、関節ごとの可動域も角度で確認できます。Blender未経験でもOK。
>
> ※映像はBlenderのレンダリングで、実物のプリントではありません。アバターはVRoidのサンプルモデル（CC0）です。
>
> Click Joints Pro：個人用 ¥3,000／Studio（商用ライセンス付き）¥7,800
> 無料版はこちら: https://extensions.blender.org/add-ons/click-joints/?utm_source=yt-droom-ja-gratis
> 詳しくはこちら: https://dortus.com/click-joints/?utm_source=yt-droom-ja-dortus

タグ: VRoid, 3Dプリント, 可動フィギュア, フィギュア, Blender, Blenderアドオン, VTuber, Click Joints

## Instellingen bij uploaden (beide)
Openbaar, niet voor kinderen, thumbnail zoals hierboven. **Insluiten toestaan: aan** (anders speelt de video niet in de winkels). Taal van de video: Engels of Japans. Categorie: Science & Technology. Vastgepinde reactie: de kooplink van regel 1 (EN Gumroad, JA BOOTH). **AI-vraag (Altered or synthetic content): Ja**, besluit hoofdchat 11 dec: de muziek komt uit door Claude geschreven code. Geen AI in titel of beschrijving (besluit Thijs 3 dec).

## Per winkel de plek (huidige embed GEZIEN met curl 11 dec)
| Winkel | Plek | Wat er nu staat | Wat erin |
|---|---|---|---|
| Superhive (superhivemarket.com/products/click-joints-pro) | 1. videoveld van het product (de video in de fotogalerij bovenaan) | youtube.com/embed/4-3l3MZZWPc | link van de EN-upload, vervangt 4-3l3MZZWPc |
| Superhive | 2. tabblad Overview, de embed bovenaan de beschrijving, boven "Your character. On your desk. In your hand." | youtube.com/embed/GBSOitt9sl4 | ook de EN-upload (voorstel: dan zie je de droom op beide plekken); of laten staan, keuze hoofdchat |
| itch (thijs-dortus.itch.io/click-joints-pro) | Edit game, veld **Gameplay video or trailer** | youtube.com/embed/GBSOitt9sl4 | link van de EN-upload |
| BOOTH (dortus.booth.pm/items/9296907) | itembeschrijving, blok **Embedded Widget** (埋め込みウィジェット), YouTube-URL | youtube.com/embed/eJWIkexKB4w | link van de JA-upload, vervangt de oude |

Na plaatsen: `curl -sL -A 'Mozilla/5.0' <winkel> | grep -o 'youtube.com/embed/[A-Za-z0-9_-]*' | sort | uniq -c`: de nieuwe id moet erin staan en 4-3l3MZZWPc (Superhive), GBSOitt9sl4 (itch, en Superhive als vervangen) en eJWIkexKB4w (BOOTH) niet meer.

## Meten
utm_source yt-droom-en-gumroad, -superhive, -itch, -gratis, -dortus en yt-droom-ja-booth, -gratis, -dortus. Nulmeting 11 dec: 0 (video nog niet online). Graag in `meters/bronnen.py`.

## Keuring
Daan 11 dec (eigen keurder), alleen de tekst. Eerste keuring 8/9/6, akkoord nee. MOET 1: Superhive heeft twee video's (galerij 4-3l3MZZWPc en Overview GBSOitt9sl4), de tabel had er één. MOET 2: de kooplink stond te laag voor YouTube. Beide opgelost, net als de KAN-punten (titel met 3D printable, "parts ready for 3D printing", JA-prijsregel, JA-dortus-link, insluiten aan, taal, categorie, vastgepinde reactie). Nakeuring: droom 8, eerlijk 9, klaar 9, Akkoord: ja. Alle links 200 GEZIEN, prijzen kloppen met de winkels.
KAN open: de acht utm_sources in `meters/bronnen.py` zetten (bestand van conversie, niet van mij).
