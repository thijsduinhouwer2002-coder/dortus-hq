# Keuring PRO-WINKEL-1812 (winkelbeelden Click Joints Pro met avatar D), vr 18 dec 2026, aparte keurder (Claude)
Wat ik keurde: `hoofdbeeld-390.png`, `hoofdbeeld-780x976.png`, `miniatuur-120.png`, `miniatuur-480.png`, `slicer-390.png`, `slicer-780x976.png`, `proef-telefoon.png`, `proef-miniatuur.png`, `bron.md`, `maak.py` in deze map (niet gecommit). Opdracht: `organisatie/codex/samenwerking/groei/pro-voorwerk-1812.md`, sectie "Winkel · avatar D". Naast: bronnen `ontwerp/pro-avatar-kit-d/beelden/proef/kit-d-figuur-r4.png`, `kit-d-slicer.png`, `kit-d-1920x1080.jpg`, vorige keuring `organisatie/codex/team/pro-beeld/keuring.md`, Cleave-vergelijking `commercie/plaatsrij/hoofdbeeld-pro/contactblad-cleave.jpg`.
Akkoord: nee

Kort: eerlijk, schoon en leesbaar, en de bronnen kloppen. Maar het hoofdbeeld belooft "jointed STL parts" en laat een gewone, ongedeelde anime-render zien: op 390 px is geen enkel gewricht of los deel te zien. De koper ziet een personage, niet wat de add-on doet. Daarnaast ontbreekt de blinde test.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Bovenregel "Click Joints Pro · Blender add-on" 17 px (vet wit plus goud) op 390, GEZIEN leesbaar. Eis minimaal 16 px gehaald. Duidelijk beter dan de 10 px van de vorige omslag (pro-beeld moet 3). | feit | hoog | |
| A2 | Kop "Turn your VRoid avatar into jointed STL parts" letterlijk, 27 px vet, goed leesbaar op 390. | feit | hoog | |
| A3 | Eén D, groot, haar (blonde bob met rode speld) en kraag (oranje strik) herkenbaar op 390 en 780. Maar de opdracht vraagt "D met de losse armen naast de romp". Hier staan de armen vast aan de romp en recht naar voren (zijaanzicht, "zombiehouding"). Niets is los. | feit | hoog (beeld), midden (lezing van "los") | Opdrachtgever vragen wat met "losse armen naast de romp" bedoeld is |
| A4 | Op 390 px is geen gewricht of naad te zien. Alleen op 780 (2x) is een bolletje bij de linkerknie en een ring bij de heup te raden. Het woord "jointed" in de kop krijgt geen beeld. Op 1920 (bron `kit-d-1920x1080.jpg`) liet "THE 10 PARTS pulled apart" dit wel zien. | feit | hoog | Vijf mensen vragen: "is dit een poppetje of een stuk software dat delen maakt?" |
| A5 | Bij de heup een oranje vlek in de rok die op 390 als renderfout of vlek leest (eigenlijk de gewrichtsrand plus textuur). Rok en vest zijn grof gefacetteerd (zichtbare blokjes). | feit (zichtbaar), vermoeden (lezing) | midden | Naast Cleave leggen, of een andere uitsnede |
| A6 | Linkerhelft van het hoofdbeeld onder de kop is leeg paars, van y 130 tot 440 op 390. Figuur rechts. Ruimte die niets vertelt. | feit | hoog | |
| A7 | Miniatuur 120: alleen "Click Joints Pro" (15 px, leesbaar) en het bovenlijf van D. Haar herkenbaar; armen als één dunne streep, nog te lezen als armen; kraag is op 120 een oranje stipje, niet als kraag herkenbaar. Geen gewricht zichtbaar, dus het oogt als een personage-asset. | feit | hoog | Proef op ware grootte (`proef-miniatuur.png`) bekeken |
| A8 | Slicerbeeld: kop "See the parts in the slicer" letterlijk, bouwvlak vergroot (uitsnede 560,400 tot 1290,930 van de bron, op 390 ongeveer 2,5x groter dan de hele schermafbeelding op die breedte zou zijn), D klein rechtsonder als referentie. Alles gehaald. | feit | hoog | |
| A9 | Slicerbeeld op 390: de delen zijn oranje klompen met veel groen support; hoofd oogt als een bol, romp en bovenarmen overlappen. Welk deel wat is, zie je alleen met moeite. Als bewijs "het zijn echte printbare delen" werkt het; als mooi beeld niet. | feit (overlap), vermoeden (indruk) | midden | Blinde test |
| A10 | "10 parts" terecht weggelaten: niet alle delen los te zien (GEZIEN in de bron, onderarm achter romp) en de slicer-STL's komen uit release `printkit-d-30cm` van 6 dec, de figuur uit de kit van 7 dec, Pro is sindsdien veranderd. Redenering in bron.md klopt. | feit | hoog | |
| A11 | "Digital preview" op beide beelden, 13 px in een gouden pil, leesbaar op 390. | feit | hoog | |
| A12 | Mobiele proef en bronverwijzing geleverd. Proef toont "$19" onder het beeld: alleen opmaak, geen prijs in het beeld zelf. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen printclaim: geen "printed", "clicks", "sturdy", "print-ready". "See the parts in the slicer" zegt alleen dat de delen in een slicer staan; onderschrift "PrusaSlicer 2.7.2 · MK4 · PLA · 0.2 mm layers" is letterlijk de zin die `producten/blender-gewrichten/proeven/kit-d-slicer.md` eerlijk noemt (GEZIEN). Past bij de open raakrand (`pro-raakranden/oordeel.md`). | feit | hoog | regel 5 |
| B2 | Bronnen GEZIEN: commit 705da1959a (7 dec) voegt `kit-d-figuur-r4.png` en `kit-d-r4.json` toe (Pro van main, 10 delen, 9 gewrichten, 30 cm). Commit e92b485712 (6 dec) voegt `kit-d-slicer.png` en het verslag toe. `maak.py` doet alleen bijsnijden, schalen, een zachte schaduwellips onder de figuur, achtergrondverloop en tekst. Geen AI, geen nieuwe render. | feit | hoog | regel 5 |
| B3 | Gebruiksrecht: curl op https://opengameart.org/content/vroid-studio-cc0-models (18 dec) toont "explicitly released by VRoid under CC0" en de zip `avatarsample_d_0.zip`. Klopt met `ontwerp/pro-avatar-kit-d/LEESMIJ.md`. | feit | hoog | regel 5 |
| B4 | "The same avatar, posed in Blender" naast slicerdelen uit een andere (oudere) export: eerlijk geformuleerd (zelfde avatar, niet zelfde delen). Een koper zal het toch lezen als "dit zijn die delen". Klein risico, gedekt door de woordkeus. | vermoeden | midden | regel 5 |
| B5 | Geen persoonsgegevens in bron.md of maak.py; maak.py 152 regels; cijfers in bron.md met GEZIEN. | feit | hoog | regel 2 |
| B6 | Niet blind getest (niet gevraagd). Volgens de skill keuren is akkoord voor een hoofdbeeld zonder uitslag GESLAAGD altijd nee. | feit | hoog | skill keuren, deel C |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Naast Cleave (`contactblad-cleave.jpg`): Cleave toont het figuur in felle kleuren uit elkaar getrokken; je ziet in één tel "dit snijdt in delen". Wij tonen een heel, getextureerd meisje in zijaanzicht. De belofte zit alleen in de tekst. | Kleine strip of tweede figuur met de 10 delen uit elkaar (bestaat al in `kit-d-1920x1080.jpg`, linker figuur), of de gewrichten met een cirkel aanwijzen. Gebruikt alleen bestaand beeld. | midden |
| C2 | Armen recht vooruit in zijaanzicht: vreemde, stijve houding; het oog leest "zombie" eerder dan "poseerbaar". | Bij bestaande beelden blijven is lastig; de uiteengetrokken figuur uit 1920 heeft een rustiger T-houding en laat de delen zien. | midden |
| C3 | Lege linkerhelft. | Figuur groter en meer naar het midden, of daar de uiteengetrokken delen. | klein |
| C4 | Slicerbeeld is druk en technisch (groen support domineert). Voor een VRoid-koper zonder printer weinig droom. | Prima als tweede of derde beeld; niet hoger zetten. | klein |
| C5 | Miniatuur: anime-meisje plus naam leest als "personage te koop". | Eén zichtbaar gewricht of een losse arm in de miniatuur. | midden |

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | Netjes en rustig, maar naast Cleave (kleurige uit elkaar getrokken delen) mist het de kern: geen enkel deel of gewricht te zien. Facetten en heupvlek doen afbreuk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 5 | Ik begrijp uit de tekst wat het doet, maar het beeld overtuigt me niet dat het mijn avatar in delen knipt. Het slicerbeeld helpt wel als tweede bewijs. |
| Zou Thijs er trots op zijn? | 6 | Eerlijk, echte bronnen, software duidelijk vermeld; maar de droom "mijn avatar als poppetje met gewrichten" komt niet over. |

## Moet (blokkeert akkoord)
1. **Gewrichten of delen zichtbaar op 390 px in het hoofdbeeld.** Nu belooft de kop "jointed STL parts" zonder beeld. Bijvoorbeeld de bestaande uiteengetrokken D uit `kit-d-1920x1080.jpg` erbij of in de plaats, of de gewrichten op de figuur aanwijzen. Daarmee is ook "losse armen naast de romp" uit de opdracht gehaald.
2. **Heupvlek en lege linkerhelft:** figuur zo snijden of plaatsen dat de oranje vlek in de rok niet als fout leest, en de lege ruimte iets laten vertellen.
3. **Blinde test** (`organisatie/blindtest/`) tegen het live Pro-beeld voor dit in een winkel gaat.

## Kan (mag later)
- Miniatuur: één los deel of gewricht zichtbaar maken (C5); kraag is op 120 niet te herkennen.
- Slicerbeeld: als dat ooit kan, een nieuwe slice van de huidige export, dan mag "10 parts" erbij en vervalt de afstand tussen 6 en 7 dec.
- Slicerbeeld blijft verder zoals het is: het is het sterkste eerlijke bewijs in deze set.

## Kritisch tegengas en kans
Tegengas: de opdracht vroeg "één herkenbare D", en dat is gedaan; mijn hoofdbezwaar (geen delen zichtbaar) gaat deels tegen de keus voor de r4-figuur in. Maar een winkelbeeld voor een add-on die figuren in delen knipt, moet die delen tonen; anders koopt de kijker (GOK) niet de software maar denkt hij aan een figuur.
Kans: de linker figuur uit `kit-d-1920x1080.jpg` ("THE 10 PARTS pulled apart") is al gemaakt, eerlijk en precies het beeld dat Cleave zo sterk maakt. Combineren met de huidige kop en bovenregel kost geen nieuwe render.
