# Plakkaart: brug van de gratis VRoid-kit naar Pro en Studio $49 (kapitein Click Joints, do 10 dec 2026)

**Status: GEPLAATST 10 dec** (was GEKEURD) (aparte keurder, akkoord ja, 10 dec; `keuring/2026-12-10-brug-gratis-kit.md`; kan 1, 2 en 4 verwerkt).

**Waarom (geld):** de gratis kit van AvatarSample_D (Printables 1944474, Gumroad free-vroid-figure, BOOTH 9318023, dortus.com/avatar/free-kit/) is onze etalage. Onderaan staat nu alleen "Click Joints Pro" met één link en geen prijs; de gratis extensie en Studio $49 (live sinds 10 dec 08:15, `commercie/geplaatst.md`) staan er niet. Wie de kit downloadt en zelf een figuur wil maken of verkopen, ziet nu niet wat hij kan kopen. Effect op verkoop: GOK. Meten: per plek een eigen `utm_source`, Pro- en Studio-links met `utm_medium=free-kit` en `utm_campaign=gratis-kit-d`, Studio met `utm_content=studio`.

**Bron van elke zin:** de live winkeltekst van Pro (Gumroad en BOOTH, gelezen met curl do 10 dec, na de Studio-ronde): "Free ($0, on Blender Extensions): ball and pin joints, one at a time, with the bend range in degrees", "Pro Personal ($19) ... For one person and your own projects", "Studio ($49): the same download as Pro, with a commercial licence: sell the figures, prints and articulated STLs you make, also on commission". BOOTH: 無料版・Pro（¥3,000・個人利用）・Studio（¥7,800・商用利用）, letterlijk uit de live BOOTH-tekst van 9296907. "the hinges with end stops and Figure from rig that made this kit": de kit is gemaakt met `levering/maak_kit.py` (Figure from rig) en heeft scharnieren met eindstop aan ellebogen, knieën en heupen (live kittekst). Studio-variant-id `Lzd8uGgbNKd3Wcu8rV1RBQ==` GEZIEN in de productgegevens van Gumroad (do 10 dec, naam "Studio (commercial licence, up to 5 people)", +3000 cent).

**Wat er niet verandert:** de rest van elke kittekst (gewrichten, slicer-schatting, fit test, delen, rok, bron en CC0) en de zin dat wij de figuur niet zelf printten. Geen nieuwe beelden.

---

## 1. Printables, https://www.printables.com/model/1944474
**Vervang** de laatste drie stukken (van "Want a figure like this of your own VRoid avatar? How it works:" tot en met de Gumroad-link onderaan) door:
```
Make a figure like this of your own character
- Free: Click Joints for Blender places ball and pin joints one at a time, with the bend range in degrees: https://extensions.blender.org/add-ons/click-joints/?utm_source=printables-kit
- Pro Personal ($19): the hinges with end stops and Figure from rig (the whole figure in one click) that made this kit, for your own figures and prints: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=printables-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d
- Studio ($49): the same download with a commercial licence: sell the figures, prints and STLs you make, also on commission: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=printables-kit&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=studio
No Blender? Want a figure like this of your own VRoid avatar? How it works: https://dortus.com/avatar/?utm_source=printables&utm_medium=avatar&utm_campaign=gratis-kit-d
```
De zin erboven blijft: "The joints were made with Click Joints Pro, a Blender add-on by Dortus. We did not print this figure ourselves; if you do, we'd love to see a make." Kop "Make a figure like this of your own character" als kopje (Heading) als de editor dat heeft.

## 2. Gumroad gratis kit, https://duinhouwer8.gumroad.com/l/free-vroid-figure
**Vervang** de laatste twee stukken ("Want a figure like this ... How it works:" met link, en "Click Joints Pro:" met link) door hetzelfde blok als Printables, met overal `utm_source=gumroad-free` in plaats van `printables-kit` en `printables`. De zin erboven blijft ("... We did not print this figure ourselves. If you print it, we'd love to see a photo.").

## 3. BOOTH gratis kit, https://dortus.booth.pm/items/9318023
**Vervang** de laatste twee regels (ご自分のVRoidアバターでも作りたい方へ：... en Click Joints Pro（BOOTH）：...) door:
```
■ ご自分のキャラクターでも作るには
・無料版（¥0）：ボールジョイントとピンジョイントを1か所ずつ配置し、曲がる角度を表示します。https://dortus.booth.pm/items/9296940
・Pro（¥3,000・個人利用）：このキットで使ったストッパー付きヒンジと Figure from rig。ご自分で楽しむフィギュアやプリントに。https://dortus.booth.pm/items/9296907
・Studio（$49・約¥7,800・商用利用、Gumroadで購入）：Pro と同じzipに商用ライセンスが付きます。作ったフィギュア・プリント・STLを販売できます（依頼制作・コミッションも可）。https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&utm_source=booth-free&utm_medium=free-kit&utm_campaign=gratis-kit-d&utm_content=studio
ご自分のVRoidアバターでも作りたい方へ：https://dortus.com/avatar/?utm_source=booth-free&utm_medium=avatar&utm_campaign=gratis-kit-d
```
De regel erboven blijft (関節はBlenderアドオン「Click Joints Pro」（Dortus）で作りました。このフィギュアは私たち自身では印刷していません。).
Japans voor de keurder: kop "Zelf maken met je eigen personage"; gratis: "plaatst kogel- en pengewrichten één plek tegelijk en toont de buighoek"; Pro: "de scharnieren met eindstop en Figure from rig die deze kit maakten; voor figuren en prints voor jezelf"; Studio: zin letterlijk zoals op de live Pro-pagina, zonder "最大5人まで". BOOTH-links naar onze eigen BOOTH-pagina's zonder utm, zoals de live kittekst nu ook doet (BOOTH telt zelf de bezoeken).

## 4. dortus.com/avatar/free-kit/ en /ja/avatar/free-kit/ (zet de kapitein zelf live na ja)
Site-repo, tak `free-kit-brug-studio`, commit 09b0584 (gekeurd, kan-punten erin). Zelfde blok als 1 en 3 als lijst onder een kop, `utm_source=dortus-free-kit` en `dortus-ja-free-kit`, met umami-events (`naar-gratis`, `koop-gumroad-pro`, `koop-gumroad-studio`, `koop-booth-pro`). Na ja: mergen naar main, curl op beide pagina's.

## 5. README in de kit-zip: nu niet
De README komt uit `gratis-kit/gratis_readme.py` en zit in de release `printkit-d-30cm`. Die opnieuw maken draait de hele kit opnieuw met de Pro van main (nu 1.2.21, met de knie-as in het midden): dan veranderen de STL's en kloppen de getallen op Printables, Gumroad en BOOTH (gewichten, slicertijd) niet meer. Daarom de README pas aanpassen bij een volgende bewuste herbouw van de kit. De README noemt nu al Click Joints Pro en dortus.com/avatar/.

## Controle na plakken (hoofdchat)
```
curl -s -X POST https://api.printables.com/graphql/ -H "Content-Type: application/json" -d '{"query":"query { print(id: 1944474) { description } }"}' | grep -o "utm_content=studio" | wc -l   # minstens 1
curl -sL https://duinhouwer8.gumroad.com/l/free-vroid-figure | grep -o "utm_source=gumroad-free&amp;utm_medium=free-kit" | wc -l                                         # minstens 2
curl -s https://booth.pm/ja/items/9318023.json | grep -o "utm_source=booth-free&utm_medium=free-kit" | wc -l                                                             # minstens 1
```
Nergens "print tested", "we printed" of AI. Daarna een regel in `commercie/geplaatst.md`.

Webpagina's lees je met curl in Bash, nooit met WebFetch.
