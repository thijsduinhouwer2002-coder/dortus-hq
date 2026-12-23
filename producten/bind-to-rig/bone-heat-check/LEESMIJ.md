# Bone Heat-check (proefmodel, D48, 23 dec 2026)

Status: concept, NIET live. `noindex` staat aan. Register: niet gevonden (de regel over Click Bind is het betaalde product, niet deze check). Nog niet gekeurd en nog niet in een browser bekeken.

Pagina waar je een .glb, .vrm, .obj of .stl in sleept. Alles gebeurt in de browser. Je krijgt: hoeveel losse delen geen bot kunnen zien, waar ze zitten (oranje), en de gratis stappen in Blender in de volgorde die bij dit bestand past.

## Voorspelt hij beter dan gokken? Ja, met botten in het bestand
Vergeleken met Blender 5.3.0 op 17 modellen (GEZIEN: `dortus-uitgaven/bindmeting-2312/*.json` van 23 dec, `organisatie/codex/click-bind/breedtetest.md` van 16 dec, Fox uit `../LEESMIJ.md`). Draaien: `node test.js C:/Users/thijs/Projects/dortus-uitgaven` en `node test-klein.js`.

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

## Waarom het klopt
`kern.js` doet de zichttest van Blender na (`meshlaplacian.cc`, op GitHub gelezen): een los deel waarvan geen enkel punt zijn dichtstbijzijnde bot ziet, krijgt geen warmte en maakt het stelsel onoplosbaar. Of Blender dan stopt of zwijgt, hangt af van afronding; dat voorspellen we niet. De regel is vooraf uit de broncode gehaald, niet op de uitslagen afgesteld.

## Eerlijke grenzen
- 17 modellen, maar uit weinig bronnen (6 KayKit, 3 VRoid). Geen enkel OBJ- of STL-bestand is tegen Blender getest, alleen tegen zelfgemaakte vormen.
- Een .glb bewaart geen eindpunt van een bot; we rekenen dat uit zoals Blenders import met Bone Dir "Temperance", ook zo gemeten. Met de standaardinstelling kan de uitslag anders zijn.
- Zonder botten mist hij kleine dichte delen (knoop op een jas). Een tweede manier die de knoop wel vond, scoorde slechter op echte figuren (12 van 17), dus de eerste is gebleven. Die keuze is wel op deze 17 gemaakt.
- "Merging should bring the hidden parts to 0" is berekend, niet per model in Blender nagedaan.
- Zelf uit Blender geexporteerd: de export knipt naden open. Daarvoor is het vinkje. Niet getest met een echte export van een mislukte binding.
- Samengeperste .glb (Draco, meshopt; onder andere Tripo Ranger) leest hij niet; hij zegt dan wat te doen.
- Open randen, vlakken die niet kloppen, binnenstebuiten en schaal meldt hij, maar die geven de fout zelden; dat staat er ook zo bij.

## Bestaat dit al?
Niet gevonden als Bone Heat-check. Twee zoekvragen en een vraag aan GitHub (daarna rem, dus niet volledig). Wel algemene mesh-controles zonder uitleg over de fout, zoals RenderHub Model Inspector (DERDEN, uit zoekresultaat; de site weigerde curl, dus niet gebruikt).

## Voor live
1. Keuring van tekst en beeld, en een blik in de browser op telefoon en breed scherm. Getest is alleen met een nagespeelde pagina in node.
2. In de kop en voet van dortus.com zetten, `noindex` weg, sitemap, link vanuit de gids. De scripts passen binnen de huidige beveiligingsregel van de site (alles in eigen bestanden).
3. Een Blender-proef van 10 minuten: mislukte binding exporteren als .glb met skelet, in de check slepen met het vinkje aan.

Bestanden: `index.html`, `pagina.css`, `pagina.js`, `werker.js` (rekent op de achtergrond), `kern.js` (lezers en meting), `advies.js` (uitleg), `test.js`, `test-klein.js`, `waarheid.json`.
