# Plak: "all 9 joints" alleen voor Blender 5.2 en 5.3 (Daan #930 M1, Bram za 5 dec ±15:30)

**Waarom:** de live 1.2.15-zin zegt "all 9 joints" en de winkel noemt "tested on 4.2 LTS". In de e2e op Blender 4.2.23 haalt dezelfde avatar minder (GEZIEN, e2e 47525187736 op 52eb52a, alleen log onder 5.3): zonder haar 6 van 9 (Left shoulder, Left hip, Right hip overgeslagen), met haar 8 van 9 (Neck overgeslagen). Op 5.2.3 en 5.3.0: 9 van 9 (GEZIEN). Dus de zin moet zeggen waar hij geldt.

**Wanneer:** bij de volgende plak op deze pagina's (of eerder als het past). Geen nieuwe zip nodig.

## Engels: Gumroad "What's new in 1.2.15" en Superhive update log 1.2.15

Vervang
Tested on one VRoid sample avatar at 300 mm: all 9 joints, both hips bend 0 to 60 degrees.

door
Tested on one VRoid sample avatar at 300 mm: all 9 joints in Blender 5.2 and 5.3, both hips bend 0 to 60 degrees. In Blender 4.2 LTS one or more joints (the neck, a shoulder or the hips) can be skipped, with the reason in the list.

## Japans: BOOTH 9296907 (2 keer) en dortus.com/ja/avatar/

Vervang
9つの関節がすべて入り、両方の股関節は0〜60度曲がりました。

door
Blender 5.2と5.3では9つの関節がすべて入り、両方の股関節は0〜60度曲がりました。Blender 4.2 LTSでは、首・片方の肩・股関節などがスキップされることがあります（理由は一覧に表示されます）。

## Controle na het plakken (curl, geen browser)
- Superhive en BOOTH: "all 9 joints," 0 keer zonder "in Blender 5.2 and 5.3" erachter; "すべて入り" alleen na "5.3では".
- dortus.com/ja/avatar/: idem.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
