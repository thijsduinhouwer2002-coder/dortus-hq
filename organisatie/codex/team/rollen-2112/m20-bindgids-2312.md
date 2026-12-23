# M20: hulppagina Bone Heat, versie na keuring (23 dec)

STATUS: concept klaar voor nakeuring. NIET geplaatst. Plaatsen wacht nog op de Blender-proef van stap 6 (hieronder) en een blik op telefoon en breed scherm. Vervangt `m3-bindgids-2312/`: die patch past niet meer (sitemap is sindsdien veranderd).

**Bestanden** in `m20-bindgids-2312/`: `index.html`, `m20-bindgids.patch` (past op site-HEAD 15daa19, `git apply --check` goed), `m20-stap6-test.py`.

## Opdrachtregel voor de hoofdchat (Blender 5.3 en 4.2, niet door M20 gedraaid)
`C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/m20-bindgids-2312/m20-stap6-test.py -- C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen/D.glb 0.01 0.005`
- D.glb is AvatarSample_D: 2.148 + 7.798 + 15.206 = 25.152 punten (GEZIEN, uit het bestand). Met `standaard` erachter: gewone Bone Dir.
- Goed als: 0 keer de fout op de kopie, 0 punten zonder gewicht aan het eind, en bij de vingers "aan een andere vinger" laag. Beweegt Middle bijna even ver als Index, dan zitten de vingers aan elkaar.

## Na de proef
- **0.01 goed:** in "What helped in our test" de zin "We started the transfer from Weight Paint mode there; the steps below do the same transfer from Object Mode." weghalen.
- **Alleen 0.005 goed:** in stap 6, punt 2 "start at 0.01 m" wordt "start at 0.005 m". De zin daarna wordt "On our two test models, about 1.8 m tall and without fingers, 0.01 m was enough."
- **Geen van beide:** stap 6 eruit, met alle verwijzingen (kopje Click Bind, HowTo, lijst, stap 1).

## Verwerkt
- Moet 1 tot en met 6 en alle drie de kan-punten.
- Volgorde nu: losse delen, dubbele punten, normalen, botten, groter, voxelkopie, envelope. De voxelkopie hielp ook op beide modellen, maar blijft stap 6 omdat hij het meeste werk is; de pagina zegt dat je er na stap 1 en 2 meteen heen mag.
- Nieuw kopje "What helped in our test", alleen met cijfers uit de proef (GEZIEN, 5.3.0 en 4.2.23 zelfde uitslag). "Where this comes from" is weg.

## Bewust anders dan de keuring of opdracht
- Moet 3: "press L and H first" in plaats van alleen H (H verbergt alleen wat gekozen is), en "outside the body" erbij, anders spreekt de regel zichzelf tegen bij een oogbot.
- Kan 2: "doe eerst stap 1" is nu een tip bij stap 1. De proef liet zien dat 21 losse stukken ook gewoon lukten.
- Het weggehaalde stuk in de proef was een kruimel van 8 punten, geen binnenstuk; zo staat het er. De proef met ogen in het hoofd gaf bij 0,01 m geen los binnenstuk.
- "One hidden button can leave a whole character standing still" klopte niet met de proef: bij 1 los plaatje bleef alleen dat plaatje leeg, bij 5 viel alles uit. Aangepast.

## Niet gedaan
Blender draaien, de pagina in een browser bekijken. Het script test geen rig met schaal 0.01 (moet 2), want D.glb heeft die niet.
