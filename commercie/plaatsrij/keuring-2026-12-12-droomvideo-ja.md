# Keuring droomvideo VRoid, Japanse versie (Short), 12 dec 2026, aparte keurder
Wat ik keurde: `dortus-uitgaven/werk-droomvideo/uit4_ja.mp4` (1080x1920, 10,7 s, GEZIEN met ffprobe), naast `uit4.mp4` (Engels, 8/8/8); tekstbron `tekst_ja.py`; kaart `commercie/plaatsrij/2026-12-12-droomvideo-ja.md`; landingspagina https://dortus.com/ja/avatar/ (curl). Beelden elke 0,5 s plus uitsneden op volle resolutie bekeken met Read (scratchpad `keur-ja/`).
Akkoord: nee (cijfers 7/8/7; drie kleine moet-punten, alle drie in `tekst_ja.py`, geen nieuwe render nodig)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alle teksten van de kaart staan op het juiste moment in beeld, zelfde montage als Engels. レンダー linksonder in alle 22 beelden. | feit | hoog | |
| A2 | Japans per regel. まだ/画面の中？ goede, natuurlijke haak. フィギュアに。 goed. 関節9か所 goed en kort. 手をふって。/歩いて。 natuurlijk. キメポーズ！ echt Japans SNS-taalgebruik, sterk. あなたのアバターを、/その手に。 klinkt als echte Japanse reclametekst (geen vertaalmachine). Toon casual, niet kinderachtig. | vermoeden (oordeel als lezer) | midden-hoog | Japanse moedertaalspreker uit de VRoid-hoek laten meelezen |
| A3 | **プリントしよう** is los te dubbelzinnig: プリント betekent in het Japans eerst papier of foto afdrukken (プリント = hand-out, フォトプリント). Een VRoid-maker zonder printer leest niet meteen 3D-printen. Overal elders (titel, pagina) staat 3Dプリント. Staat ook maar ±0,6 s in beeld. | feit (woordgebruik), effect vermoeden | hoog | |
| A4 | **Hook-beeld 0 tot 1,1 s: 画面の中？ raakt de bovenrand van de telefoon.** De onderkant van 画面の中？ (rand en schaduw) valt over de zwarte telefoonrand; in het Engels zit er ruimte tussen. Juist het eerste beeld. | feit (uitsnede op 1080 px) | hoog | |
| A5 | **Eindkaart: label レンダー raakt de gele pil リンクはプロフへ.** Label x 60 tot 245, pil begint bij x 246 tot 249 (alpha gemeten in `lagen_ja/eind.png` en `render.png`), zelfde hoogte. Ze plakken aan elkaar en lezen als één rommelig blok. In het Engels zit er ±90 px tussen omdat "link in bio" smaller is. | feit | hoog | |
| A6 | Yu Gothic Bold: kleine kana (ィ ュ ょ), volbreedte ？ en ！, 、 en 。 zien er goed uit; geen tofu of rare tekens. Blender in Latijn naast kanji (Blenderの経験は不要) oogt netjes. | feit | hoog | |
| A7 | 9 gewrichten in de beschrijving (首・肩・ひじ・股関節・ひざ = 1+2+2+2+2) klopt met de pagina (ひじ/ひざ ヒンジ, 肩/首 ボールジョイント, 股関節 ヒンジ). | feit | hoog | |
| A8 | Link `https://dortus.com/ja/avatar/?utm_source=yt-droom1-ja` geeft 200 (curl), pagina heeft Amami en utm-door.js; utm_source is uniek (grep). | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten of dat het klikt. その手に。 komt op de eindkaart na プリントしよう en naast "Blenderの経験は不要/リンク": leest als belofte (jouw avatar, in je hand), niet als bewijs. Label レンダー staat er continu bij. | feit | hoog | 5 |
| B2 | Beschrijving zegt eerlijk 映像はレンダーです（実物のプリントではありません）. Goed. | feit | hoog | 5 |
| B3 | Geen AI in titel of beschrijving, geen AI-beeld of AI-stem; CC0-voorbeeldavatar genoemd. | feit | hoog | 5 |
| B4 | Kaart zegt Altered content: nee. De Engelse Short werd door de hoofdchat met AI-gebruik **Ja** geplaatst (geplaatst.md 11 dec 16:47, om de muziek uit door Claude geschreven code). Beide kunnen verdedigd worden (REGELS.md: false bij code-geluid), maar dezelfde video hoort hetzelfde antwoord te krijgen. | feit | hoog | 5 (eerlijk, consequent) |
| B5 | Geen persoonsgegevens in kaart of beschrijving. | feit | hoog | 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | レンダー is Blender-jargon (zo heet het menu in de Japanse Blender), maar een gewone VRoid- of VTuber-kijker kent eerder レンダリング of CG. Het label moet in één oogopslag zeggen "geen echte foto". | Label `CG映像` of `レンダリング映像` (past in dezelfde maat) | klein |
| C2 | リンクはプロフへ is begrijpelijk maar net iets stijf; op Japans TikTok/Shorts is de vaste vorm プロフのリンクから of 詳しくはプロフから. Let op: op YouTube wijst "プロフ" naar de kanaallink, en die gaat naar `dortus.com/yt/` (Engels). Een Japanse kijker die de tekst volgt komt dus op een Engelse pagina. | Tekst `詳しくはプロフから`; hoofdchat beslist of de kanaallink of een vastgezette reactie naar `/ja/avatar/` kan | klein |
| C3 | Blenderの経験は不要 is correct maar formeel, voelt als een folder. | `Blender未経験でもOK` (casual, zelfde belofte, CLAUDE.md staat "No Blender experience needed" toe) | klein |
| C4 | まだ画面の中？ werkt. Iets scherper en natuurlijker: alleen op een scherm, nog niet in je hand. | `まだ画面の中だけ？` (past op één regel bij 120 px niet; twee regels まだ / 画面の中だけ？ wel) | klein |
| C5 | YouTube-titel mist het zoekwoord 3Dプリント; daar zoeken Japanse makers op. | `画面の中のアバターを、その手に。VRoidを3Dプリントできる可動フィギュアに #shorts` | klein |
| C6 | Beschrijving: "Click Joints ProはBlenderアドオンで、Blenderの経験は不要です。" loopt stroef (twee keer Blender in één zin). | `Click Joints ProはBlenderのアドオンです。Blenderを使ったことがなくても大丈夫。` en `映像はBlenderのレンダリングです（実物のプリントではありません）。` | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Beeld is dezelfde 8 als de Engelse versie (`uit4.mp4`, keuring v3b) en het Japans klinkt echt. Maar het hook-beeld (A4) en de eindkaart (A5) hebben elk een tekst die tegen iets aan plakt; het Engels heeft daar ruimte. Juist eerste en laatste beeld. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Haak, 9 stippen en de drie poses (手をふって。/歩いて。/キメポーズ！) werken in het Japans net zo goed; その手に。 is een sterke slotzin. |
| Zou Thijs er trots op zijn? | 7 | Met A3 tot A5 opgelost: 8. Nu zie je dat de Japanse tekst in de Engelse opmaak is geschoven zonder na te meten. |

## Moet (blokkeert akkoord)
1. **A4, hook raakt telefoon.** In `tekst_ja.py` laag h1 hoger zetten, bijv. `laag("h1", [...], y=190)` of de maat naar 112. Controle: tussen de onderkant van 画面の中？ en de telefoonrand een zichtbare strook achtergrond, zoals in het Engels.
2. **A5, label レンダー plakt aan de pil.** Pil smaller (lettermaat 62 naar 54) of de pil een regel lager dan het label, of het label op deze kaart 60 px hoger. Minstens ±40 px lucht tussen label en pil.
3. **A3, プリントしよう wordt `3Dプリントしよう`** (118 px past op 1080 breed: 8 tekens, ±950 px; anders 108 px). Overweeg deze laag ±0,2 s langer te laten staan.

## Kan (mag later)
- C1 label `CG映像` of `レンダリング映像` in plaats van レンダー (eerlijkheid wordt duidelijker voor niet-Blender-kijkers).
- C2 `詳しくはプロフから`; en de Japanse kijker via de kanaallink of een reactie naar `/ja/avatar/` sturen (hoofdchat).
- C3 `Blender未経験でもOK`.
- C4 `まだ` / `画面の中だけ？`.
- C5 en C6 titel en beschrijving zoals hierboven.
- B4 Altered content/AI-gebruik hetzelfde invullen als bij de Engelse Short.

Nakeuring: alleen de drie moet-punten, op nieuwe beelden bij 0,5 s, 4,0 s en 9,5 s.

## Nakeuring
Wat ik keurde: nieuwe `uit4_ja.mp4` (10,7 s), beelden elke 0,5 s plus uitsneden op volle resolutie bij 0,5 s, 4,0 s en 9,5 s (scratchpad `keur-ja/na/`); bijgewerkte kaart.
Akkoord: ja

| Moet | Uitslag | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 Hook raakt telefoon | Opgelost. まだ / 画面の中だけ？ staat met een duidelijke strook achtergrond boven de telefoonrand, ook in het tweede beeld (scherm barst). 画面の中だけ？ past ruim op de breedte. | feit | hoog |
| 2 レンダー plakt aan pil | Opgelost. Het onderblok staat hoger; tussen de pil 詳しくはプロフから en het label レンダー zit nu ±70 px lucht (op 1080 px), ze lezen als losse elementen. | feit | hoog |
| 3 3Dプリントしよう | Opgelost. Past op één regel met marge links en rechts, goed leesbaar; geen verwarring meer met papier printen. | feit | hoog |

Ook nagekeken: Blender未経験でもOK en 詳しくはプロフから zien er goed uit in het font; titel en beschrijving op de kaart zijn natuurlijk Japans en eerlijk (映像はBlenderのレンダリングです（実物のプリントではありません）); 9 gewrichten kloppen; link met utm_source=yt-droom1-ja ongewijzigd; Altered content gelijk aan de Engelse Short. レンダー blijft op verzoek van de hoofdchat: in orde, het label staat de hele video in beeld.

Blijft voor de hoofdchat (geen moet): op YouTube wijst プロフ naar de kanaallink `dortus.com/yt/` (Engels).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Zelfde niveau als de Engelse versie (8); de twee plakkende teksten zijn weg, eerste en laatste beeld zijn nu schoon. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Haak is scherper geworden (だけ), slot その手に。 sterk. |
| Zou Thijs er trots op zijn? | 8 | Japans klinkt echt en de opmaak is nu nagemeten. |
