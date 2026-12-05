# Avatar-Short met Japanse ondertitels (#954): zelfde film als `yt-short-pro-avatar.md` (r6, gekeurd #918, live https://youtube.com/shorts/6-5rpiggTlg), ondertitels in het Japans

- status: NAAR KEURING (Daan beeld en belofte, Lotte Japanse tekst). Niet plaatsen voor beide ja zeggen.
- kanaal: eigen Short op YouTube (JP) en video op de BOOTH-pagina (https://booth.pm/en/items/9296907)
- bestand: `marketing/wachtrij/yt-short-pro-avatar-ja.mp4` (1080x1920, 30/1, 1299 beelden, 43,30 s, 0 afwijkende stappen; geluid_check GOED, -16,3 dB, piek -1,3 dB; GEZIEN). sha256 begint met de7de7797e87a437. 14,6 MB.
- beeld en stem: precies de gekeurde r6 (beeld en Engelse stem van Max ongewijzigd, geluid gekopieerd). Alleen de 11 ondertitels zijn vervangen: `commercie/filmpjes/regisseur-67/ja/ondertitel_ja.py` legt de Japanse regels uit `ja/ja.json` op dezelfde plek en tijd (plan67t.json). Lettertype Noto Sans CJK JP Black, 58 tot 84 px op 1080 breed.
- eerste beeld: `commercie/filmpjes/regisseur-67/ja/eerste-beeld-ja.jpg`, blinde test set `organisatie/blindtest/sets/click-joints-pro-short-avatar-ja.json` (draait na de push).
- niet vertaald: het eindbeeld (CLICK JOINTS PRO $19, dortus.com/yt) en de Engelse knoppen van Blender; de stem zegt dortus.com/yt.

## Ondertitels (bron: Engelse ondertitel en zin van Max uit `voorlees67.md`)
| tijd | Engels (bron) | Japans |
|---|---|---|
| 0,0 tot 3,9 s | Your VRoid avatar / as a poseable figure? | あなたのVRoidアバターを / 動かせるフィギュアに？ |
| 4,1 tot 8,5 s | A free sample avatar / from an early VRoid Studio | 初期のVRoid Studioの / 無料サンプルアバター |
| 8,85 tot 10,85 s | One click: / Figure from rig | ワンクリック： / Figure from rig |
| 10,85 tot 13,2 s | Click Joints Pro / reads her skeleton | Click Joints Proが / 骨格を読み取ります |
| 13,45 tot 16,05 s | 9 separate parts, / made from the rig | 9つの別々のパーツを / リグから作成 |
| 16,1 tot 20,7 s | 8 joints in one go: / shoulders, elbows, hips, knees | 関節8か所を一度に： / 肩・ひじ・股関節・ひざ |
| 20,8 tot 24,95 s | Not every bone gets a joint: / here the neck is skipped (Max: "on this avatar, the neck is skipped") | 関節が付かない骨もあります： / このアバターでは首はスキップ |
| 25,0 tot 28,0 s | The knee stops / at 135° | ひざは / 135°で止まります |
| 28,0 tot 31,25 s | Push further: red shows / where parts would hit | さらに曲げると赤色で / パーツがぶつかる所を表示 |
| 31,35 tot 34,3 s | Then give it color / and pose it before you print | 色を付けて / プリント前にポーズを付けます |
| 34,4 tot 37,9 s | Print the Fit test strip first: / every printer is different | 最初に Fit test strip をプリント： / プリンターごとに違います |

Termen zoals op https://dortus.com/ja/avatar/ (ひじ, ひざ, 股関節, "最初に Fit test strip をプリントしてください。プリンターごとに合う隙間は違います。"), GEZIEN met curl za 5 dec 19:20.

## Titel en beschrijving YouTube (voorstel)
Titel: `VRoidアバターを動かせるフィギュアに？ #VRoid #Blender #3Dプリント`

Beschrijving:
```
Click Joints Pro（Blenderアドオン）：https://dortus.com/ja/avatar/?utm_source=youtube-ja-avatar&utm_medium=avatar
「Figure from rig」は、リグのあるアバターの骨格を読み取り、関節付きの別々のパーツを作ります。初期のVRoid Studioの無料サンプルアバターでは、9つのパーツと8つの関節（肩・ひじ・股関節・ひざ）。このアバターでは首はスキップされました。ひざは135°で止まり、さらに曲げると、パーツがぶつかる所が赤色で表示されます。
最初に Fit test strip をプリントしてください。プリンターごとに合う隙間は違います。
音声とアドオンの画面表示は英語です。
#VRoid #VRChat #Blender #3Dプリント
```
- link: https://dortus.com/ja/avatar/ bestaat (HTTP 200, lang="ja", GEZIEN za 5 dec 19:20), dus die met utm_source=youtube-ja-avatar en utm_medium=avatar.
- let op voor de hoofdchat: de Japanse pagina zegt nu "肩と首はボールジョイント" en "9つの関節がすべて入り" voor 1.2.15, de film toont 8 gewrichten en de nek overgeslagen (log "8 joints. Skipped: Neck", GEZIEN in r6). Beschrijving volgt de film.
