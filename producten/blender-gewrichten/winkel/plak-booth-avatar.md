# Plakkaart BOOTH: avatarhoek in de Pro-tekst (bord zet item 6), CONCEPT

**Status: concept van de hoofdchat, vr 4 dec 20:35. Keuring bij Daan.** Pas plakken als Pro 1.2.14 uit is (de knie-reparatie, #870) en Daan ja zegt.

**Waar:** BOOTH-product Pro, https://dortus.booth.pm/items/9296907 . Dit blok komt in de beschrijving direct na de alinea onder de eerste regel (voor "■ できること"). Daarnaast 4 tags erbij en de versieregel onderaan naar 1.2.14.

**Waarom (geld):** BOOTH is de grootste winkel voor VRoid- en VRChat-avatars; daar zitten de makers en kopers die we met de zet zoeken. In `plak-booth.md` lieten we de avatarhoek bewust weg, omdat niet vaststond of avatarlicenties (zoals VN3) een print toestaan. Daarom staat hier, net als op dortus.com/avatar/ (Daan ja 8/8/8, #866), een duidelijke licentieregel: alleen eigen avatars of als de licentie het toestaat, en kopers kijken zelf in de voorwaarden. Wij beweren niets over wat een licentie toestaat.

**Bron per zin:** vertaling van de gekeurde Engelse tekst van `plak-avatar-pagina.md`. Twee dingen zijn nieuw (graag apart keuren):
1. De regel over de extensie: het importvenster van glTF toont alleen `*.glb;*.gltf` (GEZIEN, `io_scene_gltf2/__init__.py` r. 1976 in Blender 5.3), dus een `.vrm` zie je daar niet. Via een script laadt een `.vrm` wel (GEZIEN, getest 4 dec 20:40); in het venster moet je hernoemen. Die zin ontbreekt ook op de Engelse pagina: zie "Kan" onderaan.
2. "Gebruik voor VRoid-avatars versie 1.2.14 of nieuwer": met 1.2.12 boog de knie naar voren (GEZIEN, `proeven/vroid-avatarsample-d.md`, tabel 4 dec 20:10).

## Blok voor de beschrijving (letterlijk plakken)
```
■ VRoid・VRChatアバターを可動フィギュアに
VRoid Studioで作ったアバター（VRChatで使っているものも）は、すでにリグを持っています。Click Joints Pro はそのリグを読み取り、ひじとひざはストッパー付きのヒンジ、肩と首はボールジョイントにして、3Dプリントできる可動フィギュアにします。
※ VRoidアバターには Version 1.2.14 以降をお使いください。

手順
1. BlenderのglTFインポーターでVRMを開きます（インポート画面には .glb と .gltf しか表示されないので、先に拡張子を .vrm から .glb に変えてください）。Bone Dir は「Temperance」にしてください。ボーンが正しい向きになります。
2. 高さを約30 cmにします。アニメ調の細い腕にヒンジを入れるには、ある程度の大きさが必要です。
3. 「Figure from rig」を押します。Pro が VRoid のボーン名を読み取り、関節を配置します。
4. 各関節を確認します。プリントする前に、各関節がどこまで曲がるかを角度で確認できます。入らない関節はスキップされ、その理由が一覧に表示されます。
5. すべてのパーツを STL または 3MF（mm単位）で書き出します。

テストした結果（正直に）
無料のVRoidサンプルアバター「AvatarSample_D」を高さ30 cmにしてボタンを一度押すと、関節は7つ（両ひじ、両ひざ、両肩、首）、閉じたパーツは8つになりました。股関節はスキップされました（小さなボールしか入らないため）。スカートのような薄い服は、メッシュを閉じるときに失われます。アバターごとに結果は違うので、Pro が表示する一覧を確認してください。

ライセンスについて
ご自分で作ったアバター、またはライセンスで許可されているアバターにだけ使ってください。購入したアバターは、自分用にプリントしてよいか利用規約を確認してください。
アバター制作者の方へ：ご自分のアバターの購入者に、プリントできる可動フィギュアを特典として用意できます。
```

## Wat er staat (Nederlands, zin voor zin)
- Kop: "VRoid- en VRChat-avatars als beweegbare figuur."
- "Een avatar die je in VRoid Studio maakte (ook die je in VRChat gebruikt) heeft al een rig. Click Joints Pro leest die rig en maakt er een beweegbare figuur van die je kunt 3D-printen: scharnieren met eindstop bij ellebogen en knieën, kogelgewrichten bij schouders en nek."
- "Let op: gebruik voor VRoid-avatars versie 1.2.14 of nieuwer."
- Stappen: (1) open je VRM met de glTF-import van Blender (het importvenster toont alleen .glb en .gltf, dus hernoem eerst .vrm naar .glb); zet Bone Dir op "Temperance", dan staan de botten goed. (2) Maak hem ongeveer 30 cm hoog; dunne anime-armen hebben ruimte nodig voor een scharnier. (3) Druk op "Figure from rig"; Pro leest de VRoid-botnamen en zet de gewrichten. (4) Controleer elk gewricht; vóór het printen zie je in graden hoe ver het buigt; een gewricht dat niet past wordt overgeslagen en de lijst zegt waarom. (5) Exporteer alle delen als STL of 3MF in mm.
- "Wat we testten (eerlijk): de gratis VRoid-voorbeeldavatar AvatarSample_D op 30 cm, één druk: 7 gewrichten (beide ellebogen, beide knieën, beide schouders, nek), 8 gesloten delen. De heupen werden overgeslagen (er past maar een klein balletje). Dunne kleding zoals een rokje gaat verloren bij het dichtmaken van het model. Elke avatar is anders, kijk naar de lijst van Pro."
- "Over licenties: gebruik het alleen voor avatars die je zelf maakte of waarvan de licentie het toestaat. Bij een gekochte avatar: kijk in de voorwaarden of je hem voor jezelf mag printen. Voor makers van avatars: je kunt de kopers van je eigen avatar een printbare, beweegbare figuur als extraatje geven."

## Tags erbij (4, totaal 20)
`VRoid`, `VRChat`, `VRM`, `アバター` (avatar)

## Versieregel onderaan
`Version 1.2.12。` wordt `Version 1.2.14。` (met de nieuwe zip, zodra 1.2.14 uit is).

## Kan (voor de Engelse pagina)
Stap 1 op dortus.com/avatar/ zegt "Open your VRM in Blender with the glTF importer". Het importvenster toont alleen .glb en .gltf, dus een .vrm zie je daar niet. Voorstel: "(rename .vrm to .glb first)" erachter. Klein, maar anders loopt een koper bij stap 1 vast.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
