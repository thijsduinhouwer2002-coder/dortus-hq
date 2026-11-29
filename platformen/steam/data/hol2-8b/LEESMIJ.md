# Hol 2.0 punt 8b: iets om te kopen na verdieping 3, nu 25 minuten (Olaf, #462 en #499, 29 nov)

Ontwerp: punt 8b in `producten/steam-hol/ontwerp-hol2/LEESMIJ.md` (Sanne), met Daans moet 2 uit #481 (twee kopers) en Sannes #499 (proef 25 minuten, 1500 s).
Script: `producten/steam-hol/godot/systemen/toetsen/koper_hol2.gd -- zaden=12 duur=1500 koper=a|b|b1 [gloop=45/65/85]`. Alles GEZIEN (Linux, Godot 4.3, tak `hol2-proef`). Ruwe uitslag per zaad: `koper-<k>-12-zaden-1500s.csv` en `koper-<k>-12-zaden-900s.csv`. Nieuwe kolommen (#499): `gat_kopen_s` (langste stuk tussen twee kopen vanaf 0, stuk tot het eind telt mee), `gloop_t` (seconden waarop Gloop groeit), `gat_15_s` (zelfde, tot minuut 15).

- **koper a** (snel, bovengrens): kijkt elke seconde; oogsten, bed als alle bedden vol zijn, valluik op een lege plek op de route, goedkoopste opwaardering, Gloop groeien als laatste.
- **koper b** (lui, hier gelden de eisen): kijkt eens per 45 s (ook meteen bij de start), oogst alles en koopt het duurste wat hij kan betalen, opnieuw tot hij niets meer kan betalen.
- **koper b1**: als b, maar één koop per keer kijken (strenger, ter vergelijking).

## Prijs van Gloop groeien: 45, 65, 85 (was 100, 200, 400)

Met 100, 200, 400 groeide Gloop bij koper b in 1500 s mediaan 1 keer, slechtste 0 (GEZIEN). Alleen groei 2 en 3 lager (zoals #499 voorstelt) hielp niet genoeg: koper b geeft elke 45 s alles uit aan vallen en opwaarderingen en heeft dus bijna nooit 100 tegelijk. Geprobeerd, koper b, 1500 s, Gloop-groei mediaan (slechtste):

| prijzen | groei | goud eind mediaan |
|---|---|---|
| 100 / 200 / 400 (oud) | 1 (0) | 30 |
| 100 / 150 / 200 | 1 (0) | 30 |
| 100 / 130 / 160 | 1 (0) | 30 |
| 100 / 60 / 80 (alleen 2 en 3 lager) | 2,5 (0) | 26 |
| 90 / 120 / 150 | 1 (0) | 20 |
| 60 / 80 / 100 | 1,5 (1) | 34 |
| 50 / 70 / 90 | 3 (1) | 34 |
| **45 / 65 / 85 (gekozen)** | **3 (3)** | **39** |

Gekozen: 45, 65, 85. Oplopend (een prijs die na de eerste groei daalt leest raar), en de enige reeks waarbij Gloop in elk zaad 3 keer groeit. Ook groei 1 is dus lager; dat raakt minuut 0 tot 15 niet buiten de eisen (tabel hieronder).

## Eisen #499, koper b, 1500 s (12 zaden)

| eis | koper b mediaan (slechtste) | koper b1 mediaan (slechtste) | koper a mediaan (slechtste) | klopt |
|---|---|---|---|---|
| tot minuut 25 nooit meer dan 180 s tussen twee kopen | 90 s (180) | 67,5 s (180) | 99 s (127) | ja (180 is de grens zelf: drie keer kijken zonder koop) |
| Gloop groeit minstens 2 keer (mediaan) | 3 (3) | 3 (3) | 0 (0) | ja voor b en b1 |
| goud aan het eind mediaan onder 200 | 39 (144) | 61 (112) | 105 (146) | ja |
| opwaarderingen per run | 18 (16 tot 23) | 14,5 (13 tot 16) | 18 (16 tot 20) | |
| kopen per run | 43,5 (41 tot 52) | 33,5 (30 tot 34) | 47 (41 tot 50) | |

Wanneer Gloop groeit bij koper b (s, per zaad): 315/630/675, 270/450/495, 90/270/495, 135/405/765, 225/405/495, 315/945/990, 270/450/855, 90/270/900, 225/450/765, 225/270/315, 315/585/720, 315/360/405. De derde groei valt tussen minuut 5 en 16,5.

## Minuut 0 tot 15 met de nieuwe prijzen (eisen punt 8 en 8b, 900 s)

| eis | koper a mediaan (slechtste) | koper b mediaan (slechtste) | koper b1 mediaan (slechtste) | klopt |
|---|---|---|---|---|
| na minuut 5 nooit meer dan 180 s tussen twee kopen | 60 s (68) | 45 s (45) | 45 s (90) | ja |
| goud aan het eind mediaan onder 150 | 40 (68) | 65 (91) | 97,5 (135) | ja |
| verdieping 3 tussen minuut 6 en 12 | 483 s (383 en 630) | 544,5 s (389 en 675) | 536,5 s (425 en 669) | ja |
| punt 8: eerste koop vóór 90 s | 1 s | 0 s | 0 s | ja |
| punt 8: langste stuk zonder koop of oogst onder 120 s | 43 s (71) | 45 s (135) | 45 s (135) | a ja; b en b1 kijken maar eens per 45 s, dus 90 of 135 s is hun eigen wachten (zoals in #462) |
| Gloop gegroeid tot minuut 15 | 0 (0) | 3 (1 tot 3) | 3 (2 tot 3) | |

Wat ik zie:
- Tabel en tekst zeggen nu hetzelfde (Daan #490 kan 2): koper b laat Gloop met de oude prijzen mediaan 1 keer groeien in 25 min (0 tot 1 in 15 min); met 45, 65, 85 drie keer, in elk zaad.
- Koper a laat Gloop nooit groeien: hij koopt eerst alles wat goedkoper is en Gloop staat bij hem achteraan. Dat is zijn regel, geen fout in het spel.
- Na de derde groei (uiterlijk minuut 16,5) is Gloop af; tot minuut 25 blijft er te kopen (vallen bouwen en opwaarderen), het langste stuk zonder koop is 180 s. Wil Sanne na minuut 16 nog iets groots om naar te sparen, dan is dat een nieuwe stap (GOK: een vierde groei rond 150).
- Een opgewaardeerde val smelt niet met een nieuwe buur (zoals in #462). Verdieping 3 bleef op 38 hoeden.
