# Plakkaart Click Joints Pro 1.2.23 (kapitein Click Joints, vr 11 dec 2026)

**Pas plakken als de e2e van deze commit groen is in 4.2.23, 5.2.3 en 5.3.0** (zie onder "Tests"). Prijzen en andere teksten niet aanraken.

**Vervangt `plak-1.2.22.md` als die nog niet geplakt is; dan die niet meer apart plakken en de regels van 1.2.22 hieronder meenemen.** Live is 1.2.22 (11 dec): kijk met curl (`grep -o "Version 1\.2\.[0-9]*"`) en vervang vanaf wat er staat.

**Waarom (geld):** dezelfde betalende koper (MakeHuman-figuur, 11 dec) zette met de knop Neck met de hand een nek. Hij kreeg een kogel van 2 mm op een steel van 1 mm in een nek van 20 mm, met alleen de waarschuwing "Tight". Zo'n kogel breekt bij het poseren. Figure from rig weigerde dat al; de knoppen nu ook, met een melding die zegt wat er mis is en wat je kunt doen. Kleine wijziging, geen nieuwe functie.

## 1. De zips
| | Pro | Blendkit |
|---|---|---|
| Bestand | `click_joints_pro-1.2.23.zip` | `click_joints_pro-1.2.23-blendkit.zip` |
| Inhoud-hash | **`a342721c8cbded8296d4ba6552ec3aab126fad9d0b8e9c352c667e629f2a7462`** (63 bestanden) | **`36717e24e1cb9162d448d5293b55025b18cad0e6295e398c328e3f2b19e508f8`** (63 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.23"` | zelfde, `id = "click_joints_pro"` |
| zip-sha256 van de klaargezette zip | `f4e93595203cfad7af59143cbfcae71944118841d12bdb637c94891246992651` | `ad5ab32b35403fef036b015e99661089bc94b1bbac8d844a6504ea2cefb903e8` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.23\` (beide zips).
- **Live staat de zip met Windows-regeleinden (CRLF):** inhoud-hash `142afc4de87faad5dcaafe49f8bd4fff083a917493459b1b989b268abfd7bf7c`, zip-sha256 `77c2b165178a5310c0d0273022b5f045c074401d757d7f4909525882ea5d569a` (Gumroad, Superhive, itch, BOOTH en BlendKit, 11 dec, hoofdchat). Dat is de lokaal geteste zip (0 FOUT in 4.2.23, 5.2.5 en 5.3.0). Een bouw uit commit 3e5a5e97 geeft `a342721c` (tabel hierboven): dezelfde 63 bestanden, alleen de regeleinden anders (vergeleken). Beide zips staan in `dortus-uitgaven\click-joints-pro-1.2.23\` (de live zip in de submap `oud-crlf`). Niets vervangen.
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 3e5a5e97a3127f078954141b8eacf92db7c98aba 1.2.23 click_joints_pro-1.2.23.zip a342721c8cbded8296d4ba6552ec3aab126fad9d0b8e9c352c667e629f2a7462` (laatste regel `GELIJK aan de geteste zip`; op Windows eerst `git config core.autocrlf false`) en `bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro-1.2.23-blendkit.zip`. De code komt uit commit `3e5a5e97a3127f078954141b8eacf92db7c98aba` (de eerste commit van deze kaart; latere commits aan de kaart veranderen alleen tekst en hashes).
- Niet de uitgave-workflow gebruiken. De zip komt nooit in de repo en niet in een openbare release (besluit Thijs 15 nov).
- De gratis versie verandert niet: de knoppen Shoulder, Hip en Neck zitten alleen in Pro.

## 2. Vervangingen ten opzichte van 1.2.22
- Overal `1.2.22` wordt `1.2.23` in versieregels, bestandsnamen en "is a free update" (de regel van 1.2.22 zelf houdt `Version 1.2.22`). De datum wordt de dag van plakken.
- **Gumroad:** de kop `What's new in 1.2.22` wordt `What's new in 1.2.23`. Zet bovenaan in dat blok:
```
- The Shoulder, Hip and Neck buttons no longer place a tiny ball with only a "Tight" warning. Before, a buyer got a 2 mm ball in a 20 mm neck. Now the button stops, says how thick the part is and what size ball it needs, and asks you to try a thicker spot or change the 3D cursor rotation. Your model stays selected, so you can try again right away.
```
- **Superhive update log:** begin met `1.2.23 (<datum>): The Shoulder, Hip and Neck buttons no longer place a tiny ball with only a "Tight" warning (a buyer got a 2 mm ball in a 20 mm neck). The button now stops with a clear message, like Figure from rig.`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.23`; de regels eronder blijven.
- **itch.io:** `Version 1.2.23. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.23 erbij, 1.2.22 verbergen.
- **BOOTH:** alleen beide versieregels worden `Version 1.2.23` en de zip. Geen nieuwe Japanse tekst (kleine reparatie).
- **Blendkit:** zip `click_joints_pro-1.2.23-blendkit.zip`. Zelfde tekst als Gumroad.
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.23" | wc -l` (evenveel als er eerst `1.2.22` stond), `grep -o "tiny ball" | wc -l` op Gumroad (minstens 1).

## Tests
- Keuring: `keuring/2026-12-11-pro-1223.md` (eerst nee: M1 geen actief object na de weigering, M2 winkeltekst te breed; beide verwerkt, nakeuring daar onderaan).
- Nieuwe toets `e2e/toetsen_nek_klein.py` (MakeHuman-basis, CC0, 300 mm; cursor een kwart in het nekbot, gedraaid langs het bot; daar kiest de automatische maat 3 mm met Tight in een nek van 16 mm). Met de zip van 1.2.22 in 5.3.0: 3 FOUT (knop gaf FINISHED, kogel 3 mm, oranje). GEZIEN.
- Met de eerste zip (142afc4d, zelfde code met Windows-regeleinden), lokaal Windows: 0 FOUT in 4.2.23, 5.2.5 en 5.3.0. Melding: "Not placed: only a 3.0 mm ball fits here, too small for this 16 mm thick part (at least 7 mm). Try a thicker spot, or change the 3D cursor rotation (N panel, View tab)". Daarna is de mens weer actief en geselecteerd en werkt Neck rechtop meteen (a2). Controle (b): rechtop op het begin van het nekbot blijft een nek met Good fit. GEZIEN.
- Koperbestand (bij Thijs) in 5.2.5 met de zip van vlak ervoor (zelfde code, alleen de tip aan het eind van de melding was "or point the 3D cursor along the part"): Neck langs het bot geweigerd ("only a 2.0 mm ball fits here, too small for this 20 mm thick part (at least 8 mm)", met de afronding van toen), het figuur blijft 8 gewrichten; Neck met de cursor rechtop: Good fit, 9 gewrichten. GEZIEN.
- CI op main: de push van deze kaart start de e2e met de nieuwe toets in de stap Figuurpresets. **Pas plakken als die run groen is in alle drie.**

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| 2 mm ball in a 20 mm neck, only "Tight" | Koperbestand, 1.2.22 in 5.2.5: cj_kogel_r 0,001 m, breedte 20,5 mm, "Tight: wall 0.91 mm" |
| Button stops, says size and needed ball; model stays selected | `betaald/figuur.kogel_te_klein_tight`, toets (a) en (a2) |
| Like Figure from rig | `betaald/rig.kogel_te_klein`, "only a tiny ball fits here" |

**Niet beweren:** dat de nek nu altijd lukt, "print tested", "we printed", AI. Klanten niet mailen; de koper krijgt eventueel bericht via de hoofdchat.
