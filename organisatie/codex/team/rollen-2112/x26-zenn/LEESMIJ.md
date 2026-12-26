# X26: tweede Zenn-artikel (Blender-booleans), 25 dec 2026. CONCEPT, nog keuren
**Poort vóór plaatsen:** de code is NIET gedraaid (ik mocht geen Blender). Hij is ingekort uit de scripts van X23. Draai `boolean_check.py` één keer in 5.3.0 en 4.2.23: `blender -b --factory-startup --python boolean_check.py`. Verwacht: 134 bij 0 graden, 0 bij 1 graad; voor omzetten 20 en 60 False; erna 20 en 25 False, 27 True. Wijkt het af, dan niet plaatsen. Het korte tweede codeblok (Solidify) proberen op een VRoid-haar.

## Regels van Zenn (GEZIEN 25 dec, curl zenn.dev/guideline en /terms)
- Reclame: 「製品や採用の宣伝が主目的の投稿は避けてください。…宣伝は記事末尾の固定メッセージ程度が望ましいと考えています。」 Voorwaarden verbieden: 「広告または採用を主な目的としたコンテンツを投稿する行為」. Eigen product mag dus kort onderaan.
- Hulpmiddelen: 「生成AIの活用は禁止していません。…ただし、内容の正確性を確認せずに投稿することや、フォロワー獲得やスコア上昇を目的として記事を乱造することは控えてください。」 Niet verboden; een plicht om het te vermelden vond ik niet in richtlijn of voorwaarden.
- **Besluit hoofdchat:** het artikel van 12 dec eindigt met een zin dat AI hielp. Dit concept heeft die zin niet (Thijs 23 dec: niet uit onszelf noemen). Vraagt een lezer het, dan eerlijk antwoorden.

## Wat goed loopt (GEZIEN, openbare Zenn-API, 60 per onderwerp, alleen 2025 en 2026)
- Ons eerste artikel: 0 likes, 0 bewaard, 0 reacties na 13 dagen (5.095 tekens). Weergaven zijn niet openbaar.
- Blender: 53 en 52 likes voor Blender MCP (6.006 en 8.134 tekens), 14 voor "Meshy-textuur repareren in Blender" (5.251). 3D-printen: 97, 84 en 38 (2.885 tot 6.287). VRM: 23 en 13, VRoid hooguit 6: klein publiek.
- Titelvorm: eigen ervaring met een getal ("208回印刷して分かった", "〜した話"). Daarom staat 134 naar 0 in de titel. Boolean-fouten met bpy: geen Zenn-artikel gevonden in één zoekvraag.

## Plaatsen
1. Eerst de poort hierboven, dan een aparte keuring van feiten en Japans.
2. Zenn: type tech, emoji 🔩, topics blender, python, 3dプリンター, 3dcg, vroid. Het deel tussen de `---` niet meeplakken.
3. Beelden uploaden op de twee plekken `（ここに ….jpg）`. Echte Blender-schermbeelden, zelf bekeken, in `C:/Users/thijs/Projects/dortus-uitgaven/winkelset-2212/oud-live/site/click-joints/gids/ball-joint-3d-print-blender/`: `3-exploded.jpg` en `4-too-far.jpg` (staan ook op de gids).
## Meten
`utm_source=zenn-boolean`: bezoek op 1 en 8 jan, plus likes via `https://zenn.dev/api/articles/<slug>`. Vergelijk met `web-zenn`.
Let op: `web-zenn` (eerste artikel) heeft geen enkele regel in `meters/bronnen.csv`. Er is dus nog geen gemeten bezoek vanaf Zenn.
**Niet in het artikel, wel in de X23-logs:** in 5.3.0 ging het met de solver Manifold zonder draaien ook 12 van 12 goed; Solidify Complex met Thickness Mode Fixed gaf 69 mm, geen pieken. Mag erin als de hoofdchat dat wil, want een lezer kan ernaar vragen.
