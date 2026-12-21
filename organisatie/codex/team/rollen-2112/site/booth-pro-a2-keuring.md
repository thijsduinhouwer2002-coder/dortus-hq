# Keuring BOOTH Pro A2 en click-joints-vroid-a2.patch, ma 21 dec 2026, Claude-taalkeurder
Wat ik keurde: `organisatie/codex/team/rollen-2112/site/booth-pro-a2.md` (vervangtabel BOOTH Pro, https://dortus.booth.pm/items/9296907) en `organisatie/codex/team/rollen-2112/site/click-joints-vroid-a2.patch` (https://dortus.com/click-joints/vroid/), tegen `claimlijst.md` (A1, A2, A3, A6, C1, C3, C5) en de al gekeurde Japanse zinnen in `ja-a2-keuring.md`.

Akkoord BOOTH: ja
Akkoord EN vroid-patch: ja

## Moet
Geen.

## Kan
1. BOOTH, regel 4 (動作環境): 「股関節はスキップされます」 zegt dat de heup altijd wordt overgeslagen. Eerlijker en veiliger: 「股関節はスキップされることがあります。」 (niet getoetst of het altijd gebeurt).
2. BOOTH, regel 3 (stap 5): de zin 「警告が出ていなくても、プリントする前にすべての関節を確認してください。」 staat na vervanging twee keer op de pagina (Key Features en stap 5). Niet fout, in een stappenlijst wel wat zwaar. Korter voor stap 5: 「一覧に、関節ごとの曲がる角度が表示されます。すべての関節を確認してから書き出します。」
3. BOOTH, openingsalinea (ook in de korte beschrijving van de JSON): 「肩と首にはボールジョイント…ひじとひざにはストッパー付きのヒンジが入ります。」 klinkt als vast resultaat. Geen A1-zin en de waarschuwing staat verderop, dus niet blokkerend. Wie het strak wil: 「…が入ります（結果はモデルによって違います）。」
4. BOOTH, Q&A 「使えるようになるまでお手伝いします」 belooft meer dan zeker is (oud, buiten deze tabel). Zachter: 「できるかぎりお手伝いします」.
5. BOOTH, 「Fit test strip…をプリントして、お使いのプリンターに合わせられます」: dit is de Pro-knop (B3 staat dat toe), maar de gratis strip staat op pauze omdat hij wordt bijgewerkt naar de huidige gewrichtsvorm. Hoofdchat: even nagaan of de strip uit de Pro-knop wel de huidige vorm heeft.
6. EN vroid: "If a joint is skipped, you can try that one by hand, at a spot you pick." leest soepeler als "If a joint is skipped, you can try it by hand, at a spot you pick." De claimlijst-vorm (A6) blijft dan inhoudelijk gelijk.
7. EN vroid, bijschrift r140 "…Click Joints Pro 1.2.25: 9 of 9 joints." zonder "results vary by model" in hetzelfde bijschrift (A3 strikt; zelfde punt als Kan 3 in `ja-a2-keuring.md`). Verleden tijd en over het voorbeeld, dus geen belofte.
8. EN vroid, C1-achtig (oud, buiten de patch): de droomzin r128 "a figure you print yourself" en de meta- en og-beschrijving "print it on your own 3D printer" / "then your own 3D printer" tegenover de HowTo-stap "print it at home or at a print service". De pagina richt zich op wie al een printer heeft (r130), dus niet blokkerend; gelijktrekken kan met "print it at home or at a print service".

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | BOOTH: alle vier oude zinnen staan exact zo live, elk 2 keer in de HTML (mobiel en desktop), geteld met Python `str.count` op `curl -s -A "dortus-check" https://dortus.booth.pm/items/9296907` (21 dec). De controletellingen kloppen ook: 理由を表示してスキップ 2, スキップした理由 2, 理由付きでスキップ 2, 全身の関節をボタンひとつ 2, 警告が出ていなくても 0, 手で入れてみることもできます 0. | Feit | hoog | curl + str.count |
| 2 | BOOTH: na vervanging zijn A1 (全身の関節をボタンひとつ), A2 (理由を表示, スキップした理由, 理由付き) en A6 weg. In de hele beschrijving (195 tekstregels gelezen) staat 理由 alleen in deze vier zinnen; 手で en 手動 komen niet voor; 全身 staat verder alleen in 「全身なら約50回のクリックです」 (gratis versie, geen Pro-belofte). Geen A1-, A2- of A6-zin die de tabel mist. | Feit | hoog | grep op de tekst van de live pagina |
| 3 | BOOTH nieuw regel 1 = toegestane A1-vorm ("reads your rig and places the joints in one click. Results vary by model.") en maakt de 9-van-9-zin A3-proof (voorbeeld, verleden tijd, met 結果はモデルによって違います). | Feit | hoog | claimlijst A1, A3 |
| 4 | BOOTH nieuw regel 2 en 3: woord voor woord de op dortus.com gekeurde slotzin A2 (zonder het eerste deel, dat drie regels hoger in regel 1 staat) en de gekeurde A6-zin 「スキップされた関節は、自分で選んだ位置に手で入れてみることもできます。」, nu achter de waarschuwing (logische volgorde, zoals Kan 1 in ja-a2). | Feit | hoog | `ja-a2-keuring.md`, nakeuring |
| 5 | BOOTH: niets nieuws beloofd; de tabel haalt alleen weg of zet gekeurde zinnen terug. De korte beschrijving (`booth.pm/ja/items/9296907.json`, veld description) bevat geen 理由, 全身 of 手で: klopt met de tabel. De tekst 「現在この商品は非公開中です」 in de HTML is een verborgen sjabloon (`display:none`), de pagina is openbaar. | Feit | hoog | curl JSON en HTML |
| 6 | EN: live is gelijk aan `dortus-site/click-joints/vroid/index.html` (curl, zonder \r, byte-gelijk). De patch geeft precies de toegepaste versie in `scratchpad/enwt/` (4 regels anders, dezelfde als de patch) en past met `git apply --check` op dortus-site (HEAD 9ea6bd6). | Feit | hoog | cmp, diff, git apply --check |
| 7 | EN A2: "and why a joint was skipped" is weg; in de plaats staat letterlijk de A2-slotzin "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." | Feit | hoog | claimlijst A2 |
| 8 | EN A6: "so you can place that one by hand" is vervangen door "you can try that one by hand, at a spot you pick" (toegestane vorm; "Results vary by model" staat direct ervoor). | Feit | hoog | claimlijst A6 |
| 9 | EN A1: "places the main joints in one click" (FAQ en FAQPage) en "places the main joints from the skeleton" (HowTo) hebben nu "Results vary by model." erachter, gelijk aan de oplossing die in het Japans goedgekeurd is. Sectie #start had dat al. | Feit | hoog | claimlijst A1 grens, ja-a2 Moet 1 |
| 10 | EN: zichtbare FAQ en FAQPage JSON-LD zijn woord voor woord gelijk, 4 van 4 vragen (script, na html-unescape). HowTo-stap "Place the joints" past bij de zichtbare stap (Make watertight, gratis één per klik, Pro Figure from rig, results vary). | Feit | hoog | script-vergelijking |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | C3 op beide: geen "we printed", "it clicks", "holds a pose", "snap", "not print tested" (en geen Japanse tegenhangers). Beide zeggen dat de beelden renders zijn. | Feit | hoog | C3, harde regel 5 |
| 2 | C5: geen "any pose" of 「どんなポーズ」. | Feit | hoog | C5 |
| 3 | A3 EN r140 en C1-achtige zinnen op EN: oud, buiten de patch, zie Kan 7 en 8. | Feit | hoog | A3, C1 |
| 4 | Geen persoonsgegevens toegevoegd. Het mailadres thijs@dortus.com op BOOTH is het zakelijke adres en stond er al. | Feit | hoog | harde regel 2 |

## Deel C: is het goed genoeg? (tekst)
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| BOOTH: natuurlijk, beleefd winkel-Japans in de ・-lijststijl? | 8 | です/ます, korte ・-regels zoals de rest; regel 2 is als enige een waarschuwing in de lijst "できること", maar leest normaal. De herhaling in stap 5 (Kan 2) is het enige stroeve punt. |
| EN: natuurlijk Engels? | 8 | Helder en kort; "that one" (Kan 6) is het enige kleine haakje. |
| Eerlijk naar de koper? | 9 | Belooft niets meer dan getest; de "ook zonder melding nakijken"-zin staat nu op beide plekken. |
| Zou Thijs er trots op zijn? | 8 | Ja, de laatste A1/A2/A6-resten op deze twee plekken zijn weg zonder dat de tekst braaf of zwaar wordt. |
