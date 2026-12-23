# M39 · Volumesnede: wat kunnen de anderen al · 23 dec 2026, 07:41 tot 07:58
**Uitslag: 5,8 op 10 (was 6,6). Nu niet bouwen.** EasySlice Print doet maar 1 van de 5 gevallen helemaal, dus de vervalregel gaat niet af. Maar het gat is kleiner dan M28 dacht: van de vijf is alleen het luik (3) echt nieuw werk met een open plek bij gratis, en Cleave belooft daar al iets voor. Gevallen 4 en 5 kan Click Cuts al, en dat verkocht 2 keer.

**Bronnen (GEZIEN, 23 dec):** code van [EasySlice Print](https://github.com/rafaelomodei/easySlicePrint) 0.3.7 (alleen gelezen) met handleiding, changelog en issues; winkelteksten van [CatPin](https://alexsokol.gumroad.com/l/catpin), [Cleave](https://v4ss3ur.gumroad.com/l/cleave) en [SlicerJoint Pro](https://blendarttools.gumroad.com/l/slicerjointpro). Niets gedraaid: "ja" betekent dat code of tekst het zegt, niet dat het resultaat goed is.

| Geval | EasySlice Print (gratis) | CatPin $19,50 | Cleave $23 | SlicerJoint $20 | Click Cuts (wij) |
|---|---|---|---|---|---|
| 1 Arm, schuin, 2 pennen | **Deels.** Snede ja, 1 pen per snede (a) | Snede ja, 2 pennen **onbekend** (b) | **Ja** (c) | **Onbekend** (d) | **Ja**, bij een arm van 24 mm alleen met pen van 3 mm (e) |
| 2 Hoofd langs de kraag, gebogen | **Ja**, Freehand Cut (f) | Gebogen lijn ja, rondom een kraag **onbekend** (b) | **Ja** (c) | **Onbekend** (d) | **Nee**, alleen een plat vlak (e) |
| 3 Rechthoekig luik | **Nee** (g) | **Onbekend** (b) | **Deels**: plug wel beloofd, hoeksnede mislukt (h) | **Onbekend** (d) | **Nee** (e) |
| 4 Helm in 4, wand 3 mm | **Deels.** Sneden ja, 1 pen van 1,35 mm per snede (i) | **Onbekend**: wanddikte is voor de gebruiker | **Onbekend**: waarschuwt als een verbinder niet past | **Onbekend** (d) | **Ja**, 2 pennen per vlak in blokjes, getest op 3 en 2 mm (j) |
| 5 Kapot of open model | **Nee**: "Closed manifold meshes only" (k) | **Nee**: "Open meshes are not supported" | **Ja**: Make Manifold "welds open seams and fills holes" | **Onbekend**: "Mesh cleanup", geen uitleg | **Ja**, Make watertight, getest op een open model (j) |

- **a** `core/cutting.py`: elk snijvlak heeft één `pin_matrix`. [Issue 5](https://github.com/rafaelomodei/easySlicePrint/issues/5): maker bevestigt de grens op 2 okt en belooft zoveel verbinders als je wilt. **b** De tekst noemt rechte en gebogen sneden en steeds "the connector". Onze tabel van 23 nov noemt wel "uitsnijden (ogen, ramen)" bij CatPin; vandaag niet teruggevonden op Gumroad. **c** "Fill a whole cut in one click"; "A cut can follow a collar or a sleeve". **d** Alleen "Freehand and straight-line cuts", "Edge loop splitting" en pennen; 0 beoordelingen, geen code openbaar gevonden.
- **e** `split_joints/vrije_snede.py`: plat vlak met rechthoek; raakt de zijkant het model, dan weigert hij, dus geen luik. `verbinders.py` regel 80: 2 pennen vanaf 36 x diameter² (5 mm: 900 mm², 3 mm: 324 mm²; de arm heeft er 468). **f** Handleiding: "necks, wrists, anything a plane can't reach". **g** De getekende lus wordt gevuld met een vlies, zonder diepte (`surfaces.loop_patch`). Op onze proefromp wordt dat rond 5 mm diep in plaats van 16 (berekend). Een gebruiker vroeg 2 maanden geleden om ogen en knopen los te snijden.
- **h** "Extrude turns a thin part, such as an eye, into a plug thick enough to print." Koper op 6 dec over een hoek uit een kubus: "That part has no single closed boundary". Een luik midden op een romp heeft wel één rand, dus daar kan Cleave het mogelijk al. **i** `plan.preset_size_mm`: 45% van de dikte, minstens 1 mm. **j** `e2e/toetsen_naven.py` en `toetsen_extra.py`; de helm was een halve bol. **k** Controleert wel, repareert niet.

**De L-hoek van die Cleave-koper is zwak bewijs:** in EasySlice lijkt hij te lukken met een Curve Cut met een hoek erin (`ribbon_patch`, afgeronde hoek, 1 pen). Los snijden zonder pennen is al gratis: Boolean Slice in [Bool Tool](https://extensions.blender.org/add-ons/bool-tool/).

## Wat wij hebben en wat de rest kost
**Klaar:** snijden met een doos onder elke hoek, pennen en wandtoets op een plat vlak, blokjes in dunne wanden, dichtmaken, nummers, controle, export. **Ontbreekt:** naad rondom het stuk (anders past het niet), één uitschuifrichting voor stuk en pennen, bol en eigen snijmesh, richel voor een luik in een holle romp, pennen op een gebogen vlak, paneel en voorbeeld.
**Kosten (GOK, op onze eigen historie):** de vrije snede kostte 1 ronde, Draw cut ongeveer 2 uur plus herstel op 29 nov, de blokjes 1 avond met keuring. Alleen een doos met platte bodem: **1 dag**. Alles inclusief bol, eigen mesh, holle romp en kraag: ongeveer 10 rondes van 50 minuten, met keuringen **2 tot 3 dagen**.

## Cijfer: 5,8 (GOK)
Betaling 2,4 (was 2,9: CatPin verkoopt zonder dat zijn tekst dit noemt) · gat 0,6 (was 0,8: Cleave-plug, EasySlice werkt aan meer pennen) · tien seconden 1,2 · verkoopt zelf 0,6 · haalbaar 0,6 (was 0,7) · vindbaar 0,4.

## Dagproef, €0, alleen na een ja van Thijs (Click Cuts is nu alleen onderzoek)
Script: `m39-volumesnede-2312.py` in deze map, vijf eigen vormen. Alleen op schrijffouten nagekeken, **nooit gedraaid**. `maak` schrijft de modellen, `eigen` snijdt en meet, `meet` legt de delen van EasySlice langs dezelfde lat. EasySlice bedien je echt, hooguit 15 minuten per geval; in Cleave kunnen we niet kijken zonder te kopen.
**Grens, ligt vast.** Een geval slaagt als elk deel dicht is en uit één stuk bestaat, het aantal delen en pennen klopt, het stuk groot genoeg is en 20 mm vrij uitschuift met hooguit 0,5 mm³ overlap. Bij ons ook: wand om elk gat minstens 1,2 mm en hooguit 60 seconden.
**JA** als wij alle 5 halen en EasySlice geval 3 plus minstens één ander niet haalt. **NEE** in elk ander geval. M28's grens (minstens 2 niet) was te ruim: 1 en 5 vallen volgens hun eigen tekst al af. Ook bij JA eerst bewijzen dat iemand hiervoor betaalt; we vonden één koper (Cleave) en één gratis gebruiker (EasySlice) die erom vroegen.
