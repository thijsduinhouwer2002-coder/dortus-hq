# Keuring D44 · Click Bind voor Superhive · wo 23 dec 2026, afgerond do 24 dec · aparte keurder
**Akkoord: nee. Cijfer 6.** De cijfers zijn goed overgenomen, maar de sterkste vergelijking (73 tot 91 tegen 0 tot 2, en het hoofdbeeld) is niet gemeten met de gratis stappen die onze eigen FAQ voorschrijft.
Bekeken (GEZIEN): 21 json's, `meting.py`, `maat.py`, `draai.py`, de drie beelden groot en op 300 pixels. Niet: Superhive, Blender, blinde test (ontbreekt).
## Moet (blokkeert)
1. **De gratis route is zonder samenvoegen gemeten.** De FAQ zegt: eerst merge doubles, dan splitsen, en noemt "73 to 91 ... after the free fix below". In alle 20 json's staat `eerst_gelast: false`. De glTF-import knipt naden open. Nagerekend uit de .glb's, 0,0001 m, zonder Blender: Knight 195 losse delen zonder samenvoegen, 15 met; Barbarian 162 en 14; Skeleton Mage 266 en 17. De gescheurde hand van de Knight bestaat uit 10 stukken, na samenvoegen uit 1. Of het resultaat dan goed is, weet niemand. **Voor plaatsing meten:** de drie figuren met `_splits(..., lassen=True)`. Tot dan:
   - Beschrijving, KayKit-punt, tweede zin en verder: `Of every 100 points that should move, 38 to 99 ended up out of place with Automatic Weights, and 73 to 91 after separating the loose parts without merging doubles first. With Click Bind it was 0 to 2. We have not measured them with doubles merged first, and that may do better.`
   - FAQ 1: `after the free fix below` wordt `after separating the loose parts without merging doubles first (we have not measured it with merging)`.
2. **"Not done after 15 minutes" klopt niet.** De 15 minuten golden voor de hele proef: import 78 s, Automatic Weights 3 s, splitsen 140 s. Click Bind kreeg hooguit 11 min 20 s. Beschrijving: `One game soldier had not finished when our 15-minute test run ended, so we stopped it.` FAQ: `One game soldier with about 39,000 vertices had not finished when our 15-minute test run ended, so we stopped it.`
3. **De telling volgt niet uit de uitleg.** Er staat alleen "2% naast de plek", maar 3 van de 11 keer winst (VRoid F, Quaternius Knight, Mike) komt door minder rek; Mike had zelfs iets meer foute punten (20,0 tegen 18,4). Scifi-soldaat heet gelijk, terwijl wij 78% uitrekten en gratis 1%. Neem de strenge telling van E3, die ook al in de filmtekst staat: `came out ahead on 11, level on 4 and behind on 5. On the ten characters we had never tried before, it was 3, 3 and 4.` Voeg toe: `When that count was close, less stretching decided it.` FAQ 1: `on 4 of our 20` wordt `on 5 of our 20`.
## 1. Cijfers en kersen plukken
- Klopt: 38 tot 99 (37,8 / 48,7 / 98,7), 73 tot 91 (73,3 / 86,8 / 90,6), 0 tot 2 (0 / 0 / 2,2), VRoid 18 tot 19 tegen 13 tot 14, 11/5/4 en 3/4/3 volgens onze regel, drie zware uitrekkingen (34, 58, 78%) met waarschuwing, 18 van 19 onder een minuut, een keer 117 s.
- Openen met KayKit mag: "best fit" staat erbij en de verliezen direct eronder. Maar alle drie zijn van een maker en zijn figuren waar 0.2 op is bijgesteld. Zet erbij: `We improved Click Bind on these characters, so expect less on others.`
- Terecht misleidend volgens een kritische koper: de FAQ-zin uit punt 1, en "Left: loose parts separated" zonder te zeggen dat de naden open waren.
## 2. Tien seconden
Alleen dankzij titel en korte tekst. In de beschrijving staat de foutmelding pas onderaan, bij VRoid. Nieuwe eerste zin: `Blender says "Bone Heat Weighting: failed to find solution for one or more bones", or the arm moves and the hand tears apart?` Waarom betalen en wat eerst gratis: duidelijk. De gratis stappen in de beschrijving missen merge doubles; zet `Merge doubles, separate the loose parts, ...`.
## 3. Beelden
| Beeld | Op 300 pixels, zonder uitleg | Eerlijk | Cijfer |
|---|---|---|---|
| hoofd-1 | rood: kapotte hand; groen: hele hand. Meteen duidelijk, deze klik ik aan | zelfde figuur, houding en camera, maar links met open naden (punt 1) | 8 beeld, nu niet plaatsen |
| hoofd-3 | meisje in T-houding met oranje stokken, rechts zwaait ze | ja, met bijschrift: links is kale Automatic Weights, niet de gratis fix; opname 0.2.3 | 7 |
| hoofd-2 | zelfde, te klein | zelfde | 5 |

**Keuze:** hoofd-1 zodra links opnieuw is opgenomen na samenvoegen en het verschil blijft. Eerder live: hoofd-3, met `Main image: the same VRoid sample avatar and rig. Left: Automatic Weights failed, so the arms stay put; the gold bars show the arm bones. Right: Click Bind.` Licentie klopt: Knight CC0 (licentiebestand van de maker), AvatarSample_D CC0 (OpenGameArt). Blinde test en Daan of Lotte blijven nodig.
## 4. "Refused to bind"
Nergens meer in de vijf plekken; de filmtekst is 23 dec 23:53 aangepast. dortus.com, commercie en bind-to-rig: niets over deze soldaat ("refuses" gaat daar over Mirror en klopt). Nog te vervangen:
| Plek | Nu | Wordt |
|---|---|---|
| `lang_bind_knippen.json` 43 en 44, `langbind/vol/bone-heat-2312-181151-youtube.txt` 20 | `it had not finished after 15 minutes, so we stopped it` | `it had not finished when our 15-minute test run ended, so we stopped it` |
| zelfde json 43 en txt 20 | `The knight was measured the same way.` | `The knight was measured the same way, with fix 1 only; we did not measure it after fix 2.` |
| json 237 en 241, `.srt` 207 en de film op 5:39 | `11 better, 5 about even, 4 worse.` | `11 better, 4 about even, 5 worse.` |
| YouTube zelf: ingepland 23 dec 19:21, dus voor de aanpassing | waarschijnlijk nog "refused to bind" (niet gekeken) | **voor 25 dec 15:00** in Chrome de nieuwe tekst plakken |
