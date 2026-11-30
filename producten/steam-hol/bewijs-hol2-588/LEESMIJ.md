# Bewijs #588: klik op de vloerlijn onder een val, en geen val meer op de onderrand (Iris #565 nieuw a en b)

Olaf, ma 30 nov 2026, tak `hol2-proef` vanaf 7ca2b22d (warm licht en `hol2/sier.gd` van Sanne niet aangeraakt). Gespeeld met Godot 4.3 (Linux, Xvfb, `--write-movie`, 4 beelden per s), zaad 7. Geen nieuwe kunst of kleuren.

## Wat er veranderde voor de speler

1. **Een klik op de vloerlijn direct onder een val opent het bordje van die val** (Iris: klik op het luik zelf op 328,9 s en 344,9 s ging het hol in, Gloop liep erheen; 3 px hoger werkte het wel). Het luik ligt in de vloerbalk (voet tot voet + 4), maar het klikvak hield op bij voet + 1. Nu loopt het klikvak van een plek of val door tot onder de balk, en 1 spelpx opzij en erboven zoals eerst. Ook de muis op die lijn houdt een open bordje open. Een klik op de vloer naast de val gaat nog steeds het hol in. (`lus_teken.gd` `klik_rect`)
2. **Een val op de onderste open verdieping staat nooit meer tegen of onder de onderrand.** Op hoogte 120 lag de vloer van verdieping 2 op y 118 tot 122 bij een strook van 120: van het luik zag je 2 spelpx. Hetzelfde op 168 (verdieping 3, na 38 hoeden), op 216 (verdieping 4) en bij de troon na verdieping 3 (rustplek 48 gaf vloer 166 tot 170 bij een onderrand 168). Nu schuift de strook net zo ver omlaag (2 spelpx) dat die vloer met de luiken heel in beeld is: bij de start, in rust, na het wiel, een pijltje of de tuinwijzer. Wat er bovenaan wegvalt is 2 spelpx lucht, waar klikken toch door het venster heen gaan. (`kaart.gd` `heel_scroll`, `schuif.gd`)

## Beelden

| Bestand | Wat je ziet |
|---|---|
| `val-v2-voor-na-4x.png` | links 7ca2b22d, rechts nu; film=2 op 100 s, hoogte 120, het luik op verdieping 2 bij x 1686, 4 keer vergroot. Links half afgesneden, rechts heel met de vloer eronder (GEZIEN) |
| `val-v2-x1686-na-1x.png`, `-2x.png` | hetzelfde beeld, hele strook op ware maat en de rechterhelft (960 spelpx) op 2x zoals op een scherm met schaal 2 |
| `troon-rust50-1x.png`, `-2x.png` | film=3 op 10 s, hoogte 120, verdieping 3 open: rustplek nu 50 (was 48), de troonvloer en de luiken ernaast heel in beeld |
| `hoogte168-3open-1x.png` | film=3 op 10 s, hoogte 168, verdieping 3 open: rustplek 2, vloer van verdieping 3 (166 tot 170) heel in beeld |

Zelf maken: `godot --path producten/steam-hol/godot --write-movie f.png --fixed-fps 4 res://hol2/hol2.tscn -- hoogte=120 film=2 zaad=7 duur=125 schaal=1` (of `film=3 duur=20`, met `hoogte=168` of `216`).

## Toetsen

Nieuw `systemen/toetsen/hol2_vloer.gd` (vanuit toets_hol2), 19 regels:
- klik op de vloerlijn onder een val op verdieping 1 (y 70,5 tot 73,5) opent zijn bordje; muis op die lijn houdt het open; klik 4 spelpx naast de val gaat het hol in;
- hoogte 120, 168 en 216, met 2, 3 en (waar het kan) 4 verdiepingen open, in rust en bij de tuin: elke val die je ziet staat helemaal boven de onderrand.

**Eerst rood** (GEZIEN, op 7ca2b22d met alleen de toetsen erbij): 12 FOUT, onder meer "klik op de vloerlijn 486,71.5 onder de val (voet 70) opent het bordje niet" en "hoogte 120, 2 open, rust (schuif 0): ... val op verdieping 2 (vloer 118 tot 122) staat op de onderrand 120". **Daarna** 0 FOUT. De twee oude regels over rustplek 48 zeggen nu 50.

Alle 12 (de 11 van main en toets_hol2): groen, 0 SCRIPT ERROR (GEZIEN, lokaal Godot 4.3 Linux). film=2 (125 s) en film=3 op hoogte 120, 168 en 216 (20 s): 0 SCRIPT ERROR (GEZIEN). De Windows-toetsen en de .exe draaien in `steam-hol2-proef.yml` op deze push.

## Splitsen

`lus_teken.gd` was 465 regels: voetstapjes, paddenstoel en luik-icoon staan nu in `hol2/lus_figuur.gd` (359 + 116). Het schuiven van de strook staat in `hol2/schuif.gd`; `hol2.gd` is 411 regels.
