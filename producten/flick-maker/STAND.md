# Stand rekenkern, wo 23 dec 2026 15:30 NL (F16: elke maat, stompe kop, twee knoppen, telefoontekens)
**Alles is berekend, niets is geprint.** Bouw tegen `kern/index.js`: bestaande functies en instellingen werken hetzelfde. Bij de testkling (maat 45) zijn greep en schalen tot op de byte gelijk aan vanochtend, alleen de kop van de kern en de dop zijn anders.

| Vraag | Voor | Na |
|---|---|---|
| Kling 350 mm, 4 schalen, maat 38 tot 44 | "vlak niet te vullen" | werkt; kleiner dan 38 geeft een nette melding |
| Kling 350 mm, 3 schalen, maat 29 tot 44 | "vlak niet te vullen" | werkt; kleiner dan 29 geeft een nette melding |
| Kop van de kling (standaard / testkling) | spits, 3 x 3 mm | stomp, 11,8 x 5,0 / 11,2 x 5,4 mm |
| Tester meldt "te los" of "zakt terug" | kern aanpassen | `{"stopHelling":0.03}` of `{"stopHelling":0.015}` |
| Tester meldt "dop laat los" | kern aanpassen | `{"klikGroef":0.55}` |
| Naam met `❤️` of `’` van een telefoon | geweigerd | wordt ♥ en ' |

| Standaard (770 mm, 6 schalen) | rond | zeshoek | ster | kling | hart | poot |
|---|---|---|---|---|---|---|
| Breekt rekenkundig bij (N) | 27 | 26 | 27 | 26 | 28 | 221 |
| Breedte greep (mm) | 36 | 35 | 61 | 58 | 51 | 89 |
| Gewicht massief (g) | 133 | 140 | 198 | 169 | 181 | 655 |
| Top van de kern (mm) | 9 x 9 | 8 x 9 | 9 x 9 | 12 x 5 | 26 x 13 | 64 x 50 |

- `node test.js`: 177 modellen, 0 fout, 10 van 10 vormen (gedraaid in acht stukken, hooguit 0,6 GB).
- `node toets-maten.js`: 2171 modellen op hele maten, 11 vormen, 0 fout. Duurt samen ruim 20 minuten.
- **17:15:** nieuwe instelling `gelijkDicht` (standaard uit, zie `LEESMIJ.md`); bestanden zonder die instelling zijn op de byte gelijk. `test.js` nu 252 modellen, 0 fout.
- Geen toets verruimd. Nieuw erbij: elke hele maat, spitse kop, de twee knoppen, telefoontekens. `test.js` draait nu met twee werkers en kan in stukken (`node test.js 2/8`).
- De testers kunnen `testpakket/maak.js` gewoon blijven gebruiken, ook met de twee nieuwe knoppen. De tabel in `testpakket/ANTWOORDEN.md` noemt nog de oude weg.
- **Scherp blijft:** de staande hoeken van bliksem (26 graden), maan (50), boom (55) en ster (56), langs elke schaal. Voor kinderen eerst kling, rond, zeshoek of hart.
- Vaste stop, klikdop en aansluitmaat (onderste 34 mm glad) zijn gelijk gebleven, zie `LEESMIJ.md`.
- Nog open uit `proef/uitslag.md`: `&` `,` `?` `/` Đ en Æ, naadgroefje, en poot, boom en bliksem zijn zwaar.
- Ontbreekt nog: de kromme en draaiende vormen uit `vormen/` en de naam als apart vlak met eigen kleur.
- 3MF is nog in geen enkel printprogramma geopend: bied alleen STL aan.
