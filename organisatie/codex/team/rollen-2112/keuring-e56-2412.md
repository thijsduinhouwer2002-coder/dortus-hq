# Keuring Click Bind 0.2.6 "Best of three", do 24 dec 2026, E56
Wat ik keurde: `concept-026/` (vingerafdruk 6acc3194, commit 1fc2e4c82c). **Akkoord: NEE, cijfer 6.** Gelezen en buiten Blender nagedaan; Blender zelf niet gebruikt.
GEZIEN = zelf gedraaid, GELEZEN = volgt uit de code, GOK = schatting. Er is nog niets gemeten (`bindmeting-026/` is leeg), dus alles hieronder mag nu nog.

## Moet, voor de eerste meting
**A. De HP-proef stopt nu vanzelf.** 026 is een kopie van 0.2.5 van 06:50. Daarna faalde f2 (zwaard blijft niet op zijn socket) in 5.3 en 4.2 (GEZIEN, logboeken). 0.2.5 kreeg een fix in `bewaren.py` en `kern.py` en om 07:52 een nieuwe zip. 026 heeft de fout nog. De rooktest eist bovendien dat `bewaren.py` gelijk is aan 0.2.5, en dat klopt niet meer (GEZIEN).
→ Fix overnemen, zip en vingerafdruk vernieuwen, en in GRENS.md erbij zetten: tijd, reden, "nog niets gemeten, gewichten niet veranderd".

**B. De keuze is te misleiden.** Gecontroleerd wordt alleen of een heel been of een hele arm minstens 25% van het gewicht krijgt dat een andere manier geeft. Met `drie.beste` op het proeffiguur van E47 en verzonnen gewichten wint telkens de slechte (GEZIEN; "fout" = foute punten in de maat van M27, eigen manier 0%):
| Figuur | Rek eigen / winnaar | Fout |
|---|---|---|
| 1. Armen en benen gaan maar voor 30% mee | 5,4% / 0,9% | 86% |
| 2. Losse stijve buizen (robot), linkerbeen aan het rechterbot en andersom | 5,4% / 0% | 105% |
| 3. Scheen en voet hangen aan de dij, de knie buigt niet | 5,4% / 4,2% | 26% |
| 4. Onderarm hangt aan de bovenarm, de elleboog buigt niet | 5,4% / 4,2% | **0%** |
Figuur 4 ziet ook onze meting niet: M27 buigt geen elleboog. Punten zonder gewicht tellen wel goed mee: ze blijven staan, en boven 1% valt de manier af.
→ Neem per schouder, elleboog, heup en knie de punten die het dichtst bij de botten daaronder liggen. Daar moet gemiddeld minstens de helft van het gewicht op die botten staan, anders valt de manier af. In mijn proef: goede gewichten 0,86 of hoger, elk fout gewricht 0,29 of lager. De helft is een GOK: eerst nalopen op de gewichten van de makers van de 20. Zet de vier gevallen in `test_drie.py`. Meld na de meting ook een houding met gebogen elleboog (kan uit de npz), buiten de grens om.

**C. Instellingen doen stil niets** als een andere manier wint (GELEZEN): Smooth, "Keep left and right apart" en Separate parts "On" ("Always keep separate parts on their own bones") gelden alleen voor de eigen manier.
→ Staat Separate parts niet op Auto, reken dan alleen de eigen manier. Zet bij Way: "Smooth and Keep left and right apart only change Click Bind's own way".

## Per vraag
1. **Spullen van de gebruiker: tijdens het proberen goed (GELEZEN).** Rekenen gebeurt op eigen kopieen; opruimen op identiteit, dus een eigen object "cb_try" blijft staan. Modifiers, groepen en verborgen objecten blijven af. Opnieuw binden en Ctrl+Z zijn h1 en h5, nog niet gedraaid. Twee gaten, ook in 0.2.5:
   - Een fout of Ctrl+C tijdens het **schrijven** laat meshes half gebonden achter, zonder eigen Ctrl+Z-stap. "Leaves the file as it was" klopt dus niet; h4 breekt alleen af tijdens het rekenen. → Regel schrappen, of oude gewichten, ouder en modifier terugzetten en daarop testen.
   - Na een fout is de selectie leeg en de actieve rig weg. → Selectie en actief object onthouden en terugzetten.
3. **Houdingen: gescheiden** (kleinste verschil 40 graden op het proeffiguur, GEZIEN). De maat is wel dezelfde soort rek, dus "dichterbij" weegt zwaarder dan "bruikbaar". Getallen 57, 45, 52 en 59/5/34 kloppen met E45 en E47. De grens stond op GitHub voor er gemeten is. Drie losse eindjes:
   - GRENS.md noemt kiezen in andere houdingen "ongemeten", maar het verslag zegt dat een derde houding is geschrapt na een proef op 10 figuren, zeven uit de 98. → Erbij schrijven.
   - De vingerafdruk dekt alleen `click_bind/`. De getallen 53, 7, 20 en 54 staan los in `draai_026.py`. → Ook `draai_026.py`, `meet_026.py` en `scheiding.py` vastleggen.
   - "Telt niet mee" geeft nooit een besluit. → Vooraf vastleggen: blijft het onopgelost, dan telt het als niet bruikbaar en niet dichterbij.
4. **Tijd: het zwakste punt voor de klant.** Blender staat stil zonder balk, tekst of Escape. De eigen manier duurde op de HP 117 s bij 34.000 punten en liep vast (900 s) bij 39.000; losse delen duurde daar 140 s (GEZIEN, M27). 300.000 vlakken is rond 150.000 punten: reken op minuten stilstand, misschien geen einde (GOK). De 30 s helpt niet: een groot los deel is een rekenstap.
   → Losse delen vooraf laten afvallen als een deel meer dan 30.000 punten heeft (GOK, ijken op de 20). Voortgang via `wm.progress_update` en een wachtcursor. Boven 50.000 punten in het paneel: "Large mesh: Blender will not respond for a few minutes". Elke schuif in het venster na het binden rekent alles opnieuw; zet dat bij "Takes longer".
5. **Teksten: gewoon Engels, drie niet waar of scheef.**
   - "Best of three" belooft kwaliteit, terwijl E45 25 van de 98 vond met goede rek en toch onbruikbaar. → "Try three ways".
   - "kept one closed copy" klinkt alsof er een kopie in het bestand staat, en "it stretched least" klopt niet als een afgevallen manier minder rekte. → "Tried 3 ways. Used the weights from a closed copy: least stretch of the ways that moved every limb (4% of the height, Click Bind's own way 18%)".
   - Vallen beide af, dan staat er alleen "Kept Click Bind's own way". → "The other two ways did not work on this model" erachter.
6. **Licentie: geen bezwaar.** Gewone Blender-functies, eigen code, GPL met COPYING. Naast drie bestanden van CageSkin (GPL-3.0, gratis) gelegd: alleen standaardregels gelijk (GEZIEN). Het idee is niet nieuw: nooit "only" of "first" zeggen.

**Volgorde:** A, B en C, vingerafdruk een keer opnieuw vastleggen, dan de HP. De teksten van 5 en de tijd van 4 moeten voor uitbrengen; samen met B kost dat maar een nieuwe vingerafdruk.
