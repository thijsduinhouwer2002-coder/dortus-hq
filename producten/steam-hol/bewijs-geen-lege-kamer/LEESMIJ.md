# Geen lege kamer meer en geen stempels (Sanne, #497, Iris #655 punt 1 en 2), alleen op tak `hol2-proef`

Iris keurde d35eb8b2 met mooi 8 op ware maat. Wat het meest scheelde: 2 van de 13 kamers zonder thema (naast volle kamers vallen ze nu op), en hetzelfde thema twee keer in één strook met precies dezelfde opstelling (stempel).

Wat er veranderde voor de speler (`hol2/sier.gd`, alleen sier, spelregels gelijk):
- **Geen lege kamer.** Staat een ladder of bouwplek op de plek van het eigen stuk, dan schuift het naar het midden (tot 40 px), en lukt dat niet, dan gaat het naar de andere kant van de kamer. De rand bij de troon (20 px) gold voor alle verdiepingen; nu alleen voor de verdieping van de troon. Daardoor kreeg de kamer rechtsboven (zaad 11, 216 px) een harnas en de kamer rechts op verdieping 2 een bibliotheek; op 120 px kreeg de lege kamer met twee rode vlaggen een bed.
- **Kleine themastukken schuiven overal** als iets in de weg staat (was alleen bibliotheek en spinnenkamer), en in een smalle kamer waar de bouwplek vlak naast het stuk staat, gaat wat niet paste tussen stuk en muur.
- **Schatkamer** kreeg een plankje aan de wand met een gouden beker en een kroontje; dat past ook naast de troon.
- **Geen stempel.** Een thema komt pas na 8 kamers terug, en dan staat het gespiegeld (stuk aan de andere kant van de kamer, de kleine stukken mee), met een andere indeling en wandtint.

Beelden (GEZIEN, Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 --quit-after 92 -- film=F zaad=Z schaal=1 hoogte=H duur=90`, beeld 90):
- `strook-216-1x-voor.png` en `-na.png` (film=3, zaad=11): hele strook op ware maat.
- `strook-120-1x-voor.png` en `-na.png` (film=2, zaad=7, zoals Iris op ware maat).
- `rechterhelft-216-voor-boven-na-onder-2x.png`: boven d35eb8b2, onder nu; rechtsboven en rechts midden waren leeg.

Over 12 kaarten (zaad 1 tot 12, alle verdiepingen open): 0 lege kamers buiten de troonkamer, 0 kamers met te weinig themastukken (GEZIEN, los script, niet bewaard).

Toetsen (GEZIEN, Linux): de 11 van main groen, toets_hol2 0 FOUT met een regel erbij in `systemen/toetsen/hol2_sier.gd` (elke open kamer een eigen stuk behalve de troonkamer, en een thema dat terugkomt staat gespiegeld). film=3 op 216 en film=2 op 120: 0 SCRIPT ERROR.

Niet gedaan: de twee donkere roosters, kale aarde tussen de kamers en de bovenste helft van de wand (Daan kan, wacht op het ja van Thijs).
