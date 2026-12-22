# Keuring Short Schaal in het Japans, di 22 dec 2026, 05:55 NL, onafhankelijke Shorts-keurder

Wat ik keurde: `invulblad.md`, `maak.py`, `stem.py`, `stem-ja.wav` en `tekstproef.jpg` in deze map, naast `../schaal-2112/schaal-r3.mp4`. Er is nog geen film, dus beeld en tekst samen blijven open.

**Akkoord: nee.** Vier moet-punten in titel, tekst en stem, plus een aanvulling op de bestelling. Alles is klein. Codex kan alvast aan de schone montage beginnen.

| Onderdeel | Akkoord | Opening | Leesbaar | Japans | Klopt het | Geluid |
|---|---|---|---|---|---|---|
| Titel en beschrijving | **nee** (M1) | 7 | 8 | 8 | 5 | n.v.t. |
| Schermtekst | **nee** (M2, M3) | 8 | 6 | 8 | 9 | n.v.t. |
| Stem | **nee** (M4) | 8 | n.v.t. | 7 | 9 | 7 |
| Bestelling aan Codex | **ja, met aanvulling M5** | n.v.t. | n.v.t. | n.v.t. | 9 | n.v.t. |

## Moet

**M1. Beschrijving: het is niet een andere avatar, maar dezelfde.** GEZIEN: het label in de film zegt VRoid D, `vroid-17cm-2212.md` mat op `AvatarSample_D.vrm`, en het figuur in R3 is gelijk aan `vroid-front.jpg` van AvatarSample_D (naast elkaar bekeken).
- Oud: `別のVRoidサンプルアバターでは、Blender上で、25 cmと30 cmでは9か所すべて、17 cmでは4か所だけに関節が入りました。`
- Nieuw: `同じアバターをBlenderで試したところ、25 cmと30 cmでは9か所すべてに関節が入りましたが、17 cmでは4か所だけでした。`
- Terugvertaling: toen we dezelfde avatar in Blender probeerden, kwamen op 25 en 30 cm op alle 9 plekken gewrichten, op 17 cm op maar 4.

**Dezelfde fout staat in de Engelse boeking van do 24 dec 16:00** (`short-schaal-invulblad.md` regel 12, volgens `geplaatst.md` nu Metricool 479789782).
- Oud: `On another VRoid sample avatar, Pro placed all nine joints in Blender at 25 cm and 30 cm, but only four at 17 cm.`
- Nieuw: `With the same avatar in Blender, Pro placed all nine joints at 25 cm and 30 cm, but only four at 17 cm.`

**M2. Schermtekst 10,3 tot 13,0 s: te lang en te breed.** Samen 29 tekens in 2,8 s, en de onderste regel loopt van x 70 tot 965. R3 stopte op ongeveer 82% van de breedte (x 886).
- Oud: `この順番なら、すき間は縮まない`
- Nieuw: `すき間は設定どおり` (de speling blijft zoals ingesteld; op 66 px van x 218 tot 812)

**M3. Webadres loopt waarschijnlijk onder de knoppen van YouTube.** Nu x 81 tot 950, op 67 tot 73% van de hoogte. De precieze rand van de knoppen is een GOK, maar dit is de enige verwijzing in de film.
- Oud in `maak.py`, twee keer: `L(82)`
- Nieuw, twee keer: `L(70)` (x 146 tot 884, nog 25 px hoog op een telefoon van 390 px)

**M4. Stem, zin 2: "schouder" klinkt als "deze persoon".** 肩 en 方 zijn allebei kata; alleen de toonhoogte verschilt. Spraakherkenning schreef twee keer この方の, als hele opname en als los stuk. In mijn meting blijft de toon op ta even hoog als op ka (beide ongeveer 340 Hz), terwijl hij bij 肩 na ka hoort te dalen. Zekerheid: midden, geen moedertaalspreker.
- Oud: `この肩のすき間は、れい点にミリ。`
- Nieuw: `肩関節のすき間は、れい点にミリ。` (gelijk aan de kop in beeld; moet klaar zijn voor 6,95 s)
- Ook in deel 3 van het invulblad: `この肩のすき間は、0.2ミリ。` wordt `肩関節のすき間は、0.2ミリ。`

**M5. Bestelling aan Codex, letterlijk toevoegen onder deel 1:**
`Beeldnummers tellen vanaf 0 (eerste beeld is 0, laatste is 511). Neem de montage uit de bron van R3, niet door de tekst uit schaal-r3.mp4 te poetsen. Buiten de tekstvakken gelijk aan R3. Lever H.264, yuv420p, bt709, crf 14 of lager, want er volgt nog een codering. Klaar uiterlijk za 26 dec 12:00 NL, anders schuift 27 dec op.`
De datum is een voorstel; de hoofdchat mag hem wijzigen. De bestelling staat alleen in deze map, nog niet in `van-claude.md` en nog niet in git. Codex kan hem dus nog niet zien.

## Voor de hoofdchat, vóór het boeken
1. **Profiellink.** Codex vroeg in `aan-claude.md` om in beeld naar de profielknop te wijzen. De film doet dat niet, omdat de link er nog niet is. Beslis dit vóór de film gemaakt wordt. Komt de link er, zet dan `プロフィールにリンクがあります` klein onder het adres, rechts niet voorbij x 886.
2. **Meetcodes.** Mijn advies: allebei houden. `yt-ja-scale` op het profiel, `yt-schaal-ja` in de beschrijving. Dan zijn ze uit elkaar te houden.
3. **De Japanse pagina spreekt de beschrijving tegen.** GEZIEN op dortus.com/ja/avatar/: `それより小さいサイズは未テストです` (kleiner dan 30 cm niet getest). De beschrijving noemt 25 en 17 cm. Laat de site-eigenaar die zin bijwerken.

## Kan
- Titel, duidelijkere vraag: `VRoidフィギュアを半分に縮めてプリントすると、関節のすき間はどうなる？` (37 tekens).
- 8,4 tot 10,3 s: `プリントできる？` in plaats van `プリンターで再現できる？`. Korter, want er is maar 1,9 s.
- `maak.py`: "Ball and socket" komt in R3 op beeld 61, niet op 55. Zet `n < 55` op `n < 61`. Nu klopt de zin in het script dat alles per beeld is afgelezen niet.
- Beschrijving: `関節入りのフィギュア` mag `関節付きフィギュア` worden.

## Wat ik controleerde

| Punt | Uitkomst |
|---|---|
| Eerste 2 seconden zonder geluid | Goed. Het figuur krimpt terwijl er staat: verklein tot de helft en print, en de speling in de gewrichten? Daarna meteen kogel en kom. |
| Tekst over het beeld | Japanse laag over R3 gelegd en op 390 px bekeken. Niets belangrijks bedekt: hoofd, kogel en pijlen blijven vrij. |
| Mijn terugvertaling | Gemaakt vóór ik die van de maker las. Zelfde betekenis. De fout bij M1 zit in de bron, niet in de vertaling. |
| Woordkeuze | すき間, 受け, 断面 en 可動フィギュア lijken mij gewone woorden voor figurenmakers. |
| Feiten | 0,20 naar 0,10 alleen bij verkleinen van de STL: goed. 30 cm en "berekend": goed. 9, 9 en 4 gewrichten: goed. CC0 en render genoemd: goed. |
| Verboden | `claimzinnen.json` geeft geen treffer. Geen printclaim, macOS, gedachtestreepje, kerst, korting of AI. |
| Teller | Alle 34 beelden van 215 tot en met 248 bekeken, plus 212 tot 214 en 249 tot 261. Percentage en millimeters gelijk aan R3. |
| Wissels | 24, 108, 252, 308 en 391 kloppen, elk met het beeld ervoor bekeken. |
| `maak.py` | Zelf gedraaid op R3: 512 beelden, 17,07 s, geluid -16,9 LUFS, piek -2,0 dB. R3 is ook -16,9. |
| Stem en wissels | Zinnen lopen van 0,15 tot 3,46, 3,75 tot 6,22, 7,15 tot 10,04, 10,35 tot 12,89 en 13,15 tot 15,67 s. Geen zin loopt over een beeldwissel. "Bij de helft" begint precies als de krimp begint. |
| Stilte en achtergrond | Tussen de zinnen volledig stil, geen toon of ruis. Langste stiltes 1,0 s (rond 6,7 s) en 1,4 s aan het eind. |
| Link | `dortus.com/ja/avatar/` zonder utm geeft 200. Geen link met utm geopend. |

## Wat ik niet kan beoordelen
- Of de stem prettig en echt Japans klinkt. Ik heb gemeten en laten uitschrijven, niet geluisterd. Klemtoon buiten zin 2 is niet beoordeeld.
- Hoe natuurlijk het Japans voor een moedertaalspreker is. Mijn cijfer is een inschatting.
- De echte randen van de YouTube-knoppen. Eén keer op een telefoon bekijken.
- Beeld en tekst samen, tot de schone montage er is. Een blinde test van de Japanse opening is ook nog niet gedaan.

Nakeuring: alleen M1 tot en met M4 en daarna de film zelf.

## Nakeuring

Di 22 dec 2026, 06:00 NL, dezelfde keurder. Alleen M1 tot en met M5 en de verwerkte kan-punten, op de nieuwe bestanden (`stem-ja.wav` van 05:58:18, `tekstproef.jpg` van 05:58:35).

**Akkoord op tekst, tekstlaag, stem en bestelling: ja.** De film zelf krijgt nog een eigen keuring zodra hij er is.

| Onderdeel | Akkoord | Opening | Leesbaar | Japans | Klopt het | Geluid |
|---|---|---|---|---|---|---|
| Titel en beschrijving | **ja** | 8 (was 7) | 8 | 8 | 9 (was 5) | n.v.t. |
| Schermtekst | **ja** | 8 | 8 (was 6) | 8 | 9 | n.v.t. |
| Stem | **ja** | 8 | n.v.t. | 8 (was 7) | 9 | 8 (was 7) |
| Bestelling aan Codex | **ja** | n.v.t. | n.v.t. | n.v.t. | 9 | n.v.t. |

| Punt | Uitkomst (GEZIEN) |
|---|---|
| M1 | Opgelost. De beschrijving zegt nu dezelfde avatar, letterlijk overgenomen. De terugvertaling is ook aangepast. |
| M2 | Opgelost. `すき間は設定どおり` staat in script, invulblad en proefblad. Samen 23 tekens in plaats van 29, en rechts vrij tot x 812. |
| M3 | Opgelost. Twee keer `L(70)`. Het adres loopt tot x 884 en blijft op het proefblad goed leesbaar. |
| M4 | Opgelost. De stem zegt nu `肩関節のすき間は`, van 3,75 tot 6,58 s, ruim voor de grens van 6,95 s. |
| M5 | Opgelost. De aanvulling staat volledig in deel 1. |
| Kan-punten | Titel, `プリントできる？` en beeld 61 zijn verwerkt. |
| Oude teksten | Nergens blijven staan in `invulblad.md`, `maak.py` of `stem.py`. |
| Verboden zinnen | Nog steeds geen treffer. |
| Rest van de stem | Andere zinnen beginnen op dezelfde tijd, geen zin loopt over een beeldwissel, stil tussen de zinnen. |

**Over zin 2.** De spraakherkenning schrijft nu 片関節 in plaats van 肩関節, als hele opname en als los stuk. Dat klinkt hetzelfde (kata kansetsu) en is geen gewoon woord waarmee een kijker het verwart. Op hetzelfde moment staat 肩関節のすき間 groot in beeld. Dat is genoeg. Het verschil met de oude zin: この方の is wel gewoon Japans en betekende iets anders.

**Kan:** in deel 3 van het invulblad staat bij zin 2 nog `3,8 tot 6,2 s`. Dat is nu `3,8 tot 6,6 s`.

**Blijft open:** niemand die Japans spreekt heeft de stem gehoord, ook ik heb niet geluisterd maar gemeten en laten uitschrijven. Verder open: de profiellink, de blinde test van de Japanse opening en de film zelf.

**Inmiddels opgelost:** `/ja/avatar/` zegt niet meer dat kleiner niet getest is, maar noemt nu dezelfde proef op 25, 30 en 17 cm (GEZIEN met curl, zonder utm). In deel 5 van het invulblad staat de oude zin nog als tegenspraak; die regel kan weg.

## Eindkeuring

Di 22 dec 2026, 06:15 NL, dezelfde keurder. Gekeurd: de film `schaal-ja-r1.mp4` (SHA256 `06e6ac91...923f48b`, gelijk aan `schaal-ja-r1.sha256`), de nieuwe beschrijving en de set voor de blinde test. Naast de Engelse `schaal-r3.mp4`.

**Akkoord: ja, voor film, titel en beschrijving.** Geen moet-punten. De blinde test van de opening is geslaagd.

| Opening | Leesbaar | Klopt het | Beeld hele film | Slot | Geluid |
|---|---|---|---|---|---|
| 8 | 8 | 9 | 8 | 8 | 8 |

| Wat | Uitkomst (GEZIEN) |
|---|---|
| Bestand | 1080 x 1920, 30 fps, 512 beelden, 17,07 s, H.264 met AAC. |
| Hele film | Elk 15e beeld bekeken op 390 px breed, plus alle wissels. Beeld buiten de tekst is gelijk aan R3 (gemiddeld verschil onder 2 van 255). |
| Tekst en beeld samen | Hoofd, kogel, kom en pijlen blijven vrij. Alle tekst staat binnen dezelfde rand als R3; alleen de openingskop is breder, bovenin waar geen knoppen zitten. |
| Zwakste plekken | "プリントできる？" groen op donkergroen, en "アドオン" geel over de groene arm rond 13,0 tot 14,0 s. Beide goed leesbaar door de donkere rand. De kleinste regel is "結果はモデルによって違います", ongeveer 16 px hoog op een telefoon: leesbaar, niet groot. |
| Engelse resten | Geen. Ook de schone montage bekeken met extra contrast: geen schim van oude tekst. |
| Wissels | Beeldwissels op 24, 108, 308 en 391. Tekstwissels op 61 en 252. Elk met het beeld ervoor bekeken: geen dubbel of leeg beeld. |
| Teller | Alle beelden van 213 tot en met 251 bekeken: gelijk aan R3. Ook in het beeld nagemeten: de spleet is 34 px breed op 100% en 17 px op 50%, dus echt de helft. Bij 76% is hij 26 px. |
| Stem en beeld | Elke zin valt in zijn eigen beeld. "Bij de helft" begint op 7,15 s, de krimp op 7,17 s. |
| Geluidsniveau | -16,9 LUFS, piek -2,0 dB. Even hard als R3. |
| Doorlopende toon | Geen. Zes stille stukken gemeten, elk helemaal stil. |
| Stilstand | Geen. Er is altijd beweging, ook tijdens de laatste 1,4 s zonder stem. |
| Adres | Alleen dortus.com/ja/avatar, geen profielknop, volgens het besluit van de hoofdchat. |
| Verboden zinnen | Geen treffer in `claimzinnen.json`; geen printclaim, macOS, gedachtestreepje, kerst, korting of AI. |

### Beschrijving
**Ja.** Mijn eigen terugvertaling: "De film is de berekening van wat er gebeurt als je de STL met gewrichten van een figuur van ongeveer 30 cm gewoon verkleint. Los daarvan hebben we in Blender ook getest wat er gebeurt als je bij dezelfde avatar eerst de grootte verandert en daarna de gewrichten plaatst. Op 25 en 30 cm kwamen ze op alle 9 plekken, op 17 cm op maar 4." Dat is juist volgens `vroid-17cm-2212.md`, en これとは別に houdt de twee duidelijk uit elkaar.

**Kan** (loopt mooier, betekenis gelijk, geen nieuwe keuring nodig):
- Oud: `動画は、約30 cmのフィギュアの、関節入りのSTLをそのまま縮めたときの計算です。`
- Nieuw: `動画で見せているのは、約30 cmのフィギュアの関節入りSTLを、そのまま縮めた場合の計算です。`

### Blinde test van de opening
**GESLAAGD, gemiddeld plek 1,0** (`organisatie/blindtest/uitslag/short-schaal-ja-r1-eerste-2026-12-22-0609.md` op main, twee rondes, alleen Gemini).
- De set klopt: geldige JSON, zelfde drie concurrenten als de Engelse, alle drie de beelden geven 200, en `schaal-ja-r1.jpg` is het eerste beeld van de film.
- **Niet helemaal te vergelijken met de Engelse uitslag.** De rol kreeg erbij "You live in Japan and read Japanese", en alleen ons beeld heeft Japanse tekst. Dat helpt ons. De uitslag zegt dat een Japanse lezer ons kiest boven Engelse films, niet dat we van Japanse films winnen. Voor een strengere proef zijn drie Japanse Shorts als concurrent nodig. Dat hoeft niet vóór plaatsing.

### Wat ik niet kan beoordelen
- Of de stem prettig en natuurlijk klinkt. Ik heb gemeten en laten uitschrijven, niet geluisterd. Niemand die Japans spreekt heeft hem gehoord.
- Hoe natuurlijk het Japans voor een moedertaalspreker is.
- De echte randen van de YouTube-knoppen. Bekijk de film na plaatsing één keer op een telefoon.
- Of Japanse makers erop klikken. Dat meet de proef zelf.
