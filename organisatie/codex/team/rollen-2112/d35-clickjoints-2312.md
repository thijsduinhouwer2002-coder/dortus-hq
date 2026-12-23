# D35 · /click-joints/: kleine patch zonder nieuw hoofdbeeld · wo 23 dec 2026 · CONCEPT, niet gekeurd, niets geplaatst
**Uitslag:** de moeite waard, maar klein. Direct na het eerste scherm komt nu een antwoord op "werkt het met mijn figuur?", in plaats van een installatiehandleiding. Verwachting: 0 tot 1 extra koopklik per week (GOK); D29 vond geen enkele Pro-verkoop die van onze site kwam.
Patch: `d35-clickjoints-2312.patch`, alleen `click-joints/index.html`, 27 regels erbij en 1 vervangen, geen css. Past op 29c395e; de live pagina is daaraan gelijk (GEZIEN, curl) en de patch gaat ook weer schoon terug.

## Wat er verandert
1. **Zin onder de kop** begint met het figuur: "Your VRoid, VRChat or Mixamo character as a figure you can 3D print and pose. Pro reads its rig and adds joints in one click." De waarschuwing "Results vary by model" blijft er direct onder.
2. **Nieuw tweede scherm (`#yours`), "Will it work on your character?"**, met drie kaarten:
   - VRoid: 9 van 9 op het ene voorbeeld, 8 op het andere met de nek overgeslagen
   - Mixamo: 7 van 9 op ons testfiguur, op het model van een koper alleen de twee ellebogen
   - VRChat: alleen op ons eigen figuur getest
3. Daaronder: link naar de beelden (`#results`), wat je krijgt, Blender-versie, updates, geld terug en een koopknop.

## Wat ik liet vallen uit M53
- Beeld `vroid-pose.jpg` en de kop "Made to pose": horen bij de blinde test. Naast een film in T-houding past "In moving parts" beter.
- "See yours before you pay" hoger: 0 kliks op alle dagen van 10 t/m 23 dec (GEZIEN, `meters/bronnen.csv`, knop pro-demo-mail). Het blok blijft waar het stond.
- Regel met Digital Production en 1,300+ downloads: niet nodig voor deze vraag. Beelden op scherm 2: die staan al in de film erboven en in de stappen eronder.

## Beweringen naast Gumroad (GEZIEN, curl 23 dec)
- Klopt: $19 en $49; XMAS30 30%, vanzelf toegepast, tot 27 dec 06:59 NL, dus $13.30 en $34.30; 14 dagen geld terug; alle 1.x-updates; 4.2 of hoger met 4.5 als advies; 25 cm of groter; Studio tot 5 mensen, upgrade $30; alle aantallen gewrichten; versie 1.2.30.
- De 9 en 8 van VRoid gelden voor 1.2.30 (D26). De 7 van Mixamo is gemeten met 1.2.21 (docs), daarom noemt de pagina geen versienummer. Een nieuwe Pro-zip vraagt een nieuwe meting.
- Niet op Gumroad te vinden: gratis Pro voor affiliates. Niet gekeken: Superhive en het downloadgetal.

## 27 december
- **M61-script: werkt, getest op een kopie met en zonder patch.** Beide keren 34 pagina's en SCHOON. Op deze pagina gaan alleen de kerstregel en het script weg; de nieuwe knop staat gewoon op $19 en springt tot die tijd vanzelf naar $13.30 (gelezen in `sale-2212.js`).
- **`git revert` van 2be8c29 en a415070 botst nu al, ook zonder deze patch**, in dezelfde bestanden. Niet gebruiken, alleen M61.

## Techniek
HTML sluit, geen dubbele id's, geen dode ankers. Nagerekend met de echte letters op 320, 360 en 390 breed: niets te breed, zin onder de kop blijft 3 regels. Scherm 2 is op 360 ongeveer 1.120 px hoog, zoveel zakt Quick Start. Telnamen: `koop-gumroad-pro` met plek `yours`, en nieuw `naar-resultaten`.
**Bij plaatsen in `meters/bronnen.py`:** bron `dortus-cj-yours`, knop `naar-resultaten`, plek `"yours": "dortus-cj-yours"`. Zonder dat telt de meter ze niet apart. `keuring-m53.patch` moet na deze patch opnieuw gemaakt worden.
**Nog keuren:** de Engelse tekst, en een blik in de browser op 360 en 1280 breed (niet gedaan).
