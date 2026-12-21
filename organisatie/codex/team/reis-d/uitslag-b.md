# REIS-D-2112-B: terugval na een te kleine nekkogel (alleen lezen)

Bron: werkboom van main op 21 dec, producten/blender-gewrichten/click_joints/betaald/rig.py en nek_ruim.py. Log: run 50698169906 via `python3 organisatie/controle/actions.py 50698169906 --log`.

## 1. De voorwaarde

- Drempel (GEZIEN, rig.py:653 en 684-691): een nekkogel is te klein als `2 * r < KOGEL_MIN_DEEL_NEK * b`, met `KOGEL_MIN_DEEL_NEK = 0.35`, `r = cj_kogel_r / u` (straal in mm) en `b = cj_breedte_mm` (breedte bij de snede), beide van deel A of B van de net gemaakte kogel. Alleen als `ok` en `soort != "HINGE"`, en pas nadat de checks op los stuk, verloren stuk en beide dijen niets vonden (rig.py:1275-1289).
- Dan (rig.py:1297-1300): de snede wordt teruggedraaid, `melding` en `vangnet` worden de tekst "only a tiny ball fits here ..." en de lus gaat met `continue` naar de volgende kandidaat. Die `continue` komt voor de `verder`-toets (rig.py:1309), dus een te kleine kogel leidt altijd tot de volgende plek, ongeacht de tekst.
- Welke plekken (rig.py:1170-1183): eerst `kogel_schuif` langs de lidas (t_vrij, tot 7 tussenstappen per halve mm, t_oud, eventueel t_vrij + 0,3 mm; dubbele eruit, dus hooguit 10, GEZIEN rig.py:295-307), dan bij een lidas die meer dan 0,5 graad afwijkt dezelfde reeks met de lidas precies naar het kind, en bij NECK als laatste `nek_ruim_plekken` op hooguit 2 assen: `kandidaten[precies_vanaf]` (als die er is) en `kandidaten[0]`. nek_ruim levert per as alleen een plek als het ruimste punt bestaat en meer dan 0,5 mm van het oude midden ligt (nek_ruim.py:59). Dus 0, 1 of 2 extra plekken, op dezelfde hoogte langs de as, met een ander midden.
- Geen kleinere maat op dezelfde plek: de lus over kleinere kogels geldt alleen voor SHOULDER (rig.py:1336). De tweede ronde zonder kernregel alleen na "too close" (rig.py:1229). Voor de nek is elke nieuwe poging dus een nieuwe plek.
- Opgeven: de lus stopt bij de eerste plek die zonder fout lukt, bij een plek waar `plaats_gewricht` niet lukt met een melding buiten `verder` (rig.py:1320-1321; de sprong naar de precieze as bij rig.py:1312 kan daarvoor nog komen), of na de laatste kandidaat. Is het dan niet gelukt, dan wint `vangnet` (rig.py:1353-1354): "only a tiny ball fits here" staat in de lijst overgeslagen, ook als latere plekken op iets anders strandden of niets sneden.

## 2. Twee bronregels

- producten/blender-gewrichten/click_joints/betaald/rig.py:1183
  `kandidaten = kandidaten + nek_ruim_plekken(context, doel, eerst + [kandidaten[0]])`
- producten/blender-gewrichten/click_joints/betaald/rig.py:1299-1300
  `ok, melding, vangnet = False, fout, fout` gevolgd door `continue` (de te kleine kogel gaat door naar de volgende kandidaat)

## 3. Bewijst het log de poging op een andere plek?

Leeswijzer: `_log_maat` (rig.py:670-681) schrijft alleen een regel als de snede een kogel opleverde. Een plek die niets sneed of op iets anders strandde, staat er niet in. Het veld "pogingen" is de keuze van Auto binnen één plek (maat.py:297, stand en opening, ook "nek-eerst:"), dus geen andere plek. De regel zegt niet welke kandidaat (index) het was.

Uitslag per maat (5.2.6-stable, regels gelijk in 5.3.1-stable):

- Body 300 mm: NEE (niet bewezen). Eén regel:
  `cj-maat Neck: kogel 4.50 mm, breedte 19.52 mm, verhouding 0.23, ... overgeslagen: only a tiny ball fits here (the bone sits near the skin), place it by hand`
  Latere plekken leverden geen kogel op, of de lus stopte; het log zegt niet welke van de twee.
- hele figuur 300 mm: JA, minstens twee plekken. Twee regels met een andere breedte bij de snede, dus een ander snedemidden:
  `cj-maat Neck: kogel 3.00 mm, breedte 20.05 mm, verhouding 0.15, ... overgeslagen: only a tiny ball fits here ...`
  `cj-maat Neck: kogel 3.00 mm, breedte 19.75 mm, verhouding 0.15, ... overgeslagen: only a tiny ball fits here ...`
- Body 280 mm: JA, minstens twee plekken:
  `cj-maat Neck: kogel 2.50 mm, breedte 18.93 mm, verhouding 0.13, ... overgeslagen: only a tiny ball fits here ...`
  `cj-maat Neck: kogel 3.00 mm, breedte 18.67 mm, verhouding 0.16, ... overgeslagen: only a tiny ball fits here ...`
- Slotregels: `[cj-reis] Figure from rig (...): {'FINISHED'}, 8 gewrichten, 9 delen, overgeslagen Neck (only a tiny ball fits here (the bone sits near the skin), place it by hand)` in alle drie de maten.

Of een van die plekken de nek_ruim-plek was: ONBESLIST. Het log noemt geen kandidaatindex of bron, en een andere breedte kan net zo goed een andere stap van kogel_schuif of de precieze lidas zijn. Ook valt niet uit te sluiten dat nek_ruim 0 plekken gaf (ruimste punt binnen 0,5 mm). Wie dat wil weten heeft een logregel per kandidaat nodig (index, bron, midden); dat is een codewijziging en valt buiten deze opdracht.

Kort: JA, Pro probeert na een te kleine nekkogel een volgende plek (code), en het log toont dat in 2 van de 3 maten (andere breedte, niet alleen andere diameter op dezelfde plek). Of de nek_ruim-terugval zelf aan de beurt kwam: ONBESLIST.
