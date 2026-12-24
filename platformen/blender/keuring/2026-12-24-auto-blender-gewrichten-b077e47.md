# Keuring blender-gewrichten, proef benen spreiden (E51), 24-12-2026, automatische keurder
Wat ik keurde: commit b077e472c (6f32011..b077e47): `e51-meet-benen.py`, `houding.js` en `tel.js` in `producten/blender-gewrichten/proef-benen-los/`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Er is geen eigen opdracht voor deze wijziging. `ontwerp.md` dekt Pro 1.2.8 en eerder, en het commitbericht is de enige belofte. De add-on zelf is niet veranderd. Het zijn alleen meetscripts.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging bevat geen meetuitslag. "Benen spreiden geeft meer gewrichten" is dus nog niet bewezen. | Feit | hoog | Een `tabel.md` uit een echte run met de kolom "Winst door spreiden". |
| 2 | De gebruikersstappen in `e51-meet-benen.py` kloppen met de bedoeling: Pose Mode, dijbot naar buiten, voet terug, Make watertight, Figure from rig. De code stopt als een voet naar binnen gaat. | Vermoeden | midden | Een run waarin `voet_naar_buiten_mm` voor links en rechts groter dan 0 is. |
| 3 | `tel.js` en `e51-meet-benen.py` lezen bestanden die in deze wijziging niet zitten: `../gewrichten-check/lezer.js`, `gewrichten.js` en `e19-meet-vroid.py` (met `VERSIES["1.2.30"]`). Of die bestaan en zo werken, kon ik niet zien. | Vermoeden | midden | `--plan` zonder fout, en een run van `node tel.js --alleen Sakurada`. |
| 4 | Met `--hoek 0` komt elke figuur twee keer in de runlijst. Dat kost alleen tijd, want de tweede run slaat over als de eerste KLAAR is. | Feit | hoog | Lezen van de `runs`-regel in `main`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bestaande test is aangepast. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | De bestanden zijn 270, 87 en 31 regels. Veel regels in `houding.js` en `tel.js` zijn wel erg lang en dicht, wat het nakijken moeilijk maakt. | Feit | hoog | Bestanden onder ±400 regels (kan: formeel goed) |
| 3 | `architectuur.md` is niet bijgewerkt. Dat hoeft hier niet, want de add-on is niet veranderd. | Vermoeden | midden | architectuur.md bijgewerkt |
| 4 | In `UITG` en in `tel.js` staat een lokaal pad met een gebruikersnaam (alleen melding, geen sleutels of wachtwoorden). | Feit | hoog | Geen persoonsgegevens (kan) |
| 5 | In `BROEK` en `JAS` staan voorspelde aantallen en in de docstring een duur ("20 tot 50 minuten") zonder label. De tabelkop zet er wel zelf "(GEZIEN)" boven. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK (kan: voorspelling en schatting labelen) |
| 6 | `tel.js` heeft de standen `kier` en `smal`, die de broek aanpassen. Dat doet een gebruiker niet. Die uitslagen mogen niet als gebruikerswinst gelden. | Feit | hoog | Cijfers eerlijk labelen (kan) |
| 7 | Geen spelerstekst of AI-beeld of -geluid. Er staan geen sleutels of wachtwoorden in de bestanden. | Feit | hoog | Hats-tekst en Steam-regel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Er is niets dat een gebruiker ziet of speelt. Ik kan dus niets over speelplezier of beeld zeggen. | Pas bij een echte Pro-wijziging beoordelen. Eerst de uitslag van de meting. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Dit is een intern meetscript, geen beeld, spel, winkeltekst of site voor klanten. De blinde test en de cijfers 1 tot 10 gelden hier niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet de meetuitslag (`tabel.md`) met GEZIEN erbij voordat "spreiden geeft meer gewrichten" ergens als feit komt.
- Controleer dat `lezer.js`, `gewrichten.js` en `e19-meet-vroid.py` bestaan en dat `VERSIES["1.2.30"]` klopt.
- Zet "voorspeld" en de tijdschatting expliciet als GOK, en label de `kier`- en `smal`-standen als niet-gebruikersgedrag.
- Haal de gebruikersnaam uit de paden (zet ze in een omgevingsvariabele).
- Maak `houding.js` en `tel.js` leesbaarder met kortere regels.
- Voorkom dubbele runs bij `--hoek 0`.

---
Automatische keurder, model `claude-sonnet-5-5`, 33286 tokens in, 4074 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
