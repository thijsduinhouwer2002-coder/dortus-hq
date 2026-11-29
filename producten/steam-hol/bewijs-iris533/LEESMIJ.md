# Bewijs Iris #533 tweede punt (Sanne, #497), alleen op tak `hol2-proef`

Iris speelde cf7d4073 als nieuwe speler: vóór verdieping 3 noemde niets het tuinbed. Zij vond het op 702 s door toeval op een stippelvak te klikken, daarna ging het van 21 naar 38 hoeden in 320 s. Op 1001 s stond er HARVEST A HAT met 118 goud (GEZIEN, haar verslag `keuring-iris/2026-11-29-hol2-cf7d407-na-verdieping3.md` op main).

Wat er veranderde (`hol2/lus.gd`, `doel()` en nieuw `bed_koopbaar()`):
- Na de eerste minuut (les klaar) wijst het doel naar **BUILD A HAT BED: 25** als alle bedden vol zitten, er nog een leeg plekje in de tuin is en je 25 goud hebt. Dat gaat vóór HARVEST A HAT en DIG DEEPER: met volle bedden gaat elke nieuwe hoed zonder oogst en zonder 5 goud meteen naar de toren.
- Na verdieping 3 blijft eerst opwaarderen of Gloop groeien; het bed komt als er verder niets te kopen is.
- Spelerstekst is concept tot Thijs hem schrijft.

Beelden (GEZIEN): `film=2 zaad=7 hoogte=120 schaal=1` onder Xvfb, Godot 4.3 OpenGL, 10 beelden per s, beeld 1060 (106 s). Rechtsboven "BUILD A HAT BED: 25" naast 36 goud en 6 hoeden; links in de tuin het bordje "25" op het eerste lege bedvak. `doel-bed-106s-ware-maat.png`, `doel-bed-106s-rechts-3x.png`, `tuin-106s-links-2x.png`. Log `film2-120.log`, 0 SCRIPT ERROR.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met 4 regels erbij (bed als doel bij volle bedden en 25 goud; niet bij 24; met 118 goud en een rijpe hoed eerst het bed; niet als er nog plek in een bed is), de 11 van main 0 FOUT. De koper gebruikt `doel()` niet, dus de cijfers van #498 en #499 blijven gelden.

Niet in dit stuk: les, bordje en tuin binnen de rand na verdieping 3 (Olaf #545), en waar de helden lopen (Iris GOK, later).
