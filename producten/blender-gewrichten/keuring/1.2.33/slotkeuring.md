# Slotkeuring Click Joints Pro 1.2.33, 28 dec 2026, aparte keurder
Gekeurd: 81ca769e..59673fc5, zip z36, naast z32 (live). Blender 5.3.0. rig.py in z36 is gelijk aan die in de commit.
**Akkoord: ja, cijfer 8.** In echte snedes geen enkel verschil met 32 in de 34 figuren die ik draaide. Eén kleine fout in de lus (F1), alleen aangetoond met nagebootste uitslagen, niet op een echte figuur.

## Zelf gemeten (32 naast 36, eigen testfiguren, alleen schouders, nek en ellebogen)
| # | Wat | Uitslag |
|---|---|---|
| 1 | N2: gd.py 0:37.8:6:12:1, 0:37.5:6:12:1, 0:34:6:4:1, 0:24:6:4:1 | Alle 4 gelijk: aantal, bereik, plek, reden, volume en reeks kleinere kogels. 37,8 mm: 6,5 tot 4,0 mm in beide. 24 mm: rechts weer dezelfde reden |
| 2 | Armen omlaag: 45, 60, 75, 90 graden met 38 en 48 mm bovenarm, plus 70:60, 85:60, 45:60 taps en 60:44 dik | Alle 12 gelijk. In 8 vallen beide schouders weg, in 32 ook. Alle runs binnen de limiet van 300 s |
| 3 | T-pose, bovenarm 40 tot 70 mm, 12 runs | Alle 12 gelijk, 5 gewrichten, bereik 20 tot 30, nergens minder |
| 4 | Figuren waar de extra plekken echt bestaan (arm 20 en 65 graden, taps 9/5, 36 tot 60 mm) | Alle 6 gelijk. Bij 20:39, 20:41 en 65:44 zijn ze geprobeerd en mislukt; daarna zelfde reeks en zelfde einduitslag als 32. Bij 20:39 en 20:41 lukt de kleinere kogel net als in 32 |
| 5 | Lus met nagebootste uitslagen, extra plekken mislukken altijd | 522 runs, 77 met een andere reeks, waarvan 27 met een andere einduitslag. Zie F1 |
In runs 1 tot 3 vielen de extra plekken af als dubbel of 0 mm; alleen rij 4 en 5 toetsen ze echt.

## Fout
### F1 (laag tot midden, feit in nabootsing, op een echte figuur NIET aangetoond): d_gewoon blijft staan na de eerste ronde
d_gewoon wordt een keer per gewricht leeggemaakt, niet per ronde (poging_kk). Bereikt ronde 1 de extra plekken en stopt ronde 2 (kk_uit) eerder, dan telt de maat uit ronde 1. In 32 telde de laatste maat uit ronde 2. Dat gebeurt als ronde 2:
- op een gewone plek stopt met een reden die de lus beeindigt ("too thin"), of
- op een gewone plek lukt, maar kogel_heel hem afkeurt.
Gevolg: de reeks kleinere kogels begint bij een andere maat. In de nabootsing kreeg een schouder daardoor soms wel en soms juist geen kogel. Melding, vangnet en geblokkeerd worden wel goed hersteld.
Herhalen: `/tmp/keur36/f.sh /tmp/vr/z32.zip fz1-32 1 1200`, hetzelfde met z36 (fz1-36), dan `python3 -I fc.py` in /tmp/keur36 (verwacht ook fzs3- en -fx-logs). Voorbeeld: seed 16.
Reparatie: d_gewoon = None naast `sla_tot, voor_sprong, voor_extra = 0, None, None`, en d_gewoon zetten op het moment dat i == extra_vanaf. In mijn eigen kopie (fix.zip): 0 verschillen met 32 in 527 runs.
Geen blokkade. Komt er toch nog een zip, neem het dan mee en draai rij 4 opnieuw.

## Lus nagelezen
- sla_tot en voor_sprong: goed. precies_vanaf ligt altijd voor extra_vanaf, voor_sprong wint aan het eind, net als in 32. Ook nagebootst met scheve botten (s3).
- Lege lijst: goed. extra_vanaf is dan de lengte van de lijst en wordt nooit bereikt; ook nagebootst.
- Kleinere maten: de lus stopt bij extra_vanaf; geen enkele extra plek met een kleinere maat.
- Andere gewrichten en een schouder als scharnier: extra_vanaf is None, dus geen verandering. Gelezen, niet apart gemeten.
- Bewuste keuze, geen fout: de extra plekken komen voor de tweede ronde en voor de kleinere kogel. Lukt er daar een, dan kan de kogel op een andere plek of met een ander bereik komen dan in 32. Niet gezien in mijn figuren.

## N1: opgelost
Alleen botten met een _LowerArm-kind tellen nu mee. Uit logs van de bouwer, niet zelf gedraaid: LANG groen op z36 (9 gewrichten, beide schouders 20 graden, 0 FOUT), rood op z34 (beide schouders weg, 1 FOUT). De losse logs draaien alleen de ronde LANG; het CI-log van 5.2.3 op commit 59673fc5 toont alle vijf de rondes met "KLAAR 0 FOUT".

## Niet gecontroleerd
- Echte avatars zelf; AvatarSample_F staat niet op de machine. AvatarSample_D alleen uit logs van de bouwer (z36: 9 gewrichten via de VRM Add-on).
- 4.2.23 en 5.2.3 zelf, Rigify, Mixamo, Meshy, heupen en knieen, beeld en een echte print.
- De nabootsing liep tot de tijdslimiet van 200 s per run, dus 256 tot 271 van de 1200 seeds per vergelijking.
