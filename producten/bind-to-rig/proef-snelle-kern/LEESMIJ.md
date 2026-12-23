# Proef: snelle rekenkern voor Click Bind (E2, 23 en 24 dec 2026)

**Antwoord: ja, sneller en gemiddeld beter dan Click Bind 0.2.4 in onze maten, maar geen 0,5 seconde en nog geen product.** Los prototype, alleen Python en numpy (zit in Blender), eigen code. Nooit in Blender gedraaid en niet met eigen ogen bekeken: alleen cijfers.

## Uitslag (GEZIEN, `uitslag-afstel.json` en `uitslag-toets.json`)
Click Bind is op dezelfde figuren met dezelfde maten gemeten in M27 (`dortus-uitgaven/bindmeting-2312`, `maat.py`). Afgesteld op de ene helft, daarna een keer gemeten op de andere.

| Gemiddeld | afstel: snel | afstel: Click Bind | **toets: snel** | **toets: Click Bind** |
|---|---|---|---|---|
| Juiste hoofdbot | 79,8% | 69,2% | **77,2%** | **59,4%** |
| Gemiddelde fout van de gewichten (100 - overlap) | 22,3% | 30,2% | **28,0%** | **35,5%** |
| Foute punten in de houding | 4,8% | 8,5% | **3,3%** | **12,4%** |
| Grootste extra rek (van de hoogte) | 1,8% | 2,6% | **1,6%** | **2,5%** |
| Figuren in de vergelijking | 5 | 5 | 6 | 6 |

Per figuur op de toetshelft, snel tegen Click Bind:

| Figuur | hoofdbot | foute punten | rekentijd (cpu) snel | tijd Click Bind (klok) |
|---|---|---|---|---|
| vroid-f | 53 / 34 | 3,7 / 14,1 | 3,9 s | 43 s |
| kaykit-knight (losse delen) | 77 / 94 | 0,0 / 0,0 | 0,8 s | 25 s |
| kaykit-skeleton-mage (losse delen) | 90 / 80 | 2,8 / 2,2 | 0,7 s | 15 s |
| cesiumman | 94 / 23 | 3,1 / 4,5 | 0,2 s | 3 s |
| xbot | 82 / 72 | 7,1 / 9,2 | 2,2 s | 21 s |
| seed-san | 68 / 53 | 3,2 / 44,2 | 3,7 s | 117 s |
| tps-soldaat | 34 / geen | 39,4 / geen | 2,8 s | na 15 min hele proef niet klaar |
| robotexpressive (stijve delen) | 64 / geen | 24,4 / geen | 0,7 s | niet met deze maat gemeten |

Met de vaste grenzen van M27: van de elf figuren met een uitslag van Click Bind drie keer beter (soldier, vroid-f, seed-san), acht keer gelijk, nul keer slechter. Tegen de beste gratis manier uit M27 op de zeven toetsfiguren daar: zes keer winst, een verlies (tps-soldaat). Click Bind 0.2.4 haalde op die zeven drie winst, een gelijk, drie verlies. Let op: M27 mat de gratis manier zonder eerst dubbele punten samen te voegen; met samenvoegen kan gratis beter uitvallen, vooral bij KayKit.

## Snelheid, eerlijk
- Rekentijd van de processor: middelste 0,95 s (afstel) en 1,49 s (toets), hoogste 3,9 s.
- De klok zei veel meer: middelste 10 tot 14 s. De pc zat vol met de filmfabriek en ons proces kreeg maar een klein deel. Click Bind draaide op 23 dec ook niet op een lege pc (vroid-d 30,9 s, op 16 dec 7,6 s). Klok tegen klok is dus niet zuiver.
- Een eerste, eenvoudiger versie deed op een rustig moment vroid-d in 1,35 s op de klok. Verwachting voor deze versie op een vrije pc: 0,3 tot 3 s (GOK). De 0,5 s van Adaptive Auto Skinning (eigen opgave, DERDEN) halen we met numpy niet bij grote figuren.
- Laden, gewichten terugschrijven in Blender en de houdingscontrole zitten er niet in.

## Hoe het werkt
Staat boven in `snelle_kern.py`: grof vullen in blokjes, afstand door het lijf vanaf alle botten tegelijk, zachte grens die niet afhangt van hoe dik het lijf is, losse delen volgen hun eigen bot, gladstrijken langs het oppervlak.

## Waar het zwak is
- **tps-soldaat** (145 botten, veel uitrusting): 39% foute punten, slechter dan de beste gratis manier (24%).
- **meshy-survivor** (hand vast aan de heup): 49% foute punten. **robotexpressive**: 24%.
- KayKit Knight en Barbarian: buik krijgt vaker de heup als hoofdbot dan bij de maker. In de houding geen zichtbaar verschil in de cijfers (0% fout).
- Weinig figuren, en VRoid en KayKit zitten in beide helften. De acht nieuwe .blend-figuren van M27, waaronder de lastige beul, trol en scifi-soldaat, zijn niet gemeten: deze lezer kan alleen .glb.
- `tripo-ranger` stond op de toetslijst maar viel af: het bestand is samengeperst.
- Xbot: hoofdbot beter, maar de overlap van alle gewichten is lager dan bij Click Bind (64,5 tegen 70,7%).
- Eindbotten: hier geraden, in Blender is er een echte staart. Een houding, geen handen of vingers apart gemeten.

## Verder?
**De moeite van een korte vervolgstap waard, geen reden om nu iets te verkopen.** Een dag: deze kern in Blender op dezelfde 20 figuren van M27 met `../proef-surface-heat/proef.py --cb`, plus kijken naar beelden. Doorgaan alleen als hij de vaste grens van M27 haalt (12 van 20 winst, hooguit 3 verlies, 5 van de 10 nieuwe) en ook tegen Surface Heat overeind blijft. Haalt hij dat niet, dan blijft STOPPEN staan. Snelheid alleen verkoopt niet: het gratis Automatic Weights doet het in 0,0 tot 4,7 s.

## Draaien
`python -B meet.py afstel` en `python -B meet.py toets` (`--bewaar` schrijft de json). Bestanden: `snelle_kern.py` (kern), `glb_lezen.py` (lezer), `meet.py` (meting). De toets is gebruikt: wie verder afstelt, heeft nieuwe figuren nodig.
