# Elk eigen stuk groot genoeg voor ware maat (Sanne, #497, Daan #602 moet 1 tot 3), alleen op tak `hol2-proef`

Daan keurde d7eaa5f6 op het uiterlijk met een 6: op 1x waren de eigen stukken 3 tot 8 spelpx (een rood streepje, een gele stip) en had elke kamer dezelfde vlag en dezelfde plank op dezelfde plek.

Wat er veranderde voor de speler (`hol2/sier.gd`):
- **Elk eigen stuk is het grootste ding in de kamer**, 16 tot 26 spelpx breed en 14 tot 29 hoog (vlag 12, ton 9): bed met hoofdeinde, kussen met slaapmuts en een rode deken; open schatkist vol goud met munten en een hoge hoed; zwarte kookpot aan een stelletje boven een vuur met damp; boekenkast tot halverwege de wand met een kaars en een boek op de vloer; ridderharnas met helm en rode pluim; groot web met een dikke spin aan een draad; geraamte van een gevallen held met zijn hoed nog op en zijn zwaard; hoge kapstok met vier hoeden.
- **Drie indelingen** in plaats van overal vlag plus plank: (1) één vlag en een kist aan de andere kant, (2) een plank met flesjes en een ton, (3) twee vlaggen hoog naast de bouwplekken, als een hal. Buren hebben nooit dezelfde indeling.
- **Drie wandtinten** (gewoon, koel blauwgrijs, warm rood), zacht, zodat buren ook van ver verschillen.
- **Vleermuizen** bijna zwart met twee gele oogjes (waren donkerpaars op bruin).
- Eigen vast zaad in de sier: kaart, kopers en balans blijven gelijk.

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 -- film=3 zaad=11 schaal=1 hoogte=216 duur=30`, laatste beeld.
- `strook-216-1x-na.png` en `strook-216-1x-voor.png`: de hele strook op ware maat, 1920 x 216, na en voor.
- `links-1x-*.png`, `rechts-1x-*.png`: dezelfde strook in twee helften, ook 1x.
- `drie-kamers-2x.png`: kookpot met twee vlaggen, bed met twee vlaggen, geraamte met twee vlaggen.
Op 1x kan ik per kamer zonder inzoomen zeggen welk stuk er staat (GEZIEN, eigen ogen; Daan keurt het opnieuw). Op zaad 11 heeft 16 van de 18 open kamers zijn stuk (was 15), in de andere 2 staat een ladder of bouwplek (toets).

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT, met een nieuwe regel in `systemen/toetsen/hol2_sier.gd` (elk eigen stuk minstens 14 spelpx hoog en binnen zijn breedte); niets dekkends op een bouwplek of ladder. film=3 op 216 en film=2 op 120: 0 SCRIPT ERROR. Alleen `hol2/` en de hol2-toets veranderden, main niet. De vleermuis op 1x heb ik niet apart in beeld gezocht (vermoeden dat hij nu leest).
