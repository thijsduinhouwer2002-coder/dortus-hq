STATUS: GEKEURD (keuring-2026-12-12-gratis-tegen-pro-tijd.md: nee op één punt, "by hand" weg; aangepast door de kapitein, za 12 dec 2026)

# Gratis tegen Pro: tijd en klikken voor 9 gewrichten (meting 12 dec 2026)

Opdracht hoofdchat 12 dec: één ware zin voor de winkels en de docs over het verschil in tijd en gemak. Thijs 12 dec: de gratis versie wordt niet slechter gemaakt.

## De zin (EN), voor winkels en docs

> On the VRoid sample avatar, the free version places one joint at a time: in our test it placed 8 of the 9, with about 50 clicks, and our estimate for a beginner is 20 to 30 minutes. Pro placed all 9 with one button (Figure from rig), with a few minutes of waiting.

Korte versie (winkel, één regel):
> Free: one joint at a time, about 50 clicks for a full figure. Pro: one button for all of them.

JA (BOOTH, docs):
> VRoid のサンプルアバターで試したところ、無料版では関節を 1 か所ずつ入れる必要があり、9 か所中 8 か所に入りました。クリックはおよそ 50 回、初心者なら 20〜30 分ほどと見込んでいます（当社の目安）。Pro では Figure from rig のボタンひとつで 9 か所すべてに入り、待ち時間は数分です。

Niet zeggen: dat Pro sneller rekent. Dat is niet zo (zie meting): Pro rekent langer, omdat het per gewricht ook het bereik en de eindstop meet. Het verschil zit in klikken en in de tijd van de mens.

## Meting (GEZIEN, za 12 dec 2026, deze pc, Blender 5.3.0, achter elkaar, niet tegelijk)

Model: VRoid AvatarSample_D (CC0), op 300 mm, Make watertight (2 tot 4 s, bij beide gelijk).

| | Gratis 0.1.9 | Pro 1.2.24 |
|---|---|---|
| Gewrichten geplaatst | 8 van 9 (nek geweigerd, ook met de cursor 30% en 50% verder langs het bot) | 9 van 9 |
| Rekentijd van Blender | 56 s samen (schouders 2 s, heupen 2 s, ellebogen 5 s, knieën 12 s, drie pogingen nek 13 s) | 222 s (Figure from rig, één keer) |
| Klikken (zie telling) | ±50 | 1 (Figure from rig) |

Script gratis: `producten/blender-gewrichten/sneeuwbal/meet_gratis_tijd.py` (cursor op de kop van het bot, as langs het bot, het deel onder de cursor gekozen, Place joint; volgorde nek, schouders, ellebogen, heupen, knieën; kogel voor nek, schouders en heupen, pen voor ellebogen en knieën). Pro: `figuur_beeld.sh` op hetzelfde model, tijd uit `beeld.log`. Uitslag gratis: `producten/blender-gewrichten/sneeuwbal/meting-2026-12-12-gratis.json`. Het log van Pro staat niet in de repo (lokale paden).

Waarom de nek weigert in de gratis versie: de reden zag ik niet, want Blender toont in de achtergrond de melding niet. Vermoeden: het haar raakt de rug, en dan weigert een_lid de snede. Dat is dezelfde nek die Pro 1.2.24 oploste. Bevestigen: de nek met de hand plaatsen in de gratis versie met scherm en de melding lezen.

## Telling klikken (GOK: telling op papier volgens docs stap 3 "Free", niet met een mens gemeten)
1. Het juiste deel aanklikken: na elke snede is het figuur in delen, dus eerst het deel kiezen waar het gewricht in zit (1).
2. Het beeld zo draaien dat je langs het lid kijkt (Axis staat op View direction): een cijfertoets of slepen aan het assenkruis (±2).
3. Shift + rechtsklik op het gewricht: de 3D-cursor (1).
4. Place joint (1).
5. Kijken of het goed staat: draaien of inzoomen (±1).

Samen ±6 per gewricht. Daarbij 3 keer wisselen tussen Ball en Pin. 8 geplaatst: 8 × 6 + 3 = ±51. De drie pogingen op de nek tellen niet mee, dus het werkelijke aantal ligt eerder hoger. Afgerond: "about 50 clicks".
Pro: het lijf aanklikken en Figure from rig (2). Make watertight hoort bij beide en telt niet mee. In de zin staat "one click" voor Figure from rig.

## Schatting tijd beginner (GOK)
Zo geschat: per gewricht ±2 minuten mens. Dat is 6 handelingen van 5 tot 10 s, plus 1 tot 1,5 minuut zoeken waar het gewricht zit en of het beeld goed langs het lid kijkt. De eerste gewrichten duren langer (de docs lezen, Shift + rechtsklik leren). Daarbij de rekentijd (±1 minuut samen) en een paar minuten voor een geweigerd gewricht (de nek, drie pogingen).
9 × 2 = 18 minuten, plus 1, plus 3 tot 10, geeft 22 tot 29 minuten, afgerond "20 to 30 minutes". Niet gemeten met een echte beginner; een proef met een mens (scherm opnemen, klokken) zou het bevestigen of weerleggen.
Pro voor een beginner: het lijf aanklikken, Figure from rig, 3 tot 4 minuten wachten (GEZIEN 222 s op deze pc; een tragere pc duurt langer).
