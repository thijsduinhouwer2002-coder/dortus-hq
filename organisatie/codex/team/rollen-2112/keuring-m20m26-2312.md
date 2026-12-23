# Nakeuring M20 (Engels) en M26 (Japans), hulppagina Bone Heat, wo 23 dec 2026, aparte keurder

**Uitslag met `keuring-m20m26.patch`: Engels GOEDGEKEURD, Japans GOEDGEKEURD.** Zoals aangeleverd: beide AFGEKEURD, punten hieronder.
De patch vervangt m20 en m26 samen, met alle vervangtekst al erin. Past op site-HEAD 15daa19 (sitemap live is gelijk aan HEAD). Plaats beide pagina's tegelijk, na de proef van stap 6.
Niet gedaan: Blender draaien, bekijken op telefoon en breed scherm, laten lezen door een Japanner.

## Engels: moet (staat in de patch)
1. **hreflang ontbrak**: drie regels (en, ja, x-default) in de `<head>`.
2. **Stap 2 deed niets na stap 1**: Blender voegt geen punten van losse objecten samen. Nieuw eerste punt: `Still in separate parts from step 1? Select them all, Shift-click the body last and press Ctrl+J first. Blender only merges vertices inside one object.`
3. **Vraag 1 noemde omgekeerde normalen als oorzaak van de fout**; de proef gaf daar geen melding, wel 80,6% scheve gewichten. Op de pagina en in de gegevens: `parts that no bone can see, doubled vertices or very small faces. Normals that point inwards can also make the weights wrong, even without a warning.`
4. **Knieën**: "two of our three also got a weight everywhere" las alsof de derde dat niet kreeg. Nu: `With the importer's default Bone Dir, Click Bind warned about stretching around the knees on two of our three VRoid samples.`
5. Stap 1, laatste punt: `Blender combines the vertex groups by name` (was "by joining").

## Japans: moet (staat in de patch)
1. **Volgorde sprak de Engelse tegen**: daar losse delen eerst, hier als laatste. Nu gelijk: 1 パーツを分けて試す, 2 重なった頂点をまとめる (met 孤立を削除), 3 面の向きをそろえる.
2. **Terug met Ctrl+Z en de kiesvolgorde ontbraken**: `やり直すときは、毎回 Ctrl+Z でペアレントする前の状態に戻してください。次にメッシュを選び、最後にアーマチュアを Shift+クリックして、Ctrl+P の「自動のウェイトで」を試します。`
3. Stap 2, zelfde fout als Engels: `手順1で分けたままのときは、先に Ctrl+J で一つのメッシュに戻してください。別々のオブジェクトの頂点はまとめられません。`
4. **Uitslagen van de proef gelijk aan Engels**: splitsen hielp bij beide modellen, samenvoegen bij dat met open naden, normalen bij geen van beide; het omgekeerde model was een derde, zonder foutmelding.
5. **De pagina sprong van stap 3 naar het betaalde product**, terwijl Engels nog gratis stappen heeft. Erbij: `ボーンの確認など、ほかの無料の方法は英語版のガイドで説明しています。` (met link; klopt bij elke uitslag van stap 6).
6. Kniewaarschuwing erbij: `glTFの標準設定で読み込んだときは、3体のうち2体で、ひざまわりが伸びるという Click Bind の警告が出ました。`
7. Natuurlijker: `腕がリグに合わせて動く` (was リグについて動く) en `Blenderでレンダリングした画像`.

## Na de proef van stap 6 (alleen Engels; Japans blijft gelijk)
| Uitslag | Doen |
|---|---|
| 0.01 goed | Weghalen: `We started the transfer from Weight Paint mode there; the steps below do the same transfer from Object Mode. ` |
| alleen 0.005 goed | Dezelfde zin weghalen (ontbrak in m20.md). `start at 0.01 m. That size worked on our two test models, which are about 1.8 m tall and have no fingers.` wordt `start at 0.005 m. On our two test models, about 1.8 m tall and without fingers, 0.01 m was enough.` |
| geen van beide | Na de hoofdpatch ook `keuring-m20m26-zonder-stap6.patch`: haalt stap 6 en alle verwijzingen weg, envelope wordt stap 6. Ook gekeurd. |

## Klopt
- Moet 1 tot en met 6 en kan 1 tot en met 3 van M3 zijn verwerkt. De afwijkingen van M20 (L en H, "outside the body") zijn terecht.
- Elk cijfer uit de proef klopt in 5.3.0 en 4.2.23: 5 plaatjes, 40 punten, kruimel van 8, 3 lege punten, 0,1 m tegen 0,01 m (6,9 en 7,2% tegen 0,4 en 0,5%), normalen 80,6 naar 0,2%. Lijf 1,77 m. 25.152 punten staat op de live pagina.
- Beide versies: HTML sluit, JSON geldig, vragen gelijk aan de gegevens, geen dode eigen links of ankers, hreflang heen en terug, sitemap geldig met 69 adressen zonder dubbele.
- Handleiding, GitHub en de Japanse bron geven 200. projects.blender.org gaf 403 aan curl: beide meldingen hier niet opnieuw gelezen (M3 las ze wel).
