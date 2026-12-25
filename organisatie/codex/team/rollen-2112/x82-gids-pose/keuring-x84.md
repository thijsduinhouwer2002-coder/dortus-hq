# Keuring X84: gids How to pose VRoid models in Blender, za 26 dec 2026
**JA, 8. Mag live met de nieuwe `site.patch`.** Alle hoeken en mintekens uit de oude versie kloppen. Er ontbraken wel stappen, en met de VRM-add-on zou het been naar achteren gaan.
Steekproef in Blender 5.3.0 op de achtergrond (zonder venster), met G en D en een eigen script. Dus geen echte toetsen: de draaiingen zijn nagerekend en komen op de mm uit op wat X82 met echte toetsen mat.

| Stap | Uitslag | Gemeten of aangepast |
|---|---|---|
| 2 `J_Bip*`, Shift H | klopt | 64 botten over op beide, geen ander bot erbij. Uitleg bij Extend, Data-tab en het venstertje duidelijker |
| 3 Armen 60 en -60 | klopt | Hand 226 mm naar binnen, 369 mm omlaag, links en rechts gelijk |
| 4 Elleboog, zwaaien | klopt | -25 en 25: 89 mm naar voren. Zwaaien: hand 19 cm boven de elleboog, gespiegeld binnen 1 mm. Erbij: begin zonder de 25 van de ontspannen arm |
| 5 Vingers, hoofd | klopt, aangevuld | -20 en -45 sluiten beide handen. Rechterduim ontbrak: die heeft -15 nodig (15 gaat de verkeerde kant op) |
| 6 Been, knie, rok | klopt | 418 mm (G) en 387 mm (D) naar voren; rechterbeen nu ook gemeten, gelijk. G heeft twee voorste rokbotten: er staat nu "the upper bone" |
| 6 Haar | nu gemeten | Hoofd 20 graden: 460 snijdende vlakparen, na 15 of -15 graden op drie haarbotten 200, net als in rust |
| 7 Convert | klopt | 0,0 mm verschil, ook met gezichtsstand aan en als het skelet mee gekozen is |

**VRM-add-on:** hun broncode (4.10.8) draait oudere modellen 180 graden, dus dan toont Numpad 1 het gezicht. Nagebootst met G, zowel add-on als VRM 1.0: armen en vingers gelijk, maar been, knie en knikken tegengesteld. Dat staat nu in stap 1, 3 en 6, met "can". Bij de rok is het daaruit afgeleid. De add-on zelf en een echt VRM 1.0-bestand zijn niet geprobeerd.
**Voor beginners toegevoegd:** startkubus weghalen, bestandsextensies zichtbaar maken, Material Preview, Ctrl Z en ander teken. Eerste zin bevat nu de zoekvraag. Titel 58 en omschrijving 155 tekens. Ongeveer 1.340 woorden; dat is lang, maar elke stap is los te lezen.
**Eerlijk:** geen reclametoon, nergens dat wij printten, niets van onder een rok. Bij het eerste beeld staat nu dat been en vingers minder draaien.
**Techniek:** patch past op 81fdb1f; structuurgegevens en sitemap geldig; canonical en teller-wacht.js goed. Edge op 360 en 1100, zes pagina's: niets schuift opzij, geen kapot beeld, interne links 200. Daarna alleen nog een woord in een bijschrift korter gemaakt.
**Niet gekeken:** echte toetsen en klikken, of het venstertje van Select Pattern na Enter sluit (de tekst vangt beide op), Blender 4.2, teller live.
