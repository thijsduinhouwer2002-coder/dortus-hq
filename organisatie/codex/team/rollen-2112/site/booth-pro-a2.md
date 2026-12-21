# BOOTH Pro: A1, A2 en A6 weg (rol 6 Site, ma 21 dec 2026)

Pagina: https://dortus.booth.pm/items/9296907 (Click Joints Pro, ¥3,000). Plaatsen doet de hoofdchat in Chrome (BOOTH-beheer, de blokken van de productbeschrijving).

Bron: gelezen met curl op 21 dec 2026 (`curl -s -A "dortus-check" https://dortus.booth.pm/items/9296907`). De pagina-HTML toont elk blok twee keer (mobiel en desktop); in de editor staat elke zin één keer. De korte beschrijving (`booth.pm/ja/items/9296907.json`, veld description, 20 regels) bevat geen van deze zinnen.

Zelfde Japanse zinnen als op dortus.com (gekeurd in `ja-a2-keuring.md`, live sinds commit 9ea6bd6 in dortus-site):
- Slotzin A2: 「結果はモデルによって違います。一部の関節がスキップされることがあるので、警告が出ていなくても、プリントする前にすべての関節を確認してください。」
- A6: 「スキップされた関節は、自分で選んだ位置に手で入れてみることもできます。」

## Vervangtabel

| # | Blok | Oud (exact zoals live) | Telling live (HTML, mobiel + desktop) | Nieuw | Claimregel |
|---|---|---|---|---|---|
| 1 | ✨ できること｜Key Features｜주요 기능 | `・Figure from rig：リグを読み取って、全身の関節をボタンひとつで配置します。VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに関節が入りました。` | 2 | `・Figure from rig：リグを読み取って、ボタンひとつで関節を配置します。VRoidのサンプルアバター（高さ30 cm）では、9か所すべてに関節が入りました。結果はモデルによって違います。` | A1 ("whole figure in one click"), A3 (9 van 9 alleen met "results vary") |
| 2 | ✨ できること｜Key Features｜주요 기능 | `・入らない関節は、理由を表示してスキップします。` | 2 | `・一部の関節がスキップされることがあるので、警告が出ていなくても、プリントする前にすべての関節を確認してください。スキップされた関節は、自分で選んだ位置に手で入れてみることもできます。` | A2, A6 (「結果はモデルによって違います。」 staat al aan het eind van regel 1, drie regels hoger) |
| 3 | 使い方｜How to Use｜사용방법 | `5. 「Figure from rig」をクリック。一覧で、関節ごとの曲がる角度とスキップした理由を確認します。` | 2 | `5. 「Figure from rig」をクリック。一覧に、関節ごとの曲がる角度が表示されます。警告が出ていなくても、プリントする前にすべての関節を確認してください。` | A2 |
| 4 | 動作環境｜System Requirements｜동작 환경 | `・脚がくっついているフィギュア（ズボンなど）では、股関節は理由付きでスキップされます。` | 2 | `・脚がくっついているフィギュア（ズボンなど）では、股関節はスキップされることがあります。` | A2 |

Niet veranderd (mag volgens de claimlijst): regel 「結果はキャラクターごとに違います。VRoidのサンプルアバターでは9か所すべて、…両ひじの2か所でした。」 (testuitslagen, verleden tijd), de demo-zin 「入った関節・スキップした関節についての正直なメモ」, en 「リグがないときは、部位別ボタンで1か所ずつ置けます」 (gaat over de knoppen 部位別ボタン zonder rig, niet over een overgeslagen gewricht).

## Controle na plaatsen (curl)

`curl -s -A "dortus-check" https://dortus.booth.pm/items/9296907 | grep -c <zin>` per HTML-pagina:
- 「理由を表示してスキップ」: nu 2, daarna 0
- 「スキップした理由」: nu 2, daarna 0
- 「理由付きでスキップ」: nu 2, daarna 0
- 「全身の関節をボタンひとつ」: nu 2, daarna 0
- 「警告が出ていなくても」: nu 0, daarna 4 (2 zinnen, elk mobiel + desktop)
- 「手で入れてみることもできます」: nu 0, daarna 2

(grep -c telt regels; staan beide kopieën op één HTML-regel, tel dan met Python `str.count`. Gemeten met `str.count` op 21 dec.)

Na de keuring (booth-pro-a2-keuring.md, akkoord): Kan 1 letterlijk overgenomen in regel 4 (「スキップされることがあります」), zonder nakeuring.
