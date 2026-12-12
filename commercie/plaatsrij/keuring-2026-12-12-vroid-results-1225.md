Akkoord: ja

Keuring Daan (uiterlijk), za 12 dec 2026. Gekeurd: de ongepushte wijziging in dortus-site (21 bestanden: 3 testrenders, 2 og-beelden, 16 pagina's).

Wat ik zelf deed: de drie renders en beide og-beelden bekeken, oud en nieuw naast elkaar (oud-nieuw-results.jpg, og-oud-nieuw.jpg, og-ja-oud-nieuw.jpg); md5 van de site-bestanden vergeleken met de uitvoer in demo-1225 (alle 5 gelijk); uitslag.json en demo.log gelezen (Blender 5.3.0, 300 mm, 9 geplaatst, 0 overgeslagen, 10 delen); gegrept op 1.2.21, 1.2.25, skirt, スカート en 60 in de hele site.

## Moet (blokkeert akkoord)

Niets.

- Niets nep: de site-beelden zijn byte voor byte de uitvoer van de demostraat; de rok in de renders is echte geometrie in het blauwe romp-deel, met in het uiteengetrokken beeld de twee kleine happen in de voorzoom die de tekst noemt.
- Label: beide og-beelden hebben "Render" / "レンダー" linksonder op het beeld; op de pagina's staat bij elk resultaatbeeld "Render." of "Render in Blender, not a print." in het bijschrift.
- Teksten en alt-teksten kloppen met de beelden en met joints.txt: 9 van 9, ellebogen en knieën 0 tot 135°, heupen 0 tot 56° links en 0 tot 60° rechts, nek en schouders ±20°. Alt "head and arms off at the ball joints ... legs off at the hip hinges" en "elbows and knees bent" kloppen met het nieuwe beeld.
- Geen onware resten: 1.2.21 staat alleen nog bij de Mixamo-testfiguur (mixamo-gids, resultatenblok home van Click Joints, netjes gesplitst in de lede) en in de docs als "vanaf versie 1.2.21" bij twee functies; dat klopt. De zin "In these images (1.2.21) the skirt was lost." en de Japanse tegenhanger zijn overal weg. Persmap "Pro version 1.2.25" klopt: 1.2.25 staat sinds 17:54 in alle winkels (geplaatst.md).
- Japans: correct en natuurlijk. "股関節は脚を前に0〜56度（左）・60度（右）振れるヒンジ" is goed leesbaar. De zin op de pixivFACTORY-gids "スカートの扱いは Pro 1.2.25 で変わりました（下の「正直に」をご覧ください）" klopt nog en het kopje 正直に bestaat op die pagina.
- Beter dan het oude: de rok is terug, het figuur ziet er af en compleet uit in plaats van met een kale band op de heup. Belichting, kleuren, uitsnede en maat (800x1000) gelijk aan de oude set. Het JA-og in Yu Gothic past bij de kop.

## Kan

1. og-beelden: de regel "Figure from rig in Pro 1.2.25:" (EN) begint ongeveer 3 px rechts van de regels eronder (gemeten: 63 tegen 60/61); op het JA-beeld schuiven de vier nieuwe regels 1 tot 3 px heen en weer (63 tot 65). Op ware grootte nauwelijks te zien, bij het volgende og-beeld de x-positie vast zetten.
2. Het og-beeld houdt dezelfde URL (avatar/og-2026-12.jpg). X, Facebook en Discord kunnen het oude beeld (zonder rok, "1.2.21") nog dagen uit hun cache tonen. Een nieuwe bestandsnaam of ?v=1225 in og:image en twitter:image lost dat op.
3. Engels: "the hips hinges that swing the leg forward 0 to 56° (left) and 60° (right)" leest stroef ("the hips hinges", en "60° (right)" mist "0 to"). Beter: "the hips hinges that swing the leg forward, 0 to 56° on the left and 0 to 60° on the right". Zelfde kan in het Japans: "左は0〜56度、右は0〜60度".
4. avatar/free-kit (EN) zegt dat de rok van de kit korter is omdat de panelen wegvielen; de JA-pixivFACTORY-gids zegt er al bij dat de kit van voor 1.2.25 is. Dezelfde halve zin ("made before Pro 1.2.25") op de EN-kitpagina voorkomt dat een lezer denkt dat Pro de rok nog steeds weglaat.
5. uitslag.json meldt "check_zegt_dicht": false. Geen pagina belooft een dichte mesh, dus geen probleem voor deze keuring, maar de maker kan nagaan wat dat betekent voor de STL's.
