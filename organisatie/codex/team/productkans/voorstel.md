# TEAM-PRODUCTKANS: productvoorstel (verworpen)

Marktonderzoeker (Claude), do 17 dec 2026, 11:10 tot 11:20 NL. Alles met curl gelezen op 17 dec. GEZIEN = zelf gelezen met link, DERDEN = bron van een ander met link, GOK = schatting. Superhive-tellers zijn afgeronde klassen ("1300+"), geen exacte verkopen.

## Uitslag in het kort
**Verworpen: automatische ragdoll uit een bestaande rig.** Het probleem is echt en er wordt voor betaald, en wij hebben de code al voor 60 tot 70% (GOK). Maar de markt is klein en vol: een gratis extensie die 1.194 keer is gedownload in 7 weken, een prof-product vanaf $99 en twee goedkope betaalde add-ons. Een vijfde aanbieder zonder eigen publiek haalt hier GOK minder dan $500 per jaar. Ook bekeken en verworpen: van een gerigde figuur een vast beeldje maken (betaalbewijs ontbreekt). Advies: geen nieuw product; zie onderaan.

## Wat er al lag (niet herhaald)
- `organisatie/onderzoek-2026-12-16/volgend-product.md`: (1) gewichten die niet mislukken, inmiddels gebouwd als Click Bind (`producten/bind-to-rig/`); (2) Click Cuts terug (vriezer); (3) AI-model printklaar.
- `organisatie/codex/blender-markt/50-kansen.md` en `zonder-gesprek.md`: 50 kansen, top vijf kledinggewichten, mesh repareren, wanddikte, camerawachtrij, bakken. Magneten, onderdelenlijst, 3MF meerkleur, uithollen staan er ook al in.
- `organisatie/plannen/groot-geld-figuurkits.md`: beweegbare avatarkits, door twee keurders afgewezen.
- `commercie/concurrentie/2026-12-12-winkels.md`: winkelpagina's van de leiders.
Ragdoll komt in geen van deze stukken voor (GEZIEN, grep op "ragdoll" in organisatie/ en commercie/ gaf niets buiten dit bestand).

## Het probleem
Een gerigde figuur (Mixamo, Rigify, VRoid) laten vallen, struikelen of geraakt worden met echte natuurkunde. Blender heeft geen ragdoll-knop: je moet per bot een rigid body maken, de vorm passend zetten, tussen elk paar een constraint met hoekgrenzen zetten en de botten er weer aan koppelen. Mensen lopen vast op redelijke grenzen per gewricht en op het wisselen tussen animatie en natuurkunde.

## Bronnen (onafhankelijk)
1. [How to setup reasonable ragdoll constraints between body parts?](https://blender.stackexchange.com/questions/215719) 1.021 weergaven (GEZIEN, Stack Exchange API). Ook [How do i turn my character into a ragdoll during an animation](https://blender.stackexchange.com/questions/314472) 1.146 en [Switch from rigged character to ragdoll](https://blender.stackexchange.com/questions/162651) 318. Samen 10 vragen met "ragdoll" in de titel, 10.741 weergaven; 32 met het woord ergens, 23.256 weergaven (GEZIEN). Bescheiden: de foutmelding van Heat Weighting alleen had 320.007.
2. [Ragdoll Early Access](https://blenderartists.org/t/1515820) op Blender Artists: 10.383 weergaven, 71 berichten, 145 likes (GEZIEN). Ook [3D Character Ragdoll Physics options in 2024](https://blenderartists.org/t/1528262) en [Ragdoll simulation in Blender 2.8](https://blenderartists.org/t/1211321) (GEZIEN, zoek-API).
3. Gratis extensie [Better Ragdoll](https://extensions.blender.org/add-ons/better-ragdoll/): gepubliceerd 29 okt 2026, 1.194 downloads (GEZIEN). Dat is de sterkste aanwijzing dat de vraag nu leeft.
4. Reddit (r/blender) niet gelezen: de zoek-API gaf geen JSON terug op curl. Niet meegeteld.

## Betaalbewijs
- [Ragdoll Tools](https://superhivemarket.com/products/ragdoll-tools) $21,21, 1300+ verkopen, 24 beoordelingen, ruim 8 jaar te koop (GEZIEN). Op 27 nov stond hij ook al op 1300+ (GEZIEN, top-477-bestand in commit 20a674d0); dus minder dan 100 erbij in 3 weken, de klasse zegt niet meer. Ook op [Gumroad](https://xbodya13.gumroad.com/l/ragdoll_tools) met 1 beoordeling (GEZIEN).
- [Auto Rig & Ragdoll Wizard](https://superhivemarket.com/products/auto-rig-ragdoll-wizard) $5,70, 400+ verkopen, 11 beoordelingen, ruim 2 jaar (GEZIEN).
- [Ragdoll Dynamics](https://ragdolldynamics.com/pricing) voor Blender: "From $99 one-time payment" voor freelancers (GEZIEN). Gebruikt door grote studio's volgens de maker zelf (DERDEN, [Blender Artists](https://blenderartists.org/t/1515820)).
- Rekensom (GOK op GEZIEN): de leider op Superhive deed ±1.300 x $21 = ±$27.000 bruto in 8 jaar, ±$3.400 per jaar. Haalt een nieuwkomer 5 tot 15% daarvan: $170 tot $500 per jaar.

## Sterkste gratis alternatief
[Better Ragdoll](https://extensions.blender.org/add-ons/better-ragdoll/) op extensions.blender.org: "Ragdolls with soft joint limits and neutral body posture tension", 1.194 downloads in 7 weken (GEZIEN). Daarnaast [Rigid Body Bones](https://github.com/Pauan/blender-rigid-body-bones), 155 sterren, laatste wijziging mei 2023 (GEZIEN, GitHub-API). De gratis nieuwkomer doet al precies waar ons voordeel zou zitten (grenzen per gewricht).

## Welke Dortus-code herbruikbaar is
- `producten/blender-gewrichten/click_joints/betaald/rig.py`: `gewrichten()` vindt de gewrichten in Mixamo, Rigify, MMD en VRoid; `grens_x()` leest Limit Rotation en IK-grenzen; `buig_naar()` en `knie_schuin()` weten welke kant een knie en elleboog op buigen; `cursor_matrix()` geeft het assenstelsel per gewricht. Dat is de kern van een ragdoll-constraint.
- `producten/bind-to-rig/click_bind/delen.py` en `botten.py`: de mesh per bot in stukken verdelen (afstand tot het botsegment) en handen, staarten en kanten herkennen; daaruit volgt de botsvorm per bot.
- `producten/blender-gewrichten/click_joints/gradenboog.py`: grenzen in graden per gewricht tonen.
Ontbreekt (GOK 3 tot 5 dagen): rigid bodies en constraints aanmaken, koppelen aan de botten, wisselen tussen animatie en natuurkunde, bakken naar keyframes.

## Zelfbedieningskanaal
Superhive (tag ragdoll, physics, rigging) en Gumroad; een gratis versie op extensions.blender.org naast Better Ragdoll. Geen gesprekken nodig. Maar: het publiek is animatie en games, niet ons printpubliek; Click Joints-kopers helpt het niet.

## Waarom verworpen
1. Kleine pot: de leider deed GOK ±$3.400 per jaar; de goedkope tweede vraagt $5,70.
2. Vol aan beide kanten: gratis Better Ragdoll is nieuw, groeit (1.194 in 7 weken) en heeft al gewrichtsgrenzen; aan de dure kant zit Ragdoll Dynamics vanaf $99 met studio's als klant.
3. Geen eigen voordeel dat een koper ziet: onze herkenning van knie en elleboog doet Better Ragdoll ook ongeveer. Zonder verschil en zonder publiek is de kans op 10+ verkopen laag (vorige meting: ±7% van nieuwe add-ons haalt 10+, `volgend-product.md`).
4. Verkeerd publiek: trekt geen Click Joints-kopers, terwijl de koers tot 30 tot 50 verkopen alles op Click Joints zet (`CLAUDE.md`).

## Goedkoopste toets en stopcriterium (alleen als Codex toch wil heroverwegen)
Niets bouwen. Op **zo 17 jan 2027** opnieuw met curl kijken: [Better Ragdoll](https://extensions.blender.org/add-ons/better-ragdoll/) downloads en [Ragdoll Tools](https://superhivemarket.com/products/ragdoll-tools) klasse. Pas heroverwegen als Better Ragdoll dan **boven 3.000 downloads** staat én Ragdoll Tools naar **1400+** is gegaan. Anders definitief dicht. Kost 5 minuten, geen geld.

## Ook bekeken en verworpen: vast beeldje van een gerigde figuur
Pose kiezen, alles dicht maken, voet eronder, 3MF: wij hebben die code bijna helemaal (`omhulsel.py`, `drie_mf.py`, `maat.py`). Maar de enige rechtstreekse betaalde add-on, [Pose to Print](https://superhivemarket.com/products/pose-to-print) ($24, ruim een maand te koop), heeft nog geen verkoopteller (GEZIEN, onder 10 verkopen). Ook andere nieuwe print-add-ons halen weinig: [3MF Magic Solver](https://superhivemarket.com/products/3mf-magic-solver) 10+, [AMS Splitter](https://superhivemarket.com/products/ams-splitter) 10+, [FigureCut](https://superhivemarket.com/products/figurecut) zonder teller (GEZIEN). **Betaalbewijs ontbreekt.** Bovendien lijkt het op Click Joints en zou het die verkoop eerder afsnoepen dan aanvullen.

## Kritiek en wat ik wel zou doen
- De opdracht vraagt een probleem buiten de bestaande producten met bestaande code. De sterkste kansen met die twee eigenschappen zijn al gepakt: skinning is Click Bind geworden en printsplitsen is Click Cuts (vriezer). Wat overblijft is kleiner of voller. Een vierde product naast Click Joints, Click Bind en Click Cuts zonder verkopen verdeelt de aandacht verder.
- Eigen commerciële kans in plaats daarvan (GOK): de printsplitshoek verkoopt nu het snelst (Cleave van 700+ op 15 dec naar 800+ op 17 dec, GEZIEN op [Cleave](https://superhivemarket.com/products/cleave)). Dat is een argument voor het besluit over Click Cuts uit `volgend-product.md`, niet voor iets nieuws. Dat besluit ligt bij Thijs.

## Wat ik niet heb gedaan
Reddit niet gelezen (geen JSON op curl). Better Ragdoll en Ragdoll Tools niet geïnstalleerd of getest. Fab en BOOTH niet gemeten. Geen keuring door een aparte keurder: dit is intern onderzoek, niets voor klanten.
