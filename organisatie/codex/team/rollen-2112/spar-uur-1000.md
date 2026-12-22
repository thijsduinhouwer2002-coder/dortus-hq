# Werk-spar UUR-1000, 22 dec 2026 (codex exec, alleen lezen)

Vraag: wat doen we als de 3MF-fout ook in Click Joints zit? Beslisregel vooraf, zodat de uitkomst bepaalt en niet de stemming.

Feiten (GEZIEN 09:59): drie_mf.py staat dubbel in Click Joints en Click Cuts, eerste 128 regels gelijk op de programmanaam na. STL is de standaard in Click Joints. 3MF staat als functie op Gumroad Pro, itch Pro, BOOTH Pro, Blender Extensions en dortus.com. Geen klacht gevonden in onze antwoordenmap; bij zo weinig gebruikers bewijst dat weinig.

| Uitkomst van de proef | Winkel en uitleg | Pro | Actieve maker | Short 16:00 |
|---|---|---|---|---|
| (a) Geen platte driehoeken | blijft | 1.2.30 | geen bericht | gaat door |
| (b) Wel, maar de slicer snijdt goede lagen | bij de exportuitleg STL als voorkeur, geen belofte over alle slicers | 1.2.31 maken, pas uit na keuring | melden als die 3MF gebruikt | gaat door, toont geen 3MF |
| (c) Foutmelding of verkeerde lagen | zichtbare waarschuwing voor aankoop en bij export, alleen STL | herstel gaat voor de bevriezing | waarschuwen voor gebruik | alleen als STL-route klopt en de beperking zichtbaar is, anders uitstel |

- "Het bestand opent" is geen geslaagde proef: ook de lagen moeten kloppen.
- Kopers: bij (b) geen algemene mail; bij (c) een zakelijke melding via toegestane winkelkanalen. Superhive-kopers mogen we niet mailen.
- Herstel: twee kleine gelijke patches, geen gedeelde module nu. Click Cuts wacht op Thijs.
- Uitgave van een nieuwe Pro-versie blijft een besluit na keuring; Thijs krijgt het vooraf te zien.

Toets die dit had gevonden: bekend probleemmodel exporteren, de 3MF teruglezen, en laten falen bij herhaalde hoekpunten of een oppervlak van nul. Hoort in e2e/toetsen_3mf.py van beide producten.

Werkwijze: een fout in gekopieerde code krijgt altijd een controle en een eigenaar voor elke kopie.
