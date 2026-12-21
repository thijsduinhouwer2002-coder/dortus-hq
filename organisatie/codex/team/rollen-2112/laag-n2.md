# LAAG-2112-N2 · Betalen of zwoegen makers voor controle van gewrichtsspleten? · 21 dec 2026, 22:38 NL

Rol N2 Marktvraag (Claude-agent). Gelezen met curl op 21 dec, zoeken met WebSearch. Nog niet gekruist door een andere rol.

## Conclusie
1. **Mensen hebben dit probleem: ja.** Ze steken er aantoonbaar tijd in, vooral met testprints.
2. **Mensen betalen voor een controle van hun eigen model: niet aangetoond.** Het product bestaat al (LayerMechanic, $25), maar zonder zichtbare verkoop of review.
3. **Er is wel klein geld voor het meten van de printer:** een testmodel van $2 met 50 beoordelingen. Dat is een ander product: het meet wat de printer kan, niet of jouw model na het slicen klopt.
4. **Advies: geen los product.** Hooguit een kleine gratis of Pro-waarschuwing als Codex die goedkoop vindt, niet als reden om te kopen. Eerst toetsen of het bij onze eigen export voorkomt (zie Grenzen).

## 1. Betaald alternatief met gebruiksbewijs
| Product | Wat het doet | Prijs | Gebruik | Label |
|---|---|---|---|---|
| [LayerMechanic Print-in-Place Motion Preflight](https://addonradar.com/addon/layermechanic-print-in-place-motion/) | Meet in Blender of scharnier of schuif genoeg spleet houdt over de hele beweging. Kijkt naar de mesh, niet naar de slice | $25 | "Sales Not shown", geen reviews, circa 2 maanden te koop | DERDEN |
| [3D Print Checker](https://addonradar.com/addon/3d-print--checker/) | Mesh nakijken en repareren, geen spleten | $9 | 80+ verkocht in bijna 2 jaar, geen reviews | DERDEN |
| [3Dquads Print Ready](https://addonradar.com/addon/3dquads-print-ready/) | Algemene printcontrole, geen spleten gezien | $20 | 10+ in 9 maanden | DERDEN |
| [PrintGate](https://addonradar.com/addon/printgate/) | Goed of fout per printer: gaten, dunne wanden, bed | $12 | niet getoond, 5 dagen oud | DERDEN |
| [Maker's Muse Tolerance Test V2](https://makersmuse.gumroad.com/l/hcLqg) | Printbaar testmodel, spleten 0,15 tot 0,5 mm | $2 | 50 beoordelingen, 5,0 | GEZIEN |

- **Voor het gevraagde product ontbreekt betaald gebruiksbewijs.** "Not shown" is geen bewijs van nul verkopen, wel ontbrekend bewijs. Een controle op de slice zelf (de G-code) heb ik betaald nergens gevonden.
- Het beste betaalbewijs is de $2-test. Beperking: Gumroad toont geen reviewdatums en geen verkoopaantal (sales_count is leeg), en ik weet niet of de prijs altijd $2 was. De [oudere versie](https://makersmuse.gumroad.com/l/OxKwn) is betaal-wat-je-wilt vanaf $0, met 185 beoordelingen (GEZIEN); dat telt dus niet als betaling.
- Ter vergelijking: [Cleave](https://addonradar.com/addon/cleave/), dat verbindingen maakt, staat op 700+ verkocht voor $23 in 3 maanden (DERDEN). Geld zit zichtbaar bij maken, niet bij controleren.

## 2. Tijd en handwerk
- [Clearance Tolerance Test](https://www.printables.com/model/116911-clearance-tolerance-test): 77.801 downloads en 1.000 gemelde prints, sinds jan 2022 (GEZIEN, open API van Printables; de webpagina zelf geeft 403).
- [Print in Place Tolerance Test](https://www.printables.com/model/815843-print-in-place-tolerance-test): 8.938 downloads, 77 prints, sinds mrt 2024 (GEZIEN, zelfde API). De zoekterm "clearance test" geeft 79 modellen.
- Specifiek voor kogelgewrichten is het klein: twee losse tests, 21 downloads (mrt 2026) en 3 downloads. Die laatste is onze eigen strip (`commercie/geplaatst.md` r59), dus geen marktsignaal van buiten (GEZIEN, zelfde API).
- Klachten met datum: [Bambu, mei 2023](https://forum.bambulab.com/t/13037), 2.444 keer bekeken, delen zaten na het printen vast. [Bambu, apr 2026](https://forum.bambulab.com/t/251065), 528 keer bekeken. [Prusa, okt 2019](https://forum.prusa3d.com/forum/prusaslicer/incorrectly-reading-stl-during-slice), staart brak elke keer. [Prusa, jul 2025](https://forum.prusa3d.com/forum/prusaslicer/prusa-slicer-merging-my-print-in-place-bodies), scharnier met 0,15 mm. [BambuStudio #182, aug 2022](https://github.com/bambulab/BambuStudio/issues/182), scharnier dichtgemaakt (alle GEZIEN).
- Downloads en weergaven zijn een signaal van moeite, geen betaalbereidheid.

## 3. Tegenbewijs: gratis is vaak goed genoeg
- **Een instelling lost het op.** "Slice gap closing radius" staat in Bambu Studio standaard op 0,049 mm en vult kieren kleiner dan twee keer die waarde, dus onder circa 0,1 mm (GEZIEN, [broncode](https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp)). Onze standaard is 0,20 mm, ruim erboven. Beide Bambu-vragers vonden de instelling dezelfde dag via het forum (GEZIEN).
- **Het voorbeeld in de slicer toont het al.** In minstens vier van de vijf klachten hierboven is het dichtslibben daar gezien, soms pas na een mislukte print. [Een handleiding van jul 2026](https://1c3d.com/howtos/designing-print-in-place-mechanisms-articulated-prints-clearances) raadt de doorsnede in het voorbeeld aan (GEZIEN).
- **De tolerantietest zit gratis in OrcaSlicer** ([wiki](https://www.orcaslicer.com/wiki/calibration/tolerance_calib), GEZIEN).
- **Gratis spleet meten kan in de browser:** JLC3DP legt het uit met zijn eigen gratis viewer ([25 nov 2026](https://jlc3dp.com/blog/print-in-place-hinge), GEZIEN).
- **Algemene printcontrole is gratis:** [3D Print Toolbox](https://addonradar.com/addon/print3d-toolbox/), 730K downloads (DERDEN). Of die spleten meet, heb ik niet getest.
- Rest die gratis blijft liggen: automatisch aanwijzen welk gewricht op welke laag dichtgaat of verdwijnt. Ik vond niemand die daarvoor betaalt.

## Grenzen
- Een controle na het slicen ziet uitvloeien en een geplette eerste laag niet. Handleidingen noemen juist die als oorzaak ([Sovol](https://www.sovol3d.com/blogs/news/print-in-place-3d-printing-how-to-design-hinges-joints-and-moving-parts-that-actually-work), GEZIEN). "Kan vrij bewegen" zou dus te veel beloven.
- Bijna alle klachten gaan over print-in-place. Click Joints exporteert [elk deel als eigen bestand](https://dortus.com/click-joints/docs/) (GEZIEN). Een slicer die delen los inlaadt, voegt ze dan niet samen; zo blijft vooral het verdwijnen van dunne delen over (GOK, niet getest).
- Niet gelezen: Superhive, MakerWorld, Cults en Thingiverse (403 op curl), Reddit niet geprobeerd. Verkoop daar kan ik gemist hebben. Dure CAD-pakketten zijn niet uitgezocht.
- Omslag naar "wel bouwen": een betaalde controle met gedateerde reviews, of eigen kopers die uit zichzelf een verdwenen of vastzittend gewricht melden.
