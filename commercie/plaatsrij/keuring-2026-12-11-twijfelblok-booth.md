# Keuring BOOTH twijfelblok Click Joints Pro (Japans), 11 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-11-twijfelblok-booth.md` (vier plakregels plus volledige nieuwe beschrijving), naast de huidige BOOTH-tekst (curl `https://booth.pm/ja/items/9296907.json`, veld description, 11 dec, 5985 tekens), het gekeurde Engelse blok (`2026-12-11-twijfelblok.md`) en dortus.com/click-joints `#will-it-work` (curl 11 dec).
Akkoord: nee (één moet-punt, klein; na die fix en de taalpunten hieronder kan het zonder nieuwe volledige keuring door, alleen een nakeuring van de changelogregel)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De drie stappen volgen het gekeurde Engelse blok: gratis eerst op eigen model (30 cm, één ball joint aan de schouder, groen/geel, "Too thin here" = meestal te klein), Pro doet het rig-deel, gratis Pro-demo met eerlijke notitie. Geen regel over geld terug. | feit | hoog | tekstvergelijking |
| A2 | Weggelaten t.o.v. het Engels: "Pro works best from about 20 cm" en de lijst botnamen in punt 2. Beide staan elders in de BOOTH-tekst (動作環境: 約200 mm以上; できること: ボーン名). Geen verlies. | feit | hoog | volledige nieuwe beschrijving, regels 101 en 117 |
| A3 | Getallen kloppen met de bronnen: 9 van 9 VRoid AvatarSample_D en 7 bij de Mixamo-figuur met heupen overgeslagen (`sjabloon-pro-demo.md` r. 46, Pro 1.2.21, Blender 5.2.5); 2, beide ellebogen, bij het Mixamo-model van een koper (`bevindingen-mixamo-2026-12-10.md` r. 7). "股関節がほかの関節に近すぎました" = "too close to another joint". | feit | hoog | bronbestanden gelezen |
| A4 | **Changelog 1.2.21 wordt onwaar door het omdraaien.** Oud: de elleboog-hinge (View direction, Place hinge) getest op "MakeHuman のフィギュア、高さ300 mm、Blender 4.2・5.2・5.3"; de knie-hinge getest op "VRoid の AvatarSample_D、MakeHuman、Rigify". Nieuw staat "（VRoid の AvatarSample_D、MakeHuman、Rigify でテスト）" achter de elleboogzin, dus lijkt het of de elleboog op alle drie getest is. Dat is meer dan getest. | feit | hoog | diff huidige tekst regel 81 tegen nieuwe regel 133 |
| A5 | Testalinea: weg zijn 0〜60度, de test met 4 avatars (6 naar 8), "ギザギザや穴のない" en de testomstandigheden bij 1.2.18. Wat blijft is waar en niets nieuws komt erbij. De claim "なめらかに閉じた形で残ります" staat nu zonder testomstandigheden; nog waar, wel minder onderbouwd. | feit | hoog | diff |
| A6 | Oude demo-alinea zei "すべての関節が自動で入るとは限りません". In het nieuwe blok wordt dat sterker gedekt door de 9/7/2-zin en "結果はモデルごとに違います". Geen verlies aan eerlijkheid. | feit | hoog | tekstvergelijking |
| A7 | Lengte: 5944 tekens (Python len, LF). Met CRLF dubbel geteld 6029, maar de huidige tekst zou dan ook boven 6000 zitten (5985 + 84 regeleinden) en BOOTH accepteerde die, dus enkel tellen klopt. Marge 56 tekens; mijn taalvoorstellen hieronder samen geven 5967 (plus "（MakeHuman でテスト）" 5979), nog onder 6000. | feit (telling), vermoeden (BOOTH-telling) | hoog / midden | na opslaan in BOOTH-beheer: de teller of foutmelding |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens dat wij printten of dat het klikt; de demo belooft beelden (レンダー), geen print. | feit | hoog | harde regel 5 |
| B2 | Geen v1.3-functies. | feit | hoog | masterplan |
| B3 | Geen geld-terug-belofte; BOOTH biedt het niet zelf. | feit | hoog | opdracht |
| B4 | Alleen thijs@dortus.com (zakelijk). Geen persoonsgegevens; "ある購入者" is anoniem. | feit | hoog | harde regel 2 |
| B5 | Getallen GEZIEN met bron in de kaart. | feit | hoog | regel 5 |
| B6 | A4 breekt "beloof niet meer dan getest is". | feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De kop 自分のキャラクターで使える？ is precies de vraag van een VRoid-koper, natuurlijk Japans, goed. | niets | klein |
| C2 | Punt 3 eindigt de mailzin op "thijs@dortus.com へ。", afgebroken zonder です・ます; de rest van de tekst is beleefd. | "thijs@dortus.com へお送りください。" | klein |
| C3 | "だから、まずあなたのモデルでお見せします。" klinkt vertaald: だから is spreektaal en あなた is in Japanse winkeltekst onnatuurlijk; de oude tekst gebruikte terecht お手持ちの. | "そのため、まずはお手持ちのモデルでお見せします。" | klein |
| C4 | "緑はよいフィット" is letterlijk vertaald; de rest van de tekst gebruikt "Good fit" (壁の厚さチェック). "黄色は壁が薄めでも入ります" leest stroef. | "緑は Good fit、黄色は壁が薄めですが入ります。" | klein |
| C5 | "たいていフィギュアが小さすぎます。" is grammaticaal goed maar kaal. | "たいていはフィギュアが小さすぎるのが原因です。" | klein |
| C6 | "Pro はリグの部分を担当します" is een letterlijke vertaling van "adds the rig part" en zegt een Japanse lezer weinig. | "2. Pro はリグから自動で作ります：アーマチュアを読み取り、関節とヒンジを自動で配置します。" | klein |
| C7 | "9つすべて" en "ある購入者の" | "9つの関節すべて", "購入者の方の Mixamo モデルでは" (beleefder) | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 (8 na C2 tot C6) | Inhoud sterk en eerlijk, maar enkele vertaalde zinnen (あなた, だから, よいフィット, リグの部分を担当) vallen op naast de verder verzorgde です・ます-tekst van dezelfde pagina. Vergeleken met de rest van deze beschrijving (de VRoid-alinea en 動作環境). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Haalt de twijfel "werkt het op mijn avatar" weg met een gratis eerste stap en een gratis demo, plus eerlijke cijfers. |
| Zou Thijs er trots op zijn? | 8 na de fix | Eerlijk en concreet; de changelogfout (A4) moet eruit. |

## Moet (blokkeert akkoord)
1. **Changelog 1.2.21 (A4):** zet de testvermelding weer bij de knie, niet bij de elleboog. Voorstel (5967 tekens met de taalpunten, 5979 met de laatste toevoeging):
   `Version 1.2.21：Figure from rig と Knee ボタンで作る膝のヒンジは、軸が膝の中央に来るようになりました。削る量が減り（テストした3体で37〜53%減）、曲がる範囲は同じです（VRoid の AvatarSample_D、MakeHuman、Rigify でテスト）。基本ポーズで曲がった肘にも、View direction の Place hinge でヒンジを配置できます（MakeHuman でテスト）。`
2. **Japanse toon in het nieuwe blok (C2, C3):** "へお送りください。" en "そのため、まずはお手持ちのモデルでお見せします。" De huidige zinnen breken de です・ます-toon en あなた klinkt vertaald; deel C komt anders niet aan een 8.

## Kan (mag later)
1. C4 tot C7 (Good fit, 小さすぎるのが原因, リグから自動で, 9つの関節すべて, 購入者の方). Aanbevolen in dezelfde plakronde, het kost samen minder dan 25 tekens.
2. Na opslaan in BOOTH met curl nagaan dat de lengte is geaccepteerd en dat `■ 無料デモ` weg is (staat al in de kaart).
3. De Engelse slotzin weghalen is prima; de Japanse ♡-regel blijft.

## Nakeuring (11 dec 2026, zelfde keurder)
Wat ik keurde: de bijgewerkte `2026-12-11-twijfelblok-booth.md`, Japans gelezen uit een bestand en met difflib vergeleken met de eerder gekeurde versie.
- Moet 1 (A4): de changelogregel is letterlijk het voorstel. De testvermelding van de knie staat bij de knie, achter de elleboog staat "（MakeHuman でテスト）". Dat klopt met de oude tekst. Opgelost.
- Moet 2 (C2, C3): "へお送りください。" en "そのため、まずはお手持ちのモデルでお見せします。" staan erin. Opgelost.
- C4, C5 en C7 zijn verwerkt zoals voorgesteld. C6 is nu "Pro はリグから作ります：…自動で配置します。": natuurlijk genoeg en het voorkomt twee keer 自動. Akkoord.
- De plakregels 1, 3 en 4 komen letterlijk overeen met de volledige tekst onderaan, en de oude demo-alinea en de Engelse slotzin staan er niet meer in. Lengte 5980 tekens (Python len), onder 6000.
- Kan: "購入者の方の Mixamo モデル" laat "één" weg. In het Japans kan het als meervoud gelezen worden, alsof Mixamo-modellen van kopers in het algemeen maar 2 gewrichten krijgen. "ある購入者の方の" (+2 tekens, 5982) is preciezer en gelijk aan het Engelse "one buyer's own". Het blokkeert niet, want het is geen belofte en ook geen overdrijving in ons voordeel.
- Deel C: na de taalfixes 8 op alle drie de vragen.

Akkoord: ja
