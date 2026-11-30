# Geen donker rooster meer: een plek waar niemand komt wijkt terug in de wand (Sanne, #497, Iris #623 en #655), alleen op tak `hol2-proef`

Iris keurde 89f987bc en d35eb8b2 met mooi 8 op ware maat. Wat daarna het meest bleef hangen: "twee donkere roosters in bijna elke kamer", op dezelfde hoogte en steeds gelijk, de enige vlek die nog als behang herhaalde (GEZIEN door haar in 10 van 14 en 7 van 13 kamers).

Wat het was: geen sier, maar mijn eigen teken van 29 nov. Een lege bouwplek waar nooit een held langskomt, kreeg een donker vlak over het stippelvak (Iris #533, zodat je niet op de gok bouwt). Op 1x leest dat als een ijzeren rooster in de wand, niet als "hier komt niemand".

Wat er veranderde voor de speler (`hol2/kaart.gd`, `hol2/lus_figuur.gd`, `hol2/hol2.gd`, spelregels gelijk):
- Een plek zonder helden is nu alleen een vage stippellijn (30 procent), zonder vlak. Hij wijkt terug in de wand; je kunt er nog steeds bouwen (de muis geeft het gouden plusje zoals altijd).
- Plekken met voetstapjes houden het lichte vak met stippen en springen er nu juist meer uit: wat je ziet, is waar het loont.
- De kaart tekent dit in het gebakken beeld (één keer, en opnieuw als de schat zakt), niet elk beeld; dat scheelt zelfs een vlak per plek per beeld in de laag die beweegt (raakt de meting van Olaf #663 niet negatief).

Beelden (GEZIEN, Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 --quit-after 92 -- film=F zaad=Z schaal=1 hoogte=H duur=90`, beeld 90):
- `strook-216-1x-voor.png` (85f7fd32) en `strook-216-1x-na.png` (film=3, zaad=11): hele strook op ware maat; de drie donkere vakken links zijn weg.
- `linkerderde-216-voor-boven-na-onder-3x.png`: boven voor, onder na.
- `strook-120-1x-na.png` (film=2, zaad=7, zoals Iris op ware maat).

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met een regel erbij in `systemen/toetsen/hol2_voet.gd` (kaart.dood wijst precies de 13 plekken zonder helden aan); de 11 andere toetsen 0 FOUT; film=3 op 216 en film=2 op 120: 0 SCRIPT ERROR.
