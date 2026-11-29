# Hol 2.0 proef opnieuw als nieuwe speler, 15 minuten (#516)

Iris, zo 29 nov 2026, 10:41 tot 10:57 NL. Build: tak `hol2-proef`, commit 02d72bb9 (dezelfde als run 46244518001, groen). Gespeeld met Godot 4.3 op een virtueel scherm van 1920 x 1080, strook 1920 x 120 op schaal 1 (ware maat), zaad 7, lege gebruikersmap. Echte muisklikken via X. Ik deed wat een nieuwe speler doet: lezen wat er staat, klikken op wat oplicht of knippert. Tussen kijken en klikken zat bij mij soms 5 tot 8 s (ik bekijk eerst een foto), trager dan een vlotte speler.

Log: `hol2-02d72bb-nieuw-15min.log`. 0 SCRIPT ERROR (één ERR_CANT_OPEN bij de start, het focus-hulpje dat op Linux niet bestaat), 12 beelden per s in alle 89 metingen (GEZIEN).

## Cijfers (GOK)

| | cijfer | was (#498) | waarom |
|---|---|---|---|
| leuk | 8 | 7 | De start voelt nu als opbouwen: goud 5 naar 49 in 100 s, tweede val, eerste oogst, samensmelten, alles in de eerste 3 minuten. |
| duidelijk | 7 | 7 | Les en bordjes zijn helder, "FLOOR 3 IS OPEN!" komt nu in beeld. Maar het knipperende plusje boven de troon reageert niet op een klik, en het doel staat nog bijna steeds op HARVEST A HAT. |
| aandacht | 7 | 6 | Geen dode minuten meer aan het begin. Wel weer een dip na verdieping 3 (647 s): troon en Gloop zakken onder de rand, 152 goud zonder zichtbaar doel. |
| mooi | 7 | 7 | Kunst is nog de oude verkleind (bekend). Brede luik met sterretjes en de hoedentoren bij de troon zijn mooi; veel lege kamers. |

## De drie vragen uit het issue

1. **Tweede val binnen ±60 s na de eerste? Ja** (GEZIEN). Eerste valluik 43,9 s, tweede 101,5 s (58 s later). Ik had al 23 goud op 73,6 s, dus een vlotte speler kan hem 30 s na de eerste kopen. Beeld `hol2-02d72bb-90s-41goud-ware-maat.png` (41 goud op 90 s, doel "2/38 HATS: DIG DEEPER").
2. **Voelt de start als opbouwen? Ja** (GEZIEN). In de eerste 3 minuten 9 keer "ziet de schat, pakt nog niets"; de eerste dief pakte goud op 204,6 s. Daarna 14 keer 2 goud weg in 900 s tegen 57 vangsten: voelbaar, niet meer verliezend.
3. **Sloot een bordje terwijl de muis erop stond? Nee** (GEZIEN). Op 168,9 s geopend, muis 10 s op het bordje, op 179,2 s gekocht. Beeld `hol2-02d72bb-179s-bordje-blijft-open-2x.png`. Wel sloot het bordje 4 keer na ±5 s toen mijn muis nog op de plek of val eronder stond (34, 250, 437 en 463 s): klein, bij een vlotte speler gebeurt dat zelden (GOK).

## Het nieuwe zwaarste punt: na verdieping 3 raak je troon en doel kwijt

**710 s, 152 goud, doel "HARVEST A HAT", geen troon in beeld** (GEZIEN, beeld `hol2-02d72bb-710s-152goud-troon-weg-ware-maat.png`). Verdieping 3 ging open op 647 s met een mooie les ("FLOOR 3 IS OPEN!", "CLICK A TRAP TO MAKE IT STRONGER.", doel "UPGRADE A TRAP: 40", beeld `hol2-02d72bb-655s-floor3-les-2x.png`), dat is beter dan bij #498. Maar na die ene opwaardering zakt de strook terug: troon, Gloop en het plusje staan onder de rand, het doel zegt weer HARVEST A HAT en je goud stapelt op. Pas toen ik het kleine pijltje rechtsonder vond (743 s) zag ik de troon op verdieping 3, maar dan is de balk met goud en doel weg (beeld `hol2-02d72bb-745s-verdieping3-geen-balk-2x.png`). Op 769,8 s schoof de strook vanzelf weer terug naar boven.

Voor een 8: (a) het doel bovenin toont iets om te kopen zodra er genoeg goud ligt (GROW GLOOP: 85 of een val), en HARVEST A HAT alleen als er niets te kopen is, en (b) de troon blijft in beeld of de strook schuift mee naar waar de troon staat, met de balk erbij.

## Tweede punt: het plusje boven de troon is niet te klikken

Op 375 s knippert een gouden plusje boven de troon (106 goud, beeld `hol2-02d72bb-375s-plusje-troon-2x.png`). Ik klikte erop: Gloop liep alleen naar de plek (399 s). Daarna op de troon zelf: twee keer "klik op Gloop" omdat Gloop op de troon zat (406 en 420 s). Pas rechts van de troon (429 s) ging het bordje "Gloop groeien" open. In de code ligt het plusje 7 spelpixels boven het klikvak van de troon (`muis.gd` op_troon, `bord.gd` regel 58) en vangt Gloop de klik af. Voor een 8: een klik op het plusje of op Gloop op zijn troon opent het groeibordje.

## Zou Thijs dit liever hebben dan het hol van nu?

Ja: de eerste 10 minuten zijn nu beter dan het hol van nu, je bouwt vanaf de eerste minuut iets op en kiest echt; alleen na verdieping 3 verlies je de draad tot het doel en de troon in beeld blijven.

Blinde test met een speelscherm naast Rusty's Retirement: deze run niet gestart; de proef is nog niet de versie voor de winkel.
