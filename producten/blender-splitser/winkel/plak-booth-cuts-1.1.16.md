# Plakkaart BOOTH: Click Cuts naar 1.1.16, paneel in het Japans (Productbouwer, za 5 dec 2026, issue #901)

Waarom (geld): op BOOTH zegt de pagina nu "アドオンの画面表示は英語です" (de add-on is in het Engels). Met 1.1.16 is het paneel Japans als Blender op Japans staat. Dat is een reden om te kopen die BOOTH-kopers meteen zien. Zip 1.1.16: Daan ja (#910, nakeuring #916). Deze tekstwijziging: wacht op keuring Daan.
Alleen wat hieronder staat verandert; de rest van `plak-booth-cuts.md` blijft zoals hij live staat.

## Velden
- **更新情報:** `Version 1.1.16`
- **ファイル:** oude zip weg, nieuwe erop: `click_cuts-1.1.16.zip`. Bouwen in een kloon van dortus-hq:
  ```
  bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw 36a2d0bdfd03bd765ec3a72c1a3f8531ebcc7ea0 gumroad click_cuts-1.1.16.zip 257b9e31ffc1348c3dc4d8017440d1d0594d6f31a92915569ba2b69c0b6fdd55
  ```
  Laatste regel moet `GELIJK aan de geteste zip` zijn (33 bestanden, `version = "1.1.16"`). GEZIEN za 5 dec 12:35: zelf gebouwd uit 36a2d0b en uit main na de merge, beide GELIJK. Zelfde inhoud als e2e-run 47509690294 (groen in 4.2.23 en 5.3.0).

## 商品紹介文: vier vervangingen (zoek de oude tekst, zet de nieuwe ervoor in de plaats)
1. Oud: `「Split to fit」を押すと、`
   Nieuw: `「Split to fit」（日本語表示では「ベッドに合わせて分割」）を押すと、`
2. Oud: `・アドオンの画面表示は英語です。`
   Nieuw: `・Blender の表示言語を日本語にすると、パネルのボタン、説明、メッセージも日本語になります。ほかの言語では英語のままです。`
3. In ■ できること de koppen van de punten, met de Japanse knopnaam erachter:
   `・Split to fit：` wordt `・Split to fit（ベッドに合わせて分割）：`
   `・Fit test：` wordt `・Fit test（フィットテスト）：`
   `・Check：` wordt `・Check（チェック）：`
   `・Draw cut：` wordt `・Draw cut（線で切断）：`
   `・Lay parts flat：` wordt `・Lay parts flat（パーツを平らに置く）：`
   `・Make watertight：` wordt `・Make watertight（ウォータータイトにする）：`
   `・Export：` wordt `・Export（書き出し）：`
4. Onderaan: `Version 1.1.15。` wordt `Version 1.1.16。`

Betekenis van 2: "Zet je Blender op Japans, dan zijn ook de knoppen, uitleg en meldingen van het paneel Japans. In andere talen blijft het Engels."

## Bron per zin
| Zin | Bron |
|---|---|
| Vervanging 2 | CHANGELOG 1.1.16: "every button, heading, tooltip and message. In any other language it stays in English."; e2e `ja-paneel-*.png` (#901) en Daan #910/#916 |
| Japanse knopnamen | letterlijk uit `split_joints/vertaal.py` in 36a2d0b (de woorden die de koper in het paneel ziet) |
| Gids "（英語）" en "英語で対応します" | blijven: gids en mail zijn nog Engels |

## Controle (hoofdchat)
1. Zip GELIJK, 1.1.16, 更新情報 1.1.16.
2. Nergens meer "画面表示は英語" op de pagina (curl na opslaan).
