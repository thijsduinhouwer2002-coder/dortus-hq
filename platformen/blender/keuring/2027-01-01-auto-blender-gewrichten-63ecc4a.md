# Keuring blender-gewrichten Pro 1.2.37 (deelnamen en scharnierlijst bij botten omhoog), 01-01-2027, automatische keurder
Wat ik keurde: commit 63ecc4a75 (e50b192..63ecc4a): `rig.py`, `afstand.py`, `scharnier.py`, `e2e/toetsen_rig_omhoog.py`, `architectuur.md`, `keuring/1.2.37/keuring.md`
Akkoord: ja (alleen als testversie; uitbrengen valt buiten dit oordeel, zie onderaan)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bot_midden` gebruikt bij een bot dat niet bij een kind eindigt het midden tussen zijn kop en de kop van het kind. Dat past bij de oorzaak die de bouwer noemt (midden van het scheenbot lag in de romp). | Feit (code) | Hoog | De nieuwe toets `lange_botten` groen in de e2e op 4.2, 5.2 en 5.3. |
| 2 | De docstring zegt "verste kind", maar de code gebruikt `naar_kind` en `_kind_afstand`. Uit de diff is niet te zien of dat het verste kind is. | Vermoeden | Midden | Die twee functies lezen, of een toets met een bot met twee kinderen van ongelijke afstand. |
| 3 | `afstand.verdeel` geeft elk scharnier aan het deel waar het echt aan zit. Bij beide of geen van beide valt het terug op `kant`. Dat lost het genoemde geval op (linkerknie op het rechterscheenbeen). | Feit (code) | Hoog | Toets `lange_botten`, de regel "draagt zijn eigen knie en niets van een ander lid". |
| 4 | `_bij_deel` telt "binnen de mesh" niet meer mee, alleen nog de afstand tot de huid (knokkel_r + 1 mm). Dat geldt ook voor `markeer_kogel`. Een scharnier dat dieper in dik materiaal ligt, hoort dan mogelijk bij geen van beide delen. De claim "ligt nooit dieper" is niet bewezen. | Vermoeden | Midden | Groene toetsen rig, rig_armen, rig_omhoog, rigify, mpfb en mens (Michelle 9 van 9) na deze wijziging. |
| 5 | De bouwer schrijft dat de uitkomst op Meebit zelf is nagekeken (romp, dijen en schenen heten goed). Het bewijs ontbreekt in de wijziging. | Vermoeden | Midden | Een run-id of log van Meebit, of een nakeuring door een ander. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets bij gekomen. Bestaande toetsen zijn niet aangepast, alleen `figuur()` kreeg de parameter `lang`. | Feit | Hoog | Tests niet aangepast om te slagen: goed. |
| 2 | `architectuur.md` is bijgewerkt op de bestaande regel over deelnamen (1.2.37, `bot_midden`, `afstand.verdeel`, toets `lange_botten`). | Feit | Hoog | Architectuur bijgewerkt: goed. |
| 3 | "7 van 10 FOUT" en "op Meebit nagekeken" staan zonder GEZIEN, DERDEN of GOK, en zonder run-id. | Feit | Hoog | Cijfers met label. |
| 4 | `rig.py` is al ruim 1280 regels en krijgt er ±22 bij. De regel is ±400 regels. Het probleem bestond al. | Feit (regelnummers in de diff) | Hoog | Bestanden onder ±400 regels. |
| 5 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Persoonsgegevens. |
| 6 | Volgens `keuring.md` zijn de twee herstellingen alleen door de bouwer zelf getoetst. Een onafhankelijke controle ontbreekt. Het groene vinkje van de e2e is in deze tekst niet te zien. | Feit | Hoog | Keuren door een ander dan de maker. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een gebruiker ziet van deze wijziging alleen de namen van de delen ("avatar left shin") en of elk deel zijn eigen knie kent. Klopt dat, dan zijn de namen in de export direct bruikbaar. Aan de tekst is dat niet te zien. | Een schermafbeelding of lijst met de deelnamen van Meebit in de e2e-uitvoer. | Klein |
| 2 | Het gewricht krijgt bij botten die omhoog wijzen nog steeds zijn plek via de gewone regels. De wijziging voegt niets toe voor wie die botten niet gebruikt. | Niets nodig. | Klein |

## Deel C: is het goed genoeg?
Er verandert geen beeld, video, winkeltekst of spel dat een klant als eerste ziet. De blinde test en de cijfers 1 tot 10 zijn daarom niet van toepassing. Een cijfer zou ik uit alleen tekst niet eerlijk kunnen geven, dus ik geef er geen. Speelplezier en beeld beoordeelt Iris of Daan.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Vóór uitbrengen is een onafhankelijke keuring verplicht: groene e2e in 4.2, 5.2 en 5.3, en de regressietoetsen (rig, rig_armen, rig_omhoog, rigify, mpfb, mens en Michelle 9 van 9) opnieuw gedraaid na de wijziging in `_bij_deel` (A4, B6).
2. Zet GEZIEN met run-id bij "7 van 10 FOUT" en bij de Meebit-controle (B3, A5).
3. Controleer of `naar_kind` het verste kind geeft, of pas de docstring aan (A2).
4. De toets `lange_botten` laat op Blender onder 4.5 de heup-controles stil over (de lus `heupen` is dan leeg). Laat hem daar iets zinnigs toetsen of meld dat hij overslaat.
5. De toets vergelijkt met afgeronde gehele mm (`round(c)`), wat broos is. Een marge van ±1 mm is sterker.
6. Splits `rig.py` op, want het bestand is veel groter dan ±400 regels (B4).
7. In het toetsbestand staan nu drie lege regels voor `lange_botten`. Dat is alleen opmaak.

---
Automatische keurder, model `claude-sonnet-5-5`, 30749 tokens in, 7267 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
