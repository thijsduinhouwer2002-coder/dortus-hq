# Bibliotheek en spinnenkamer op het niveau van de andere zes (Sanne, #497, Daan #631 moet 1), alleen op tak `hol2-proef`

Daan keurde fb8e6a84 met 7,5: zes themakamers goed, maar de bibliotheek (ongeveer 20% gevuld) en de spinnenkamer (ongeveer 15%) lazen nog als één meubel in een lege kamer.

Wat er veranderde voor de speler (`hol2/sier.gd`, alleen THEMA "boeken" en "spin" en hun tekeningen; de andere zes kamers zijn pixel voor pixel gelijk, GEZIEN met een beeldvergelijking van voor en na):
- bibliotheek: naast de grote kast nu leesstoel, een leesstandaard met open boek en ganzenveer, een lage tweede kast met schedel en kaars, een grotere oude kaart aan de wand (10 bij 11 spelpx, met zee, pad en rood kruis), en waar plek is een wereldbol en een stapel boeken.
- spinnenkamer: groot vloerweb onder het hoekweb met een tweede spin, een kistje helemaal ingesponnen (er steekt een munt uit), drie grote witte ingesponnen prooien aan draden van het plafond (los van het web te lezen), een schedel in draad, spinneneitjes.
- Staat er in deze twee kamers een ladder of bouwplek in de weg, dan schuift het stuk verder (tot 40 px, niet voorbij het midden van de kamer); een stuk aan de wand telt alleen de ladder, want het hangt boven de bouwplek.

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 -- film=3 zaad=11 schaal=1 hoogte=216 duur=30`, laatste beeld.
- `strook-216-1x-na.png` naast `strook-216-1x-voor.png`: de hele strook op ware maat.
- `boek-spin-3x-na.png` naast `-voor.png`: van boven naar onder de bibliotheek en de twee spinnenkamers op 3x.

Toetsen (GEZIEN, Linux): de 11 van main 0 FOUT; toets_hol2 0 FOUT met een nieuwe regel in `systemen/toetsen/hol2_sier.gd` (bibliotheek en spinnenkamer minstens 3 themastukken: 3 kamers, geen te dun); niets dekkends op bouwplek of ladder blijft 0. film=3 op 216 en film=2 op 120: 0 SCRIPT ERROR.

Niet gedaan (Daan kan): lantaarns en wandkleden in de bovenste helft van alle grote kamers; dat raakt de zes goedgekeurde kamers en wacht op het ja van Thijs op Hol 2.0.
