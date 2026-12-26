---
title: "Blender のブーリアンが壊れた：円柱を 1° 回したら非多様体エッジが 134 → 0 になった話"
emoji: "🔩"
type: "tech"
topics: ["blender", "python", "3dプリンター", "3dcg", "vroid"]
published: false
---

Blender で 3D プリント用のボールジョイントを組んでいたら、ブーリアンの結果が壊れました。入力は円柱、UV 球、円錐、立方体だけで、どれも穴のないメッシュです。ソルバーは初期設定の「正確（Exact）」。それでも、できあがったパーツには非多様体エッジが 134 本ありました。

直し方は、**最初の円柱を Z 軸まわりに 1° 回す**だけでした。

この記事では、そのとき測った値と、フィギュア用のデータを作る中で見つけたほかの 2 つの落とし穴をまとめます。

1. 円柱と球の頂点の並びがそろうと、ブーリアンが壊れることがある
2. ブーリアンを残したまま衝突判定をすると、いつも「ぶつからない」になる
3. VRoid の髪にソリッド化の「複雑」を使うと、長いトゲが出ることがある

画面なしの実行ではどれもエラーが出ず、見た目でも気づかないことがあるので、数値で確かめる Python コードも載せます。

:::message
**計測環境**：Blender 5.3.0 と 4.2.23 LTS。どちらも画面なし（`-b --factory-startup`）で実行しました。1 Blender 単位を 1 mm として扱います。ボタンやメニューの名前は日本語 UI のものです。数値はすべてメッシュの計算結果で、プリントした結果ではありません。
:::

## 作っていたもの

太さ 16 mm の円柱を、ボール側と受け側の 2 つに分けます。切り口は平面ではなく、ボールと同じ中心の大きな球です。

![Blender の画面。右のパーツから首とボールが出ていて、左には先が丸い山になった受け側のパーツが離して置かれている](（ここに 3-exploded.jpg）)
*目指す形の例。筆者のアドオンで作った別のモデルを、Blender で分解表示した画面です（下の計測に使った円柱ではありません）*

使うブーリアンは次のとおりです。左の対象に、右の順番でモディファイアーを追加します。

| 対象 | 順番 |
|---|---|
| 箱 | 合成：つなぎ目の球（小） |
| ボール側 | 差分：箱 → 差分：つなぎ目の球（大） → 合成：ボール → 合成：首 |
| 受け側 | 交差：箱 → 差分：受けの球 → 差分：入り口の円錐 |

## 落とし穴 1：頂点の並びがそろうと壊れる

太さを 4 通りに変えて組み立て、ボール側のパーツを調べました。

| 円柱の太さ | 回さないとき | 1° 回したとき |
|---|---|---|
| 10 mm | 問題なし | 問題なし |
| 12 mm | 非多様体エッジ 3 本（5.3.0 ではボールも消えた） | 問題なし |
| 16 mm | 非多様体エッジ 134 本 | 問題なし |
| 20 mm | 面が裏返った（ボールまで消えた回もある） | 問題なし |

回さないと、4 通りのうち 3 通りが壊れました。5.3.0 でも 4.2.23 でも同じ 3 通りです。1° 回した場合は、受けの大きさも 3 通りに変えて合計 12 通りを試しました。両方のバージョンで 12 通りとも、ボール側と受け側がそれぞれ、穴のない 1 つのメッシュになりました。

### なぜ 1° で変わるのか

円柱は初期設定の 32 頂点なので、側面の縦のエッジは 11.25° おきに並びます。球は 64 セグメントなので、経線は 5.625° おきです。中心の軸も同じなので、円柱の縦のエッジは 1 本残らず、球の経線と同じ角度に来ます。

ブーリアンは面と面の交線を求める計算です。ところがこの配置では、交点がちょうど頂点やエッジの上に集中します。円柱を 1° 回すと、この一致がなくなります。

それなら、5.625° の倍数で回したときは、また並びがそろって壊れるはずです。16 mm の円柱で角度を変えて、ボール側の非多様体エッジを数えました。

| 円柱を回す角度 | Blender 5.3.0 | Blender 4.2.23 |
|---|---|---|
| 0° | 134 | 134 |
| 0.5°、1°、2°、3°、5° | 0 | 0 |
| 5.625° | 6 | 6 |
| 11.25° | 6 | 262 |

予想どおり、並びがそろう角度だけで壊れました。

ただし、Blender の内部の計算までは追っていません。「並びがそろうと壊れることがあり、ずらしたら試した範囲ではすべて直った」というのが、ここで言えることです。

:::message
5.3.0 では、ソルバーを「多様体（Manifold）」に変える方法もありました。この場合は円柱を回さなくても、同じ 12 通りがすべて問題なしでした。4.2.23 にはこのソルバーがないので、両方で使える「1° 回す」を基本にしています。
:::

### 手元で試せるコード

太さ 16 mm の場合を組み立てて、結果を数えるスクリプトです。落とし穴 2 の確認も入っています。

:::message alert
シーンのオブジェクトをすべて削除します。作業中のファイルでは実行しないでください。
:::

```python:boolean_check.py
import math
import bmesh
import bpy
from mathutils import Matrix
from mathutils.bvhtree import BVHTree


def sphere(radius):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=radius)
    return bpy.context.object


def add_boolean(obj, operation, tool):
    mod = obj.modifiers.new("Boolean", 'BOOLEAN')
    mod.solver = 'EXACT'
    mod.operation = operation
    mod.object = tool


def build(angle):
    """太さ 16 mm の円柱を、ボール側と受け側に分ける。angle: 円柱を Z 軸まわりに回す角度（度）"""
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj)

    bpy.ops.mesh.primitive_cylinder_add(radius=8, depth=60)  # 初期設定の 32 頂点
    ball_side = bpy.context.object
    ball_side.rotation_euler.z = math.radians(angle)

    ball = sphere(4.0)
    socket = sphere(4.2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=2, depth=12, location=(0, 0, -6))
    neck = bpy.context.object
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=8.5, radius2=2.9, depth=10.5,
                                    location=(0, 0, -6.75))
    entrance = bpy.context.object
    seam_small = sphere(8.9)
    seam_large = sphere(9.1)
    bpy.ops.mesh.primitive_cube_add(size=100, location=(0, 0, 50.01))
    box = bpy.context.object

    socket_side = ball_side.copy()
    socket_side.data = ball_side.data.copy()
    bpy.context.collection.objects.link(socket_side)

    add_boolean(box, 'UNION', seam_small)
    add_boolean(ball_side, 'DIFFERENCE', box)
    add_boolean(ball_side, 'DIFFERENCE', seam_large)
    add_boolean(ball_side, 'UNION', ball)
    add_boolean(ball_side, 'UNION', neck)
    add_boolean(socket_side, 'INTERSECT', box)
    add_boolean(socket_side, 'DIFFERENCE', socket)
    add_boolean(socket_side, 'DIFFERENCE', entrance)
    for tool in (ball, socket, neck, entrance, seam_small, seam_large, box):
        tool.hide_set(True)  # 隠してもブーリアンは効く
    bpy.context.view_layer.update()
    return ball_side, socket_side


def evaluated(obj):
    """モディファイアー適用後の形を、ワールド座標の BMesh で返す"""
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    bm = bmesh.new()
    bm.from_mesh(ev.to_mesh())
    ev.to_mesh_clear()
    bm.transform(obj.matrix_world)
    return bm


def report(label, obj):
    bm = evaluated(obj)
    bad = sum(1 for e in bm.edges if not e.is_manifold)
    z = [v.co.z for v in bm.verts]
    bmesh.ops.triangulate(bm, faces=bm.faces)
    volume = bm.calc_volume(signed=True)
    bm.free()
    print(f"{label}: 非多様体エッジ {bad} / 体積 {volume:.0f} / z {min(z):.2f}..{max(z):.2f}")


def touches(a, b):
    trees = []
    for obj in (a, b):
        bm = evaluated(obj)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        trees.append(BVHTree.FromBMesh(bm))
        bm.free()
    return bool(trees[0].overlap(trees[1]))


def tilt(obj, degrees, angle):
    """ボールの中心（原点）を軸に、X 軸まわりに傾ける"""
    obj.matrix_world = (Matrix.Rotation(math.radians(degrees), 4, 'X')
                        @ Matrix.Rotation(math.radians(angle), 4, 'Z'))
    bpy.context.view_layer.update()


# 落とし穴 1：0° と 1° を比べる
for angle in (0, 1):
    ball_side, socket_side = build(angle)
    report(f"円柱 {angle}° ボール側", ball_side)

# 落とし穴 2：ブーリアンを残したまま傾ける
for degrees in (20, 25, 27, 60):
    tilt(socket_side, degrees, 1)
    print(f"変換前 {degrees}°: ぶつかる = {touches(ball_side, socket_side)}")

# メッシュに変換してから傾ける
tilt(socket_side, 0, 1)
bpy.ops.object.select_all(action='DESELECT')
ball_side.select_set(True)
socket_side.select_set(True)
bpy.context.view_layer.objects.active = socket_side
bpy.ops.object.convert(target='MESH')
for degrees in (20, 25, 27, 60):
    tilt(socket_side, degrees, 1)
    print(f"変換後 {degrees}°: ぶつかる = {touches(ball_side, socket_side)}")
```

画面を開かずに実行できます。

```bash
blender -b --factory-startup --python boolean_check.py
```

`blender` が見つからないと言われたら、実行ファイルのパスをそのまま書いてください。5.3.0 と 4.2.23 で実行した結果は、どちらも同じでした。

```text
円柱 0° ボール側: 非多様体エッジ 134 / 体積 4956 / z -30.00..4.00
円柱 1° ボール側: 非多様体エッジ 0 / 体積 4927 / z -30.00..4.00
変換前 20°: ぶつかる = False
変換前 25°: ぶつかる = False
変換前 27°: ぶつかる = False
変換前 60°: ぶつかる = False
変換後 20°: ぶつかる = False
変換後 25°: ぶつかる = False
変換後 27°: ぶつかる = True
変換後 60°: ぶつかる = True
```

### エッジの本数だけでは足りない

12 mm の例は、非多様体エッジがたった 3 本です。数だけ見ると軽い傷に見えますが、5.3.0 ではボールが丸ごと消えていました。20 mm のボール側にいたっては **0 本**です。閉じてはいるのに、面が裏返って体積がマイナスになっていました。

そこでコードでは、次の 3 つを一緒に出しています。

- **非多様体エッジの数**：0 なら閉じている
- **符号つきの体積**：マイナスなら面が裏返っている
- **Z の範囲**：16 mm なら -30〜4 mm。上端が 4 mm に届かなければ、ボールが欠けている

## 落とし穴 2：ブーリアンを残したまま衝突判定をすると、いつも合格になる

次に、関節が何度まで曲がるかを調べました。受け側を傾けて、ボール側と重なるかを見るだけです。結果は 20° でも 60° でも「ぶつからない」。この形で 60° も曲がるはずがありません。

原因は、モディファイアーを適用していなかったことです。受け側のオブジェクトを傾けても、箱、受けの球、入り口の円錐は元の向きのままです。Blender は傾いた円柱に対してブーリアンを計算し直すので、穴はいつも元の向きに開きます。つまり、**傾いているのは外側だけ**です。

`evaluated_get()` で評価後のメッシュを取得していても、これは防げません。評価後の形そのものが、計算し直されたものだからです。

対策は、傾ける前に形を確定することです。画面なら「オブジェクト > 変換 > メッシュ」、Python なら `bpy.ops.object.convert(target='MESH')` です。変換したあとは、結果が変わりました。

| 傾き | 変換前 | 変換後 |
|---|---|---|
| 20° | ぶつからない | ぶつからない |
| 25° | ぶつからない | ぶつからない |
| 27° | ぶつからない（誤り） | **ぶつかる** |
| 60° | ぶつからない（誤り） | **ぶつかる** |

0.5° 刻みで調べると、16 mm の例が最初に触れるのは 26.0° でした。

![Blender の画面。受け側を限界の 20° より 8° 多く曲げた状態で、首の当たる部分が赤く表示されている](（ここに 4-too-far.jpg）)
*曲げすぎたときに当たる場所の例（首の赤い部分）。こちらも別のモデルなので、限界の角度（20°）は上の結果と違います*

「必ず合格する検査」は、検査がないより困ります。検査を書いたら、まず**失敗するはずの値**（ここでは 60°）を入れて、ちゃんと失敗するかを確かめるのがおすすめです。

## 落とし穴 3：ソリッド化の「複雑」で、髪から長いトゲが出る

最後は VRoid のモデルです。スカートや袖は厚みのない面なので、プリント用に閉じた形にする前に、ソリッド化（Solidify）で厚みをつけます。モードには「シンプル」と「複雑」があります。入り組んだ髪には「複雑」のほうが向いていそうですが、結果は逆でした。

VRoid のサンプルモデル AvatarSample_G を高さ 300 mm に拡大し、髪に幅 1.5 mm、オフセット -1 でソリッド化をかけました。次の表は、髪全体を囲む箱（バウンディングボックス）のいちばん長い辺です。

| 設定 | Blender 5.3.0 | Blender 4.2.23 |
|---|---|---|
| ソリッド化なし | 68 mm | 68 mm |
| 複雑（Complex） | **約 650 mm** | **約 1,220 mm** |
| シンプル（Simple） | 69 mm | 69 mm |

高さ 300 mm のフィギュアなのに、髪だけで 650 mm になっています。髪からトゲが遠くまで伸びたためです。トゲの長さは、下準備の手順を少し変えただけでも変わりました。

- VRoid のモデル 6 体のうち 5 体で、髪にトゲが出ました（両バージョンとも）
- 2 体で試したところ、オフセットを -1、0、1 のどれにしても直りませんでした
- シンプルでは、6 体ともトゲは出ませんでした
- 複雑のままでも、「厚み付けモード」を「固定」にすると、6 体ともトゲは出ませんでした
- 髪だけの問題でもなく、別のモデルではトップスも 88 mm から 165 mm に伸びました

一方、AvatarSample_G のワンピースは「複雑」でも問題ありませんでした。「髪はシンプルにする。ほかの部分も、処理の前後で大きさを比べる」と決めておくのが安全です。

トゲは細いので、見落とすことがあります。ソリッド化の前後で大きさを比べれば、すぐ分かります。次のコードは、髪のオブジェクトを選んでから、Blender のテキストエディターで実行します。先ほどのスクリプトとは別に、これだけで動きます。結果はシステムコンソールに表示されます（スケールは適用済みで、1 単位 = 1 mm の前提です）。

```python
import bpy


def longest_side(obj):
    """モディファイアー適用後の、いちばん長い辺（ワールド座標）"""
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [obj.matrix_world @ v.co for v in ev.to_mesh().vertices]
    ev.to_mesh_clear()
    return max(max(p[i] for p in points) - min(p[i] for p in points) for i in range(3))


hair = bpy.context.object  # 髪のオブジェクトを選んでおく
before = longest_side(hair)

mod = hair.modifiers.new("Solidify", 'SOLIDIFY')
mod.solidify_mode = 'EXTRUDE'  # シンプル。複雑は 'NON_MANIFOLD'
mod.thickness = 1.5
mod.offset = -1
bpy.context.view_layer.update()

after = longest_side(hair)
print(f"いちばん長い辺: {before:.0f} → {after:.0f} mm")
if after > before + 2 * mod.thickness + 0.1:
    print("トゲの疑いあり")
```

厚み 1.5 mm をつけただけなら、増えるのは両側を合わせても 3 mm ほどのはずです。それより大きく伸びていたら、トゲを疑ってください。AvatarSample_G の髪では、シンプルで「68 → 69 mm」、`NON_MANIFOLD` に変えると 5.3.0 で「68 → 650 mm」と表示され、警告も出ました。

## まとめ

| 症状 | 確かめ方 | 対策 |
|---|---|---|
| ブーリアンの結果に穴、裏返り、欠け | 非多様体エッジ、符号つき体積、Z の範囲 | 円柱を 1° 回して、頂点の並びをずらす（5.3.0 ならソルバー「多様体」も候補） |
| どれだけ曲げてもぶつからない | 失敗するはずの角度を入れてみる | 傾ける前にメッシュへ変換する |
| ソリッド化で巨大なトゲ | 前後でいちばん長い辺を比べる | 髪はモードをシンプルにする |

画面なしで実行した範囲では、3 つとも Blender からの警告はありませんでした。形を作るコードを書いたら、結果を数えるコードも一緒に書いておくと、こうした失敗に早く気づけます。

ここで測ったのは、太さ 10〜20 mm の円柱 4 通りと、VRoid のモデル 6 体だけです。ほかの形やバージョンでは、結果が変わるかもしれません。スライサーでの確認と、実際のプリントはしていません。

太さ 10、12、16、20 mm の寸法表と、マウス操作で同じ関節を組み立てる手順は、こちらのガイドに書きました。

https://dortus.com/ja/click-joints/gids/ball-joint-3d-print-blender/?utm_source=zenn-boolean

---

筆者（Dortus）は、このような関節を作る Blender アドオン Click Joints を開発しています。
