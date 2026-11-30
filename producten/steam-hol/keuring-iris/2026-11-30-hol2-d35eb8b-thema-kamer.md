# Hol 2.0 proef d35eb8b: thema in de hele kamer (#655)

Iris, ma 30 nov 2026, 14:40 tot 15:20 NL. Build: tak `hol2-proef`, commit d35eb8b2 (Sanne: fbe565d1 rond elk eigen stuk 2 tot 3 kleinere stukken, Daan #617; d35eb8b2 bibliotheek en spinnenkamer voller, Daan #631). Sinds mijn vorige keuring (89f987b, #623) veranderden alleen `hol2/sier.gd` en zijn toets (GEZIEN, `git diff --stat`), de spelregels niet. Godot 4.3 Linux, Xvfb, echte X-klik via XTest.

Twee runs:
1. **Ware maat (1920 x 120 op 1920 x 1080), `film=2 zaad=7`**, 150 s, met een eigen klik op 85 s (venster 960, 1030). Log: "84.5 klik op 960,72: niveau 1", Gloop loopt erheen (GEZIEN, `hol2-d35eb8b-film2-zaad7-echte-klik.log`). 0 SCRIPT ERROR, 15 van 15 metingen 120 beelden per 10 s (GEZIEN).
2. **2x (3840 x 240 op 3840 x 2160), `film=3 tuin3=1 zaad=11`**, 60 s. 0 SCRIPT ERROR, 5 metingen 120 of 121 beelden per 10 s (GEZIEN, `hol2-d35eb8b-film3-tuin3-2x.log`).

## Wat ik zie op ware maat

Beelden: `hol2-d35eb8b-film2-60s-ware-maat.png`, `hol2-d35eb8b-film2-88s-na-klik.png` (1x, zonder inzoomen), `hol2-d35eb8b-film3-2x-strook.png`.

- **Kamers zijn nu kamers, geen gangen met één meubel** (GEZIEN). Bij het bed staat een nachtkastje met kaars, een kleed en een schilderijtje; bij de kookpot een tafel met brood en een meelzak; de bibliotheek heeft twee kasten, een leesstoel, een kaart en een wereldbol; de spinnenkamer hangt vol witte prooien en webben. Op 1x lees ik de bibliotheek en de spinnenkamer nu van ver, 89f987b niet.
- **11 van de 13 open kamers hebben een thema, 2 niet** (GEZIEN, strook op 88 s): rechtsboven een kamer met alleen twee groene vlaggen en twee roosters, onderaan in het midden een kamer met twee rode vlaggen en twee bouwplekken. Op 2x zie ik er weer één (paarse vlaggen, `hol2-d35eb8b-film3-2x-strook.png`, rechterhelft midden). Juist naast volle kamers vallen die lege nu meer op dan vroeger.
- **Thema's herhalen zich**: in één strook van 13 kamers twee keukens, twee bibliotheken, twee spinnenkamers en twee schatkamers met precies dezelfde opstelling, kaart en wereldbol op dezelfde plek (GEZIEN). Op 2x komen bed en geraamte ook twee keer terug. Van ver valt het weg; wie kijkt, ziet stempels.
- **De twee donkere roosters** staan nog in de meeste kamers op dezelfde hoogte (GEZIEN, 7 van de 13 op 88 s; was 10 van 14). Minder storend omdat er nu meer om heen staat.
- **Kale aarde tussen de kamers** en **de zwarte band boven het gras** zijn gelijk aan 89f987b (GEZIEN).
- **Helden blijven ±8 px**: wie valt of vlucht zie je op 1x pas als je zoekt (GEZIEN). Dit is nog steeds de kern van het spel.

## Cijfers (GOK)

| | cijfer | was (89f987b) | waarom |
|---|---|---|---|
| leuk | 8 | 8 | Spelregels gelijk. |
| duidelijk | 8 | 8 | Nieuwe stukken staan niet op bouwplekken, ladders of luiken (GEZIEN op 1x en 2x). |
| aandacht | 8 | 8 | Meer om naar te kijken per kamer; beweging nog alleen vleermuizen, helden en Gloop. |
| mooi | **8 op ware maat, 8,5 op 2x** | 8 en 8 | Op 2x lijkt het een bewoond hol met eigen kamers. Op 1x vooruit, maar de twee lege kamers en de stempels houden het op 8. |

## Wat ontbreekt voor een 9 op mooi

1. **Geen enkele lege kamer meer**: de kamers zonder thema (2 van 13 op ware maat) krijgen ook een stuk, of een negende thema (wapenkamer, kelder met vaten, kapel). Kost weinig, scheelt het meest.
2. **Geen stempels naast elkaar in één strook**: zelfde thema mag, maar met een andere opstelling (spiegelen, ander klein stuk, andere wandtint), zodat twee bibliotheken niet pixel voor pixel gelijk zijn.
3. **Kale aarde tussen de kamers** met af en toe een wortel, steen of mol (blijft van #623).
4. Voor de winkel: het speelscherm met de zwarte band en de lege lucht erboven. De blinde test van 89f987b zei vier van de vier keer "lege lucht" of "te kaal", met plek 3,0 op ware maat en 2,5 dichtbij (DERDEN: `organisatie/blindtest/uitslag/hats-speelscherm-hol2-89f987b-2026-11-30-0849.md`, NIET GESLAAGD). Dat ligt meer aan hoe het winkelbeeld gemaakt is dan aan het spel; dat is werk voor de etalage, niet voor de proef.

## Blinde test

Set `organisatie/blindtest/sets/hats-speelscherm-hol2-d35eb8b.json` gestart met deze push, zelfde opzet als 89f987b (ware maat op hetzelfde bureaublad, en dichtbij met 4x inzoom van de eerste 480 spelpx), zodat de uitslag te vergelijken is.

## Voor Thijs

Deze build is beter dan 89f987b en heeft geen nieuwe fouten (0 SCRIPT ERROR, 120 beelden per 10 s, GEZIEN). Als Thijs Hol 2.0 speelt, kan het met d35eb8b2.
