# Keuring nek-schil.patch (REIS-D-2112, schilvoorstel), ma 21 dec 2026, keurder (Claude, apart van rol 4)
Wat ik keurde: `organisatie/codex/team/rollen-2112/nek-schil.patch` (sha256 069927e01402d8ba198151ee052eba1243a3888d91c65276f08f5cb7425b7491, gelijk aan nek-ab.md) tegen `producten/blender-gewrichten/click_joints/gesloten.py` (HEAD), uitleg in `nek-ab.md` punt 5, opdracht in `organisatie/codex/aan-claude.md` (Rollenbord 4). Geen Blender, geen CI, niets in `producten/` gewijzigd, niets gecommit.
Akkoord: **AKKOORD** (alleen: geschikt om door Codex en de bouwer met Blender te laten proberen; geen akkoord voor integratie, zip of claim)

## Per punt
| # | Vraag | Oordeel | Bewijs |
|---|---|---|---|
| 1 | Past de patch? | JA | Tijdelijke git-map met alleen `gesloten.py` van HEAD (LF, UTF-8): `git -c core.autocrlf=false apply --check` gaf CHECK_OK, daarna toegepast. `diff` origineel tegen gepatcht: alleen regels 232 tot 241 erbij, niets weg. |
| 2 | Andere paden letterlijk gelijk? | JA | AST-vergelijking (eigen script in de scratchmap): 30 toplevel-knopen voor en na, alleen `dichte_kopie` verschilt. `dichte_kopie` met het nieuwe `if o is not bron:`-blok eruit is AST-gelijk aan het origineel. Dus tak met één deel, `continue` voor gesloten delen (staat vóór het blok), `schil_erbij` (offset -1), `SCHIL_VOXELS = 2.0`, `samen_mesh`, `_remesh` ongewijzigd. |
| 3a | bmesh-aanroep juist? | JA | `import bmesh` staat al op r2 van gesloten.py. Context7 (docs.blender.org/api/current, bmesh.ops): `bmesh.ops.reverse_faces(bm, faces=[], flip_multires=False)`, "reverses the winding ... flipping the normal". Patroon `bmesh.new()`, `from_mesh`, `to_mesh`, `free` gebruikt het bestand al (r21, r77, r104). De op bestaat al heel lang (ook 2.8x), dus 4.2 tot 5.4: GOK dat het werkt, hoge zekerheid; niet in elke versie gedraaid. |
| 3b | Werkt de Solidify-richting zoals bedoeld? | JA, op papier | Context7 (Blender-handboek, Solidify): "The inside and outside is determined by the face normals". Met offset -1 gaat de schil tegen de normaal in; na omdraaien van de vlakken gaat hij dus naar de kant waar de normaal eerst heen wees. Solidify maakt van een consistent omgedraaide invoer een consistent georiënteerde plaat, dus geen binnenstebuiten-volume. "Naar buiten" klopt alleen als de normalen van het deel naar buiten wezen: zie 4. |
| 4 | Regressierisico haar, kraag, strik, gezicht | Risico aanwezig, niet blokkerend voor een proef | Zie tabel hieronder. |
| 5 | NameError bmesh in toets_reis_schaal.py | Fout in het **toetsscript**, niet in de patch | `laad()` haalt alleen drie functies en twee toewijzingen uit de bronnen en draait ze in `env = {"np": np}`; `meet()` zet `bpy` en de helpers als mock in env, maar geen `bmesh`. De import op r2 wordt nooit uitgevoerd. GEZIEN: origineel script op HEAD slaagt (303,8 mm, 8 combinaties goed); op de gepatchte kopie `NameError: name 'bmesh' is not defined` (product r237). Met alleen `bmesh=MagicMock()` erbij in `env.update(...)` (kopie in de scratchmap, het echte script niet aangeraakt): alle 4 maten x 8 combinaties goed, voxel en schil gelijk aan HEAD, en `reverse_faces` 0 keer bij 1 deel en 2 keer bij 3 delen (bron overgeslagen). |
| 6 | Staat in nek-ab.md eerlijk wat onbewezen is? | JA, met één aanvulling | Punt 5 noemt de oorzaak een vermoeden, zegt dat de route met één deel ook een haarschil naar binnen heeft en toch de nek plaatst, noemt gezicht, kraag, normalen van haarkaarten en de remesh als GOK, en de beslissende proef. Missen: gevolg voor de gratis zip en toets_zips (zie moet 3), en de dubbele omdraaiing bij gespiegelde delen (zie R5). |

## Regressierisico (punt 4)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| R1 | Printkit, schilproef 16 dec (pony, haar, kraag, strik dicht) en Rig_dicht gaan via de tak met één deel: letterlijk ongewijzigd. | Feit (AST, nek-ab.md 1 en punt 5) | hoog | |
| R2 | Kraag en strik: alleen geraakt als ze in een los deel zitten. In VRoid zitten kleren meestal in Body (de bron). | Vermoeden | midden | Meshnamen van AvatarSample_D na import (Outliner of glTF-nodes) |
| R3 | Haar: "naar buiten" hangt af van de normalen van de haarkaarten. Is het haar een dubbele laag of een omhulsel met een binnenkant waarvan de normaal naar het hoofd wijst, dan groeide de schil daar tot nu toe de haarmassa in (onschuldig) en groeit hij met de patch juist **naar de nek**. Dan maakt de patch het erger, niet beter. Bij enkelzijdige kaarten met de normaal naar buiten werkt het zoals bedoeld. | Vermoeden | midden | Zonder Blender: de .vrm/.glb van AvatarSample_D met numpy lezen en per haarvlak tellen of de normaal van het hoofdmidden af wijst, en de kortste afstand achterhaar tot nek meten |
| R4 | Gezicht (Face, los deel): groeit 2 voxels (±1 mm op 300 mm) naar buiten. De keuring van 16 dec (A6) zag de wimperkaart al voller worden met de schil naar binnen; naar buiten kunnen oogleden, wimpers en lippen nog voller worden, en een randje bij de naad gezicht/hoofd. Grootste zichtbare risico. | Vermoeden | midden | Beeld van het gezicht naast watertight-voor-na.jpg |
| R5 | Gespiegeld deel (negatieve schaal): `m.transform` keert de winding al om (keuring 16 dec, K3); de patch draait daarna nog eens om, dus zo'n los deel krijgt de schil weer naar binnen. Geen VRoid-geval, wel denkbaar bij MPFB of eigen modellen. | Vermoeden (code gelezen) | midden | Een gespiegeld los deel in een e2e-toets |
| R6 | Andere modellen met meer delen (MPFB met pak, Human Base Meshes, issue 675): kleren, wenkbrauwen en wimpers worden ±1 mm dikker naar buiten in plaats van naar de huid. Ook als de gebruiker niet Body maar een ander deel als actief kiest, groeit het lichaam naar buiten (bron = actief object, `figuur_delen`). | Vermoeden | midden | `[cj-vroid-heup]`, toetsen_delen, MPFB-toets met de patch |
| R7 | Remesh met omgedraaide schil: Solidify levert een consistent georiënteerde plaat, dus gaten of holtes door de richting zijn onwaarschijnlijk. Dat de voxel remesh helemaal richtingsonafhankelijk is, heb ik niet nagekeken. | Vermoeden | midden laag risico | Remesh-uitslag 0 foute randen in de proef |
| R8 | Tijdelijke kopie: `m` is een eigen mesh uit `new_from_object` die na `schil_erbij` wordt verwijderd; de echte objecten van de koper worden niet geraakt. | Feit (code, schil_erbij r190) | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `gesloten.py` zit in de gratis zip (toets_zips.py r139, sha256 675baa5f...). De patch verandert ook de gratis Make watertight met meer delen en maakt toets_zips rood. | Feit | hoog | gratis zip gelijk aan gekeurde stand |
| B2 | Bestand na patch 393 regels, onder 400. Commentaar zonder persoonsgegevens, met verwijzing naar d6b13b70a. | Feit | hoog | |
| B3 | Geen test aangepast. Het herstel van toets_reis_schaal.py (bmesh-mock) is geen versoepeling: het script mist een afhankelijkheid die het product terecht importeert; de controles blijven gelijk. | Feit | hoog | tests niet aanpassen om te slagen |
| B4 | Opdracht gevolgd: één wijziging, alleen de samen_mesh-tak, intern, niets in producten/, niets gecommit. | Feit (git status, nek-ab.md) | hoog | |

## Moet (blokkeert akkoord voor integratie, niet voor de proef)
1. Beslissende proef met Blender: reisproef 3 maten op 5.2.3 en 5.3.0 met nek geplaatst, toetsen_vroid_haar 9 van 9, en beelden van pony, achterhaar bij de nek, kraag en gezicht naast watertight-voor-na.jpg. Zonder dat geen integratie.
2. Toetsscript herstellen in het script, niet in het product: in `toets_reis_schaal.py` `bmesh=MagicMock()` toevoegen aan `env.update(...)` in `meet()` (en bij voorkeur toetsen dat `bmesh.ops.reverse_faces` `aantal - 1` keer wordt aangeroepen bij meer delen). Niet `mesh.flip_normals()` in het product om het script te laten slagen.
3. Bij integratie: toets_zips nieuwe sha256 met regel "Opnieuw ..." en architectuur.md bij gesloten.py (gratis gedrag verandert, B1).

## Mag (later of als alternatief)
- R3 eerst goedkoop toetsen zonder Blender (normalen van de haarvlakken in de .vrm tellen). Wijzen ze voor een groot deel naar het hoofd, dan de proef niet draaien maar het voorstel herzien.
- Netter dan de mesh omdraaien: `schil_erbij` per mesh een offset laten krijgen (+1 voor losse delen, -1 voor de bron). Zelfde effect zonder bmesh-rondgang, wel een wijziging in `schil_erbij` en dus in een ander pad.
- R5: voor het omdraaien kijken naar het teken van het volume (keuring 16 dec, kan K3) in plaats van alleen `o is not bron`.
- Tegenproef met `SCHIL_VOXELS = 0` alleen voor losse delen, om de oorzaak (haarschil in de nekspleet) los te bewijzen van de richting.
