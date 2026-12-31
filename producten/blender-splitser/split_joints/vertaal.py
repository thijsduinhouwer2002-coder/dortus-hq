"""Japanese panel (#901, BOOTH buyers): bpy.app.translations with ja_JP. When Blender is set to Japanese the
panel, tooltips and messages are Japanese; every other language keeps the English text unchanged.
Static labels, property names, tooltips and operator names are translated by Blender itself from JA.
Lines with numbers go through t("template {}", values): the template is the key, so English stays as it was.
Word list EN to JP: producten/blender-splitser/architectuur.md, words as on the BOOTH page."""
import re

# English (exactly as in the code) -> Japanese. Templates use {} fields like str.format.
JA = {
    # panel: headings, buttons, short lines
    "Your printer": "プリンター",
    "Bed size in mm": "ベッドサイズ（mm）",
    "Convert to mesh": "メッシュに変換",
    "Click your model in the viewport": "ビューポートでモデルをクリック",
    "Print size (mm)": "プリントサイズ（mm）",
    "Split to fit": "ベッドに合わせて分割",
    "See More settings, step 4": "詳細設定の 4 を見てください",
    "Size changed: press": "サイズが変わりました：",
    "Cuts changed: press": "切断が変わりました：",
    "Clearance changed: press": "クリアランスが変わりました：",
    "Split to fit again": "もう一度「ベッドに合わせて分割」",
    "Draw cut": "線で切断",
    "Cut piece": "パーツを切る",
    "Flip side": "反対側にする",
    "Export parts ({})": "パーツを書き出す（{}）",
    "Not saved: files go to temp": "未保存：一時フォルダーに保存",
    "Save first (Ctrl+S)": "先に保存（Ctrl+S）",
    "1  Printer": "1  プリンター",
    "Usable: {:.0f} x {:.0f} x {:.0f} mm": "使える範囲：{:.0f} x {:.0f} x {:.0f} mm",
    "2  Cuts": "2  切断",
    "Model is {}": "モデルは {}",
    "Wrong unit? (mm model in a meter scene)": "単位違い？（mのシーンにmmのモデル）",
    "Plan cuts": "切断を計画",
    "Cut {} (mm)": "切断 {}（mm）",
    "and {} more cuts": "ほか {} か所の切断",
    "{} cells: too many, remove cuts": "{} 区画：多すぎます。切断を減らしてください",
    "{} cells, {} fit the bed": "{} 区画、{} 個がベッドに収まります",
    "Add cut:": "追加：",  # short: the full words were cut off in the panel
    "3  Joints and numbers": "3  接合と番号",
    "Magnets use half: clearance on the diameter": "マグネットは半分：クリアランスは直径に",
    "Number depth (mm)": "番号の深さ（mm）",
    "Split": "分割",
    "4  Check and export": "4  チェックと書き出し",
    "Assemble clip": "組み立て動画",
    "{}: {}": "{}：{}",
    "{} D-pins of {:g} mm, {:g} mm long (flat side, one way)": "Dピン {} 本 {:g} mm、長さ {:g} mm（平らな面、向きは一つ）",
    "{} pins of {:g} mm, {:g} mm long": "ピン {} 本 {:g} mm、長さ {:g} mm",
    "{} magnet holes of {} mm (magnets not included)": "マグネット穴 {} 個 {} mm（マグネットは付属しません）",
    "Fit and glue in these steps:": "この手順で合わせて接着してください：",
    "Try the fit before you glue": "接着の前に仮組みしてください",
    "and {} more, see README.txt": "ほか {} 手順（README.txt を参照）",
    "Free cut (one piece, any angle)": "自由切断（任意の角度）",  # short: fits the panel
    "Add free cut": "自由切断を追加",
    "Export {}": "{} を書き出す",
    "{} (closed)": "{}（閉じたコピー）",
    "{}: {:,} faces": "{}：{:,} 面",
    "This is text, not a mesh": "これはテキストで、メッシュではありません",
    "This is a curve, not a mesh": "これはカーブで、メッシュではありません",
    "This is a surface, not a mesh": "これはサーフェスで、メッシュではありません",
    "This is a metaball, not a mesh": "これはメタボールで、メッシュではありません",
    "{:.1f}M faces: Split takes about {} min": "{:.1f}M 面：分割に約 {} 分",
    "Needs about {} GB of memory": "メモリが約 {} GB 必要です",
    "{} parts, all fit the bed": "{} パーツ、すべてベッドに収まります",
    "1 part, it fits the bed": "1 パーツ、ベッドに収まります",
    "{} parts, {} need attention": "{} パーツ、{} 個は要確認",
    "{} magnets {} mm": "マグネット {} 個 {} mm",
    ", {:.2f} mm clearance": "、クリアランス {:.2f} mm",
    "{} pins, {:.2f} mm clearance": "ピン {} 本、クリアランス {:.2f} mm",
    "{} note: see More settings": "注意 {} 件：詳細設定を見てください",
    "{} notes: see More settings": "注意 {} 件：詳細設定を見てください",
    # lines after Make watertight (stored in English, shown in the panel)
    "1 hole closed": "穴を1つ閉じました",
    "{} holes closed": "穴を {} 個閉じました",
    "The model keeps its detail": "モデルの細部はそのままです",
    "Seams joined": "継ぎ目をつなぎました",
    "Closed copy made (voxel)": "閉じたコピーを作りました（ボクセル）",
    "Open surface made 2 mm thick": "開いた面を2 mmの厚さにしました",
    # warning when the closed copy lost shape
    "Shape lost: about {}% of the surface": "形が失われました：表面の約 {}%",
    "Often thin cloth, hair or wings": "薄い布、髪、翼によくあります",
    "Look at every part before you print": "印刷前に全パーツを確認",
    "Shape lost: about {}% of the surface is not in the parts. Look before you print": "形が失われました：表面の約 {}% がパーツにありません。印刷前に確認してください",
    "{}. {}": "{}。{}",
    # result box when Split to fit stopped (stored lines)
    "Parts of the model overlapped, so Click Cuts split a watertight copy": "モデルの一部が重なっていたので、Click Cuts はウォータータイトなコピーを分割しました",
    "Select the model first": "先にモデルを選択してください",
    "Wrong unit? Type the Print size above": "単位違い？上のプリントサイズを入力",
    "or use Convert to mm in More settings": "または詳細設定の「mmに変換」",
    "The model is open and could not be made watertight. Try a larger voxel size":
        "モデルが開いていて、ウォータータイトにできませんでした。ボクセルサイズを大きくしてください",
    "No plan: check the unit or pick a bigger printer": "計画できません：単位を確認するか、大きいプリンターを選んでください",
    "No pieces came out: parts of the model overlap": "パーツができません：モデルの一部が重なっています",
    "Click Make watertight (More settings)": "「ウォータータイトにする」を押して（詳細設定）",
    "then Split to fit again": "もう一度「ベッドに合わせて分割」",
    "No pieces came out: parts of the model overlap. Click Make watertight (More settings), then Split to fit again":
        "パーツができません：モデルの一部が重なっています。「ウォータータイトにする」（詳細設定）を押して、もう一度「ベッドに合わせて分割」",
    "Split did not work: {}": "分割できませんでした：{}",
    "see the info log": "情報ログを見てください",
    "No pieces came out": "パーツができません",
    "{}{}. {}": "{}{}。{}",
    "{}. ": "{}。",
    "Too big: {} mm": "大きすぎます：{} mm",
    "About {:.0f} times your bed": "ベッドの約 {:.0f} 倍",
    "Scale it down (S)": "縮小する（S）",
    "or pick a bigger printer": "または大きいプリンターを選ぶ",
    # check line per piece
    "too big": "大きすぎ",
    "not watertight": "ウォータータイトでない",
    "wall {:.1f}": "壁 {:.1f}",
    ", ": "、",
    # Make watertight
    "Make watertight": "ウォータータイトにする",
    "Make a watertight copy: first only the holes are closed, the model keeps its detail. If that is not enough, a voxel remesh. The original is kept, hidden":
        "ウォータータイトなコピーを作ります。まず穴だけを閉じ、モデルの細部はそのままです。足りないときはボクセルリメッシュ。元のモデルは非表示で残ります",
    "Make watertight failed ({} bad edges). Try a larger voxel size.": "ウォータータイトにできませんでした（不良エッジ {} 本）。ボクセルサイズを大きくしてください。",
    "{} would need {:.0f} voxels across (limit {}). Check the unit of the scene (Convert to mm) or use a bigger voxel size":
        "{} はボクセルが {:.0f} 個必要です（上限 {}）。シーンの単位を確認する（mmに変換）か、ボクセルサイズを大きくしてください",
    "{}: {}, {:,} faces": "{}：{}、{:,} 面",
    # properties: names and tooltips
    "Printer": "プリンター",
    "Your printer. Split to fit cuts the model to fit its build volume": "お使いのプリンター。「ベッドに合わせて分割」は造形サイズに収まるようにモデルを切ります",
    "Material": "素材",
    "Your filament or resin. Each material starts at its own clearance (Resin 0.10, PLA 0.20, PETG and ABS 0.25, TPU 0.30 mm) until you save a fit test. The clearance that fits is remembered per printer and material":
        "お使いのフィラメントかレジン。フィットテストを保存するまで、素材ごとのクリアランス（レジン 0.10、PLA 0.20、PETG と ABS 0.25、TPU 0.30 mm）から始めます。合ったクリアランスはプリンターと素材ごとに記憶されます",
    "Build width of your printer in millimeters": "プリンターの造形幅（mm）",
    "Build depth of your printer in millimeters": "プリンターの造形奥行き（mm）",
    "Build height of your printer in millimeters": "プリンターの造形高さ（mm）",
    "Margin (mm)": "余白（mm）",
    "Keep this much room free on every side of the bed": "ベッドの四方にこれだけ余白を残します",
    "Joint": "接合",
    "What holds the pieces together": "パーツをつなぐもの",
    "Pins": "ピン",
    "Printed pins in holes on both sides of every cut. A face with room for one pin gets a D-pin (one flat side), so the part cannot spin around the pin":
        "切断面の両側の穴に入れる、プリントしたピン。ピン1本分の広さしかない面にはDピン（片側が平ら）が付き、パーツがピンのまわりで回りません",
    "Magnets": "マグネット",
    "A hole for a disc magnet on both sides of every cut. Magnets are not included": "切断面の両側に円形マグネット用の穴。マグネットは付属しません",
    "Magnet (mm)": "マグネット（mm）",
    "Diameter x thickness of your disc magnets. The hole gets the clearance on the diameter and 0.3 mm extra depth for glue":
        "円形マグネットの直径 x 厚さ。穴は直径にクリアランスが加わり、接着剤のために深さが 0.3 mm 深くなります",
    "Disc magnet {:g} mm across, {:g} mm thick": "円形マグネット 直径 {:g} mm、厚さ {:g} mm",
    "Pin diameter (mm)": "ピンの直径（mm）",
    "Diameter of the pins. Holes get the clearance on top": "ピンの直径。穴にはクリアランスが加わります",
    "Clean cuts": "きれいな切断位置",
    "Move the planned cuts to a better spot where the bed leaves room: narrow places, short seams and as few loose chunks as possible. Off: cuts at equal distances":
        "ベッドに余裕があるとき、切断をよりよい位置へ動かします：細い所、短い継ぎ目、離れたかけらをできるだけ少なく。オフ：等間隔で切断",
    "One solid part per number": "番号ごとに一つのパーツ",
    "A cut can leave loose chunks, like the tip of an ear. On: such a chunk stays on its neighbor when they fit the bed together, or becomes a part with its own number and pins. Off: loose chunks in one cell share one number":
        "切断すると、耳の先のような離れたかけらが残ることがあります。オン：隣のパーツと一緒にベッドに収まるならつないだまま、収まらないなら番号とピン付きの別パーツにします。オフ：同じ区画のかけらは同じ番号になります",
    "Piece {}: has a bit that touches nothing, it was already loose in your model": "パーツ {}：どこにも触れていないかけらがあります。元のモデルで最初から離れていました",
    "Piece {}: left out {}, engraving it would damage the part": "パーツ {}：{} は形を壊さずに彫れないため省きました",
    "The size of the model changed, so your cuts were planned again": "モデルのサイズが変わったため、切断面を計画し直しました",
    "With your cuts the parts would not fit the printer, so the cuts were planned again": "今の切断面ではパーツがプリンターに収まらないため、切断面を計画し直しました",
    "Piece {}: a part of the model got lost while cutting. Use Make watertight, then Split again": "パーツ {}：切断中にモデルの一部が失われました。「閉じたコピーを作る」のあと、もう一度「分割」してください",
    "Piece {}: touches no other piece, it was already loose in your model": "パーツ {}：ほかのパーツに触れていません。元のモデルで既に離れていました",
    "No rod fits, try a shorter or thinner one": "棒が入る場所がありません。短いか細いものを試してください",
    "No magnet fits, try a smaller one": "磁石が入る場所がありません。小さいものを試してください",
    "Smaller pins on small faces": "小さい面には細いピン",
    "Use a smaller pin (down to 3 mm) where the default does not fit": "標準のピンが入らない所では細いピン（3 mm まで）を使います",
    "Pin length (mm)": "ピンの長さ（mm）",
    "Total length of a pin. Each hole is half this deep plus 0.3 mm": "ピン全体の長さ。各穴の深さはその半分 + 0.3 mm",
    "Clearance (mm)": "クリアランス（mm）",
    "Gap between pin and hole on every side, in millimeters. Magnet holes get this gap on the diameter (half on each side)":
        "ピンと穴のすき間（片側、mm）。マグネット穴は直径にこのすき間が加わります（片側は半分）",
    "Min. wall (mm)": "最小の壁（mm）",
    "Keep at least this much material around every hole": "すべての穴のまわりに最低これだけの厚みを残します",
    "Engrave numbers": "番号を刻印",
    "Engrave the piece number and its neighbor on every cut face, for example 3-5 on piece 3 where it meets piece 5":
        "各切断面にパーツ番号と隣の番号を刻印します。たとえばパーツ 3 がパーツ 5 と接する面に 3-5",
    "Depth (mm)": "深さ（mm）",
    "How deep the numbers go into the cut face": "番号を切断面に彫る深さ",
    "Voxel (mm)": "ボクセル（mm）",
    "Voxel size for Make watertight in millimeters": "「ウォータータイトにする」のボクセルサイズ（mm）",
    "Format": "形式",
    "One binary STL file per piece, in millimeters": "パーツごとにバイナリSTLファイルを1つ（mm）",
    "3MF in millimeters: one file with every piece laid out on beds, or one file per piece":
        "mm の3MF：すべてのパーツをベッドに並べた1ファイル、またはパーツごとに1ファイル",
    "One file, laid out on beds": "1ファイル、ベッドに並べる",
    "Write one 3MF with every piece and pin plate laid out on the bed of your printer, with a next bed beside it when they do not all fit. Off: one 3MF per piece":
        "すべてのパーツとピンのプレートをプリンターのベッドに並べた3MFを1つ書き出します。収まらないときは隣に次のベッド。オフ：パーツごとに3MFを1つ",
    "Folder": "フォルダー",
    "Folder for the exported files. Empty: click_cuts folder next to the .blend": "書き出すファイルのフォルダー。空欄：.blend の隣の click_cuts フォルダー",
    "Lay parts flat": "パーツを平らに置く",
    "Write README.txt": "README.txt を書き出す",
    "README.txt not written: {}": "README.txt を書き出せませんでした: {}",
    "Turn every piece so a cut face lies on the bed, only if it still fits the printer. Otherwise the piece keeps its own way up. Pins and fit test stay as they are":
        "プリンターに収まる場合だけ、切断面がベッドに接するように各パーツの向きを変えます。収まらないときは元の向きのまま。ピンとフィットテストはそのままです",
    "Exploded view": "分解表示",
    "Show the pieces a little apart, only in the viewport. The export uses the real position": "ビューポートだけでパーツを少し離して表示します。書き出しは本当の位置を使います",
    "Colors": "色",
    "Per piece": "パーツごと",
    "Every piece its own color, neighbors never the same. Pins in gold. Replaces materials on the pieces":
        "パーツごとに別の色、隣どうしは同じ色になりません。ピンは金色。パーツのマテリアルを置き換えます",
    "Check": "チェック",
    "Green fits, orange thin wall, red needs attention": "緑は収まる、オレンジは壁が薄い、赤は要確認",
    "Model": "モデル",
    "The model the cuts belong to": "切断が属するモデル",
    "More settings": "詳細設定",
    "Printer margin, cuts, pins, fit test, check and export": "プリンターの余白、切断、ピン、フィットテスト、チェックと書き出し",
    "Position": "位置",
    "Where the cut lies along its axis, in mm (drag or type, G also works)": "軸に沿った切断の位置（mm、ドラッグか入力、G も使えます）",
    "Print size": "プリントサイズ",
    "Longest side of the model in mm. Type the size you want to print, the model scales evenly to it. Then press Split to fit":
        "モデルの一番長い辺（mm）。プリントしたいサイズを入力すると、モデルが均等に拡大縮小します。そのあと「ベッドに合わせて分割」を押します",
    "Wrong unit": "単位違い",
    "Custom size": "サイズを入力",
    "Type your own build volume": "造形サイズを自分で入力",
    "{} mm": "{} mm",
    "{:,.0f} mm (about {:,.0f} m)": "{:,.0f} mm（約 {:,.0f} m）",
    "{:,.0f} mm (about {:g} m)": "{:,.0f} mm（約 {:g} m）",
    # materials
    "Flexible filament": "柔らかいフィラメント",
    "Resin": "レジン",
    "Resin printer": "レジンプリンター",
    "Other": "その他",
    "Any other material": "そのほかの素材",
    # operators: names and tooltips
    "Cut the selected model into pieces that fit your printer, with pins, holes and numbers, in one click (makes a watertight copy first when the model is open)":
        "選択したモデルを、ピン、穴、番号付きでプリンターに収まるパーツにワンクリックで分割します（モデルが開いているときは先にウォータータイトなコピーを作ります）",
    "Split to fit (Click Cuts)": "ベッドに合わせて分割（Click Cuts）",
    "Cut the selected model into pieces that fit your printer, with pins, holes and numbers, and open the Click Cuts tab in the sidebar":
        "選択したモデルを、ピン、穴、番号付きでプリンターに収まるパーツに分割し、サイドバーの Click Cuts タブを開きます",
    "Select your model first: click it in the viewport, then right-click it": "先にモデルを選択：ビューポートでクリックしてから右クリック",
    "{}: use Object > Convert > Mesh first": "{}：先に オブジェクト > 変換 > メッシュ を使ってください",
    "Place cut planes so every piece fits on the bed, with as few pieces as possible": "すべてのパーツがベッドに収まり、パーツ数ができるだけ少なくなるように切断面を置きます",
    "Add cut": "切断を追加",
    "Add a cut plane through the middle of the model along this axis": "この軸に沿ってモデルの真ん中に切断面を追加します",
    "Remove cut": "切断を削除",
    "Remove this cut plane": "この切断面を削除します",
    "Cut the model along the cut planes into pieces with pin holes and engraved numbers": "切断面に沿って、ピン穴と刻印番号付きのパーツに分割します",
    "Export": "書き出し",
    "Write every piece and the pins as STL or 3MF files in millimeters": "すべてのパーツとピンを mm の STL か 3MF ファイルに書き出します",
    "Convert to mm": "mmに変換",
    "Set the scene unit scale so the model measures between 10 and 3000 mm. The model does not change":
        "モデルが 10 から 3000 mm になるようにシーンの単位スケールを設定します。モデル自体は変わりません",
    "Animate the pieces flying in to their place, with a camera and a light, 9:16 for a Short. Press Space to play, Ctrl+F12 to render. The export keeps the real position":
        "パーツが飛んできて元の位置に収まるアニメーションを、カメラとライト付きで作ります（9:16、ショート動画用）。スペースで再生、Ctrl+F12 でレンダリング。書き出しは本当の位置のままです",
    "Make fit test": "フィットテストを作る",
    "A small block with your pin on 4 clearances (engraved) plus 4 pins. Print it and pick the clearance where the pin slides in by hand without wobble":
        "自分のピンを4つのクリアランス（刻印付き）で入れる小さなブロックと、ピン4本。プリントして、ピンが手で入り、ぐらつかないクリアランスを選びます",
    "This one fits": "これが合う",
    "Use this clearance and remember it for this printer and material": "このクリアランスを使い、このプリンターと素材用に記憶します",
    "Export fit test": "フィットテストを書き出す",
    "Write the fit test block and its pins as STL or 3MF files in millimeters": "フィットテストのブロックとピンを mm の STL か 3MF ファイルに書き出します",
    "Drag a line across the active piece where you want to cut it. The cut goes along the line, straight away from you, and only as wide as the line. Then press Cut piece":
        "切りたい場所で、アクティブなパーツを横切る線をドラッグします。切断は線に沿って奥へまっすぐ、線の幅だけです。そのあと「パーツを切る」を押します",
    "Add a cut plane for the active piece that you can move (G), turn (R) and scale (S). It only cuts what lies inside its rectangle, on the side its arrow (local Z) points to":
        "アクティブなパーツに、移動（G）、回転（R）、拡大縮小（S）できる切断面を追加します。四角の内側で、矢印（ローカルZ）が向く側だけを切ります",
    "Cut the piece in two along the free cut, with pins and numbers, only inside the rectangle": "自由切断に沿って、四角の内側だけ、ピンと番号付きでパーツを2つに切ります",
    "Cut off the other part: turns the free cut half a turn, so the arrow and the lit part change side":
        "反対側を切り離します。自由切断を半回転させ、矢印と光る部分が反対側になります",
    "Watch Draw cut": "線で切断の動画を見る",
    "Watch Draw cut (short video)": "線で切断の動画を見る（短い動画）",
    # fit test box
    "Fit test: print this first": "フィットテスト：最初にプリント",
    "Saved for this printer: {:.2f} mm": "このプリンター用に保存済み：{:.2f} mm",
    "Use saved {:.2f} mm": "保存した {:.2f} mm を使う",
    "Start value for {}:": "{} の初期値：",
    "print the fit test to be sure": "確実にするにはフィットテストをプリント",
    "Make fit test ({} to {} mm)": "フィットテスト（{}～{} mm）",  # short: fits the button
    "Export fit test ({})": "フィットテストを書き出す（{}）",
    "Printed? Click the one that fits:": "プリントしたら、合うものをクリック：",
    "Saved clearances": "保存したクリアランス",
    "No saved clearances yet. Print a fit test (sidebar, step 3).": "保存したクリアランスはまだありません。フィットテストをプリントしてください（サイドバー、3）。",
    "{} + {}: {:.2f} mm": "{} + {}：{:.2f} mm",
    "Fit test made: {:g} mm pin, clearances {} mm": "フィットテストを作りました：ピン {:g} mm、クリアランス {} mm",
    "The fit test block is not watertight": "フィットテストのブロックがウォータータイトではありません",
    "Make the fit test first": "先にフィットテストを作ってください",
    "Clearance {:.2f} mm saved for {} + {}": "クリアランス {:.2f} mm を {} + {} 用に保存しました",
    "{} {} files in {}": "{1} ファイル {0} 個：{2}",
    "This Blender has no STL export (needs 4.2 or newer)": "この Blender には STL 書き出しがありません（4.2 以降が必要）",
    # Split, plan and export messages
    "Split the model first": "先にモデルを分割してください",
    "{} pieces, {} cuts. Move a cut with G if you like.": "{} パーツ、切断 {} か所。G で切断を動かせます。",
    " Only {} is planned: {} other selected objects are not part of it": " 計画したのは {} だけです。ほかに選択した {} 個のオブジェクトは含まれません",
    "No plan found: the model has no points": "計画できません：モデルに頂点がありません",
    "{} pieces, holes for {} magnets of {} mm": "{0} パーツ、{2} mm のマグネット穴 {1} 個",
    "{} pieces, {} pins": "{} パーツ、ピン {} 本",
    ", {} need attention": "、{} 個は要確認",
    ", all fit": "、すべて収まります",
    ". {} notes in the panel": "。パネルに注意 {} 件",
    "{} is not watertight ({} bad edges). Use Make watertight first.": "{} はウォータータイトではありません（不良エッジ {} 本）。先に「ウォータータイトにする」を使ってください。",
    "These cuts make {} cells (limit {}). Remove cuts or plan again": "この切断では {} 区画になります（上限 {}）。切断を減らすか、もう一度計画してください",
    "No pieces came out of {}: parts of it overlap. Use Make watertight, then Split again": "{} からパーツができません：一部が重なっています。「ウォータータイトにする」を使ってから、もう一度分割してください",
    "Piece {}: the number {} could not be made as a closed shape and was left out": "パーツ {}：番号 {} を閉じた形にできなかったので省きました",
    "{} is {} mm, about {:.0f} times as long as your bed ({} mm): that needs at least {:,} pieces (limit {}). Scale it down (S) or pick a bigger printer":
        "{0} は {1} mm で、ベッド（{3} mm）の約 {2:.0f} 倍の長さです。最低 {4:,} パーツ必要です（上限 {5}）。縮小する（S）か、大きいプリンターを選んでください",
    "{} is {}: no unit (mm, cm or m) makes that printable. Scale it yourself (S)": "{} は {} です。どの単位（mm、cm、m）でもプリントできません。自分で縮小してください（S）",
    "{} is {}, it looks {}{}. Open More settings and press Convert to mm, then Split to fit again":
        "{} は {} で、{}{}ようです。詳細設定を開いて「mmに変換」を押し、もう一度「ベッドに合わせて分割」",
    "{:,.0f} times too big": "{:,.0f} 倍大きすぎる",
    "{:,.0f} times too small": "{:,.0f} 倍小さすぎる",
    ": a {} model in a {} scene": "（{1} のシーンに {0} のモデル）",
    "Unit scale {:g}: the model now measures {} (was {})": "単位スケール {:g}：モデルは {} になりました（前は {}）",
    "No unit (mm, cm or m) gives a size between 10 and 3000 mm (now {}). Scale the model yourself.":
        "どの単位（mm、cm、m）でも 10 から 3000 mm になりません（今は {}）。自分でモデルを拡大縮小してください。",
    # notes per joint (shown under step 4)
    "{}: piece only {:.1f} mm thick here, {} needs {:.1f} mm. Glue this joint": "{}：ここはパーツの厚さが {:.1f} mm しかなく、{}には {:.1f} mm 必要です。この接合部は接着してください",
    "a magnet": "マグネット",
    "a pin": "ピン",
    "{}: no room for the number on a part of this face": "{}：この面の一部に番号を入れる余地がありません",
    "Cut {}-{}": "切断 {}-{}",
    "too small for a magnet: the face is {:.1f} mm across, a {} needs {:.1f} mm with {:.1f} mm wall. Glue this joint or pick a smaller magnet":
        "マグネットには小さすぎます：面の幅は {0:.1f} mm、{1} には壁 {3:.1f} mm 込みで {2:.1f} mm 必要です。この接合部は接着するか、小さいマグネットを選んでください",
    "no safe spot for a magnet: the wall around the hole would be under {:.1f} mm or it would hit another hole. Glue this joint or pick a smaller magnet":
        "マグネットを置ける安全な場所がありません：穴のまわりの壁が {:.1f} mm 未満になるか、ほかの穴に当たります。この接合部は接着するか、小さいマグネットを選んでください",
    "too small for a pin: the face is {:.1f} mm across, a {:g} mm pin needs {:.1f} mm. Glue this joint":
        "ピンには小さすぎます：面の幅は {:.1f} mm、{:g} mm のピンには {:.1f} mm 必要です。この接合部は接着してください",
    "no safe spot for a pin: a hole here would break out of the model or hit another pin. Glue this joint":
        "ピンを置ける安全な場所がありません：ここに穴を開けるとモデルの外に出るか、ほかのピンに当たります。この接合部は接着してください",
    "{} mm magnet": "{} mm マグネット",
    # red pieces at export
    "Piece {} needs attention: {}. Fix it or print at your own risk": "パーツ {} は要確認：{}。直すか、自己責任でプリントしてください",
    "Pieces {} need attention: {}. Fix them or print at your own risk": "パーツ {} は要確認：{}。直すか、自己責任でプリントしてください",
    "wall {:.1f} mm at a hole": "穴の壁 {:.1f} mm",
    "red in the check": "チェックで赤",
    " and ": "と",
    # export lines
    "{} part": "{} パーツ",
    "{} parts": "{} パーツ",
    " and {} pin plate": "とピンのプレート {} 枚",
    " and {} pin plates": "とピンのプレート {} 枚",
    " on {} beds": "、ベッド {} 枚",
    ", all on one bed": "、すべて1枚のベッドに",
    "Part {}": "パーツ {}",
    "{} fits no empty bed, on its own bed": "{} は空いたベッドに収まらないので、専用のベッドに",
    "{} fit no empty bed, on their own bed": "{} は空いたベッドに収まらないので、専用のベッドに",
    "a temporary folder: ": "一時フォルダー：",
    "{}: {} in {}": "{}：{}（{}）",
    ". Save your .blend (Ctrl+S) and export again to get it next to it": "。.blend を保存（Ctrl+S）してもう一度書き出すと、その隣に保存されます",
    "{} {} files in a temporary folder: {}. Save your .blend (Ctrl+S) and export again to get them next to it":
        "{1} ファイル {0} 個を一時フォルダーに：{2}。.blend を保存（Ctrl+S）してもう一度書き出すと、その隣に保存されます",
    "Saves next to the .blend": ".blend の隣に保存",
    "Saves to a temporary folder": "一時フォルダーに保存",
    # clip
    "Assemble clip: {} parts, {:.1f} s, 1080 x 1920. Space plays it, Ctrl+F12 renders the video":
        "組み立て動画：{} パーツ、{:.1f} 秒、1080 x 1920。スペースで再生、Ctrl+F12 で動画をレンダリング",
    # follow the shape (1.1.26)
    "Follow the shape": "形に沿わせる",
    "For Draw cut and Free cut. Off: the cut is flat. On: the seam looks for the grooves of the model near the cut, like the edge of a belt or a collar, so it shows less. One body part at a time":
        "「線で切断」と「自由切断」用。オフ：平らに切断。オン：ベルトや襟の縁など、切断の近くにあるモデルの溝に継ぎ目を通すので目立ちにくくなります。一度に体の一か所ずつ",
    "Reach (mm)": "探す範囲（mm）",
    "How far the seam may go from the cut plane, to both sides. More reach finds grooves farther away, but the cut face gets steeper":
        "継ぎ目が切断面から両側へ離れてよい距離。大きくすると遠くの溝も見つかりますが、切断面の傾きが急になります",
    "Show seam": "継ぎ目を表示",
    "Seam shown: Cut piece uses it": "継ぎ目を表示中：この線で切ります",
    "Find the seam that follows the shape near the free cut and show it on the piece, before you cut":
        "自由切断の近くで形に沿う継ぎ目を探し、切る前にパーツの上に表示",
    "The line shows the seam, the lit part comes off. Press Cut piece, or move the plane and press Show seam":
        "線が継ぎ目で、光る部分が切り離されます。「パーツを切る」、または面を動かして「継ぎ目を表示」",
    " (with {:.0f} mm reach: more did not work here)": "（範囲 {:.0f} mm：ここではこれ以上広げられませんでした）",
    "The seam can't follow the shape of {} here: {}. Move the plane or switch off Follow the shape":
        "ここでは継ぎ目を {} の形に沿わせられません：{}。面を動かすか、「形に沿わせる」をオフにしてください",
    "it finds no closed line around this part. Scale the plane up (S) so it goes around the whole part, or give it more reach":
        "この部分を一周する線が見つかりません。面を拡大（S）して全体を囲むか、範囲を広げてください",
    "the shape hangs over the seam here (like a chin over a neck), so the parts would not slide together":
        "形が継ぎ目の上に張り出している（首の上のあごなど）ため、パーツを差し込めません",
    "the part does not come loose along the seam": "継ぎ目に沿ってパーツが離れません",
    "loose chunks would come off along the seam": "継ぎ目に沿って小さなかけらが出ます",
    "Cut {}-{} is curved: these parts can't lie flat on that face and may need supports":
        "切断 {}-{} は曲面です：この面を下にして平らに置けないため、サポートが必要になることがあります",
    # free cut and Draw cut
    "Free cut": "自由切断",
    "Drag the line all the way across the piece: Draw cut again, with the line past both edges": "パーツの端から端まで線をドラッグしてください：両端の外まで線を引いて、もう一度「線で切断」",
    "comes off": "切り離す",
    "The free cut does not go through {}. Move it (G) so it crosses the piece": "自由切断が {} を通っていません。パーツを横切るように動かしてください（G）",
    "The free cut goes through a {} hole of {} (to piece {}). Move it at least {:.1f} mm away from the hole":
        "自由切断が {1} の{0}穴（パーツ {2} へ）を通っています。穴から {3:.1f} mm 以上離してください",
    "magnet": "マグネット",
    "pin": "ピン",
    "Draw cut: click and drag a line across the piece   Esc: cancel": "線で切断：パーツを横切る線をクリックしてドラッグ   Esc：キャンセル",
    "Cut placed: the lit part comes off. Press Cut piece, or Flip side for the other part": "切断を置きました：光る部分が切り離されます。「パーツを切る」、または反対側なら「反対側にする」",
    "Move (G), turn (R) and scale (S) the free cut, then Cut piece": "自由切断を移動（G）、回転（R）、拡大縮小（S）して、「パーツを切る」",
    "holes for {} magnets": "マグネット穴 {} 個",
    # rods (#1166)
    "Rods": "ロッド",
    "A hole on both sides of every cut for a rod you buy: metal rod, wooden dowel or carbon tube. Stronger than a printed pin for long props. Rods are not included":
        "切断面の両側に、市販のロッド（金属棒、木製ダボ、カーボンパイプ）用の穴。長い小道具ではプリントしたピンより丈夫です。ロッドは付属しません",
    "Rod diameter (mm)": "ロッドの直径（mm）",
    "Diameter of your rod or dowel. The hole gets the clearance on the diameter": "ロッドまたはダボの直径。穴にはクリアランスが直径に加わります",
    "Rod length (mm)": "ロッドの長さ（mm）",
    "Length of each rod. Each hole is half this deep plus 0.3 mm for glue": "ロッド 1 本の長さ。各穴の深さはその半分に接着剤用の 0.3 mm を足したものです",
    "Rods: clearance on the diameter": "ロッド：クリアランスは直径に",
    "{} pieces, holes for {} rods of {} mm": "{0} パーツ、{2} mm のロッド穴 {1} 本分",
    "{} rods of {} mm (rods not included)": "ロッド {} 本 {} mm（ロッドは付属しません）",
    "{} rods {} mm": "ロッド {} 本 {} mm",
    "holes for {} rods": "ロッド穴 {} 本分",
    "{} mm rod": "{} mm ロッド",
    "a rod": "ロッド",
    "rod": "ロッド",
    "too small for a rod: the face is {:.1f} mm across, a {} needs {:.1f} mm with {:.1f} mm wall. Glue this joint or pick a thinner rod":
        "ロッドには小さすぎます：面の幅は {0:.1f} mm、{1} には壁 {3:.1f} mm 込みで {2:.1f} mm 必要です。この接合部は接着するか、細いロッドを選んでください",
    "no safe spot for a rod: the hole would break out of the model, hit another hole or leave under {:.1f} mm wall. Glue this joint or pick a thinner or shorter rod":
        "ロッドの安全な位置がありません：穴がモデルから突き出るか、他の穴に当たるか、壁が {:.1f} mm 未満になります。この接合部は接着するか、細いまたは短いロッドを選んでください",
    "{} pins": "ピン {} 本",
    "Piece {} and new piece {}, {}": "パーツ {} と新しいパーツ {}、{}",
    ", check the red piece": "、赤いパーツを確認してください",
    "The other part comes off now. Press Cut piece": "反対側が切り離されるようになりました。「パーツを切る」を押してください",
    "The free cut is too small: scale it up (S) so it covers the part you want to cut off": "自由切断が小さすぎます：切り離したい部分を覆うように拡大してください（S）",
    "The free cut box touches {} at its side ({:.1f} mm2). Scale the plane up (S) so it goes around the whole part, or turn it":
        "自由切断の四角の側面が {} に触れています（{:.1f} mm2）。部分全体を囲むように面を拡大する（S）か、回転させてください",
    "Drag a longer line across the piece": "パーツを横切る、もっと長い線をドラッグしてください",
    # review question after the 3rd good result
    "Rate": "評価する",
    "Later": "あとで",
    "Never": "今後表示しない",
    "Open the {} page in your browser to leave a rating": "ブラウザーで {} のページを開いて評価します",
    "Ask again after {} more good results": "あと {} 回うまくいったら、もう一度聞きます",
    "Don't ask again": "今後表示しない",
    "Enjoying {}?": "{} は気に入りましたか？",
    "A short rating helps other makers find it.": "短い評価で、ほかの作り手が見つけやすくなります。",
    "Rate on {} (opens browser)": "{} で評価する（ブラウザーが開きます）",
    # #1094: Load web tool settings (zip or json from dortus.com/tools/split/)
    "Load web tool settings": "Webツールの設定を読み込む",
    "Pick the zip (or click_cuts_settings.json) from the free split tool on dortus.com. Fills in your printer, print size and clearance, so Split to fit starts where the web tool stopped": "dortus.com の無料分割ツールの zip（または click_cuts_settings.json）を選びます。プリンター、印刷サイズ、クリアランスが入力され、ベッドに合わせて分割を Webツールの続きから始められます",
    "Web tool settings loaded": "Webツールの設定を読み込みました",
    "Loaded: {}, {:.2f} mm clearance": "読み込み：{}、クリアランス {:.2f} mm",
    ", {} at {:.0f} mm": "、{} を {:.0f} mm に",
    "This is not a web tool settings file": "Webツールの設定ファイルではありません",
    "This settings file has no printer or clearance in it": "この設定ファイルにはプリンターもクリアランスもありません",
    "No click_cuts_settings.json in this zip. Split again on dortus.com/tools/split/": "この zip には click_cuts_settings.json がありません。dortus.com/tools/split/ でもう一度分割してください",
    "File not found": "ファイルが見つかりません",
    # 1.1.20: inner bosses for thin walls. The boss line must not end on a bare "本": is_info() matches the tail
    # after the last {}, and "ピン {} 本" ends many other lines.
    "Thin walls: add inner bosses": "薄い壁：内側にボスを追加",
    "Where a wall is too thin for a pin (a helmet or armor shell of 2 or 3 mm), add a small boss on the inside of the wall at the cut, with the pin hole in it. Pins only, not magnets or rods. The outside stays as it is":
        "壁が薄くてピンが入らない所（2〜3 mm のヘルメットや鎧のシェル）では、切断面の壁の内側に小さなボスを付け、その中にピン穴を開けます。ピンのみで、マグネットやロッドには使えません。外側はそのままです",
    " ({} in inner bosses)": "（うち {} 本は内側のボス）",
    "{} pins ({} in inner bosses), {:.2f} mm clearance": "ピン {} 本（うち {} 本は内側のボス）、クリアランス {:.2f} mm",
    "{}: thin wall: {} pins in inner bosses": "{}：薄い壁のため、ピン {} 本を内側のボスに入れました",
    "Inner bosses left out: the model with bosses was not watertight ({} bad edges)":
        "内側のボスを省きました：ボス付きのモデルがウォータータイトではありませんでした（不正な辺 {} 本）",
}

_KONTEKSTEN = ("*", "Operator")  # labels use "*", operator names "Operator"; both, so every key is found
_KLAAR = {"ja_JP": {(k, en): ja for en, ja in JA.items() for k in _KONTEKSTEN}}


# English words after a count, for "1 pin" instead of "1 pins"
_VELD = re.compile(r"\{[^{}]*\}")
_EEN = [(re.compile(a), b) for a, b in (
    (r"( pin)s in inner bosses\b", r"\1 in an inner boss"), (r"( in) inner bosses\b", r"\1 an inner boss"),
    (r"( other selected object)s are\b", r"\1 is"), (r" need attention\b", " needs attention"), (r" fit the bed\b", " fits the bed"),
    (r"( (?:bad |magnet |more |\{\} )?(?:D-)?(?:pin|magnet|rod|part|piece|cut|hole|note|cell|edge|file))s\b", r"\1"))]


def enkelvoud(tekst, waarden):
    """The English template with the word after every {} that is exactly 1 in the singular."""
    uit, eind = "", 0
    for m, w in zip(_VELD.finditer(tekst), waarden):
        if m.start() < eind:
            continue
        uit += tekst[eind:m.end()]
        eind = m.end()
        if type(w) is int and w == 1:
            for patroon, een in _EEN:
                raak = patroon.match(tekst, eind)
                if raak:
                    uit, eind = uit + raak.expand(een), raak.end()
                    break
    return uit + tekst[eind:]


def t(tekst, *waarden):
    """Translated template (Japanese when Blender is Japanese), filled with the values like str.format."""
    try:
        import bpy
        uit = bpy.app.translations.pgettext_iface(tekst)
    except Exception:
        uit = tekst
    if waarden and uit == tekst:  # not translated: English
        uit = enkelvoud(tekst, waarden)
    return uit.format(*waarden) if waarden else uit


# Only through eigen(), not registered: "meter" in Blender's own Japanese menus must stay as Blender has it.
_ALLEEN_EIGEN = {"meter": "m"}


def eigen(tekst):
    """Our own Japanese word even where Blender has its own (Material is マテリアル in Blender, 素材 on BOOTH).
    Only when our translations are active, so English and other languages stay as they are."""
    try:
        import bpy
        if bpy.app.translations.pgettext_iface("Split to fit") != "Split to fit":
            return _ALLEEN_EIGEN.get(tekst, JA.get(tekst, tekst))
    except Exception:
        pass
    return tekst


def registreer():
    import bpy
    from .verbinders import MAGNETEN
    for k, d, dik in MAGNETEN:  # enum items of Magnet (mm), made from the list
        for ctx in _KONTEKSTEN:
            _KLAAR["ja_JP"][(ctx, f"Disc magnet {d:g} mm across, {dik:g} mm thick")] = JA["Disc magnet {:g} mm across, {:g} mm thick"].format(d, dik)
    try:
        bpy.app.translations.unregister(__package__)
    except Exception:
        pass
    bpy.app.translations.register(__package__, _KLAAR)


def afmelden():
    import bpy
    try:
        bpy.app.translations.unregister(__package__)
    except Exception:
        pass
