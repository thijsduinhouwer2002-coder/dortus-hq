# Opdracht Regisseur: 3 tutorials op zoektermen met weinig concurrentie (kapitein Verkeer, 8 dec 2026)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Waarom: verkeer is het lek (Gumroad 30 dagen, GEZIEN door de hoofdchat: 560 views op alle producten samen; wie de Pro-pagina ziet, koopt redelijk). Onze Shorts trekken kijkers maar zijn niet vindbaar op zoekwoord. Een lange tutorial (5 tot 8 min, liggend) met de zoekterm in de titel wordt jaren gevonden.

Concurrentie per term (DERDEN, YouTube-zoekpagina met curl, 8 dec 23:25 NL, top 10):
| Zoekterm | Wat er nu staat | Kans |
|---|---|---|
| vroid to 3d print | "How to 3d print Vroid models with Blender" 837 views (1 jaar), "Easy Tutorial: 3D Printing a VRoid VTuber Model" 2.900 (2 jaar), "Vroid 3d Printing" 975 (5 jaar). Niets over poseerbaar. | hoog: bijna leeg, en het is precies onze avatar-lijn |
| blender ball joints 3d print | "Ball Joints in Blender (EASY)" 29.390 (4 jaar, Blender 3.0), "Cleave Quick Tip: Ball Joints for 3D Printed Figures" 1.540 (1 maand, concurrent) | midden: oude video's, één verse concurrent |
| split stl for 3d printing | "An EASY Way to Cut & Separate..." 452.681 (3 jaar), MeshyAI 3,4 mln, "STL TOO BIG... This FREE Tool Splits It!" 9.822 (3 weken), "Free Browser Tool" 11.688 (3 maanden) | lager: druk, maar gratis-browsertool-video's halen 10K in weken |

Vaste regels (CLAUDE.md, gaan voor alles): nooit zeggen of laten zien dat wij printten (geen hand met een print die van ons lijkt, alleen schermopname en renders); nooit "not print tested"; zeg "every printer is different, print a test joint first". Geen AI-beeld of AI-persoon. Stem: ElevenLabs Max (besluit 8 dec). Altered content in Studio aanvinken. Elke link in de beschrijving met eigen utm_source (hieronder). Keuring in dezelfde run (skill `keuren`), Daan of Lotte op het miniatuurbeeld (blinde test).

## Film 1: "VRoid to 3D Print: Turn Your Avatar into a Poseable Figure (Blender)"
- Zoekterm in titel, eerste zin van de beschrijving en in het gesproken begin: "vroid to 3d print".
- Opbouw (±6 min): 0:00 eindbeeld eerst (render van het samengestelde sample-figuur in drie poses) / 0:15 VRoid Studio: export als VRM / 0:45 in Blender importeren (VRM-importer) / 1:30 Make watertight, wat er wegvalt (dunne rok, eerlijk zeggen) / 2:30 schalen naar ±30 cm, waarom dunne armen ruimte nodig hebben / 3:00 Click Joints Pro: Figure from rig, de lijst met overgeslagen gewrichten en waarom / 4:30 Fit test strip, speling kiezen / 5:15 export STL per deel / 5:40 gratis kit van het sample-figuur (Printables 1944474) om eerst te proberen.
- In beeld: alleen schermopname (Blender, VRoid Studio) en renders. Gebruik de bestaande opname van het sample-figuur (regisseur #864, Temperance 300 mm).
- Links: dortus.com/avatar/?utm_source=youtube-vroid-tutorial ; Printables 1944474.

## Film 2: "Ball Joints in Blender for 3D Printed Figures (Free Add-on, Blender 4.2+)"
- Zoekterm: "blender ball joints 3d print". Verschil met de 4 jaar oude topvideo: Blender 4.2 en 5.2, één klik in plaats van handwerk, en je ziet hoe ver het gewricht buigt.
- Opbouw (±5 min): 0:00 gewricht dat buigt (render) / 0:20 installeren vanaf Blender Extensions / 0:50 3D-cursor op de schouder, Place joint / 1:40 ring groen/geel/rood, wat een te dunne plek doet / 2:30 buighoek in 8 richtingen ("Bends ±20°") / 3:20 speling in mm, waarom een testgewricht eerst / 4:00 export / 4:30 een zin over Pro voor wie een rig heeft (één keer, niet opdringen).
- Links: dortus.com/click-joints/?utm_source=youtube-balljoints-tutorial ; Pro via die pagina.

## Film 3: "Split an STL for 3D Printing, Free in Your Browser (No Upload)"
- Zoekterm: "split stl for 3d printing". Onderscheid: geen upload, geen account, pennen met D-vorm, genummerde delen.
- Opbouw (±4 min): 0:00 groot model dat niet op een A1 mini past / 0:20 dortus.com/tools/split/, bestand erin, printer kiezen / 1:00 hoe hij knipt (langste kant, 2 mm marge) / 1:40 pengaten, D-pen, speling / 2:30 zip en één 3MF / 3:00 eerlijk wat hij niet kan (zelf de snijlijn kiezen: dan Click Cuts) / 3:30 Split Pro in één zin (magneetgaten, plat leggen).
- In beeld: alleen de echte site in de browser. Let op: kapitein Split Pro trekt de teksten over graveren gelijk; noem graveren niet tot dat klaar is.
- Links: dortus.com/tools/split/?utm_source=youtube-split-tutorial ; Split Pro via die pagina.

## Meten
YouTube Studio: vertoningen uit "YouTube-zoeken" per film na 7 en 28 dagen; site: bezoeken per utm_source hierboven. Stopregel (GOK): na 28 dagen minder dan 100 zoekvertoningen per film, dan geen vierde tutorial op dit recept.
