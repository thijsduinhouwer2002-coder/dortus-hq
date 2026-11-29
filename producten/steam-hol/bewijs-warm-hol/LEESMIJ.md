# Warm licht en leven in het hol (Sanne, #497, Iris #565 mooi 7), alleen op tak `hol2-proef`

Iris gaf de proef leuk 8, duidelijk 8, aandacht 8, mooi 7 (GOK). Haar reden: de blinde test van het speelscherm 61a7870 zette ons bij Gemini op plek 4 van 4, vier keer ("too dark, empty", "barren underground tunnel", "brighten up the pixel art and add colorful activity"). Uitslag `organisatie/blindtest/uitslag/hats-speelscherm-hol2-61a7870-2026-11-29-2051.md` op main.

Wat er veranderde voor de speler:
- **Kamers van warme zandsteen** in plaats van grijs (`hol2/maak_kunst.py`, wand 66,60,66 naar 138,108,86, elke steen een lichte bovenrand). Aarde iets lichter, de donkere band over de verdiepingen van 0,55 naar 0,4.
- **Elke fakkel geeft een warme lichtvlek** op de wand (drie getrapte lagen, binnen de kamer).
- **Leven in de kamers** (`hol2/sier.gd`, nieuw): mos aan de bovenrand, spinrag in de hoeken, een vlag met een hoedje erop (rood, blauw, groen of paars), in brede kamers een plank met gekleurde flesjes, een ton en een kist bij de randen. In de aarde tussen de kamers wortels en lichtgevende paddenstoeltjes.
- **Ladders donkerder met lichte sporten**, zodat je ze op de lichte wand blijft zien. Lege bouwplekken: donker vak met lichte stippen (was licht vak, viel weg op de lichte wand).
- **Dichte verdieping**: geen zwevende fakkels meer (bord.gd tekende ze ook in de dichte aarde), iets minder zwart, met losse stenen.
- Vrij gehouden: de bouwplekken en de ladders (toets). Eigen rng met vast zaad, dus kaart, kopers en balans blijven precies gelijk.
- Losse fout opgelost: film=3 op hoogte 120 en 216 gaf een SCRIPT ERROR in `menu_rect` (ook op e4f97bdd, GEZIEN); nu 0.

Beelden (GEZIEN): Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1 -- film=3 zaad=11 schaal=1`, beeld 799.
- `voor-na-2x.png`: boven e4f97bdd, onder deze versie, zelfde zaad en seconde, rechterhelft op 2x.
- `scherm-warm-ware-maat.png` (hoogte 120, 1x) en `scherm-warm-groot.png` (hoogte 216, rechterhelft 2x) op hetzelfde donkere bureaublad als de test van 61a7870, om eerlijk te vergelijken.
- `scherm-warm-groot-licht-bureaublad.png`: hetzelfde spel op een licht bureaublad (het spel is boven de strook doorzichtig; je ziet daar je eigen achtergrond).
- `strook-ware-maat-120.png`: de strook los.

Toetsen (GEZIEN, Linux): toets_hol2 0 FOUT met 4 regels erbij (`systemen/toetsen/hol2_sier.gd`: niets dekkends op een bouwplek of ladder, gloed en vlaggen aanwezig, elke keer gelijk), de 11 van main 0 FOUT, film=2 en film=3 (120, 168, 216) 0 SCRIPT ERROR.
