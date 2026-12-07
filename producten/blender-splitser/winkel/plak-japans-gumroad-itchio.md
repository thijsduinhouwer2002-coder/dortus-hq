# Plakkaart: Japans blok onderaan Click Cuts op Gumroad en itch.io (Productbouwer, ma 7 dec 2026, issue #1037)

Waarom (geld): sinds 1.1.16 is het paneel Japans als Blender op Japans staat, en BOOTH heeft al een Japanse pagina (9304014). Wie uit Japan via X, YouTube of zoeken op Gumroad of itch.io landt, ziet daar alleen Engels en weet niet dat het paneel Japans spreekt. Dit blok zegt het in het Japans, met installatie, gids en een link naar BOOTH voor wie liever in yen betaalt. Verwachting: 0 tot 1 extra verkoop per maand (GOK).
Alle zinnen komen uit de gekeurde BOOTH-tekst (Daan ja #778, #890, #920) en de CHANGELOG; er is geen nieuwe bewering bij.
Status: wacht op keuring Daan. Daarna plakt de hoofdchat. Alleen toevoegen, niets op de pagina's weghalen.

## A. Gumroad (Click Cuts > Edit > Description), helemaal onderaan, na "Does it work with Click Joints Pro?"
Eerste regel als kop (H2 of vet), de rest als gewone alinea's:
```
日本語

Click Cuts は、大きなモデルをお使いのプリンターのベッドに収まるパーツに分割する Blender アドオンです。プリンターを選んで「Split to fit」（日本語表示では「ベッドに合わせて分割」）を押すと、切断面にピン、ピン穴、刻印されたパーツ番号が付きます。各パーツは、ベッドに収まり、閉じた（ウォータータイトな）メッシュで、穴のまわりの壁が十分なら緑に、そうでなければオレンジか赤になり、その理由が表示されます。

Blender の表示言語を日本語にすると（Edit > Preferences > Interface > Language）、パネルのボタン、説明、メッセージも日本語になります。ほかの言語では英語のままです。

Blender 4.2以降。変更のたびに Blender 4.2 と 5.3 でテストしています。

インストール：zipをダウンロードしたら、解凍せずに使います。Blenderで Edit > Preferences > Get Extensions > 右上の矢印 > Install from Disk を選び、zipを指定してください。3DビューポートでNキーを押し、「Click Cuts」タブを開きます。

使い方ガイド（英語）：https://dortus.com/click-cuts/?utm_source=gumroad&utm_medium=referral&utm_content=cuts-ja

円で購入したい方は BOOTH でも同じアドオンを販売しています：https://dortus.booth.pm/items/9304014?utm_source=gumroad&utm_medium=referral&utm_content=cuts-ja

質問はストアから、またはガイドの Support からどうぞ（英語で対応します）。
```

## B. itch.io (https://thijs-dortus.itch.io/click-cuts > Edit game > Description), helemaal onderaan, na "Version 1.1.17. GPL-3.0-or-later. Made by Dortus."
Zelfde blok, alleen de links en de laatste regel anders:
```
日本語

Click Cuts は、大きなモデルをお使いのプリンターのベッドに収まるパーツに分割する Blender アドオンです。プリンターを選んで「Split to fit」（日本語表示では「ベッドに合わせて分割」）を押すと、切断面にピン、ピン穴、刻印されたパーツ番号が付きます。各パーツは、ベッドに収まり、閉じた（ウォータータイトな）メッシュで、穴のまわりの壁が十分なら緑に、そうでなければオレンジか赤になり、その理由が表示されます。

Blender の表示言語を日本語にすると（Edit > Preferences > Interface > Language）、パネルのボタン、説明、メッセージも日本語になります。ほかの言語では英語のままです。

Blender 4.2以降。変更のたびに Blender 4.2 と 5.3 でテストしています。

インストール：zipをダウンロードしたら、解凍せずに使います。Blenderで Edit > Preferences > Get Extensions > 右上の矢印 > Install from Disk を選び、zipを指定してください。3DビューポートでNキーを押し、「Click Cuts」タブを開きます。

使い方ガイド（英語）：https://dortus.com/click-cuts/?utm_source=itchio&utm_medium=referral&utm_content=cuts-ja

円で購入したい方は BOOTH でも同じアドオンを販売しています：https://dortus.booth.pm/items/9304014?utm_source=itchio&utm_medium=referral&utm_content=cuts-ja

質問・不具合：thijs@dortus.com（英語で対応します）、またはこのページにコメントしてください。
```

## Wat er staat (Nederlands)
1. Click Cuts is een Blender-add-on die een groot model in delen knipt die op je printbed passen. Kies je printer en druk op Split to fit (in het Japans "ベッドに合わせて分割"): op de snijvlakken komen pennen, pengaten en een ingegraveerd nummer. Elk deel wordt groen als het past, dicht is en genoeg wand rond de gaten heeft, anders oranje of rood met de reden.
2. Zet je Blender op Japans (Edit > Preferences > Interface > Language), dan zijn ook de knoppen, uitleg en meldingen Japans. In andere talen blijft het Engels.
3. Blender 4.2 en nieuwer. Bij elke wijziging getest in Blender 4.2 en 5.3.
4. Installeren: zip niet uitpakken, Install from Disk, N, tabblad Click Cuts.
5. Gids (Engels).
6. Liever in yen betalen: dezelfde add-on staat ook op BOOTH.
7. Gumroad: vragen via de winkel of Support in de gids (wij antwoorden in het Engels), zoals de Engelse FAQ daar al zegt. itch.io: mail of een reactie op de pagina, zoals de Engelse HELP-regel daar.

## Bron per zin
| Zin | Bron |
|---|---|
| 1, eerste zin | BOOTH-naam "3Dプリント用にモデルをベッドに収まるパーツへ分割【Blenderアドオン】" (live, curl `booth.pm/ja/items/9304014.json` ma 7 dec 13:35, GEZIEN) |
| 1, rest | BOOTH alinea 2, letterlijk zoals live (zelfde curl, GEZIEN); bron daarvan de Gumroad-tekst (`plak-booth-cuts.md`) |
| 2 | BOOTH ■ できること, live regel na #920 (GEZIEN); menupad uit CHANGELOG 1.1.16; Japans paneel in de e2e met `ja_JP` (`e2e/scherm_paneel.py`, Daan #910/#916) |
| 3 | BOOTH ■ できること laatste regel; workflow `click-cuts-uitgave.yml`: "groen in Blender 4.2.23 en 5.3.0" |
| 4 | BOOTH ■ インストール, letterlijk (Daan ja #839, #890) |
| 5 | BOOTH gidsregel, met eigen utm_source |
| 6 | Nieuwe zin. Prijs niet genoemd (BOOTH ¥3.000, Gumroad $19, GEZIEN curl ma 7 dec), dus hij veroudert niet bij een prijswijziging |
| 7 Gumroad | live Gumroad FAQ: "through the store (or see Support in the guide)" (curl ma 7 dec, GEZIEN); "英語で対応します" uit BOOTH |
| 7 itch.io | live itch HELP-regel "mail thijs@dortus.com or leave a comment below" (curl ma 7 dec, GEZIEN); bedrijfsadres, geen persoonsadres |
| Knopnaam ベッドに合わせて分割 | `split_joints/vertaal.py` regel 14 |

Nergens: AI, "print tested", プリント済み, iets over passen of klikken van de pennen. "テスト" alleen over Blender-versies.

## Controle na plakken (hoofdchat, met curl, geen browser op Gumroad)
```
curl -s https://duinhouwer8.gumroad.com/l/click-cuts.json | grep -c "ベッドに合わせて分割"   # 1 of meer
curl -s https://duinhouwer8.gumroad.com/l/click-cuts.json | grep -o "utm_source=gumroad&amp;utm_medium=referral&amp;utm_content=cuts-ja" | head -1
curl -s https://thijs-dortus.itch.io/click-cuts | grep -c "ベッドに合わせて分割"             # 1 of meer
curl -s https://thijs-dortus.itch.io/click-cuts | grep -c "utm_source=itchio"
```
Als Gumroad de Japanse tekens als `&#...;` toont: zoek dan op `Click Cuts は` na `python3 -c "import html,sys;print(html.unescape(sys.stdin.read()))"`.
Daarna één regel onderaan `commercie/geplaatst.md`.

Meten: bezoek met `utm_content=cuts-ja` op dortus.com/click-cuts en op BOOTH (dashboard), verkopen op BOOTH.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
