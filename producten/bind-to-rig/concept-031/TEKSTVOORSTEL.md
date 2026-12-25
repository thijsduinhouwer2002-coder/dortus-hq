# Click Bind 0.3.1: klaar voor jouw ja

Er is niets geplaatst of veranderd in een winkel. Alle OUD-zinnen op Gumroad, BOOTH en dortus.com zijn op 25 december naast de live pagina gelegd: elke zin staat er precies een keer.

## Wat je goedkeurt

- **Bestand:** `click_bind-0.3.1.zip` (sha256 `0c86fef347afc4804a0083b8f46a165e3b014d201d56c32343e2ce241354d70d`)
- **Terug:** `click_bind-0.2.5.zip` met de huidige teksten terugzetten. Wie 0.3.1 al heeft, kan ook zelf Method op Classic zetten.

## Wat er verandert, kort

1. **Robots, poppen en blokfiguren gaan niet meer stuk.** In 0.2.5 gingen 8 van de 8 stuk op een Mixamo-achtig skelet. Nu 7 van de 8 foutloos.
2. **Schoenen scheuren niet meer bij een gebogen knie** op onze drie VRoid-voorbeelden (beeld `bewijs-schoen-voor-en-na.jpg`). Dat was de zwakke plek die nu op de winkelpagina staat.
3. **Sneller:** meestal een halve seconde, was ruim drie seconden.
4. **Vergissingen worden opgevangen:** een vloer of tweede figuur mee geselecteerd, een uitgezette modifier, een skelet in een pose.
5. **Nieuwe keuze Method:** Fast is standaard, Classic is de oude methode.

## Wat niet beter is

- Over alle soorten samen is het geen bewezen vooruitgang: 44 tegen 40 bruikbaar op 61 nieuwe figuren. De gratis voxelkopie haalde 45.
- Wezens gaan achteruit met Fast (2 van 6, was 4 van 6). Classic staat er daarom nog in.
- Ver gekromde vingers: de nagelpunt steekt een klein stukje uit. Dat had 0.2.5 niet.
- Van de 15 figuren die mislukten, kregen er 10 geen waarschuwing.

## Getest

- Windows, in Blender 4.2.23, 4.5.18 en 5.3.1: installeren uit de zip en 17 proeven, alles goed. Gratis, zonder nieuwe instelling. Dit draaide op de achtergrond, dus niemand heeft op Windows met de muis geklikt. De schoenen zijn op Linux nagekeken.
- Linux, 4.5.18 en 5.3.1: dezelfde 17 proeven, alles goed.
- Mac: niet getest.

## Versienotitie (Engels, om te plakken)

```
0.3.1
- Robots, toys and blocky characters: each hard piece now follows one bone, also on rigs with shoulder bones such as Mixamo.
- New method Fast, on by default. Classic, the method of 0.2.5, is still there under Method.
- VRoid characters: extra bones on the floor are left out, so shoes no longer stretch towards the floor when a knee bends.
- A floor, a table or a second character selected by accident is left alone, and the panel names it.
- Clear messages when the rig is posed, shows its Rest Position, or when the mesh has two Armature modifiers for it.
```

## Beelden

| Beeld | Klopt het? | Wat te doen |
|---|---|---|
| Gumroad, alle beelden | ja, ook met 0.3.1 | niets |
| BOOTH, beeld 1, 2 en 5 (arm omhoog) | ja, ook met 0.3.1 | niets |
| BOOTH, beeld 6 ("25,152 of 25,152") | ja. **Mijn eerdere opmerking dat dit fout was, klopte niet:** ik heb het nagemeten en kwam op hetzelfde getal. | bij 0.3.1 weghalen: "111 of 121 bones" hoort bij de oude methode, en beeld 2 zegt hetzelfde |
| BOOTH beeld 4 en dortus.com `grenzen-1600.jpg` ("shoe and knee deform") | nu ja, met 0.3.1 niet meer | bij 0.3.1 vervangen door `knie-en-schone-mesh-1920.jpg` |
| BOOTH beeld 3 en dortus.com `handen-1200.jpg` | gemaakt met de oude methode | mag blijven als erbij staat dat het Classic is |
| dortus.com `help-panel-1460.jpg` | nu ja, met 0.3.1 niet meer (knop Method ontbreekt) | bij 0.3.1 vervangen door de nieuwe `help-panel-1460.jpg` |

De beelden bij Superhive en BlenderKit heb ik niet live kunnen zien.

## Let op

- Het Japans is niet door een moedertaalspreker gelezen.
- De Superhive- en BlenderKit-teksten komen uit onze eigen bestanden, niet van de live pagina. Controleer daar elke OUD-zin eerst.
- De vertaalde pagina's op dortus.com (Japans, Koreaans, Chinees, Spaans, Portugees) en de twee gidsen noemen ook de oude methode of de schoen. Die moeten mee als 0.3.1 live gaat. Die zinnen staan hier nog niet uitgeschreven.
- Op dortus.com moet bovenin de code ook `softwareVersion` naar 0.3.1.
- BOOTH: zet in 更新履歴 een nieuwe regel bovenaan: `Version 0.3.1 新しい標準の計算方法「Fast」を追加しました。以前の方法は「Classic」として残しています。硬いパーツのキャラは、パーツごとに1本のボーンにつくようになりました`

---

## Gumroad, Click Bind

https://duinhouwer8.gumroad.com/l/clickbind

### A. Klopt nu al niet, kan los van 0.3.1

**A1.** Alle negen lopen op twee benen.

OUD:
```
creatures (4 of 9)
```
NIEUW:
```
two-legged creatures (4 of 9; we did not test four-legged animals)
```

**A2.** In 0.2.5 gaat de bescherming daar niet vanzelf aan: 8 van de 8 blokfiguren gingen stuk, bij 7 zonder waarschuwing.

OUD:
```
Click Bind tries to keep each piece with its own bones. It does not always pick the right bone.
```
NIEUW:
```
Click Bind tries to keep each piece with its own bones. It does not always pick the right bone. For hard pieces on a rig with shoulder bones, such as Mixamo, set Separate parts to On and check the shoulders.
```

**A3.** Koper leest nu alleen dat het 'een kneepje' kan missen. Het miste ruim een derde van de mislukkingen.

OUD:
```
It does not catch every pinch, so try a knee bend yourself.
```
NIEUW:
```
A clean report is not a guarantee: 19 of the 53 characters that failed our test got no warning. So bend an arm and a knee yourself.
```

**A4.** Ik tel ongeveer 54 makers, 44 als je Mixamo als een telt. Dit getal klopt in elk geval.

OUD:
```
98 rigged characters from 69 makers
```
NIEUW:
```
98 rigged characters from more than 40 sources
```

**A5.** Er mist een stap. Zonder die stap vindt de koper het lijstje niet.

OUD:
```
After that, pick the mesh with "before Click Bind" in its name in the Data tab.
```
NIEUW:
```
After that, select your mesh first, then pick the mesh with "before Click Bind" in its name in the Data tab. Do this for each mesh.
```

**A6.** Bij robots maakt Off het juist slechter.

OUD:
```
If sleeves or arms stay behind, set Separate parts to Off and bind again.
```
NIEUW:
```
If sleeves of soft clothing stay behind, set Separate parts to Off and bind again. If hard pieces bend or follow the wrong limb, set it to On.
```

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.** Dit cijfer hoort bij de oude methode.

OUD:
```
45 of our 98 test characters came out as a usable start.
```
NIEUW:
```
With the method of version 0.2, 45 of our 98 test characters came out as a usable start.
```

**B2.** Zelfde reden.

OUD:
```
The quick ones didn't help, and you don't want to make a voxel copy by hand? Click Bind does that in one click.
```
NIEUW:
```
The quick ones didn't help? Click Bind tries another way in one click.
```

**B3.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
The voxel copy, in one click. Click Bind builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back to your own meshes.
```
NIEUW:
```
Two methods, one click. Fast works out the weights from the distance between the skin and the bones. Classic builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back. If Fast does not fit your model, Click Bind uses Classic and tells you.
```

**B4.** Gaat in 0.3.1 vanzelf aan. 7 van de 8 blokfiguren foutloos.

OUD:
```
Click Bind tries to keep each piece with its own bones. It does not always pick the right bone. For hard pieces on a rig with shoulder bones, such as Mixamo, set Separate parts to On and check the shoulders.
```
NIEUW:
```
Robots, toys and blocky characters: each hard piece follows one bone, so it turns but does not bend. It does not always pick the right bone.
```

**B5.** Ook in 0.3.1 waarschuwt hij te weinig.

OUD:
```
A clean report is not a guarantee: 19 of the 53 characters that failed our test got no warning. So bend an arm and a knee yourself.
```
NIEUW:
```
A clean report is not a guarantee: in our test of version 0.3.1, 10 of the 15 characters that failed got no warning. So bend an arm and a knee yourself.
```

**B6.** Nagemeten op dit figuur, zie het bewijsbeeld.

OUD:
```
In a deep knee bend, the thigh flattened just above the knee and the shoe stretched out of shape.
```
NIEUW:
```
With the Fast method, the knee and the shoe kept their shape in a deep knee bend. With Classic, the thigh flattened and the shoe stretched.
```

**B7.** Nagemeten op AvatarSample_D, E en F.

OUD:
```
On the three VRoid samples where we bent the knee about 80 degrees, the leg pinched just above the knee and the shoe stretched out of shape.
```
NIEUW:
```
On three VRoid samples with a deep knee bend, the shoe stretched out of shape with the Classic method and kept its shape with Fast.
```

**B8.** Macs zijn niet getest.

OUD:
```
We tested version 0.2.5 on 4.2 LTS and 5.3.
```
NIEUW:
```
We tested version 0.3.1 on Windows with 4.2 LTS, 4.5 LTS and 5.3, and on Linux with 4.5 LTS and 5.3. Not on macOS.
```

**B9.** Zelfde reden.

OUD:
```
the voxel copy route in one click instead of a list of steps by hand, plus a report.
```
NIEUW:
```
one click instead of a list of steps by hand, plus a report.
```

**B10.** Zonder deze zin lijkt 45 van 98 van de nieuwe methode te zijn.

OUD:
```
We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.
```
NIEUW:
```
We ran this test with version 0.2.4. Its method is still there as Classic. Fast, the default since 0.3.1, is not in these numbers. On 61 other characters the two methods came out about even, so we do not promise more usable starts.
```

**B11.** Gemeten op 61 nieuwe figuren.

OUD:
```
On the cloud computer we tested with: under 10 seconds for 91 of our 98 characters, and 54 seconds for the slowest.
```
NIEUW:
```
On the cloud computer we tested with: Fast took about half a second for a typical character and 16 seconds for the slowest of 61. Classic took under 10 seconds for 91 of our 98 characters, and 54 seconds for the slowest.
```

**B12.** Dit was de oude methode.

OUD:
```
One game soldier with about 39,000 vertices had not finished when
```
NIEUW:
```
With Classic, one game soldier with about 39,000 vertices had not finished when
```

**B13.** Met Fast niet opnieuw gemeten.

OUD:
```
On the other Tripo character, no vertex got a weight.
```
NIEUW:
```
On the other Tripo character, no vertex got a weight. We ran this with the method of version 0.2.
```

**B14.** De koper heeft nu een tweede kans met een klik. Wezens: 2 van 6 met Fast, 4 van 6 met Classic.

OUD:
```
If sleeves of soft clothing stay behind, set Separate parts to Off and bind again. If hard pieces bend or follow the wrong limb, set it to On.
```
NIEUW:
```
If sleeves of soft clothing stay behind, set Separate parts to Off and bind again. If hard pieces bend or follow the wrong limb, set it to On. Still wrong? Try the other Method: Classic instead of Fast. For creatures and animals, try Classic too.
```

**B15.**

OUD:
```
Version 0.2.5 · GPL-3.0
```
NIEUW:
```
Version 0.3.1 · GPL-3.0
```

---

## Gumroad, bundel

https://duinhouwer8.gumroad.com/l/pose-and-print-bundle

### A. Klopt nu al niet, kan los van 0.3.1

Niets gevonden.

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.** Dit cijfer hoort bij de oude methode. De rest van de alinea hoort daar ook bij en kan blijven.

OUD:
```
in our test on 98 characters, 45 came out as a usable start,
```
NIEUW:
```
in our test on 98 characters with the method of version 0.2, 45 came out as a usable start,
```

---

## BOOTH (Japans)

https://dortus.booth.pm/items/9410457

### A. Klopt nu al niet, kan los van 0.3.1

**A1.** Geen waarschuwing is geen garantie.

OUD:
```
空の頂点があるときは、レポートで警告します
```
NIEUW:
```
空の頂点があるときは、レポートで警告します。ただし、警告が出なくても、きれいに動くとは限りません
```

**A2.** Twee redenen om te weigeren ontbraken.

OUD:
```
・メッシュデータを他のオブジェクトと共有している、
```
NIEUW:
```
・メッシュが別ファイルからリンクされている、メッシュデータを他のオブジェクトと共有している、ボーン名が一部だけ同じ別のリグにもついている、
```

**A3.** Bij robots maakt Off het juist slechter.

OUD:
```
「Separate parts」を Off にして、もう一度バインドしてください
```
NIEUW:
```
「Separate parts」を Off にして、もう一度バインドしてください。Mixamoのように肩のボーンがあるリグで、ロボットなど硬いパーツのキャラを使うときは On にしてください
```

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.** Nagemeten op dit figuur.

OUD:
```
ただし、ひざを深く曲げると、ひざのすぐ上がつぶれ、靴も伸びて形が崩れました。
```
NIEUW:
```
ひざを深く曲げたとき、Classic ではひざのすぐ上がつぶれ、靴も伸びて形が崩れましたが、Fast では形が保たれました。
```

**B2.** Deze cijfers horen bij de oude methode.

OUD:
```
■ 98体でのテスト
```
NIEUW:
```
■ 98体でのテスト（バージョン0.2の方式。0.3.1の Classic にあたり、新しい標準の Fast の数字ではありません）
```

**B3.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
選んだメッシュから一時的なボクセルの面を作り、その上でBlender標準の自動ウェイトを計算します。そのウェイトをなめらかにして、元のメッシュの各頂点に戻します（1頂点あたり最大4ボーン）。
```
NIEUW:
```
Fast（標準）：メッシュの表面とボーンの距離からウェイトを計算します。Classic：選んだメッシュから一時的なボクセルの面を作り、その上でBlender標準の自動ウェイトを計算して、元のメッシュに戻します。Fast が合わないモデルでは自動で Classic を使い、レポートでお知らせします（どちらも1頂点あたり最大4ボーン）。Fine hands と Keep left and right apart は Classic 用の設定です。
```

**B4.** Macs zijn niet getest.

OUD:
```
（4.2 LTS / 5.3 で動作確認）
```
NIEUW:
```
（Windows：4.2 LTS / 4.5 LTS / 5.3、Linux：4.5 LTS / 5.3 で動作確認。macOSは未確認）
```

**B5.** Nagemeten op D, E en F.

OUD:
```
上げた腕がリグについて動きましたが、ひざを約80度曲げると、ひざのすぐ上がつぶれ、靴も伸びて形が崩れました。
```
NIEUW:
```
上げた腕がリグについて動きました。ひざを深く曲げると、Classic では靴が伸びて形が崩れましたが、Fast では形が保たれました。
```

**B6.** Gemeten op 61 nieuwe figuren.

OUD:
```
・処理時間：テストに使ったクラウドPCでは98体中91体で10秒未満、最長54秒でした。
```
NIEUW:
```
・処理時間（テストに使ったクラウドPC）：Fast は約0.5秒が目安で、61体中の最長は16秒でした。Classic は98体中91体で10秒未満、最長54秒でした。
```

**B7.** Dit cijfer hoort bij de oude methode.

OUD:
```
On 98 test characters, Click Bind gave
```
NIEUW:
```
On 98 test characters, Click Bind (with the method of version 0.2) gave
```

**B8.**

OUD:
```
click_bind-0.2.5.zip（
```
NIEUW:
```
click_bind-0.3.1.zip（
```

---

## dortus.com/click-bind/

https://dortus.com/click-bind/

### A. Klopt nu al niet, kan los van 0.3.1

**A1.** Alle negen lopen op twee benen.

OUD:
```
Creatures: 4 of 9.
```
NIEUW:
```
Two-legged creatures: 4 of 9. We did not test four-legged animals.
```

**A2.** Er mist een stap. Zonder die stap vindt de koper het lijstje niet.

OUD:
```
After that, pick the saved mesh in the Data tab to go back.
```
NIEUW:
```
After that, select your mesh and pick the saved one in the Data tab to go back. Do this for each mesh.
```

**A3.** Bij robots maakt Off het juist slechter.

OUD:
```
If sleeves or arms stay behind, set Separate parts to Off and bind again.
```
NIEUW:
```
If sleeves of soft clothing stay behind, set Separate parts to Off and bind again. If hard pieces bend or follow the wrong limb, set it to On.
```

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.** Dit cijfer hoort bij de oude methode.

OUD:
```
45 of our 98 test characters came out as a usable start.
```
NIEUW:
```
With the method of version 0.2, 45 of our 98 test characters came out as a usable start.
```

**B2.** Zelfde reden.

OUD:
```
The quick ones didn't help, and you don't want to make a voxel copy by hand? Click Bind does that in one click.
```
NIEUW:
```
The quick ones didn't help? Click Bind tries another way in one click.
```

**B3.** Het plaatje van de hand is met de oude methode gemaakt. Met Fast steken de nagels een klein stukje uit.

OUD:
```
Fine hands builds a finer surface around each hand it finds, so the fingers bend apart instead of as one block.
```
NIEUW:
```
With both methods the fingers bend apart instead of as one block. The picture shows Classic, which builds a finer surface around each hand it finds. With Fast, nail tips can stick out a little on a tightly curled finger.
```

**B4.** Nagemeten.

OUD:
```
In a deep knee bend after Click Bind, the thigh flattened just above the knee and the shoe stretched out of shape.
```
NIEUW:
```
In a deep knee bend, the thigh flattened and the shoe stretched with Classic. With Fast, both kept their shape.
```

**B5.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
By hand, this route is a list of steps: make a closed copy of your character, let Blender weight that, then transfer the weights back. Click Bind does it from one button and shows a report.
```
NIEUW:
```
By hand, this is a list of steps: make a closed copy of your character, let Blender weight that, then transfer the weights back. Click Bind gives you weights from one button and shows a report.
```

**B6.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
What happens inside: Click Bind builds a temporary voxel surface from your selection, lets Blender's own heat weighting run on that, smooths the weights and transfers them back to your original meshes, with up to four deform bones per vertex.
```
NIEUW:
```
What happens inside: Fast, the default method, works out the weights from the distance between the skin and the bones. Classic builds a temporary voxel surface, lets Blender's own heat weighting run on that and transfers the weights back. Both use up to four deform bones per vertex.
```

**B7.** Dit cijfer hoort bij de oude methode.

OUD:
```
On five characters, two of them VRoid avatars, Click Bind left 90% or more of the vertices without a weight.
```
NIEUW:
```
With Classic, five characters, two of them VRoid avatars, were left with 90% or more of the vertices without a weight.
```

**B8.** Nagemeten.

OUD:
```
We bent the knee on three VRoid samples. On all three, the leg pinched just above the knee and the shoe stretched out of shape at about 80 degrees. The shoe already stretched in a small step, and with the leg raised higher, the thigh went flat. The report does not always warn about this, so try a step and a knee bend yourself.
```
NIEUW:
```
We bent the knee on three VRoid samples. With Classic, the shoe stretched out of shape on all three. With Fast, it kept its shape. That is no promise for your character, and the report does not always warn you, so try a step and a knee bend yourself.
```

**B9.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
What you pay for with Click Bind: the voxel copy route in one click instead of a list of steps by hand, plus a report.
```
NIEUW:
```
What you pay for with Click Bind: one click instead of a list of steps by hand, plus a report.
```

**B10.** Zonder deze zin lijkt 45 van 98 van de nieuwe methode te zijn.

OUD:
```
We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.
```
NIEUW:
```
We ran this test with version 0.2.4. Its method is still there as Classic. Fast, the default since 0.3.1, is not in these numbers. On 61 other characters the two methods came out about even, so we do not promise more usable starts.
```

**B11.** Macs zijn niet getest.

OUD:
```
We tested version 0.2.5 on 4.2 LTS and 5.3.
```
NIEUW:
```
We tested version 0.3.1 on Windows with 4.2 LTS, 4.5 LTS and 5.3, and on Linux with 4.5 LTS and 5.3. Not on macOS.
```

**B12.** De koper heeft nu een tweede kans met een klik. Wezens: 2 van 6 met Fast, 4 van 6 met Classic.

OUD:
```
If sleeves of soft clothing stay behind, set Separate parts to Off and bind again. If hard pieces bend or follow the wrong limb, set it to On.
```
NIEUW:
```
If sleeves of soft clothing stay behind, set Separate parts to Off and bind again. If hard pieces bend or follow the wrong limb, set it to On. Still wrong? Try the other Method: Classic instead of Fast. For creatures and animals, try Classic too.
```

**B13.** Gemeten.

OUD:
```
Under 10 seconds for 91 of our 98 characters, and 54 seconds for the slowest.
```
NIEUW:
```
Fast took about half a second for a typical character and 16 seconds for the slowest of 61. Classic took under 10 seconds for 91 of our 98 characters, and 54 seconds for the slowest.
```

**B14.** Ook softwareVersion bovenin de pagina.

OUD:
```
(GPL-3.0): version 0.2.5 on Gumroad and BOOTH.
```
NIEUW:
```
(GPL-3.0): version 0.3.1 on Gumroad and BOOTH.
```

---

## dortus.com/click-bind/help/

https://dortus.com/click-bind/help/

### A. Klopt nu al niet, kan los van 0.3.1

Niets gevonden.

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.**

OUD:
```
This is the help page for Click Bind 0.2.5, for Blender 4.2 and newer.
```
NIEUW:
```
This is the help page for Click Bind 0.3.1, for Blender 4.2 and newer.
```

**B2.**

OUD:
```
Click Bind 0.2.5 replaces the bone weights
```
NIEUW:
```
Click Bind replaces the bone weights
```

**B3.** Tweede kans met een klik.

OUD:
```
A sleeve or arm stays behind?
```
NIEUW:
```
Switch Method from Fast to Classic, or back, and bind again. For creatures and animals, try Classic. A sleeve or arm stays behind?
```

**B4.** Fast toont deze regel niet.

OUD:
```
That hand got its own finer surface, so the fingers can bend apart.
```
NIEUW:
```
That hand got its own finer surface, so the fingers can bend apart. You only see this line with the Classic method.
```

**B5.** Hoort bij het nieuwe schermbeeld.

OUD:
```
It has no separate fingers, so “Hands: not found” is normal here.
```
NIEUW:
```
It bound in under a second with the Fast method.
```

**B6.** Nagemeten.

OUD:
```
on the VRoid samples we tried, a deep knee bend pinched the leg just above the knee and stretched the shoe. Expect to paint there.
```
NIEUW:
```
on three VRoid samples, a deep knee bend stretched the shoe with Classic and not with Fast. Always check them.
```

**B7.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
With Click Bind you pay for the voxel route in one click and a report, not for a closer match.
```
NIEUW:
```
With Click Bind you pay for one click and a report, not for a closer match.
```

**B8.** Oude methode.

OUD:
```
One game soldier had not finished when
```
NIEUW:
```
With Classic, one game soldier had not finished when
```

---

## Superhive (klaargezette tekst in de repo, pas na goedkeuring)

### A. Klopt nu al niet, kan los van 0.3.1

**A1.** Ik tel ongeveer 54 makers, 44 als je Mixamo als een telt. Dit getal klopt in elk geval.

OUD:
```
98 rigged characters from 69 makers
```
NIEUW:
```
98 rigged characters from more than 40 sources
```

**A2.** Alle negen lopen op twee benen.

OUD:
```
creatures (4 of 9)
```
NIEUW:
```
two-legged creatures (4 of 9; we did not test four-legged animals)
```

**A3.** Alle negen lopen op twee benen.

OUD:
```
Creatures (4 of 9)
```
NIEUW:
```
Two-legged creatures (4 of 9)
```

**A4.** In 0.2.5 gaat de bescherming daar niet vanzelf aan: 8 van de 8 blokfiguren gingen stuk, bij 7 zonder waarschuwing.

OUD:
```
Click Bind tries to keep each piece with its own bones. It does not always pick the right bone.
```
NIEUW:
```
Click Bind tries to keep each piece with its own bones. It does not always pick the right bone. For hard pieces on a rig with shoulder bones, such as Mixamo, set Separate parts to On and check the shoulders.
```

**A5.** Koper leest nu alleen dat het 'een kneepje' kan missen. Het miste ruim een derde van de mislukkingen.

OUD:
```
It does not catch every pinch, so try a knee bend yourself.
```
NIEUW:
```
A clean report is not a guarantee: 19 of the 53 characters that failed our test got no warning. So bend an arm and a knee yourself.
```

**A6.** Er mist een stap. Zonder die stap vindt de koper het lijstje niet.

OUD:
```
After that, pick the mesh with "before Click Bind" in its name in the Data tab.
```
NIEUW:
```
After that, select your mesh first, then pick the mesh with "before Click Bind" in its name in the Data tab. Do this for each mesh.
```

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.** Dit cijfer hoort bij de oude methode.

OUD:
```
45 of our 98 test characters came out as a usable start.
```
NIEUW:
```
With the method of version 0.2, 45 of our 98 test characters came out as a usable start.
```

**B2.** Zelfde reden.

OUD:
```
The quick ones didn't help, and you don't want to make a voxel copy by hand? Click Bind does that in one click.
```
NIEUW:
```
The quick ones didn't help? Click Bind tries another way in one click.
```

**B3.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
The voxel copy, in one click. Click Bind builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back to your own meshes.
```
NIEUW:
```
Two methods, one click. Fast works out the weights from the distance between the skin and the bones. Classic builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back. If Fast does not fit your model, Click Bind uses Classic and tells you.
```

**B4.** Gaat in 0.3.1 vanzelf aan. 7 van de 8 blokfiguren foutloos.

OUD:
```
Click Bind tries to keep each piece with its own bones. It does not always pick the right bone. For hard pieces on a rig with shoulder bones, such as Mixamo, set Separate parts to On and check the shoulders.
```
NIEUW:
```
Robots, toys and blocky characters: each hard piece follows one bone, so it turns but does not bend. It does not always pick the right bone.
```

**B5.** Ook in 0.3.1 waarschuwt hij te weinig.

OUD:
```
A clean report is not a guarantee: 19 of the 53 characters that failed our test got no warning. So bend an arm and a knee yourself.
```
NIEUW:
```
A clean report is not a guarantee: in our test of version 0.3.1, 10 of the 15 characters that failed got no warning. So bend an arm and a knee yourself.
```

**B6.** Nagemeten.

OUD:
```
On the three VRoid samples where we bent the knee about 80 degrees, the leg pinched just above the knee and the shoe stretched out of shape.
```
NIEUW:
```
On three VRoid samples with a deep knee bend, the shoe stretched out of shape with the Classic method and kept its shape with Fast.
```

**B7.** Macs zijn niet getest. Staat er twee keer: allebei vervangen.

OUD:
```
We tested version 0.2.5 on 4.2 LTS and 5.3.
```
NIEUW:
```
We tested version 0.3.1 on Windows with 4.2 LTS, 4.5 LTS and 5.3, and on Linux with 4.5 LTS and 5.3. Not on macOS.
```

**B8.** Zelfde reden. Staat er twee keer: allebei vervangen.

OUD:
```
the voxel copy route in one click instead of a list of steps by hand, plus a report.
```
NIEUW:
```
one click instead of a list of steps by hand, plus a report.
```

**B9.** Zonder deze zin lijkt 45 van 98 van de nieuwe methode te zijn.

OUD:
```
We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.
```
NIEUW:
```
We ran this test with version 0.2.4. Its method is still there as Classic. Fast, the default since 0.3.1, is not in these numbers. On 61 other characters the two methods came out about even, so we do not promise more usable starts.
```

**B10.** Dit cijfer hoort bij de oude methode.

OUD:
```
In our test on 98 characters, 45 came out as a usable start.
```
NIEUW:
```
In our test on 98 characters with the method of version 0.2, 45 came out as a usable start.
```

**B11.** 51 van de 64 figuren binnen een seconde.

OUD:
```
On our laptop it usually took under a minute.
```
NIEUW:
```
On the cloud computer we tested with, it usually took about a second or less.
```

**B12.**

OUD:
```
Click Bind 0.2.5 as a Blender extension ZIP
```
NIEUW:
```
Click Bind 0.3.1 as a Blender extension ZIP
```

---

## BlenderKit (ingediende tekst volgens de repo)

### A. Klopt nu al niet, kan los van 0.3.1

**A1.** Alle negen lopen op twee benen.

OUD:
```
creatures 4 of 9,
```
NIEUW:
```
two-legged creatures 4 of 9,
```

**A2.** De proef duurde 15 minuten, maar Click Bind zelf kreeg er hooguit 11 minuten en 20 seconden van.

OUD:
```
one had not finished after 15 minutes.
```
NIEUW:
```
one had not finished after 11 minutes, when our test run ended.
```

**A3.** Koper leest nu alleen dat het 'een kneepje' kan missen. Het miste ruim een derde van de mislukkingen.

OUD:
```
It does not catch every pinch.
```
NIEUW:
```
A clean report is not a guarantee.
```

### B. Pas als 0.3.1 daar live staat (na stap A)

**B1.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
The voxel copy, in one click. It builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back to your own meshes. By hand, that is a list of steps.
```
NIEUW:
```
Two methods, one click. Fast works out the weights from the distance between the skin and the bones. Classic builds a temporary closed surface around your character, lets Blender weight that, and moves the weights back. If Fast does not fit your model, Click Bind uses Classic and tells you.
```

**B2.** De standaard werkt niet meer via een voxelkopie.

OUD:
```
You pay for the voxel copy route in one click plus a report,
```
NIEUW:
```
You pay for one click plus a report,
```

**B3.** Zonder deze zin lijkt 45 van 98 van de nieuwe methode te zijn.

OUD:
```
We ran this test with version 0.2.4; for characters without old weights, 0.2.5 calculates the same weights.
```
NIEUW:
```
We ran this test with version 0.2.4. Its method is still there as Classic. Fast, the default since 0.3.1, is not in these numbers. On 61 other characters the two methods came out about even, so we do not promise more usable starts.
```

**B4.** Fine hands hoort alleen bij Classic.

OUD:
```
Fine hands. Each hand it finds gets a finer surface, so fingers can bend apart.
```
NIEUW:
```
Fingers can bend apart.
```

**B5.** Nagemeten.

OUD:
```
On three VRoid samples, a deep knee bend pinched the leg above the knee and stretched the shoe.
```
NIEUW:
```
On three VRoid samples, a deep knee bend stretched the shoe with Classic and not with Fast.
```

**B6.** Fast is niet op de laptop gemeten.

OUD:
```
On our laptop, about 17 seconds was typical.
```
NIEUW:
```
On our laptop, about 17 seconds was typical with Classic. On our test computer, Fast was about seven times quicker.
```

**B7.** Macs zijn niet getest.

OUD:
```
We tested version 0.2.5 on 4.2 LTS and 5.3.
```
NIEUW:
```
We tested version 0.3.1 on Windows with 4.2 LTS, 4.5 LTS and 5.3, and on Linux with 4.5 LTS and 5.3. Not on macOS.
```
