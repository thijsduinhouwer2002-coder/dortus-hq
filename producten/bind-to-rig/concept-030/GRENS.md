# Click Bind 0.3.0 (concept): de grens, vastgelegd voor de meting
Opgeschreven door E11 op do 24 dec 2026 om 01:50, in opdracht van de hoofdchat. Op dat moment had de nieuwe kern nog nooit in Blender gedraaid en was hij op geen van de 98 figuren van het cloudproject met die opzet gemeten. **Na dit moment niet meer veranderen.**

**Figuren:** precies de 98 van het cloudproject (tak `ct-7f0jvz`): 30 uit `surface-heat-2312/figuren.json`, 34 uit `examen-025-2312/figuren3.json`, 34 uit `laatste-ronde-2412/figuren4.json`. Geen figuur eraf of erbij. Maat: `maat.py` van M27, niet veranderd. Knoppen op standaard, import met "Temperance", een meting per figuur.

## Click Bind gaat alleen door als alle drie kloppen
1. **Dichter bij het origineel dan Surface Heat op minstens 60% van de 98**, dus minstens 59. Dichterbij = `maat.vergelijk(click_bind, surface_heat) == 1`, de kolom "zonder regel" in `hertel.py`. Gelijk telt niet als dichterbij.
2. **Een bruikbaar begin op minstens 60 van de 98**: `maat.bruikbaar(click_bind)`.
3. **Vaker een bruikbaar begin dan elke gratis weg**: Automatic Weights, splitsen, voxelkopie en Surface Heat, elk apart geteld op dezelfde 98.

Een figuur dat vastloopt, weigert, langer dan 15 minuten duurt of niet te meten is, telt als niet dichterbij en niet bruikbaar. Valt Click Bind zelf terug op de oude methode, dan telt die uitkomst gewoon mee; hoe vaak dat gebeurt, wordt gemeld. Voor de gratis wegen gelden de bestaande uitslagen van het cloudproject, mits Automatic Weights nu hetzelfde geeft als toen.

**Haalt hij dit niet, dan stopt Click Bind definitief.** Geen tweede poging, geen bijstelling na het zien van een uitslag.

## Wel melden, niet beslissend
- Dezelfde telling op de 89 figuren die E2 en E11 nooit gebruikt hebben. Eerder gezien: kaykit-barbarian, riggedfigure, michelle, soldier (op afgesteld), kaykit-knight, kaykit-skeleton-mage, cesiumman, xbot, seed-san (toetshelft).
- De telling "winst alleen als de winnaar bruikbaar is", de tijd, en de uitslag naast 0.2.4, 0.2.5 en de nieuwe code van het cloudproject.
- De meting op de 20 figuren van M27 (`draai_030.py`) met de vaste grens van M27: 60% winst, hooguit 15% verlies, helft van de nieuwe figuren.
