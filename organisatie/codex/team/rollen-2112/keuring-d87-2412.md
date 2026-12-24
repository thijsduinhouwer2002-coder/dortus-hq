# Keuring D87: taal en waarheid van D83 (BOOTH) en D74 (tweede gewricht), do 24 dec 2026
Gelezen: D83, beide patches, D70, E18, E19, de live pagina's en zeven BOOTH-pagina's (curl). Ik ben geen moedertaalspreker en draaide geen Blender. Tegel gezien, geen telefoonscherm.

| Onderdeel | Akkoord | Cijfer | Taal, hoe zeker |
|---|---|---|---|
| A. BOOTH-tekst D83 zoals hij er staat | **NEE** | 7,5 | Japans: hoog tot midden |
| A. met A1 tot en met A6 letterlijk erin | **JA** | 8 | geen nieuwe keuring nodig |
| B. Engels | **JA** | 8 | hoog |
| B. Japans (`/vroid/`, `/docs/`, `/free/`) | **JA** | 8 | hoog tot midden |
| B. Koreaans | **NEE**, met B-tekst **JA** | 7, dan 8 | midden: laat een Koreaanse lezer kijken als het kan |
| B. Chinees, vereenvoudigd en traditioneel | **JA** | 8 | midden tot hoog |

## A. BOOTH: moet (oude zin, dan nieuwe)
**A1. 5.4, derde regel van "結果は…".** `自作のテスト用フィギュア` leest als een echt, geprint figuur. Dat is een verkapte printclaim. En "minder" is zwakker dan "far fewer" in D70. De twee zinnen vanaf `Mixamo形式の…` worden:
`Mixamo形式のリグを入れた自作のテスト用3Dモデルでは、以前のバージョンのProで7か所でした（股関節は入りませんでした）。ほかのMixamoモデルでは、これより大幅に少なくなることがあります。`
NL: Ons eigen 3D-testmodel met Mixamo-rig kreeg 7 met een eerdere Pro, zonder heupen. Bij andere Mixamo-modellen kan het veel minder zijn.
**A2. 5.4, eerste regel.** Er mist een に. Wordt: `スカートのVRoidサンプルアバターでは、25 cmと30 cmでは9か所すべてに、17 cmでは4か所だけに関節が入りました。`
NL: Bij de voorbeeldavatar in rok kwamen er op 25 en 30 cm in alle 9 plekken gewrichten, op 17 cm maar in 4.
**A3. 5.1, kop en ○ △.** Er staat niet wat "erin gaat", en 股関節には関節が stapelt twee keer hetzelfde woord. Wordt:
```
■ うちの子でも使える？ 服装で結果が大きく変わります
○ 関節が入りやすい：ひざ上丈のスカートやワンピースで、左右の脚のあいだにすき間があるモデル
△ 関節が入りにくい：ロングコートのモデルや、左右の脚がくっついているズボンのモデル。両脚がひとかたまりになり、ひざと股関節はほとんどの場合スキップされます。
```
NL: Werkt het met jouw personage? De kleding maakt veel uit. / Gewrichten gaan er makkelijk in: rok of jurk boven de knie met ruimte tussen de benen. / Moeilijk: lange jas, of broek met benen aan elkaar. Beide benen worden één geheel en knieën en heupen worden meestal overgeslagen.
**A4. 5.1, regel na de vier uitslagen.** `首と肩もスキップされることがよくあります。` NL: Ook nek en schouders worden vaak overgeslagen.
**A5. 5.1, alinea over de beelden.** De koper leest "voorbeeldavatar 9" en ziet er een met 8. Het zijn twee avatars (GEZIEN op `/ja/click-joints/vroid/`). Na de eerste twee zinnen:
`画像の白い服のアバターは、上のテストとは別のVRoidサンプルアバターです（関節8か所、首は固定）。ロボットは9か所・10パーツです。犬の前脚のボーンには、腕と同じ名前を付けています。`
NL: De avatar in witte kleding is een andere dan die uit de proef (8 gewrichten, nek vast). Robot 9 en 10 delen. De voorpootbotten van de hond hebben dezelfde namen als armen.
**A6. 5.7, eerste antwoord.** Onderwerp mist. Wordt: `ロングコートや、左右の脚がくっついているズボンでは、ひざと股関節はほとんどの場合スキップされます。` De rest van dat antwoord blijft.

**Kan:** `プリント` als ding klinkt als papier; verkopers van figuren schrijven 出力品 (GEZIEN bij 4446211 en 7112825). In 5.5 `STL・出力品・フィギュアの販売には`, in 5.8 `フィギュア・出力品・可動STL`. NL: STL's, geprinte stukken en figuren.
**Toon:** です・ます, うちの子, か所, 可動フィギュア, 球体関節 en ✅ passen bij きせった en まるふし. De overige ◆-zinnen zijn goed, ook 5.2, 5.8 en de regel voor de gratis pagina.
**Telefoon:** bij ongeveer 23 tekens per regel (GOK) is de langste alinea van 5.1 acht regels (185 tekens). きせった blijft meestal onder 35 tekens, まるふし gaat tot 170. Breek die alinea af vóór `「Figure from rig」を押すと` en vóór `首と肩は`: dan hooguit vier regels per stuk.

## Waarheid
- **BOOTH, klopt met D70:** hooguit 9; 9, 8, 6, 3, 3, 2, 0; Mixamo 7 zonder heupen met oudere Pro; 30 cm, Blender 5.3; 14 dagen geld terug. 25 en 17 cm staan niet in D70 maar wel op dortus.com/click-joints/docs/. De zes cijfers blijven DERDEN: de ruwe meting ontbreekt.
- Geen klantuitslag en geen gratis proefbelofte in de nieuwe tekst. Wel via de gids: `/ja/click-joints/vroid/` raadt de gratis Pro-demo nog aan (GEZIEN). Haal die weg vóór 29 dec, anders is de BOOTH-pagina maar half schoon.
- Printclaim: alleen A1. De tegel zegt eerlijk "3D render".
- **B klopt met E18.** "Kan geweigerd worden" is juist en de volgorde (eerst uitzetten, dan cursor) ook. Voor Pro is het uit de code gelezen, niet gemeten; de raad kan daar geen kwaad.

## B. Beter: één zin die nu én na 29 dec klopt
Plaats niet de lange zin van D74 om hem op 29 dec weer te wijzigen. Deze zin is nu al waar, en blijft waar als 0.1.15 later komt (de toets stond om 05:36 op 6 van 8). "In every version" blijft nodig: in 0.1.15 wordt een cursor van vóór het schuiven nog steeds geweigerd (E18).
- **EN** (`/docs/` stap 3 Free, `/vroid/` Free): `Before each new joint, click the part you want to cut, then set the 3D cursor on the joint where you see it now. In version 0.1.14 or older, first turn off <em>Exploded view</em> and set <em>Bend</em> to 0.`
- **EN `/free/`:** `<strong>Too close or too thin at the second knee?</strong> Nothing was cut. In version 0.1.14 or older, turn off <em>Exploded view</em> and set <em>Bend</em> to 0. In every version: click the chest (2), set the 3D cursor on the other knee (3) where you see it now, and click <em>Place joint</em>.`
- **JA `/vroid/`:** `<strong>次の関節を入れる前に：</strong>切りたいパーツをクリックして選び、関節が今見えている位置に3Dカーソルを置きます。無料版0.1.14以前と Pro では、その前に Exploded view をオフ、Bend（ベンド）を0にしてください。「Too close ...」や「Too thin ...」と出たときも同じです。` NL: Voor het volgende gewricht: kies het deel, zet de cursor waar je het gewricht nu ziet. In gratis 0.1.14 of ouder en in Pro eerst Exploded view uit en Bend op 0. Ook bij die twee meldingen.
- **JA `/free/`:** `まだ何も切られていません。バージョン0.1.14以前では、Exploded view をオフ、Bend（ベンド）を0にします。そのあと胸（2）をクリックし、今見えているもう片方のひざ（3）に3Dカーソルを置き直してから、Place joint をクリックします。` NL: zelfde als Engels `/free/`.
- **KO:** `다음 관절을 넣기 전에 자를 파츠를 클릭해 선택하고, 지금 보이는 관절 위치에 3D 커서를 놓으세요. 버전 0.1.14 이하에서는 먼저 Exploded view를 끄고 Bend(굽히기) 값을 0으로 되돌리세요.` In D74 is `Bend를 움직였다면` voor een schuif stroef; veiliger is `Bend(굽히기) 값을 바꿨다면`. NL: zelfde als Engels `/docs/`.
- **ZH-hans:** `放置下一个关节之前，先选中要切割的零件，再把 3D 游标放到现在看到的关节位置。0.1.14 及更早版本：请先关闭 Exploded view，并把 Bend（弯曲）调回 0。`
- **ZH-hant:** `放置下一個關節之前，先選取要切割的零件，再把 3D 游標放到現在看到的關節位置。0.1.14 及更早版本：請先關閉 Exploded view，並把 Bend（彎曲）調回 0。` NL (beide): zelfde als Engels `/docs/`.

## Wat vervalt door 0.1.15, en wat blijft
| Zin in B | Vanaf 0.1.15 |
|---|---|
| `/free/` alinea "Tried the Bend slider?" | **vervalt helemaal**, nu al weglaten: de zin hierboven dekt hem |
| `/free/` (EN, JA) "Too close or too thin"; `/docs/` en `/vroid/` Free; KO, ZH, JA `/vroid/` | uitzetten vervalt, "deel kiezen, dan cursor" blijft: tekst hierboven |
| JA `/free/`, reeks "zelfde stroom" met Exploded view uit en Bend op 0 | wordt `次に切るパーツをクリック、3Dカーソルを置く、Place joint`; de zin over Bend weg |
| `/docs/` Pro stap 3, `/vroid/` Pro, knoppen per lichaamsdeel | **blijven:** Pro 1.2.30 heeft de fout nog |
| `/docs/` Exploded view en drie meldingen, JA `/docs/` | **blijven**, maar begin met `In Pro, and in free version 0.1.14 or older:` / `Pro と無料版0.1.14以前では、` |
| `/free/` stap 6 "zet Exploded view uit" | blijft, goed voor elke versie; "From version 0.1.15 you can leave it on" pas na de uitgave |
