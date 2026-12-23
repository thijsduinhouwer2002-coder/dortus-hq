# M7 · Rigging en personages voor games · 23 dec 2026, 06:00 tot 06:30

**Uitslag: geen van beide haalt een 7.** Harnas (6,3) is een proef van een dag waard; hoofdwissel (5,2) niet nu. Freelancer, forums en Addon Radar met gewone curl gelezen. Verkoop via Addon Radar is DERDEN, de rest GEZIEN. Bij Freelancer is het bedrag de budgetband, niet het eindbedrag. Fiverr en Superhive weigeren curl: niet gekeken. Niets zelf getest.

## 1. Harnas dat metaal blijft · 6,3
**Belofte:** "Put armor on any rigged character. Plates stay stiff, straps bend."
**Koper:** makers van mods en kleine games die losse harnassen op een vast skelet zetten (Unreal, Unity). Komt terug per stuk.
**Betaalbewijs (drie, niet even sterk):**
1. [18 stuks uitrusting aan een figuur, Unity](https://www.freelancer.com/projects/unity/Unity-Armor-Attachment-Rigged-Character), 13 apr 2026, $30 tot 250, **gegund**, status "In Progress". Afronding niet gezien.
2. [Harnassen op het UE5-skelet](https://www.freelancer.com/projects/3d-rigging/Humanoid-Armor-Rigging), 27 mei 2026: "budget per piece is firmly USD 100–200", met meer stukken "over the coming months". 19 biedingen, gemiddeld $110. **Verlopen zonder gunning**: bewijs van vraag en prijs, niet van betaling.
3. [Bestaand harnas op een CK3-lichaam](https://blenderartists.org/t/1656752), 4 nov 2026, vier vaste biedingen van $100 tot $200. Keuze van de klant onbekend.
Kopers betalen wel voor de buurtaak: [Voxel Heat](https://addonradar.com/addon/voxel-heat-diffuse-skinning/) $30, 13.300+; [Adaptive Auto Skinning](https://addonradar.com/addon/adaptive-auto-skinning/) $29,75, 1.300+ in 5 maanden.
**Wat het beste hulpmiddel laat liggen:** gebruiker over Voxel Heat: "the voxel engine does not know what part of the character is flexible or rigid (such as metallic parts of a character, armor) and some subtle things have to be tweak by hand" ([14 nov 2017](https://blenderartists.org/t/696066/22), oud). In de CK3-draad, 2 dec 2026: "Any plate that deforms like cloth reads as rubber". Of Adaptive Auto Skinning dit ook laat liggen, is onbekend.
**Tien seconden:** ridder buigt zijn knie. Links golft de plaat als rubber, rechts blijft hij stijf en buigt alleen het leer.
**Prijs:** $25, Studio $59 (GOK).
**Eigen code:** `click_bind/delen.py` (losse stukken vinden), `posecontrole.py`, `oppervlak.py`, `kern.py`. KayKit-ridder: afwijking van 25,2 naar 1,3% (LEESMIJ v0.2.2). Dat is een figuur uit losse delen, geen harnas over een lichaam. Een plaat zonder eigen bot krijgt nu gewone huidgewichten: "een plaat, een bot" en stijf of zacht herkennen is nieuw werk. Passend maken valt buiten de proef.
**Sterkste reden om het NIET te doen:** het is vol en gratis kan ook. [Wardrobe Retarget](https://addonradar.com/addon/wardrobe-retarget/) ($22,49, 20+ in 10 dagen) noemt "rigid gear pins", [Weight Pilot](https://addonradar.com/addon/weightpilot/) ($14,50, 2 sterren uit 1) noemt "hard armor". Met de hand is het [per plaat selecteren en gewicht 1 geven](https://blender.stackexchange.com/questions/121542). Minstens zes nieuwe gewichtshulpen tonen nog geen verkoop, en Click Bind verkocht voor avatars ook niets.
**Proef, 1 dag, €0:** drie vrije harnassen (20+ losse platen) op een Mixamo-figuur, vijf houdingen. Vergelijk met Blender-overdracht plus handwerk, tijd erbij. **Ja** als in alle drie minstens 90% van de platen zonder ingreep stijf blijft (rek onder 1%), er geen nieuwe gaten bij gewrichten komen en het minstens 5 keer sneller is. Anders stoppen. Bij ja eerst Adaptive Auto Skinning en Wardrobe Retarget naast dezelfde invoer (samen ongeveer $52, vraagt een ja van Thijs).

## 2. Hoofd op een ander lijf, zonder naad · 5,2
**Belofte:** "Put any head on any body. No neck line, face sliders still work."
**Koper:** gamemakers die twee modelpakketten combineren, en avatarbouwers.
**Betaalbewijs: een echte, twee zwakke.**
1. [Hoofd op de nek van een ander lijf, man en vrouw, Blender naar Unity](https://www.freelancer.com/projects/3d-animation/Game-character-blend-head-onto), 17 nov 2026, $30 tot 250, 59 biedingen, gemiddeld $129, **gegund en "Completed"**.
2. [GLB-figuur verbeteren: hoofdvorm, rig en mondstanden](https://www.freelancer.com/projects/3d-rigging/Enhance-GLB-Rig-Visemes), 4 sep 2026, €30 tot 250, gegund. Breder dan de naad.
3. [Head Swap](https://addonradar.com/addon/head-swap/), $19, 13 dagen oud, verkoop niet getoond: een aanbod, geen betaling.
**Wat blijft liggen:** de klant van klus 1 over eigen werk "made with automatic tools": "visible seam, stepped edge, crease and colour change between head, neck and chest". Welk hulpmiddel is onbekend. Zelfde klacht: [2021](https://blender.stackexchange.com/questions/233895) en [2024](https://blender.stackexchange.com/questions/310640), 828 en 2.341 weergaven.
**Tien seconden:** hoofd zakt op een ander lijf, de neklijn verdwijnt, het gezicht lacht en het figuur danst. **Prijs:** $19 tot $25 (GOK).
**Eigen code:** sneden en dichte netten uit Click Joints, gewichten uit Click Bind. Huidkleur gelijk maken en gezichtsvormen bewaren zijn nieuw.
**Sterkste reden om het NIET te doen:** Head Swap belooft al nekvoorbeeld, passende naad en behoud van gezichtsbediening. Een voltooide klus is te weinig.
**Proef, 1 dag:** drie paren van vrije figuren. **Ja** alleen als er in alle drie van vier kanten en in vijf houdingen geen naad of kleurstap te zien is en alle gezichtsvormen nog werken. Pas beginnen als er nog twee afgeronde klussen gevonden zijn.

| | Betaling (3) | Gat (2) | Tien sec. (1,5) | Verkoopt zelf (1,5) | Haalbaar (1) | Vindbaar (1) | Totaal |
|---|---|---|---|---|---|---|---|
| Harnas | 1,7 | 1,0 | 1,2 | 1,0 | 0,8 | 0,6 | **6,3** |
| Hoofdwissel | 1,2 | 0,7 | 1,3 | 0,9 | 0,6 | 0,5 | **5,2** |

**Afgevallen:** rok- en haarbotten (SwayRig $15, twee op BOOTH), gewichten repareren (Weight Fix, Weight Guard, Weight Mend), gezicht op een dicht AI-hoofd (Make It Talk, nu $14,25, opent al dichte ogen), Roblox-kleding (UGCLift $20, RBX Toolbox gratis).
