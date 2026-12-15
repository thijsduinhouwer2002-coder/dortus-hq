# Plakkaart Click Joints Pro 1.2.28 en gratis 0.1.13 (kogelsteel, di 15 dec 2026)

**Pas plakken als de e2e van de commit met deze kaart groen is in 4.2.23, 5.2.3 en 5.3.0 én de keuring van deze tekst ja zegt.** Prijzen en andere teksten niet aanraken. Eerst de hoofdchat; niets naar een winkel zonder haar.

**Waarom (geld):** de eerste klantprint (D-kit 30 cm, PLA, 14 dec): de kogel ging niet in de kom en een nek brak. Een koper die dat ziet, koopt niet opnieuw en schrijft geen review. Deze versie maakt de klikrand wijder en de nek sterker waar het kan. Wij printen niet: of het nu klikt, weten we pas na een nieuwe print van een koper.

## 1. De zips
| | Pro | Blendkit | Gratis |
|---|---|---|---|
| Bestand | `click_joints_pro-1.2.28.zip` | `click_joints_pro-1.2.28-blendkit.zip` | `click_joints-0.1.13.zip` |
| Inhoud-hash | **`2e9f938214a70646265652d9426d537566960ba49e4ec246d2822ee7e8fc6e75`** (66 bestanden) | **`d6abab74bff1e2b5d552482316520ce8820419ffdac40088b56401c61f7140b2`** (66 bestanden) | **`981fa33c28623e14f72893af40a24f5ea1a2ca98affccff3650c71b0ac20c479`** (21 bestanden) |
| Manifest | `id = "click_joints"`, `name = "Click Joints Pro"`, `version = "1.2.28"` | zelfde, `id = "click_joints_pro"` | `version = "0.1.13"` |

- Klaargezet buiten de repo: `C:\Users\thijs\Projects\dortus-uitgaven\click-joints-pro-1.2.28\` (Pro en Blendkit) en `...\click-joints-0.1.13\` (gratis, ook in `uitgave/click_joints-0.1.13.zip`).
- De Pro-inhoud is gebouwd uit commit 75f67d186 (click_joints, kern zonder tests, e2e/betaald/init_betaald.py); de latere commits van deze uitgave veranderen alleen het gratis manifest, dat in de Pro-zip toch zijn eigen naam en versie krijgt. Dezelfde bouw gaf voor f37f9d1e precies de inhoud-hash van 1.2.27 (727429a9) en Blendkit (70b4696b), dus de methode klopt.
- Zelf bouwen: `bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 75f67d186 1.2.28 click_joints_pro-1.2.28.zip 2e9f938214a70646265652d9426d537566960ba49e4ec246d2822ee7e8fc6e75`.
- Gratis naar extensions.blender.org: tag `click-joints-v0.1.13` (workflow click-joints-uitgave.yml).

## 2. Vervangingen ten opzichte van 1.2.27 (Pro) en 0.1.12 (gratis)
- Overal `1.2.27` wordt `1.2.28` en `0.1.12` wordt `0.1.13` in versieregels, bestandsnamen en "is a free update". De datum wordt de dag van plakken.
- **Gumroad (Pro):** de kop `What's new in 1.2.27` wordt `What's new in 1.2.28`. Zet bovenaan in dat blok (de regels van 1.2.27 blijven eronder):
```
- Ball joints are easier to push in. After the first customer print, where the ball would not go into the socket, the rim of the socket now opens to 98% of the ball instead of 85%.
- The neck of a ball joint is thicker at the same ball size where the wall around the socket allows it, sometimes with a little less bend (the panel shows the range), and it now widens a little towards the body.
- New Opening slider (0.90 to 1.00) under Clearance, and Fit test: ball opening makes three test joints at 96, 98 and 100% so you can print them and pick the one that pushes in by hand and still holds.
- Figure from rig looks for a thicker neck when the first one is under 3 mm, always with a Good fit (wall 1.5 mm or more), and skips a ball whose neck would still be under 2.5 mm, with a message so you can place that one by hand.
- Auto still picks the same ball size as before. If the wall around the wider rim comes out under 1.5 mm, Place joint says Tight and tells you Auto kept the size.
```
- **Superhive update log:** begin met `1.2.28 (<datum>): ball joints are easier to push in (socket rim 98% of the ball instead of 85%, after the first customer print), a thicker neck where the wall allows it, a new Opening slider and Fit test: ball opening (96, 98 and 100%), and Figure from rig picks a thicker neck where it can and skips a ball whose neck would be under 2.5 mm (it tells you).`
- **Superhive "New in Pro":** de kop wordt `New in Pro 1.2.28`; de regels van 1.2.27 blijven staan.
- **itch.io:** `Version 1.2.28. GPL-3.0-or-later. Made by Dortus.`, zip 1.2.28 erbij, 1.2.27 verbergen. Gratis zip 0.1.13 erbij, 0.1.12 verbergen.
- **BOOTH:** beide versieregels worden `Version 1.2.28` en de zip. Geen nieuwe Japanse tekst (reparatie).
- **Blendkit:** zip `click_joints_pro-1.2.28-blendkit.zip`. Zelfde tekst als Gumroad.
- **Gumroad gratis en dortus.com:** zip `click_joints-0.1.13.zip`; de regels van CHANGELOG.md 0.1.13 (vier regels, zonder Fit test en schouders: die zitten alleen in Pro).
- **Controle na plakken:** curl op Gumroad en BOOTH, `grep -o "Version 1\.2\.28" | wc -l` (evenveel als er eerst `1.2.27` stond), `grep -o "98% of the ball" | wc -l` op Gumroad (minstens 1).
- **Kits (Dummy 13, VRoid D en G, MakerWorld-generator):** de STL's zijn nog met de rand van 0,85 gemaakt. Nieuwe kits volgen apart (levering/maak_kit.py en de scad staan al op 0,98); tot dan niets over de kits beweren.

## Tests (GEZIEN, GitHub Actions)
- E2e op 75f67d186 (run 49480375649): groen op 5.2.3 en 5.3.0 (melding hoofdchat); 4.2.23 zie de run.
- Meetrun schouders (click-joints-schouder.yml, bpy 5.3.0, MakeHuman in T-pose): voor 14 dec 9 van 9; met de rand 0,98 en de ondergrens 3 mm 7 van 9 (run 49466828159); nu 9 van 9, beide schouders kogel 5,00 mm, Good fit wand 1,54 mm, steel 2,90 mm (run 49470282481).
- Meetrun D en G 30 cm (click-joints-kogelmaat.yml, run 49365358244): D 9 van 9 en G 8 van 8, voor en na; nek D 4,95 naar 5,66 mm (voet 6,57), schouders D 6,47 en 6,17 naar 6,66 en 7,06 mm.
- BUIG-rekensom volgt de echte vorm (toetsen_beweeg groen sinds run 49365358155).

## Waar de zinnen vandaan komen
| Zin | Bron (GEZIEN) |
|---|---|
| first customer print, ball would not go in | keuring/2026-12-14-kogel-opening.md, commit 316fdc8ec |
| rim opens to 98% instead of 85% | maat.KLIK 0,98, OPENING_SMAL 0,85 (vorm van voor 14 dec) |
| neck thicker where the wall allows, widens towards the body | maat.VORMEN (tussenvormen 0,94 en 0,90 alleen bij Good fit), maat.steel (kegel STEEL_KEGEL), meetrun 49365358244 |
| Opening slider 0.90 to 1.00 | eigenschappen.opening (min 0,90, max 1,0) |
| Fit test: ball opening 96, 98, 100% | betaald/testkaart.OPENINGEN |
| sometimes a little less bend | maat.beste_maat (NEK_MIN_MM 3: Good fit met dunnere steel, dan een kleinere stand) |
| looks for a thicker neck, always Good fit | maat.NEK_EERST-blok in beste_maat, nakeuring 6 |
| skips a ball whose neck would be under 2.5 mm, with a message | rig.steel_te_dun, maat.NEK_ONDER_MM |
| Auto keeps the size, says Tight | maat.kies_auto (dik="oud"), gewricht.py "Auto kept the ball size; the wall is tight here." |

**Niet beweren:** dat het nu klikt of niet meer breekt, "print tested", "we printed", dat de nek overal dikker is (alleen waar de wand het toelaat; vaak gelijk), dat de kits al nieuw zijn, AI. Klanten niet mailen zonder de hoofdchat.

Keuring: keuring/2026-12-14-kogel-nek.md (Nakeuring 8: nee, M1 tot M3 verwerkt; Nakeuring 9: ja).

**Oude beloftes elders (Nakeuring 8, nog bijwerken in een tekstronde, eigenaar winkelteksten):** "the largest ball with a good fit" in repo-click-joints/README.md, vindbaar/printables-addon.md, winkel/plak-blender-artists.md, plak-blendernation.md, plak-blendkit.md, plak-itchio.md, plak-beschrijving-584.md en commercie/blender-click-joints/winkeltekst.md; "0.85 times the ball" in winkel/plak-makerworld-generator.md en de kit-README's (tot nieuwe kits); de losse repo click-joints-repo heeft nog OPENING 0,85.
