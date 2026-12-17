# Kits E en G opnieuw met de huidige Pro (17 dec 2026, kits-eg-nieuw)

Opdracht hoofdchat: kits E en G opnieuw bouwen met de huidige Pro, zonder codewijziging, naar aanleiding van `../kraag-meting/oordeel.md`. Niets geplaatst en niets geüpload. De hoofdchat wacht nog op de fix van de raakranden (pro-raakranden), dus deze kits zijn er nog niet voor de winkels.

## Werkwijze (GEZIEN)
- E en G kwamen niet uit `printkit-d.yml` maar uit `.github/workflows/voorbeeldfiguur.yml`: `ontwerp/voorbeeldfiguur/bron/bouw.py`, dat `levering/maak_kit.py` draait. Hoogte 30 cm, avatars van opengameart (CC0). Die stappen heb ik lokaal gevolgd op de HP, in Blender 5.3.0, en de workflow heb ik niet gedraaid (die schrijft in de live release).
- Pro: `git archive` van HEAD be7d24276a (schil van 2 voxels uit d6b13b70a0), ingepakt met `../kraag-meting/scripts/bouw_pro.py`. Het ongetrackte `betaald/grof_net.py` zit er niet in.
- Bestanden, buiten de repo: `C:/Users/thijs/dortus-lokaal/kits-eg-2026-12-17/` (`w-E/`, `w-G/` met parts, fit_test, README.txt, uitslag.json en kit.blend; logs `bouw-E.txt` en `bouw-G.txt`; scripts `run.sh`, `meet.py`, `stlc.py`, `render.py`, `blad.py`).
- Oude kits: de zips uit `dortus-lokaal/hoekmeting-2026-12-17` (E van 14 dec, G van 15 dec, D van 16 dec).

## Gewrichten (GEZIEN, uitslag.json en README)
| Kit | Delen | Gewrichten | Wat anders is |
|---|---|---|---|
| E oud (14 dec) | 9 | 8: ellebogen en knieën 0–135, nek ±20, linkerschouder ±20, heupen 0–58 | rechterschouder vast; opening 0,85 |
| **E nieuw** | 9 | 8: ellebogen en knieën 0–135, **nek ±30**, linkerschouder ±20, heupen 0–58 | rechterschouder vast ("joint outside the mesh"); opening 98% |
| G oud (15 dec) | 9 | 8: ellebogen en knieën 0–135, beide schouders ±20, heupen 0–56 | nek vast; opening 98% |
| **G nieuw** | **8** | **7**: ellebogen en knieën 0–135, rechterschouder ±20, heupen 0–56 | nek vast, **linkerschouder nu ook vast** ("no clean spot for a shoulder ball on this upper arm (arm touches the body or is short)") |

G heeft met de huidige code dus een gewricht minder dan de kit die nu op Cults3D en Thangs staat ("8 points of articulation").

Bouwtijd: E 2209 s, G 2159 s. Bij E en G stond de linkerheup op 4 plekken telkens op "the cut would take both legs (they touch here)". Daarna lukte het op een volgende plek, met hetzelfde bereik als de oude kit. Elke mislukte poging kost een volledige snede op ruim 550.000 vlakken.

## Meting STL's
Open randen en V-E+F met `numpy unique` op float32-punten (methode `../kraag-meting/scripts/stlmeet.py`). Raakranden met `controle()` uit `organisatie/codex/samenwerking/stlcontrole.py`. Het script zelf stopt in `__main__` op `NameError: args` (regel `controle(pad, args.details)`), dus ik roep `controle()` aan via `stlc.py` en heb het script van Codex niet veranderd.

| Deel | Driehoeken | Open randen | Raakranden | V-E+F | Dubbel (stlcontrole) |
|---|---|---|---|---|---|
| D hoofd (16 dec, referentie) | 177.706 | 0 | 11 | -13 | 10 |
| D romp | 344.204 | 0 | 12 | -6 | 11 |
| E hoofd oud | 238.170 | 0 | 1 | -91 | 1 |
| **E hoofd nieuw** | 259.308 | **0** | 6 | **-26** | 6 |
| E romp oud | 619.382 | 0 | 6 | 6 | 6 |
| **E romp nieuw** | 629.396 | **0** | 11 | 11 | 11 |
| G romp met hoofd oud | 799.804 | 0 | 26 | -146 | 25 |
| **G romp met hoofd nieuw** | 818.820 | **0** | 20 | **-48** | 20 |
| E hele kit oud / nieuw | 1.108.690 / 1.128.612 | 0 / 0 | 9 / 20 | | 9 / 20 |
| G hele kit oud / nieuw | 1.106.168 / 1.090.810 | 0 / 0 | 33 / 21 | | 32 / 21 |

Alle cijfers GEZIEN (eigen run). V-E+F is bij raakranden een benadering. Hoe negatiever, hoe meer tunnels. Het hoofd van E gaat van -91 naar -26, de romp van G van -146 naar -48. Op de kit-STL's zie ik dus dezelfde daling als in de meting van Make watertight (genus E 50 naar 21, G 90 naar 38). In het nieuwe E en G is elke raakrand een dubbele driehoek. Daar werkt pro-raakranden aan.

## Beelden
`voor-na-E-G.jpg` (Workbench, grijs, holtes zichtbaar, zelfde camera per figuur): rij D is kit D van 16 dec als lat, rij E en G links de oude kit, rechts de nieuwe; kolommen voor, achter en schuin op hoofd en kraag.

Niet beweerd: dat iets geprint is, dat het klikt of dat het printbaar is. Alleen digitale meting in Blender.

## Wat ik zelf zag in de beelden
E achterhaar: in de oude kit gaten tussen de lokken en bovenop het hoofd, in de nieuwe kit dicht. De kraag van E was oud bijna weg en is nu een dichte plaat met strik. Het haar van G is nu dicht, de pony ook, en de rafels aan de kraag zijn weg. Wat blijft: getande kraagranden bij de schouders (ook bij D) en losse strengen in de staart van G.

## Keuring
`keuring.md`, door een aparte keurder (Claude-subagent, 18 dec). **E: akkoord ja (8, 8, 8).** **G: akkoord nee (8, 7, 7).** De nieuwe G heeft 7 gewrichten, maar de gratis G op Cults3D en Thangs en de betaalde figuur (hoofdbeeld, printgids) beloven er 8. Geen nakeuring gedaan: om de linkerschouder van G terug te krijgen moet de code veranderen, en dat valt buiten deze opdracht.
