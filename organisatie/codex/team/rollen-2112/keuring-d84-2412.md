# Keuring cloudtakken Click Joints (PR 1276 en 1269), do 24 dec 2026 05:45 NL, D84
Wat ik keurde: `pt/uv6o0g` t/m be95c2d8 (PR 1276; na 04:34 kwamen er nog twee commits, 04:48 en 05:24, de laatste gelezen via GitHub) en `pt/um771v` dfdc8564 (PR 1269).
**Akkoord: nee, allebei nog niet samenvoegen. Niets in 0.1.15.** De richting is goed. Een nieuwe fout blokkeert.
Hoe: code gelezen, samenvoegen nagedaan op losse bestanden, twee rekenfuncties buiten Blender gedraaid. **Blender niet gedraaid.** Op beide PR's draaide na deze commits alleen de automatische keurder, geen Blender-toets op GitHub (GEZIEN).

## 1. Wat is geraakt
- **Verboden bestanden: niets** (`naden.py`, `grof_net.py`, `toetsen_dun.py`; GEZIEN). Let op: `betaald/dun.py` is wel gewijzigd (1 regel, vaste volgorde).
- **Geen bestaande toets of grens soepeler.** Wel is in be95 een eigen nieuwe toets aangepast (STL met Subdivision): hij zet nu zelf de stand gelijk. Verdedigbaar, zie fout 3.
- 1276: acht gedeelde bestanden, zes in `betaald/`, twee nieuwe toetsen. Click Cuts zat er een kwartier in en is er weer uit; netto niets.
- 1269: `wegwijs.py`, `paneel.py`, `gesloten.py`, `gewricht.py`, CHANGELOG, README, `init_betaald.py`. `toets_zips.py`: alleen de lijst gekeurde bestanden bijgewerkt.

## 2. Fouten
| # | Geval | Zeker | Gewicht |
|---|---|---|---|
| 1 | **Nieuw in 1276: Place joint gooit kleine details van het model weg, zonder melding.** Figuur van 200 mm met 220 losse knoopjes van 1 mm: `los_stuk.ruim` haalt alle 220 weg (met 120 knoopjes: 0; de versie van 02:10 ook 0). Oorzaak: vanaf 200 stukken krijgt een stuk geen kader maar een middelpunt, dus niets wordt herkend (`_stukken`); sinds 04:34 tellen kleine stukken bovendien niet meer mee. Herstel: altijd het echte kader rekenen | feit, buiten Blender nagespeeld | moet |
| 2 | **1269: los onderdeel telt als holte.** L-vormig lichaam met een los omgekeerd blok in de hoek, 40 mm ernaast: telt 1, moet 2. Een zwaard met omgekeerde vlakken naast het been krijgt dus geen tip. Het tellen duurt nu 3,1 s in plaats van 0,7 s bij 250.000 punten (drukke pc) | feit, buiten Blender | vervalt als de telling eruit gaat |
| 3 | STL volgt nu de renderstand van een modifier. Blenders eigen STL-knop doet dat pas sinds 5.2; 4.2 tot en met 5.1 nemen wat je op het scherm ziet (broncode GitHub, GEZIEN). Speelt alleen als iemand na het snijden zelf een modifier toevoegt | feit | kan: alleen vanaf 5.2 |
| 4 | Pro in 4.2: het scharnier gebruikt daar bewust de gewone `een_lid.bereid`, omdat een diep omhulsel het andere onderbeen kwijtraakte (run 28). Die gewone versie krijgt nu ook punten tot de volle diepte (`_huid_punten`) | vermoeden | toetsen voor Pro |
| 5 | Pengat vrijgemaakt en `pen_in_b` nieuw, maar geen toets met een pen | feit | moet |
| 6 | Na "Nothing was cut: the Boolean solver ... did nothing" (1276) zegt 1269 er bij losse stukken achteraan dat die de reden kunnen zijn | feit uit de code | moet bij samenvoegen |
Goed: na `bereid` worden de kogelmaten gewist, en de zorg van de automatische keurder over `HEEL_VLAK` klopt niet: die tak roept `bereid` niet nog eens aan.
**Zes punten van E24:** 2 half (kogel tussen twee benen en kruimel wel, pen niet). Open: 1 paneel hapert, 3 toetsen draaien nergens mee, 4 woord "Pro" (nu drie plekken: `los_stuk.py` 14 en 16, `gewricht.py` 461), 5 Figure from rig stopt bij "loose piece" of vaste kogel omdat de reden niet doorkomt, 6 Blender 4.2.
**Van E15 open:** README noemt nog "9 of 9, 8 on another, 7 of 9"; tellen is trager geworden.
**Botsingen (nagedaan, GEZIEN):** 1276 met 1269: alleen Check mesh in `gesloten.py`. `e18-exploded.patch` past op 1276 en op beide samen. `paneel.py` van 0115-c gaat met beide schoon samen. Inhoudelijk wel: 1269 zegt bij het volgende gewricht nog "Turn off Exploded view.", na e18 hoeft dat niet. Die regel moet weg.

## 3. Splitsing
- **Gratis 0.1.16 (rond 14 jan):** uit 1276 `gewricht`, `een_lid`, `los_stuk`, `gesloten`, `drie_mf`, `exporteer`, `paneel`, `schaal`, `toetsen_fouten`; uit 1269 de tips, zonder telling en `_holtes`. Eerst e18. Niet klaar op 10 jan: dan 0.1.17.
- **Pro (STOP-PRO, alleen na een ja van Thijs):** alles in `betaald/`, `toetsen_beeldje_schaal.py`, `init_betaald.py`. In een aparte PR, na het gratis deel (`beeldje.py` en `figuur.py` gebruiken nieuwe functies daaruit). De acht gratis bestanden zitten ook in Pro: de verkochte zip verandert niet, maar een volgende Pro-zip van main wel. Dus 0.1.16 van een eigen tak bouwen, en pas naar main als fout 4 en E24 punt 5 weg zijn.
- **Click Cuts:** niets in deze PR. Het project kondigt een eigen wijziging aan: niet bouwen zonder ja van Thijs.

## 4. Nog te bewijzen in Blender (5.3 en 4.2.23)
| Wat | Toets |
|---|---|
| Losse brokken, vaste kogel, Make watertight, tijden | `e24-proef.py`; **zet eerst `VERSIES["tak"]` op de nieuwe commit**, hij wijst nog naar 0c2b4a66 |
| Kleine details blijven, pen, kruimel, export | `toetsen_fouten.py`, plus twee nieuwe gevallen: 220 knoopjes en een pen naast een ander been |
| Tweede gewricht met Exploded view | `e18-exploded-proef.py` en `toets_0115.py` op de samengevoegde code |
| Gratis geheel | `test_achtergrond.py` (met kraag en wegwijs), `toets_zips.py` |
| Pro blijft gelijk | `toetsen_een_lid.py`, `toetsen_scharnier.py`, `toetsen_vroid_haar.py`, E19 fase 3 |

## 5. Antwoord aan het project (klaar om te sturen)
Dank, de richting klopt en de verboden bestanden zijn niet geraakt. Nog niet samenvoegen. Graag in deze volgorde:
1. Nieuwe fout sinds dc2dfcee: `los_stuk.ruim` wist kleine details bij modellen met 200 of meer losse stukken. 220 blokjes van 1 mm op een figuur van 200 mm: alle 220 weg, zonder melding. Reken in `_stukken` altijd het echte kader en voeg dit geval toe als toets.
2. Splits PR 1276: gratis deel in een PR, alles in `betaald/` met `toetsen_beeldje_schaal.py` in een andere. Pro ligt stil tot Thijs ja zegt. Click Cuts ook: niets bouwen.
3. Nog open van de vorige keuring: `schaal.maat_mm` maakt het paneel traag bij grote figuren; `toetsen_fouten.py` moet meedraaien in `test_achtergrond.py` en bij een vastloper code 1 geven; het woord "Pro" weg uit `los_stuk.py` en `gewricht.py`.
4. `gewricht.py` is gedeeld met Pro. Zet bij "loose piece" en bij een vaste kogel de reden in `bron["cj_weigering"]`; `plaats_gewricht` leest dat al. Zonder reden stopt Figure from rig bij de eerste plek. Voor de vaste kogel moet `rig.py` die tekst ook herkennen: dat ene regeltje in de Pro-PR.
5. Voeg een toets toe voor een pen naast een ander been.
6. STL in renderstand alleen vanaf Blender 5.2; daarvoor nam Blender zelf de schermstand.
7. PR 1269: haal de telling van losse stukken met `_holtes` weg en gebruik `in_elkaar` van 1276. Haal ook "Turn off Exploded view." weg (0.1.15 lost dat op) en de cijfers 9, 8 en 7 uit de README.
8. Draai daarna de volle gratis toets in 4.2.23 en 5.3 en zet de uitslag in de PR. Geen nieuwe functies erbij: doel is 0.1.16 rond 14 januari, klaar uiterlijk 10 januari.
