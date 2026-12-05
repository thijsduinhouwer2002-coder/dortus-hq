# Nakeuring leverkit README (#950, na #942 en #943), 5 dec 2026, Lotte
Wat ik keurde: commit 3769b67, `proeven/932-kit/voorbeeld_README.txt` (run D, 30 cm), `in_elkaar` en `klantreden` in `levering/maak_kit.py`, de leverregel in `KAART.md`. `klantreden` zelf gedraaid op de opgeslagen uitslag.json van D, E, F en Shino (GEZIEN). Vormen nagelopen in `architectuur.md` (klikopening 0,85, neusjes met kuiltje, wangen met zaagsnede).
Akkoord: **ja, 8.** Alleen de moet-punten van Daan #942 nagekeken.

## Moet-punten
| # | Moet (Daan #942) | Uitslag |
|---|---|---|
| 1 | "Putting it together" | gedaan. Kogel: opening 0,85 keer de kogel, recht en stevig drukken, smalle rand houdt hem; klopt met architectuur.md. Scharnier: tong met neusjes recht in de sleuf, wangen veren door de zaagsnede; klopt met `scharnier_neus.py`. Volgorde en "Too tight? Don't force it" staan erin. Alleen soorten die in de kit zitten (F krijgt geen kogeldeel). Nergens dat het klikt of dat wij printten (regel 5): goed dat Bram "tot hij klikt" uit de keuring niet overnam. |
| 2 | Redenen in klantentaal | gedaan. E: "Right shoulder: the upper arm is too thin at 30 cm for a ball joint, so the upper arm is part of the body." F nek: "there is too little room inside the neck at 30 cm for a ball joint, so the head is part of the body." Geen Blender-raad meer, zinnen lopen. |
| 3 | "we'll make the kit again" | gedaan, op beide plekken. |
| 4 | Leverregel in KAART | gedaan, letterlijk de drie gevallen van Daan bij "kijk vóór elke levering naar exploded.jpg". |

## Vergeleken met de lat
Dummy 13 (https://www.printables.com/model/872458, DERDEN) legt uit hoe je in elkaar zet; dat doet onze README nu ook, per gewricht en met namen. Dummy 13 heeft wel plaatjes per stap; wij verwijzen naar exploded.jpg zonder namen erin. Daarom 8 en geen 9.

## Kan (blokkeert niet)
1. Shino rechterheup: README zou zeggen "the thigh is part of the body", maar in het echt zijn beide dijen één deel. Volgens de leverregel wordt Shino nooit geleverd, dus geen klant ziet dit; wel goed als het script dit geval later zelf herkent (Kan uit #942).
2. Namen in exploded.jpg (Kan C2 #942), dan hoeft de koper niet bestand en kleurvlak te koppelen.
3. Bij een overgeslagen schouder of nek "Reply and we'll make it again at 40 cm" aanbieden, maar alleen als een run op 40 cm laat zien dat het helpt.
