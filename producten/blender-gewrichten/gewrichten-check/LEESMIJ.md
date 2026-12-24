# Gewrichten-check (E22, 24 dec 2026). Concept, niet live, nog niet gekeurd
Gratis pagina: sleep een .vrm of .glb erin en zie welke van de negen gewrichten Pro waarschijnlijk plaatst. Alles draait in de browser.
Beoogd adres: `/click-joints/joint-check/`.

- `gewrichten.js`: rekendeel, los te gebruiken (geen DOM). `meet(stukken)` een keer per figuur, `oordeel(meting, mm)` meteen (schuif). Past zo ook in de probeerpagina.
- `lezer.js`: kopie van `../../bind-to-rig/bone-heat-check/kern.js`, alleen `lees` wordt gebruikt.
- `werker.js`, `pagina.js`, `pagina.css`, `index.html`: de pagina. `/styles.css`, `/site.js` en `/utm-door.js` komen van de site.
- `node test.js`: voorspeld naast echt. Modellen: `dortus-uitgaven/gewrichten-check-modellen` (niet in de repo).

## Hoe hij kiest
Figuur in blokjes (400 over de hoogte), dan per gewricht op de eerste drie plekken langs het bot de doorsnede weghalen en kijken of het lid los is van romp en andere been. Een losse mouw of rok om het lid telt mee. Daarna dikte en lengte. De maten voor elleboog en knie volgen uit `scharnier_vorm.maten`; NEK, DIJ en SCHOUDER zijn geijkt op de tien figuren hieronder.

## Voorspeld en echt, 30 cm
| Figuur | Voorspeld | Echt | Mis |
|---|---|---|---|
| D | 9 | 9 | |
| E | 9 | 9 | |
| F (oudere Pro) | 9 | 8 | nek |
| G | 8 | 8 | |
| Victoria Rubin | 8 | 8 | |
| Sendagaya Shino | 7 | 6 | schouder |
| Sakurada Fumiriya | 5 | 3 | twee schouders |
| AvatarSample_C | 4 | 3 | schouder |
| AvatarSample_A | 2 | 2 | |
| AvatarSample_B | 2 | 0 | twee ellebogen |

83 van 90 goed. De beste vaste gok per soort gewricht haalt 60 van 90, altijd "ja" 56. Gemiddeld 0,7 gewricht ernaast, tegen 3,4 bij altijd negen.

## Wat je moet weten
- De laatste zes uitslagen komen van het cloudproject (DERDEN). Welke figuur bij welk cijfer hoort is door E19 uit de kleding afgeleid; alleen B staat bij naam op de site.
- Dezelfde figuren zijn gebruikt om af te stellen. Er is geen onafhankelijke toets. G en Victoria hebben bijna hetzelfde lijf.
- Buiten VRoid: een figuur vergeleken (KayKit Skeleton Warrior, 24 cm), voorspeld 4, echt 2. Daarom de waarschuwing op de pagina.
- 17 en 25 cm rusten op een figuur (D). Op 25 cm ligt de elleboog op de grens.
