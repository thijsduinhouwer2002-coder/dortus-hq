# Zoeker 1: kansen Blender-add-ons (nieuwste bovenaan)

Sprint 30 nov tot en met 2 dec 2026. Per run één kans diep. Opdracht: `onderzoek/zoeker/opdracht.md` en de vaste opdracht van de geplande taak. Zoeker 2 (3D-printen buiten Blender-add-ons) schrijft in `onderzoek/zoeker/kansen-2.md`.

## Gesorteerde lijst van beide zoekers (op cijfer, hoogste eerst)

| Cijfer | Kans | Zoeker | Waar |
|---|---|---|---|
| 3 | Eigen beweegbare figuren als STL op onze Gumroad | Z2 | `kansen-2.md`, kans 1 |
| 2 | Gewichten en skinning herstellen (herhaalmeting) | Z1 | hieronder, kans 1 |

---

## Kans 1: gewichten en skinning herstellen, herhaalmeting na twee weken (ma 30 nov, run ±17:25 NL)

**Cijfer: 2 van 10.** Nee, en nu met nieuw bewijs. Dit idee (advies 1 van Vera, 15 nov) viel al af op 16 nov (`platformen/blender-2/add-on-2.md`, Ruben) en op 27 nov (`platformen/ideeen/grotere-markt-2026-12/route-c.md`, cijfer 3). Volgens de opdracht doe ik het alleen opnieuw met nieuw bewijs. Dat bewijs is er: dezelfde winkel twee weken later opnieuw gemeten. Het bevestigt het nee. Elk opspoor- en herstelgereedschap staat nog steeds op 0 tot 9 verkopen. Het geld gaat naar binden in één klik van één maker, en die maker zit sinds kort ingebouwd in Auto-Rig Pro.

### Hoe gemeten (GEZIEN, 30 nov)
- Superhive-zoekopdracht voor "weight paint", "skinning", "weights", "skin weights", "weight transfer" en "auto weights", pagina 1 tot 5: 474 verschillende producten. Van elk de productpagina gelezen (prijs, verkoopblok, ratings, "Published"). Rustig gedaan, niet ingelogd, alleen openbare pagina's. Data: `onderzoek/zoeker/data/superhive-gewichten-zoek-2026-11-30.tsv`, scripts `superhive-zoek-script.py` en `superhive-pagina-script.py` in dezelfde map.
- Verkoopblok lezen zoals Vera: geen blok betekent 0 tot 9, "100+" is een ondergrens.
- Let op: dit is een zoekmeting, geen volledige categorie. Producten die geen van de zes woorden noemen, missen.

### De vraag
- **Er wordt betaald voor binden in één klik** (GEZIEN, Superhive 30 nov): [Adaptive Auto Skinning](https://superhivemarket.com/products/adaptive-auto-skinning) (Jessy Leite) 1.100+, 25 ratings, $35, "5 months ago". Op 16 nov stond hij op 900+ en op 27 nov op 1.000+ (GEZIEN in `add-on-2.md` en `route-c.md`). Dat is GOK ±100 verkopen per week, in de Cyber-saleweek.
- **Oud geld in dezelfde hoek** (GEZIEN): Voxel Heat Diffuse Skinning 13.200+ ($30, 77 ratings, ±9 jaar), Handy Weight Edit 1.900+ ($27), Lazy Weight Tool 1.400+ ($28), Adjust Vertex Weights 1.100+ ($13), Weight Shaper 700+ ($29,99), Smooth Weights 400+ ($17,99, sinds 16 nov niet gestegen).
- **Vragen op het forum lopen door** (GEZIEN, Blender Artists zoek-JSON): 50 onderwerpen met "weight paint" sinds 1 sep 2026 (het maximum dat de zoekopdracht teruggeeft), onder meer "I need help with weight painting the shoulder/clavicle area" (17 nov, 81 keer bekeken, https://blenderartists.org/t/1657891), "How do i weight paint the jaw" (22 nov, 56, https://blenderartists.org/t/1658376), "The mesh doesn't move even after automatic weighting with Rigify" (29 nov, 62, https://blenderartists.org/t/1658975). Klein bereik per vraag: 50 tot 80 keer bekeken.
- **Gratis trekt veel meer** (GEZIEN, extensions.blender.org): EasyWeight 64.525 downloads op 30 nov, op 16 nov 62.906. Dat is +1.619 in 14 dagen, GOK ±115 per dag.

### Wat niet verkoopt: opsporen, meten en herstellen (GEZIEN, 30 nov)
Dit is precies het idee van Vera (kapotte vervorming opsporen, glad maken, rapport per gewricht). Van de 37 gewicht- en rig-add-ons van 0 tot 3 maanden in mijn meting halen er 9 de 10+ en 1 de 100+. Geen van die 9 is een opspoor- of herstelgereedschap.

| Add-on | Maker | Prijs | 16 nov | 30 nov |
|---|---|---|---|---|
| [WeightForge](https://superhivemarket.com/products/weight-painting-addon-fix-weight-painting) | Anvil | $30 | 20+ | 20+ |
| WeightForge Pro 2.0 | Anvil | $45 | 0 tot 9 | 0 tot 9 (22 dagen) |
| WeightGuard | Aaron Thompson (SquishyFX) | $14,99 | 0 tot 9 | 0 tot 9 |
| SmartWeight, DeformProof, BindProof, Rig Inspector | skava (Mykola Piatkov) | $9,99 | 0 tot 9 | 0 tot 9 |
| WeightMend | mendworks | $15 | 0 tot 9 | 0 tot 9 |
| Volume Weight Tool | blood-pixel | $15 | 0 tot 9 | 0 tot 9 |
| WeightFix (4 dagen), GroupFix (2 dagen), SkinKit, SwayRig, FingerRig, HairFit, DrapeFix | meshwright | $9,99 tot $19 | nieuw | alle 0 tot 9 |
| Character Deformation Validator (3 dagen) | fieldstate | $29 | nieuw | 0 tot 9 |
| WeightPilot (25 dagen) | arthzuul | $29 | nieuw | 0 tot 9 |

Eén maker (meshwright) bracht in een maand zeven gewicht-add-ons uit en verkoopt van geen enkele 10. Dat is dezelfde vloed als Hanru in de printhoek.

### Het aanbod (de 3 sterkste)
| Product | Prijs | Verkopen en ratings | Laatste update | Wat het is |
|---|---|---|---|---|
| [Adaptive Auto Skinning](https://superhivemarket.com/products/adaptive-auto-skinning) | $35 (Gumroad ook, 8 ratings, 4,8) | 1.100+, 25 ratings; van de reviews op pagina 1 tot 3 is er geen enkele klacht, recentste 1 dag oud: "Fantastic add-on!" (GEZIEN) | Blender 4.2 tot 5.3, maker antwoordt op elke review en werkt aan gezichten (DERDEN, eigen antwoord) | binden op de GPU in een seconde, lijf plus kleren; een review noemt "the official ARP implementation" (DERDEN, review): hij zit dus in Auto-Rig Pro (71.600+) |
| [Voxel Heat Diffuse Skinning](https://superhivemarket.com/products/voxel-heat-diffuse-skinning) | $30 | 13.200+, 77 ratings | ±9 jaar oud, nog verkocht | binden via voxels |
| [Handy Weight Edit](https://superhivemarket.com/products/handy-weight-edit) | $27 | 1.900+, 29 ratings | ±4 jaar | gewichten met de hand bijwerken |

Daarnaast: Voxel Weight Transfer (ook Jessy Leite) 40+ in 22 dagen voor $25 (GEZIEN), en op Gumroad Smooth Weights 3 (brave rabbit, 17 ratings, $15) en Super Skin Pro (12 ratings, $20) (GEZIEN, Gumroad-zoek-API). Grote spelers zijn er dus: Jessy Leite heeft het binden, Artell (Auto-Rig Pro) heeft hem ingebouwd, en de handgereedschappen zijn jaren oud en goed beoordeeld.

### Waarom wij zouden winnen
**Geen voordeel.** Ons enige raakpunt is dat Click Joints Pro rigs leest (8 soorten, `organisatie/lat/click-joints-pro.md`). Maar dat leest botten, geen gewichten, en Pro werkt op een figuur dat stil staat om te printen; vervorming tijdens animatie raakt onze kopers niet. "Zonder scherm meten" is goed voor onze eigen toetsen, maar verkoopt niet: tien makers bieden het al aan en niemand koopt het (tabel hierboven). Een binder die beter is dan Adaptive Auto Skinning (0,57 s per figuur, benchmark van 202 figuren, DERDEN, `route-c.md`) kunnen we niet eerlijk beloven.

### Hoe we de kopers bereiken
- De kopers zijn riggers en animatoren, niet printers. Onze kanalen raken printers: gratis Click Joints op Extensions 473 downloads (GEZIEN 30 nov 08:50, `producten/blender-gewrichten/KAART.md`), YouTube ±9.400 weergaven in totaal (opdracht Zoeker), Pro 2 verkopen (GEZIEN, kaart). Van dat publiek wil GOK hooguit een paar procent een rig vervormen.
- Superhive zelf: een nieuwe gewicht-add-on komt tussen 37 andere van de laatste 3 maanden te staan, waarvan 28 onder de 10 (GEZIEN, mijn meting). Zonder naam is de winkel geen bereik.
- Blender Artists: 50 tot 80 lezers per vraag (GEZIEN); daar reageren met een eigen product is reclame, en plaatsen doen wij niet (marketing staat stil, `marketing/STOP`).
- GOK: met wat we hebben bereiken we in 3 maanden hooguit een paar honderd mensen die met gewichten worstelen.

### Bouwtijd
GOK 1 tot 2 weken voor een opspoor- en herstelgereedschap (kan binnen 2 weken, maar dat is precies wat niet verkoopt). GOK 6 tot 10 weken voor een eigen binder die naast Adaptive Auto Skinning kan staan (`route-c.md`); kan niet binnen 2 weken.

### Opbrengst eerste 3 maanden (GOK)
- Laag: $0 (zoals alle 10 opspoor- en herstelgereedschappen in de tabel: 0 tot 9 verkopen; 9 verkopen keer $15 keer 0,7 is ±$95 als bovengrens van "0 tot 9").
- Midden: $150 (15 verkopen keer $15 keer 0,7 na winkelkosten; WeightForge haalde 20+ in 4 maanden).
- Hoog: $630 (60 verkopen keer $15 keer 0,7; de bovenkant van Vera's GOK van 15 nov, nu door niemand in deze hoek gehaald behalve de binders).

### Stopregel
Dit idee is dood zolang geen enkel opspoor- of herstelgereedschap op Superhive de 100+ haalt. Opnieuw kijken alleen als een van WeightForge Pro, WeightGuard, WeightFix of Character Deformation Validator vóór half januari 2027 op 100+ staat (zelfde scripts), of als Adaptive Auto Skinning ophoudt met bijwerken en kopers gaan klagen.

### Bijvangst (geen kans, wel bruikbaar)
- **Rig2Motion** (toprak-tatveren): figuur automatisch riggen plus 308 animaties, $14, 70+ in 22 dagen, 0 ratings (GEZIEN). Snelste nieuwkomer in deze meting. Riggen plus kant-en-klare animatie is een andere klus dan gewichten herstellen. Kandidaat om in een volgende run uit te zoeken, na zachte fysica.
- **RadFit** (kleding passend op elk lijf) staat sinds 16 nov stil op 100+ (GEZIEN); Voxel Weight Transfer van dezelfde maker als Adaptive Auto Skinning loopt wel (40+ in 22 dagen). In deze hoek wint de maker met een naam, niet het idee.
- Les voor de lijst: dit is de derde keer dat gewichten en skinning nee krijgt (16 nov, 27 nov, 30 nov). Niet opnieuw onderzoeken zonder dat de stopregel hierboven omslaat.

Bronnen: Superhive-zoekpagina's en productpagina's `superhivemarket.com/search` en `superhivemarket.com/products/<slug>` (curl 30 nov), reviews `superhivemarket.com/products/adaptive-auto-skinning/ratings` pagina 1 tot 3, extensions.blender.org/add-ons/easyweight/, Blender Artists `blenderartists.org/search.json` en `/t/<id>.json`, Gumroad-zoek-API `gumroad.com/products/search` (alle met curl, 30 nov).
