# Keuring V13 · Japanse gewrichtencheck, deelbeeld en MoguLive · do 24 dec 2026
**Uitslag: JA, 8, met `v13-check-ja.patch` en `v13-mogulive.txt`.** V10 zoals het er lag: NEE, 7 (de tekst beloofde op twee plekken te veel en legde Blender te laat uit). GEZIEN = zelf gelezen, bekeken of gedraaid. Japans niet door een moedertaalspreker gelezen. Niet in een browser gezien.
| Onderdeel | V10 | V13 |
|---|---|---|
| Japanse pagina en meldingen | NEE, 7 | **JA, 8** |
| Deelbeeld Japans en Engels | **JA, 8**, ongewijzigd | zelfde |
| Bericht MoguLive | NEE, 7 (datum open, "kleding wisselen" onduidelijk) | **JA, 8** |

**Klopt (GEZIEN):** 79 van 90 op tien figuren van 30 cm, schouders 13 van 20, knie en heup 40 van 40, en de kledingcijfers (LEESMIJ van de check). Geen printclaim. Alle 15 meldingen vertaald. Engels in 77 standen gelijk aan de oude `pagina.js`. BOOTH-links goed: gratis ¥0, Pro ¥3.000. Alle linkdoelen 200, `#legs` bestaat. De vijf gewijzigde sitebestanden zijn live nog gelijk aan c56a97a.
**Deelbeeld:** ook op 300 pixels breed zijn kop en rondjes te lezen, "3Dレンダー" dan nauwelijks; het staat daarom ook in het bericht. Niets afgesneden. Figuur is CC0 (`licenties.md`), dus vrij gebruik mag.
## Vervangen in de Japanse pagina (de rest is kleine taal, staat in de patch)
- Belofte, uitslag: `なら、ワンクリックで全身の関節をまとめて入れます。入れにくい場所はスキップされます。`
- Belofte, gratis of Pro: `ワンクリックで全身の関節をまとめて入れます（入れにくい場所はスキップされます）。ヒンジ（ちょうつがい型の関節）も使います。どちらも、無料の3Dソフト「Blender」に追加して使うアドオンです。アドオンの画面は英語です。`
- Bovenaan: `有料のBlenderアドオン「Click Joints Pro」のワンクリックで、どこに関節が入りそうかを、購入前にチェックできます。このチェックだけなら、Blenderは要りません。`
- Schatting: `これは目安で、結果を保証するものではありません。` Onder 25 cm stond "niet te vertrouwen", strenger dan het Engels: `特に25 cm未満の結果は、大まかな参考としてご覧ください。`
- Bij de gratis versie staat nu dat Blender nodig is. Melding over de bovenarm herschreven, die was niet te volgen.
## Engels
Alleen de twee punten van V11: `try the whole figure in one click` en `tries the whole figure in one click`.
## Doen, in deze volgorde
1. `git apply --index v13-check-ja.patch` op de site (in plaats van V10, niet erbovenop). Past schoon op c56a97a. Zonder `--index` weigert hij in een map met Windows-regeleinden.
2. Na live: curl op de Japanse pagina, `teksten.js` en `og.jpg` (alle drie 200), en een keer openen met een echte .vrm.
3. Pas dan `v13-mogulive.txt` insturen, zelfde formulier als 12 dec. Wordt het na middernacht live, pas dan 公開日 aan.
**Kan later:** `utm-door.js` geeft de herkomst alleen door aan Gumroad. Een BOOTH-klik toont dus `ja-joint-check`, niet MoguLive.
