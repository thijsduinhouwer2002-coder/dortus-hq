# Dummy 13 Grip Joints (gratis gewrichtenset voor Printables en Thingiverse)

Stand do 3 dec 2026 ±07:00 NL. Gemaakt door een agent in opdracht van de hoofdchat. Nog niet gekeurd, niets geplaatst. Doel: bereik, met een verwijzing naar de gratis Click Joints voor Blender.

## Wat het is
Vervangende frame-delen voor **Dummy 13 v1.0** van soozafone, met meer grip dan het origineel, in drie standen:
- knie- en elleboogklem (`frame, knee and elbow`, 4 per figuur)
- heup- en schouderkom (`frame, hip and shoulder`, 4 per figuur)
- enkelkom (`frame, ankle`, 2 per figuur)
- een testplaat met van elk deel elke stand (9 delen)

Alleen de binnenkant van het gewricht is veranderd. Buitenvorm, pantser, bewegingsbereik: als het origineel. Op elk deel staan stipjes (1, 2 of 3) die de stand laten zien.

## Licentie (GEZIEN, 3 dec 2026, Printables-API)
- Origineel: https://www.printables.com/model/981111-dummy-13-version-10 (v1.0, 335.180 downloads, 32.462 likes) en de beta https://www.printables.com/model/593185 (226.224 downloads). Beide: license "CC-BY" (Creative Commons Attribution 4.0), `disallowRemixing: false`, licentietekst "Remix Culture allowed, Commercial Use". De maker schrijft zelf: "you are free to share and adapt this work, including for commercial purposes, provided that you give proper attribution" met als voorbeeld "Dummy 13 Version 1.0 © 2024 by Gabriel Rosiak is licensed under CC BY 4.0".
- Wij gebruiken alleen de Printables-bestanden (de MakerWorld-kopie is CC BY-NC, onderzoek/overal).
- Naamsvermelding staat in de plakkaarten, op elk beeld en hieronder. Onze remix is ook CC BY 4.0.

## Waarom grip en geen scharnier met eindstop
- **Gemeten in de originele STL's (GEZIEN):** alle gewrichten van het frame klemmen met **0,10 mm overlap**: de klem van knie en elleboog op de V-groef van de pen (pen r 2,5 met een V van 45 graden tot r 1,5; klem 0,10 mm kleiner), en de kommen (r 2,90) op de kogels (r 3,00) van heupen, sleutelbeen en scheen. Het deel veert een beetje open en houdt zo vast. Speling (een opening) zou het gewricht slap maken; daarom gebruiken we de drie getallen uit de opdracht als **overlap**: 0,15 / 0,20 / 0,25 mm.
- De bekende klacht is losse gewrichten ("Stronger Joints" 32.335 downloads op MakerWorld, "Fixing Loose Joints" met hars, "Joints+" met inzetstukken; GEZIEN in onderzoek/overal/4). soozafone zelf: PLA "will creep under stress, so the joints will become loose over time".
- Een scharnier met eindstop past niet op de bestaande ronde pennen van de ledematen; daarvoor moeten dij, scheen, boven- en onderarm opnieuw. Dat is groter werk en lost de klacht niet op. De eindstop en kogels zitten wel in Click Joints, waar de tekst naar verwijst.

## Hoe gemaakt
Geen nieuwe vormen getekend: de originele STL's zijn genomen en alleen de punten van het binnenvlak zijn verschoven (`maak/build.py`).
- Knieklem: instapcilinder r 2,40 naar 2,40 min d, de 45-gradenflank schuift d naar binnen, de punt (r 1,541) blijft even groot en wordt d breder in de hoogte, zodat hij de bodem van de V niet raakt. d = 0,05 / 0,10 / 0,15.
- Kommen: alle punten op de bol r 2,90 (middelpunt 0, 0, 2,5) gaan d naar het middelpunt.
- Stipjes: 0,6 mm breed, 0,3 mm diep, bovenop (manifold3d).
- Testplaat: `maak/plate.py`. Beelden: `maak/scene_d13.py` (Blender 5.3 uit pip, Cycles, zelfde licht, vloer en kleuren als `producten/makerworld-gewrichten/omslag/`), tekst met `compose_cover.py` en `compose_plate.py`, schema met `diagram.py`. Originelen ophalen: `maak/haal.sh`.

## Gecontroleerd (GEZIEN, op de werkplek, `maak/verify.py` en `maak/opening.py`)
| Deel | Waterdicht | Losse delen | Overlap gerekend | Overhang < 45 graden |
|---|---|---|---|---|
| origineel knie / heup / enkel | ja | 1 | 0,101 / 0,101 / 0,101 mm | 0,06 / 8,16 / 0 mm2 |
| grip 0,15 (alle drie) | ja | 1 | 0,151 mm | gelijk aan origineel |
| grip 0,20 (alle drie) | ja | 1 | 0,201 mm | gelijk aan origineel |
| grip 0,25 (alle drie) | ja | 1 | 0,251 mm | gelijk aan origineel |
- Overlap gerekend met manifold3d: kleinste radiale inzet van een exacte pen of kogel waarbij de doorsnede met het deel leeg is (de 0,001 extra komt van de facetten).
- Geen zelfdoorsnijding (volume gelijk na unie met zichzelf), manifold zonder fouten, winding klopt. Testplaat: 9 losse delen, waterdicht.
- Overhang: geen nieuwe; de 8,16 mm2 bij de heup zit in de draaischijf van het origineel (brug, soozafone zegt "Supports: None").
- Indrukken: de knieklem moet aan de buitenkant 1,20 / 1,27 / 1,35 mm openveren tegen 1,12 bij het origineel (smalste opening midden gelijk: 2,525 mm op een hals van 3,0). De kommen: 1,26 / 1,34 / 1,43 mm tegen 1,18. Dus iets meer kracht nodig; dat staat in de tekst.
- In elkaar gezet op de werkplek (dij, knieklem, scheen, enkel, heupkom): alleen overlap op de gewrichten zelf, verder nergens botsing (knie 4,67 mm3 bij 0,20, schaalt mee met de grip).

## Niet getest
- **Niets is geprint.** Of 0,15 tot 0,25 mm in PETG of ABS goed gaat (indrukken zonder scheuren, houdt het een pose), is onbekend. De tekst zegt alleen: "Print one test joint first: every printer is different."
- Niet gekeken naar de handen (kom op de pols), de nek, borst en buik; die zitten niet in de set.
- Alleen v1.0 op 100%. Niet voor de beta, niet geschaald.

## Etalage
- Omslag `beelden/omslag.png` (1920 x 1440): een been (heupkom, dij, knieklem, scheen, enkel) in elkaar, onze delen oranje, de originele wit. Variant `omslag-zonder-labels.png`. Echte renders van de STL's, geen foto.
- Galerij: `beelden/2-testplaat.png` (testplaat met de stipjes), `beelden/3-wat-verandert.png` (doorsnede, overlap 2x groter getekend, staat erbij).
- Blinde test: `organisatie/blindtest/sets/dummy13-gewrichten-omslag.json` tegen Dummy 13 Joints+ (872458, 4.775 dl), multi joints for Dummy 13 and Lucky 13 (169928, 2.308 dl) en Wider Hinged Hip Joints (782833, 1.385 dl): de drie gewrichten-remixen met de meeste downloads bij "dummy 13 joints" (GEZIEN, Printables-API 3 dec). Die drie hebben echte foto's van prints; wij een render, dus dat is de zwakke plek.

## Plaatsen
`plak-printables.md` en `plak-thingiverse.md`. Na keuring door een ander (issue voor Daan) en GESLAAGD in de blinde test.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
