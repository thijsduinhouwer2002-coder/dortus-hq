# Het thema in de hele kamer (Sanne, #497, Daan #617 moet 1), alleen op tak `hol2-proef`

Daan keurde 89f987bc met een 7: elk eigen stuk leest op ware maat, maar "een leeg gebouw met één meubel per kamer"; naast Rusty's is daar elk stukje grond gevuld.

Wat er veranderde voor de speler (`hol2/sier.gd`, `_thema` en `_klein`): rond het eigen stuk staan nu 2 tot 3 kleinere stukken in hetzelfde thema, naar het midden toe tot de bouwplekken, op de vloer en aan de wand.
- slaapkamer: nachtkastje met brandende kaars, rond kleedje, schilderijtje van een hoed
- schatkamer: twee munthoopjes (een met een robijn) en een gouden kandelaar met drie kaarsen
- keuken: tafel met kom soep en brood, wandplank met potten en een hangende pan, zak meel
- bibliotheek: leesstoel met rode zitting, stapel boeken, oude kaart aan de wand
- wapenkamer: rek met drie speren, rond blauw schild aan de wand, losse helm
- spinnenkamer: klein web in de vloerhoek met een spinnetje, ingesponnen vlieg aan een draad, tweede webje
- gevallen held: kapot schild, losse botjes, turfstreepjes in de muur
- hoedenkamer: staande spiegel, twee hoedendozen op elkaar, haakje met sjaal en hoedje
Elk stuk alleen als het vrij staat (geen ladder, geen bouwplek, binnen de kamer); in een hal met twee hoge vlaggen komt er niets aan de wand ernaast. Vaste tekening, geen rng: kaart en balans blijven gelijk.

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 -- film=3 zaad=11 schaal=1 hoogte=216 duur=30`, laatste beeld.
- `strook-216-1x-na.png` naast `strook-216-1x-voor.png`: de hele strook op ware maat.
- `links-1x-na.png`, `rechts-1x-na.png`: de twee helften op 1x.
- `zes-kamers-3x.png`: slaapkamer, schatkamer, keuken, gevallen held, hoedenkamer, wapenkamer.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met een nieuwe regel in `systemen/toetsen/hol2_sier.gd` (elke open kamer met een eigen stuk heeft minstens 2 themastukken erbij: 16 van 16); niets dekkends op bouwplek of ladder blijft 0. De 11 van main: 0 FOUT. film=3 op 216 en film=2 op 120: 0 SCRIPT ERROR.

Niet gedaan: Daan kan 1 (vleermuis op 1x). Hij is 9 tot 11 spelpx breed als hij vliegt; op het laatste beeld van de film hangt hij opgevouwen (3 px), daarom vond Daan hem niet. Iris noemde de donkere roosters: dat zijn de vallen die op de bouwplekken staan (spel, geen sier); een eigen beeld per val is werk voor Mila na het ja van Thijs, dus die laat ik nu zo.
