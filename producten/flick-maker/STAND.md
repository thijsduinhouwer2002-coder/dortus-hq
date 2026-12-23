# Stand rekenkern, wo 23 dec 2026 13:00 NL (F14: maat, vaste stop, klikdop, punt)
**Alles is berekend, niets is geprint.** Bouw tegen `kern/index.js`: bestaande functies en instellingen zijn gelijk gebleven, er kwam alleen iets bij.

| Standaard: 770 mm, 6 schalen, speling 0,4 | Voor | Na |
|---|---|---|
| Zwakste koker breekt bij (rond / zeshoek / ster / kling) | 7,5 / 8,0 / 10,3 / 21,9 N | 28,7 / 30,5 / 28,1 / 30,1 N |
| Dikte van de binnenste staaf bij rond | 6,8 mm | rond 12 mm |
| Breedte van de greep bij rond / zeshoek / ster / kling | 23 / 23 / 41 / 46 mm | 36 / 36 / 60 / 59 mm |
| Gewicht massief, rond / ster / kling / hart / poot | 68 / 121 / 142 / 186 / 656 g | 127 / 191 / 169 / 178 / 645 g |
| Hoogte op het bed | 170 mm | 149 mm |
| Lengte bij printer 0,1 mm krapper / ruimer | 620 / 920 mm | 745 / 795 mm |
| Printer 0,3 mm ruimer | valt eruit vanaf 0,17 | 845 mm, 10 mm in elkaar; valt eruit vanaf 0,5 |
| Nog in elkaar bij 0,4 mm | 50 mm | 25 mm |
| Speling 0,20 tot 0,28 | geweigerd | werkt, zelfde hoogte |
| Dop | 0,19 mm los, lijmen | vier kliklippen, neus grijpt 0,44 mm |
| Naam EMMA op ster | liep door zichzelf | hersteld, en de toets keurt het nu af |
| Punt | stomp vlak | spits met bolle top bij 6 van 10 vormen |

- `node kern/test.js`: 115 modellen, 0 fout, 10 van 10 vormen. `proef/keur.py`: 22 van 25 goed. De andere drie zijn de proeven met een afwijkende printer; die zakken op de afwijking zelf (wand 1,10, speling 0,30, dop niet precies passend), niet op het uitschuiven.
- **Prijs van de stop:** de overlap is 25 in plaats van 50 mm, en de grepen zijn dikker. Rond en zeshoek wegen bijna het dubbele.
- **Hart, poot, bliksem en klaver** krijgen een afgeronde top, geen echte punt (uitleg in `LEESMIJ.md`).
- **Aansluitmaat** voor de losse greep (D13): onderste 34 mm glad, `ontwerp(...).aansluiting.omtrek`. Zie `LEESMIJ.md`.
- De dop hoeft niet meer gelijmd: zeg in het scherm "druk hem vast tot hij klikt, nadat alles los is".
- Nog open uit `proef/uitslag.md`: tekens van een telefoon (`❤️` en `’`), naadgroefje, en poot, boom en bliksem zijn zwaar.
- Ontbreekt nog: de kromme en draaiende vormen uit `vormen/` en de naam als apart vlak met eigen kleur.
- 3MF is nog in geen enkel printprogramma geopend: bied alleen STL aan.
