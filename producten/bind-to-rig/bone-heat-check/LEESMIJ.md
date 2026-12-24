# Bone Heat-check (D48, 23 en 24 dec 2026)

Status: concept, NIET live. `noindex` staat aan. Gekeurd door D55 op 24 dec (6,5, `organisatie/codex/team/rollen-2112/keuring-d48-2412.md`); moet-punten 1 tot en met 9 en de kan-punten verwerkt, wacht op nakeuring. Nog niet in een browser bekeken. Bedoeld pad: `/click-bind/bone-heat-check/`, met `/styles.css`, kop en voet van dortus.com.

Pagina waar je een .glb, .vrm, .obj of .stl in sleept. Alles gebeurt in de browser. Je krijgt: hoeveel losse delen geen bot kunnen zien, waar ze zitten (oranje), en de gratis stappen in Blender in de volgorde die bij dit bestand past.

## Voorspelt hij beter dan gokken? Ja, met botten in het bestand
Vergeleken met Blender 5.3.0 op 17 modellen (GEZIEN: `dortus-uitgaven/bindmeting-2312/*.json` van 23 dec, `organisatie/codex/click-bind/breedtetest.md` van 16 dec, Fox uit `../LEESMIJ.md`). Draaien: `node test.js C:/Users/thijs/Projects/dortus-uitgaven`, `node test-klein.js` (zelfgemaakte vormen) en `node test-keuring.js` (een toets per keurpunt, met een nagespeelde pagina).

| Voorspelling | Echt mis, voorspeld | Echt goed, voorspeld | Samen |
|---|---|---|---|
| Met botten: minstens 1 punt zonder gewicht | 13 van 13 | 4 van 4 | 17 van 17 |
| Met botten: de foutmelding zelf | 10 van 10 | 4 van 7 | 14 van 17 |
| Zonder botten (schatting): de foutmelding | 10 van 10 | 5 van 7 | 15 van 17 |
| Zonder botten: minstens 1 punt zonder gewicht | 12 van 13 | 4 van 4 | 16 van 17 |
| Gokregel: altijd "mis" (alle 17 hebben losse delen) | 10 van 10 | 0 van 7 | 10 van 17 |
| Na By Loose Parts nog een fout (12 gemeten) | 1 van 1 (VRoid F) | 11 van 11 | 12 van 12 |

- Echt de fout: VRoid D, E, F, KayKit Knight, Mage, Rogue, Skeleton Mage, Soldier, Seed-san, TPS-soldaat.
- **Missers (vals alarm voor de melding):** KayKit Barbarian, KayKit Skeleton Warrior, Michelle. Blender zweeg daar, maar liet 22, 117 en 3.130 punten leeg. De check telt precies diezelfde aantallen.
- Goed zonder melding en zonder lege punten: Xbot, CesiumMan, RiggedFigure, Fox.
- Extra, niet in de telling: bij RobotExpressive liet Ctrl+P 8 punten leeg (`../LEESMIJ.md`); de check telt er ook 8.

## Waarom het klopt
`kern.js` doet de zichttest van Blender na (`meshlaplacian.cc`, op GitHub gelezen): een los deel waarvan geen enkel punt zijn dichtstbijzijnde bot ziet, krijgt geen warmte en maakt het stelsel onoplosbaar. Of Blender dan stopt of zwijgt, hangt af van afronding; dat voorspellen we niet. De regel is vooraf uit de broncode gehaald, niet op de uitslagen afgesteld.

## Eerlijke grenzen
- 17 modellen, maar uit weinig bronnen (6 KayKit, 3 VRoid). Geen enkel OBJ- of STL-bestand is tegen Blender getest, alleen tegen zelfgemaakte vormen.
- Een .glb bewaart geen eindpunt van een bot; we rekenen dat uit zoals Blenders import met Bone Dir "Temperance", ook zo gemeten. Met de standaardinstelling kan de uitslag anders zijn.
- Zonder botten mist hij kleine dichte delen (knoop op een jas). Een tweede manier die de knoop wel vond, scoorde slechter op echte figuren (12 van 17), dus de eerste is gebleven. Die keuze is wel op deze 17 gemaakt.
- "Merging should bring the hidden parts to 0" is berekend, niet per model in Blender nagedaan.
- Zelf uit Blender geexporteerd: de export knipt naden open, en aan het bestand is niet te zien of dubbele punten van de export zijn of echt in de scene zitten. Met het vinkje aan blijft de stap samenvoegen daarom altijd staan. Nog niet getest met een echte export: zie de exportproef.
- Grenzen aan de grootte: 500.000 driehoeken, 150 MB (.obj 60 MB). Gemeten in node: 126.000 driehoeken 4,6 s rekentijd en piek 168 MB. Bij 500.000 dus ongeveer 20 s en 0,5 GB (GOK, niet gedraaid). Lukt de werker op de achtergrond niet, dan stopt de pagina al bij 100.000.
- Samengeperste .glb (Draco, meshopt; onder andere Tripo Ranger) leest hij niet; hij zegt dan wat te doen.
- Open randen, vlakken die niet kloppen, binnenstebuiten en schaal meldt hij, maar die geven de fout zelden; dat staat er ook zo bij.

## Bestaat dit al?
Niet gevonden als Bone Heat-check. Twee zoekvragen en een vraag aan GitHub (daarna rem, dus niet volledig). Wel algemene mesh-controles zonder uitleg over de fout, zoals RenderHub Model Inspector (DERDEN, uit zoekresultaat; de site weigerde curl, dus niet gebruikt).

## Click Bind op deze pagina
Nergens "beter": op 98 figuren ongeveer gelijk aan de gratis wegen (`git show origin/ct-7f0jvz:producten/bind-to-rig/proef/laatste-ronde-2412/UITSLAG.md`). De laatste stap noemt altijd de voxelkopie en Surface Heat Diffuse Skinning.

## Exportproef (nog te draaien, door de hoofdchat)
```bash
D=C:/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/bone-heat-check; U=C:/Users/thijs/Projects/dortus-uitgaven
C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P $D/exportproef.py -- $U/click-bind-modellen $U/bone-heat-exportproef && node $D/exportproef-check.js $U/bone-heat-exportproef
```
Knight (faalt) en CesiumMan (lukt), ruw en na By Distance, gekoppeld en na Ctrl+Z. Bewijst of de uitleg "zo maak je het bestand" klopt, wat het vinkje doet op een echte export, en of samenvoegen de fout bij Knight echt weghaalt. Zegt de check MIS, dan eerst de tekst of de code aanpassen.

## Voor live
1. Exportproef goed, nakeuring, en een blik in de browser op telefoon en breed scherm.
2. `noindex` weg, sitemap, `llms.txt` en de link in de gids: de regels staan in de keuring.
3. De pagina meet `bone-heat-check-klaar` met soort bestand, botten ja of nee en verborgen ja of nee. Nooit de bestandsnaam.

Bestanden: `index.html`, `pagina.css`, `pagina.js`, `werker.js` (rekent op de achtergrond), `kern.js` (lezers en meting), `advies.js` (uitleg), `test.js`, `test-klein.js`, `test-keuring.js`, `waarheid.json`, `exportproef.py`, `exportproef-check.js`.
