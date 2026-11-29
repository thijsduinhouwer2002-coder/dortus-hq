# Hol 2.0 punt 8b: iets om te kopen na verdieping 3 (Olaf, #462, 29 nov)

Ontwerp: punt 8b in `producten/steam-hol/ontwerp-hol2/LEESMIJ.md` (Sanne), met Daans moet 2 uit #481: twee kopers.
Script: `producten/steam-hol/godot/systemen/toetsen/koper_hol2.gd -- zaden=12 duur=900 koper=a|b|b1`. Alles GEZIEN (Linux, Godot 4.3, tak `hol2-proef`). Ruwe uitslag per zaad: `koper-a-...csv`, `koper-b-...csv`, `koper-b1-...csv` (kolommen `gat_na_5min_s`, `opwaarderingen`, `gloop_groei` erbij).

- **koper a** (snel, bovengrens): kijkt elke seconde; oogsten, bed als alle bedden vol zijn, valluik op een lege plek op de route, goedkoopste opwaardering, Gloop groeien.
- **koper b** (lui, hier gelden de eisen): kijkt eens per 45 s (ook meteen bij de start), oogst alles en koopt het duurste wat hij kan betalen, opnieuw tot hij niets meer kan betalen.
- **koper b1**: als b, maar één koop per keer kijken (strenger, ter vergelijking).

| eis | koper a mediaan (slechtste) | koper b mediaan (slechtste) | koper b1 mediaan (slechtste) | klopt |
|---|---|---|---|---|
| na minuut 5 nooit meer dan 180 s tussen twee kopen (stuk tot het eind telt mee) | 60 s (68) | 45 s (45) | 45 s (45) | ja |
| goud aan het eind mediaan onder 150 | 40 (68) | 64 (97) | 89,5 (125) | ja |
| verdieping 3 tussen minuut 6 en 12 | 483 s (383 en 630) | 529,5 s (389 en 675) | 529,5 s (405 en 675) | ja |
| punt 8: eerste koop vóór 90 s | 1 s | 0 s | 0 s | ja |
| punt 8: langste stuk zonder koop of oogst onder 120 s | 43 s (71) | 45 s (135) | 45 s (135) | a ja; b en b1 kijken maar eens per 45 s, dus een gat van 90 of 135 s is zijn eigen wachten |
| opwaarderingen per run | 9 (7 tot 13) | 9 (7 tot 11) | 6,5 (5 tot 9) | |
| Gloop gegroeid | 0 | 0 (hoogstens 1) | 1 (0 tot 1) | |

Wat ik zie:
- Het gat is dicht: het goud loopt niet meer op tot 493 tot 959 (mediaan 698, #462), maar eindigt rond 40 tot 90.
- Opwaarderen is de uitgave die het werk doet. Gloop groeien komt bij de luie koper één keer aan bod (100); 200 en 400 haalt geen enkele koper in 15 minuten. Voor de proef is dat goed (er blijft iets om naartoe te sparen), maar groei 2 en 3 zijn in 15 min niet getest. Vraag voor Sanne als ze de proef langer wil laten duren.
- Een opgewaardeerde val smelt niet meer met een nieuwe buur (anders zou je een gratis niveau krijgen); de beste plek telt alleen een buur van niveau 1 mee.
- Prijzen niet veranderd: alle eisen klopten met de getallen van het ontwerpblad (opwaarderen 2x en 4x de bouwprijs, brede val het dubbele; Gloop 100, 200, 400). Verdieping 3 bleef op 38.
