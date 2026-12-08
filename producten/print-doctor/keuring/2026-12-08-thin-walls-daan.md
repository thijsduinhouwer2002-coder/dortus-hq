# Keuring Print Doctor 0.2.0 Thin walls (#1147), di 8 dec 2026, Daan
Wat ik keurde: commit 64b7ed1, `print_doctor/dokter.py` (`wanddikte`, `_straal`, `dikte_kleuren`), `__init__.py` (Thin walls, Clear colours, paneel, `pd_min_wall`), beeld `kijken/2026-12-08-thin-walls-beker.png`.
Akkoord: **nee, 7**

Zelf getest in pip-bpy 5.3.0 (GEZIEN, di 8 dec ±03:00 NL):
- `python3 test/toets_print_doctor.py`: KLAAR 0 FOUT.
- Snelheid, holle bol met wand 0,6 mm: 10.240 vlakken 0,1 s; 163.840 vlakken 2,7 s; 655.360 vlakken 10,5 s; alles rood, dunst 0,60 mm. Goed.
- **Klant-route:** holle doos 40 mm, wand 0,6 mm, als STL bewaard, in een nieuwe standaardscène geïmporteerd met `wm.stl_import` (standaard). Uitslag: "No walls thinner than 1.60 mm", 0 rood. Check zegt Size 40000 x 40000 x 40000 mm.
- Zelfde doos, Check: "12 inside-out faces". Fix: "12 faces turned outward", getekend volume ging van 3268 naar 124732 (Blender-eenheden). Fix draaide de binnenwand van een goed hol model om.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Op getekende modellen in een meterscène of mm-scène klopt de meting (toetsen, en mijn bol tot 655k vlakken). | Feit | hoog | |
| 2 | **Een STL in mm, gewoon geïmporteerd, geeft een vals "alles goed".** Blender leest 40 mm als 40 m; `mm_per_eenheid` = 1000, dus 0,6 mm leest als 600 mm. De gewone koper (STL van Printables, Meshy of Tripo) zit precies in dit geval. Een vals groen licht is erger dan geen knop: hij print, en de wand faalt. | Feit (zelf gezien) | hoog | herhaal met `/tmp`-script: STL export, factory settings, stl_import, thin_walls |
| 3 | De bovenrand van een dunne wand blijft grijs (beeld: rand van de beker). Staat eerlijk in de KAART. | Feit | hoog | |
| 4 | Uitslag in het paneel blijft staan na schalen, bewerken of een andere Min. wall: oude getallen naast een nieuw veld. | Feit (code: `pd_dikte` wordt alleen bij Thin walls en Clear gezet) | hoog | |
| 5 | Geen voortgang of annuleren; 655k vlakken is 10 s stil. Voor 1 à 2 miljoen vlakken (scan, Meshy op hoog) is dat 20 tot 40 s bevroren beeld (GOK, lineair doorgerekend). | Vermoeden | midden | meten op 2M vlakken |
| 6 | Buiten deze knop, gevonden bij het testen (0.1.0): Check telt de binnenwand van een hol model als "inside-out" en Fix draait hem om. Dat maakt een goede holle vaas, helm of beker kapot voor de slicer. Oorzaak waarschijnlijk: elke schil los op getekend volume beoordeeld, terwijl een schil binnen een andere schil een holte is. | Feit (uitkomst), vermoeden (oorzaak) | hoog / midden | holle doos: check, fix, getekend volume voor en na |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Bestanden 310 en 290 regels, onder 400. | Feit | hoog | grootte |
| 2 | Toetsen niet versoepeld om te slagen; wel geen toets met een geïmporteerde STL en geen toets met een holle schil door Check/Fix. | Feit | hoog | tests |
| 3 | Geen reclame of verkooplink in de add-on (Extensions-regel). | Feit | hoog | Extensions |
| 4 | Engels klopt. "colours" is Brits terwijl Blender zelf "Color" schrijft; mag, maar kies één. "Measured from each face straight inward" klopt met de code (heen plus terug). | Feit | hoog | tekst |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De kleurkaart is in één oogopslag duidelijker dan 3D Print Toolbox, die alleen vlakken selecteert. Goed idee. | | |
| 2 | Bij "No thin walls" ziet de klant niet waarom; met maat erbij ("model is 40000 mm") had hij de fout zelf gezien. | Toon de modelmaat in de Thin walls-uitslag | klein |
| 3 | Rode en oranje vlakken: geen manier om naar de dunste plek te springen. | Later: "Select red faces" | klein |

## Deel C: goed genoeg?
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Op het niveau van de beste? | 7 | Beter beeld dan 3D Print Toolbox (Thickness-check, gratis bij Blender, 714.846 downloads volgens KAART). Maar Toolbox toont maten in scène-eenheden, zodat je "0.6 m" ziet; Print Doctor zegt "No walls thinner than 1.60 mm" en verbergt de fout. |
| Zou ik het kopen/installeren hierop? | 7 | Op een eigen getekend model ja; op een gedownloade STL geeft hij nu het verkeerde antwoord. |
| Zou Thijs trots zijn? | 7 | Niet zolang de gewone route een vals groen geeft. |

## Moet (blokkeert akkoord)
1. Geïmporteerde STL in mm moet goed gemeten worden. Bijvoorbeeld: is het model groter dan ±5 m bij Unit Scale 1, ga dan uit van mm en zeg dat in de melding ("Model looks like it is in mm: measured as mm"), of meld duidelijk "Model is 40 m big. Is it in mm? Set Unit Scale to 0.001". Keuze aan de bouwer, maar geen vals "No walls" meer. Met een toets: STL export, nieuwe scène, stl_import, 0,6 mm rood. Dit raakt ook Size en Volume van Check (nu "40000 mm" en "124731724427.8 cm3").
2. Check/Fix (0.1.0) mag de binnenwand van een hol model niet "inside-out" noemen of omdraaien. Toets: holle doos of bol (solidify toegepast), Check 0 inside-out, Fix verandert niets.

## Kan (mag later)
1. Uitslag in het paneel weghalen of grijs maken als het model of Min. wall verandert.
2. Voortgang (`wm.progress_begin`) bij grote modellen.
3. Modelmaat in de Thin walls-uitslag tonen.
4. Eén spelling: "colors" zoals Blender.
