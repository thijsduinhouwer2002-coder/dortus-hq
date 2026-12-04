# Plakkaart: gratis printset "VRoid AvatarSample_D als beweegbare figuur" (lokker voor de avatar-lijn)

Hoofdchat, vr 4 dec 2026 ±23:20 NL. Idee: Japanse en westerse VRoid-fans zoeken op BOOTH en Printables naar gratis printbestanden. Een gratis set van de voorbeeldavatar laat in één download zien wat Pro met je eigen avatar doet, en elke pagina linkt naar /avatar/. Kost niets, raakt geen prijs. **Nog niet geplaatst. Keuring: Daan. Eerste beeld: blinde test.**

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Wat er is (GEZIEN)
- Avatar: AvatarSample_D van VRoid Project, **CC0** (DERDEN: https://opengameart.org/content/vroid-studio-cc0-models , "explicitly released by VRoid under CC0", en de bronvraag op https://vroid.pixiv.help/hc/en-us/articles/4402614652569 ). Ons figuur mag dus gratis gedeeld worden; wij geven het ook als CC0 weg.
- Gemaakt met Click Joints Pro **1.2.14** (de uitgebrachte zip, inhoud-hash 2ade9c8e), glTF-import met Bone Dir Temperance, hoogte 300 mm, één klik op Figure from rig. Script: `/home/claude/vroidproef/kit_vroid.py` (haar vooraf vereenvoudigd en de dichte kopie op een voxel van 0,7 tot 0,8 mm, anders liep 8 GB geheugen vol). Log: 7 gewrichten (ellebogen en knieën scharnier 0 tot 135°, schouders en nek kogel ±20°), heupen overgeslagen, **8 dichte delen, 0 open** (GEZIEN).
- Speling 0,2 mm. Maten van de delen staan in `LEESMIJ` in de zip.
- Wat NIET mag in de tekst: dat wij het geprint hebben, dat het klikt, of "not print tested". Geen beloftes over hoe het print.

## Gumroad (gratis, $0+) en Printables: Engels

**Titel:** `Free poseable VRoid figure: AvatarSample_D, 8 parts, STL (CC0)`

**Tekst:**
```
A free, ready-to-print poseable figure of AvatarSample_D, the CC0 sample avatar from VRoid Studio. 300 mm tall, 8 parts: head, torso, upper arms, forearms and shins.

The elbows and knees are hinges that bend 0° to 135° and stop there. The shoulders and the neck are ball joints. The clearance in every joint is 0.2 mm. Print a small test first if you are not sure your printer holds that.

The hips are not a joint in this set: on this avatar only a tiny ball fits there, so the legs stay in one piece with the torso.

This set was made in one click with Click Joints Pro, a Blender add-on. Got your own VRoid or VRChat avatar? Pro does the same with yours: https://dortus.com/avatar/?utm_source=<plek>&utm_medium=kit

License: CC0, like the original avatar. Do whatever you like with it.
```

## BOOTH (¥0): Japans

**Titel:** `【無料・CC0】VRoid AvatarSample_D 可動フィギュア STLデータ（8パーツ）`

**Tekst:**
```
VRoid Studioのサンプルアバター「AvatarSample_D」（CC0）を、3Dプリントできる可動フィギュアにした無料データです。高さ30 cm、8パーツ（頭、胴体、上腕、前腕、すね）。

ひじとひざはストッパー付きのヒンジで、0°から135°まで曲がります。肩と首はボールジョイントです。すべての関節のすき間は0.2 mmです。お使いのプリンターで心配な場合は、先に小さなテストを印刷してください。

このデータでは股関節は関節になっていません（このアバターでは小さなボールしか入らないため）。脚は胴体とつながっています。

このデータは Blenderアドオン「Click Joints Pro」でボタンひとつで作りました。ご自分のVRoid・VRChatアバターでも同じことができます：https://dortus.booth.pm/items/9296907

ライセンス：元のアバターと同じくCC0です。自由にお使いください。
```
**Tags:** 無料, VRoid, VRM, 可動フィギュア, フィギュア, 3Dプリント, 3Dプリンター, STL, 球体関節, ヒンジ, アバター, CC0

## Beelden (Beeldmaker of hoofdchat, daarna blinde test voor het eerste beeld)
1. De figuur heel en uit elkaar naast elkaar (nu als proef: `/home/claude/vroidproef/kit_voor.png` en `kit_uit.png`, werkbankrender, nog niet goed genoeg als eerste beeld).
2. Liefst een gebogen pose (elleboog en knie gebogen), zoals #876.

## Zip
`avatarsample_d_poseable_figure_300mm.zip`: 8 STL's in mm, `LEESMIJ.txt` (EN en JP, maten per deel, speling, CC0, link naar /avatar/).

## Stand vr 4 dec 23:20 (hoofdchat)
- Zip gemaakt: `producten/blender-gewrichten/gratis-kit/avatarsample_d_poseable_figure_300mm.zip` (5.785.305 bytes, sha256 begint met 097356aa, 8 STL's plus LEESMIJ.txt), proefbeelden `kit_voor.png` en `kit_uit.png`, script `kit_vroid.py`.
- Eerlijk over het beeld: de pony ziet er wat gesmolten uit door het vereenvoudigde haar en de voxel van 0,8 mm (GEZIEN in kit_voor.png). Een tweede poging met meer detail (haar 0,6, voxel 0,7) gaf 0 gewrichten (losse stukjes bij elke snede), dus dit is de beste die nu lukt.
- Let op bij plaatsen: de zip is groter dan 3,8 MB (grens van de upload in Chrome). Opties: twee zips (armen en benen apart), of de STL's iets lichter maken.
