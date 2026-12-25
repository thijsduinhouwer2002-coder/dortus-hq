# X46 · Beeldplan Click Together met AvatarSample_G en D · ronde 2, vr 25 dec 2026
Besluit hoofdchat na proef 51813765535, staat als code in `plan.py` (KEUS). Kijkblad van ronde 2: `kladblad.jpg` (echte kleine Blender-renders, niet plaatsen).

| Nu op de site | Waar | Wordt (map `site/touch/`) | Maat | Beeld |
|---|---|---|---|---|
| `og.jpg` | og-beeld en bovenaan, en en ja | `high-five.jpg` | 1200x630 | **Hoofdbeeld.** High five dicht, teal, handen in het midden, allebei glimlach, zonder rondje |
| (nieuw) | en, ja, tweede beeld | `holding-hands.jpg` | 1200x630 | Handen vasthouden dicht, teal, ze kijken elkaar aan; rondje met de vingers, want die zijn hier klein |
| `panel-before-after.jpg` | en, ja | `floating-and-touching(-ja).jpg` | 1600x896 | Dicht, teal. Links nagemaakt, staat in beeld en eronder |
| (nieuw) | en, ja, bij de stappen | `start-and-result(-ja).jpg` | 1600x840 | Zoals ingeladen, en na een druk op de knop |
| `two-characters-touching.jpg` | en | `six-poses(-ja).jpg` | 1800x1350 | Zes houdingen wijd, teal |
| `help/og.jpg` | hulppagina | `help/start-and-result-og.jpg` | 1200x630 | Zelfde als start-and-result |

BOOTH (1200x1200): 1 high five met Japanse kop, 2 start en resultaat, 3 zweven en raken, 4 handen vast, 5 zes houdingen. YouTube (1280x720): vingers groot in beeld, FLOATING (recreated) in een rondje, want de film gaat over handen vasthouden. In `keuze/`: high five 1280x720 en 1200x1200 zonder tekst, handen vast zonder rondje.

**Belichting:** eerste proef had op de high five 50% van het figuur boven 250 in een kleur en 11% helemaal wit (gemeten op het contactblad). Nu ongeveer de helft van het licht en minder oranje. Gemeten in echte kleine Blender-renders (25 dec 18:15): 0,01% of minder; daarom is `helder` 8% lichter gezet. Opnieuw gemeten op alle 15 beelden: hooguit 0,5%. De run meet elk beeld zelf (`meting.txt`, "TE LICHT" boven 1%). Tweede stand: `rustig`, ongeveer een kwart donkerder.
**Gezicht van D:** camera recht ervoor in plaats van 12 graden opzij, hoofd 30 graden naar de camera, ogen 12 graden terug naar G, klein lampje aan de camerakant. G: hoofd 12, ogen 6 graden.
**Glimlach:** in de eerste proef stond er helemaal geen glimlach op: Blender leest de namen van de gezichtsstanden niet uit deze bestanden en noemt ze target_0, target_1 enzovoort. Nu haalt `touchset.py` de namen zelf uit het bestand; mond en wenkbrauwen staan op vol (MTH_Fun, BRW_Fun).
**Van ons, staat in de bijschriften:** glimlach, hoofd en ogen, licht, achtergrond. Handen, armen en lijf zijn overal de uitkomst van de add-on (0.1.4, draai van X40). Start-and-result, zes houdingen en de losse handen: niets aan houding of gezicht veranderd.
