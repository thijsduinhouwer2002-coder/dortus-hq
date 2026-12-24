# Click Bind 0.2.6 "Try three ways": de grens, vastgelegd voor de meting
De grenswaarden zijn opgeschreven door E47 op do 24 dec 2026 om 07:16 (NL) en sindsdien niet veranderd. **Na de eerste meting niets meer veranderen.**
**Bevroren om 08:58:11 (NL).** Vingerafdruk van `click_bind/`, `draai_026.py` (daar staan de grenswaarden in), `meet_026.py` en `scheiding.py` samen: 6fa7ac6838d42857c31ebcc95d771cc307984fe030b2285056ca4e8f87cab4b3. Het meetprogramma weigert andere code.
Vervangt de vingerafdruk van 08:13:43 (begon met 391341ad). Reden: aanroep van een oude proef hersteld; add-on, meting en grenswaarden ongewijzigd; nog geen figuur gemeten.
Die van 08:13:43 verving de vingerafdruk van 07:16 (begon met 6acc3194, alleen `click_bind/`). Reden: keuring E56 (keuze te misleiden, instellingen die stil niets deden, tijd) en twee herstellingen uit 0.2.5. Op dat moment was **geen enkel figuur gemeten**; wel had de rooktest 17 proeven gedraaid in Blender 5.3, zonder meting tegen een maker.
Maat: `maat.py` van M27, niet veranderd. Vergeleken wordt met **0.2.5**, dus met de eigen manier uit dezelfde rekenbeurt (rekent hetzelfde als 0.2.4).

## Wat ik al wist toen ik dit opschreef
Uit oude uitslagen van dezelfde 98, met de rek in de meethouding zelf: 57 bruikbaar tegen 45, 31 dichterbij en 5 verder, Surface Heat 59 / 5 / 34 tegen 44 / 5 / 49. De 98 zijn dus **niet blind**. Daarom bestaat deel B. Nieuw en ongemeten zijn: kiezen in andere houdingen, de eigen handen die blijven, en onze eigen uitvoering van de twee andere manieren.
Niet blind gekozen, voor het bevriezen: een derde keuzehouding (voorover) is weggehaald na een proef op 10 figuren, en de grenzen van de gewichtscontrole (35 en 50%) zijn gekozen op de makersgewichten van 27 figuren van de HP. In beide groepen zitten figuren uit de 98 en de 20. Boven 40.000 punten rekent alleen de eigen manier: 5 van de 98, gekozen op de oude tijden en uitslagen.

## Deel A: de 98 figuren van het cloudproject. Alle vier nodig
1. **Bruikbaar bij minstens 53**, en minstens 7 meer dan 0.2.5. 53 is een meer dan de 52 die een klant haalt door alle vier gratis wegen zelf te proberen. De 60 van E45 en E47 gold voor 0.3; met deze drie manieren was 57 het hoogst haalbare.
2. **Dichter bij het origineel dan 0.2.5 op minstens 20**, en verder weg op hooguit een derde daarvan.
3. **Dichter bij het origineel dan Surface Heat op minstens 54** (0.2.5: 44).
4. **Extra tijd:** midden hooguit 6 s, en 9 van de 10 figuren onder 15 s, op de cloudmachine.

## Deel B: 40 nieuwe figuren van nieuwe makers. Alleen na deel A, allebei nodig
5. **Minstens 3 meer bruikbaar** dan 0.2.5.
6. **Dichterbij op minstens 8**, en verder weg op hooguit een derde daarvan.
De lijst ligt vast voor de eerste meting. Minder dan 40 is geen oordeel.

## De 20 op de HP: alleen een noodrem
Minder bruikbaar dan 0.2.5, of vaker verder weg dan dichterbij: eerst uitzoeken, niet naar de cloud sturen. Gehaald zegt niets over uitbrengen, want deze 20 zijn te weinig.

## Gescheiden houdingen
Meten: linkerarm omhoog, rechterdij naar voren, knie terug (M27). Kiezen: armen naar voren met gebogen ellebogen, en benen uit elkaar. Staat een meetbot in een keuzehouding minder dan 25 graden van de meethouding, dan telt dat figuur niet mee en is er geen oordeel tot het is uitgezocht.
**Telt een figuur na een herhaling van het meetscript nog steeds niet mee, om welke reden ook, dan telt het als niet bruikbaar en niet dichterbij** (`--oordeel --streng`).
Los gemeld, buiten de grens: de elleboogproef. De meethouding van M27 buigt geen elleboog en zag een stijve elleboog als 0% fout.

## Gevolg
- Alles gehaald: 0.2.6 mag naar keuring. "Beter dan gratis" zeggen mag alleen als 3 minstens 59 is (60%) en deel B is gehaald.
- Iets niet gehaald: 0.2.6 komt niet uit, 0.2.5 blijft, geen tweede poging op deze figuren en geen bijstelling na het zien van een uitslag.
- Vastlopen, weigeren of langer dan 15 minuten telt als niet bruikbaar en niet dichterbij. Een kapot meetscript mag over: `click_bind/` en de grenswaarden blijven gelijk, en de nieuwe vingerafdruk komt hier met tijd en reden bij.
- Staat los van 0.3: de grens in `concept-030/GRENS.md` verandert niet.
