# 14 · Click Cuts · BOOTH
**Pagina:** https://dortus.booth.pm/items/9304014
**Bewerken:** https://manage.booth.pm/items/9304014/edit (staat in onze documenten)
Geen moedertaalspreker heeft het Japans gelezen.
**Controle na opslaan** (vanuit deze map): `python -X utf8 controle.py 14`
**Terugdraaien:** zet per veld de tekst onder "Zoek" terug en sla op. Een zin over een koper komt nooit terug.

## 1. Nu, eerst

### 14.1 · Blender-versie
**Bron:** plaklijst 13.5 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・Blender 4.2以降。変更のたびに Blender 4.2 と 5.3 でテストしています。
```
**Wordt:**
```
・Blender 4.5以降で使ってください。Blender 4.2～4.4 にもインストールできますが、使わないでください。パーツどうしが重なり合ったモデルでは一部が失われることがあり、それでもパネルに「すべてベッドに収まります」と表示される場合があります。そこで一部が失われたモデルも、Blender 4.5 と 5.3 ではすべて残りました。新しい Blender は無料で、古いバージョンと並べてインストールできます。ただし、どのバージョンでも、マントやヘルメットのような厚みのない開いた面は消えることがあります。プリントの前に、各パーツを確認してください。Linux では blender.org の Blender を使ってください。Ubuntu のパッケージ版では正しく切断できません。
```

### 14.2 · Vraag over Blender-versies
**Bron:** plaklijst 13.6 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
A. 4.2以降です。
```
**Wordt:**
```
A. 4.5以降で使ってください。古い Blender で分割したモデルは、プリントする前に 4.5以降でもう一度分割してください。
```

### 14.3 · Punt "Check"
**Bron:** plaklijst 13.3 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・Check（チェック）：すべてのパーツが緑（収まる、ウォータータイト、穴のまわりの壁が十分）、オレンジ、赤のどれかで表示され、理由もわかります。
```
**Wordt:**
```
・Check（チェック）：すべてのパーツが緑（収まる、ウォータータイト、穴のまわりの壁が十分）、オレンジ、赤のどれかで表示され、理由もわかります。プリントの前に、各パーツを確認してください。テストした23モデルのうち15モデルで、少なくとも1つのパーツが2つ以上のばらばらのかたまりになりました。Click Cuts はこれを警告しません。
```

## 2. Nu, daarna

### 14.4 · Zin over Split to fit
**Bron:** plaklijst 13.1 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
切断面にはピン、ピン穴、刻印されたパーツ番号が付きます
```
**Wordt:**
```
切断面には、入る所にピン、ピン穴、刻印されたパーツ番号が付きます
```

### 14.5 · Punt "Export", van "すべてのパーツとピン" tot en met "書き出すこともできます。"
**Bron:** plaklijst 13.2 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
すべてのパーツとピンのプレートをプリンターのベッドに並べた3MFファイルを1つ書き出します。1枚に収まらないときは、ベッドを横に並べます。スライサーにはファイルを1つドラッグするだけです。パーツごとにSTLまたは3MFを1つずつ書き出すこともできます。
```
**Wordt:**
```
パーツごとに1つのSTLファイルを書き出します。
```

### 14.6 · Punt "Split to fit"
**Bron:** plaklijst 13.4 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
・Split to fit（ベッドに合わせて分割）：ボタンひとつで、選択したモデルをプリンターのベッドに収まるパーツに分割します。ピン、ピン穴、パーツ番号付きです。
```
**Wordt:**
```
・Split to fit（ベッドに合わせて分割）：ボタンひとつで、選択したモデルをプリンターのベッドに収まるパーツに分割します。入る所にピン、ピン穴、パーツ番号が付きます。
```

### 14.7 · Vraag over snelheid, één zin
**Bron:** plaklijst 13.7 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
Blender 4.2〜4.4 では同じデータで約3分かかります。
```
**Wordt:** weghalen, niets ervoor terug.

### 14.8 · Vraag over geheugen
**Bron:** plaklijst 13.8 (gekeurd: GOED) · **Ja van Thijs:** vraag 1
**Zoek:**
```
とても大きいモデル（300万面）では、Blender 4.2〜4.4 で約9 GB 必要です。Blender 5.3 では約5 GB です。メモリが8 GBなら、そのくらい大きいモデルには Blender 5.3 を使ってください。
```
**Wordt:**
```
とても大きいモデル（300万面）では、Blender 5.3 で約5 GB 必要です。
```
