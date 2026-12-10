# Keuring blender-gewrichten (Click Joints Pro, samenvoegfouten stap 2), 10-12-2026, automatische keurder
Wat ik keurde: commit 02d068838 (b29b2e0..02d0688), drie bestanden in `producten/blender-gewrichten/click_joints/betaald/`
Akkoord: ja

## Deel A: doet het wat beloofd is?
De opdracht is het commitbericht: samenvoegfouten in Pro oplossen (`cursor_lid` uit de hoofdmap, `as_en_punt_huid` met `kijk`). In `ontwerp.md` staat geen belofte die hierdoor verandert.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | In `figuur.py`, `kogel_huid.py` en `scharnier_buig.py` wijst de import van `cursor_lid` nu naar `..cursor_lid` (de hoofdmap). Dat past bij het commitbericht. | Feit (uit de diff) | Hoog | Niet nodig. |
| 2 | `as_en_punt_huid(context, inst, kijk=None)` geeft `kijk` door aan `_oud[0]`. Dit klopt alleen als de oorspronkelijke functie in de hoofdmap die derde parameter ook heeft. | Vermoeden | Midden | Een groene Pro-e2e-run in 4.2.23, 5.2.3 en 5.3.0 met een gewricht via kijkrichting, of de handtekening van de oude functie. |
| 3 | In `betaald/` kunnen andere bestanden nog `from . import cursor_lid` of `from .cursor_lid import ...` gebruiken. Ik zie alleen drie bestanden. | Vermoeden | Laag | `grep cursor_lid` over `betaald/` of een groene import van de hele Pro-build. |
| 4 | De diff bevat geen testresultaat en geen testwijziging. Of de fout echt weg is, kan ik uit de tekst niet halen. | Feit | Hoog | De e2e-run op deze commit. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test aangepast. | Feit | Hoog | Tests niet aanpassen om te slagen: in orde. |
| 2 | De wijziging is drie keer één regel. De bestandsgrootte ligt vast niet boven 400 regels door deze commit, maar de totale lengte zie ik niet. | Vermoeden | Laag | Bestanden onder ±400 regels. |
| 3 | `architectuur.md` is niet bijgewerkt. Voor een importfout is dat te verdedigen, want er verandert geen onderdeel. | Feit | Hoog | architectuur.md bijgewerkt: kan. |
| 4 | Er staan geen persoonsgegevens, sleutels of cijfers zonder label in de diff. Spelerstekst en AI-beeld of -geluid komen er niet in voor. | Feit | Hoog | Overige regels: in orde. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Niet te beoordelen. De wijziging bevat geen beeld, tekst of spel dat een gebruiker ziet. Ik geef daarom geen cijfers. Dit is geen blinde-test-beeld, dus de GESLAAGD-eis geldt hier niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Wacht op een groene e2e-run (4.2.23, 5.2.3, 5.3.0) op deze commit voor het uitbrengen. Dat bevestigt punt A2 en A4. Zonder die run is dit akkoord alleen een tekstoordeel.
- Zoek in `betaald/` naar overgebleven oude imports van `cursor_lid` (A3).
- Zet de fix in een regel in `CHANGELOG.md` als het een gebruiker raakte. Als het alleen een interne samenvoegfout was, hoeft dat niet.

---
Automatische keurder, model `claude-sonnet-5-5`, 20186 tokens in, 2068 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
