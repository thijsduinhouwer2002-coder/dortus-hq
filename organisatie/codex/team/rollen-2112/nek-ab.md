# Nek: verkochte Pro 1.2.30 tegen de versie in de Short, en wat we mogen claimen

Rol 4 Product, ma 21 dec ±13:05 NL. Na STOP van Codex (aan-claude.md, cca8cbb0be): alleen bestaande logs en git gelezen. Geen CI gestart, geen opdrachtbestand gemaakt, niets gecommit of gepusht, geen Blender.

## 1. De twee bronnen naast elkaar

| | Verkochte Pro 1.2.30 (A1) | Versie in de Short (release printkit-d-30cm) |
|---|---|---|
| Bron | `commercie/filmpjes/week-1218/A1/bron.md` (GEZIEN 17 dec door de maker van A1) | `.github/workflows/printkit-d.yml`, commit eb48e31528 (16 dec 21:14 NL), run 49894467333 (16 dec 20:14 UTC, success); assets van de release 16 dec 20:21 UTC (GitHub API, GEZIEN) |
| Code | de verkochte zip 1.2.30 (op Superhive en Gumroad sinds 15 dec 22:14 NL, superhive-actie.md punt 5); de code is bacb2b21 (PRO_VERSIE 1.2.30) | main op eb48e31528: tegen bacb2b21 extra `gesloten.py` (+47, de schil uit d6b13b70a) en `betaald/glad.py` (niet geregistreerd). Add-on en `levering/` zijn gelijk aan 25fe59494 en main nu (`git diff --stat eb48e31528 25fe59494` leeg). Nooit als zip verkocht |
| Blender | 5.3.0 | 5.2.3 LTS (printkit-d.yml r30) |
| Avatar | AvatarSample_D (CC0, opengameart) | dezelfde, `avatarsample_d_0.zip` |
| Route | glTF-import, geschaald naar 300 mm, Make watertight, Figure from rig. Of Body of de hele figuur 300 mm werd: staat niet in bron.md | `levering/maak_kit.py`: scène vooraf in mm (r41), rig geschaald zodat **Body** 300 mm is (r55), schaal toegepast, **alle meshes samengevoegd** in Body (r59 tot 61, dus gezicht en haar zitten erin), dan Make watertight |
| Uitslag | 9 gewrichten, 10 delen, `Neck / Ball / ±20° / preset` | 9 gewrichten, 10 delen (workflow eist `9 gewrichten, 10 delen`, run success). README moet gelijk zijn aan `proeven/932-kit/voorbeeld_README.txt`, en die zegt `Neck · Ball · ±15°` (r14) |

Correctie op short-neck.md: daar staat "Dat pad gebruikt alleen Body (geen gezicht en haar erbij)". Dat klopt niet: maak_kit.py voegt eerst alle meshes samen (zie keuring-d punt 8 en 10). Het is de tak met één deel in Make watertight, niet de tak `samen_mesh` die in de reisproef de nek kwijtraakt.

## 2. Extra bron: de kopersreis in CI (alleen bestaande runs, GEZIEN)

`e2e/toetsen_reis_vroid.py` volgt de gids: scène in meters, armature schalen met S, alleen Body geselecteerd, Make watertight pakt `Body + 2 parts`. Drie maten: Body 300, hele figuur 300 (Body 296,6), Body 280 mm. Vanaf Blender 4.5 is "nek geplaatst, niets overgeslagen" een harde eis.
- Code gelijk aan 1.2.30 plus de ongebruikte glad.py (run 49653299805, b3e3ddd3d; ook 49633920898 en 49632296952): stap 14 OK op 5.2.3 en 5.3.0, dus de nek is geplaatst in alle 3 maten. De hoek en de kogelmaat staan niet in het log, want geslaagde jobs worden niet bewaard.
- Code van de Short en van main (run 49894228522, 1ace7855; 49893642990, d6b13b70a): in alle 3 maten wordt Neck overgeslagen ("only a tiny ball fits here"), met een kogel van 2,5 tot 4,5 mm.

## 3. Grens van wat we over de nek mogen claimen

**Mag (GEZIEN):**
- "Ball joint at the neck" voor **Click Joints Pro 1.2.30** op de **VRoid AvatarSample_D**, 300 mm. Op deze avatar zit de nekkogel er ook bij Body 280 mm en hele figuur 300 mm (CI, 5.2.3 en 5.3.0).
- "Neck ±20° (20 degrees each way)" alleen als het gaat om **1.2.30, AvatarSample_D, 300 mm, Blender 5.3.0** (A1). Bij de andere maten en bij 5.2.3 is de hoek onbekend.
- Voor de **gratis kit zelf** (de STL-bestanden in de Short en op dortus.com/avatar/free-kit/): "Neck: ball joint, 15° each way". Dat gaat over die bestanden, niet over wat Pro bij de koper maakt.
- Wat de Short laat zien (kogel op de nek, kom onder het hoofd, tien delen): klopt voor 1.2.30 op deze avatar. De Short noemt geen hoek.

**Mag niet:**
- Een nekhoek als eigenschap van Pro in het algemeen, en ±15° als wat Pro geeft: die ±15° komt van main-code die nooit verkocht is, via de samengevoegde route.
- Een nek op elk model of elke maat. Getest is alleen deze ene avatar (de tekst op Superhive: "results differ per model").
- Iets over de nek in de volgende Pro-versie of in main: daar wordt de nek in de kopersreis overgeslagen.
- Blender 4.2: daar is de reis niet streng getoetst (1.2.23 gaf met haar maar 2 gewrichten, toetsen_reis_vroid.py-commentaar).
- Dat het geprint is of klikt.

**Voorwaarde (blijft):** geen Pro-zip uit main uploaden zolang de reisproef de nek overslaat. Anders klopt "ball joint at the neck" niet meer voor nieuwe kopers, en ook de "9 of 9" op Superhive niet.

## 4. Conclusie
De Short toont een tussenversie (main na d6b13b70a, Blender 5.2.3, samengevoegde route, nek ±15°). Wat de Short zegt, klopt wel voor de verkochte 1.2.30 op dezelfde avatar (nek ±20° op 300 mm in 5.3.0). De Short claimt geen hoek, dus hij mag blijven, onder de voorwaarde hierboven. In winkel- of posttekst geen nekhoek zonder de context "1.2.30, AvatarSample_D, 300 mm".

## 5. Schilvoorstel: nek-schil.patch (besluit Codex e2cdd60451, alleen intern)

Ma 21 dec 13:13 NL. Bestand: `organisatie/codex/team/rollen-2112/nek-schil.patch` (sha256 begint met 069927e01402d8ba). Gebouwd tegen een kopie van `gesloten.py` (HEAD, laatst gewijzigd in d6b13b70a0). `producten/` is niet aangeraakt (`git status` op gesloten.py leeg). Niet gecommit, geen Blender, geen CI.

**Wat de patch doet.** Eén blok van 10 regels in de lus van de tak met meer delen (`else:`, nu r226 tot 232). Elk open deel dat niet de bron is (bij VRoid: Face en Hair001; de bron Body staat altijd eerst, `figuur_delen` r50) krijgt in zijn tijdelijke schilkopie omgedraaide vlakken (`bmesh.ops.reverse_faces`). `schil_erbij` zet de Solidify op `offset -1` (tegen de normaal in), dus de schil van zo'n deel groeit nu naar buiten in plaats van naar binnen. De dikte blijft `SCHIL_VOXELS * voxel` (2 voxels). De bron houdt de schil naar binnen, zoals in d6b13b70a. Het idee: het haar wordt even dik als in de schilproef, maar groeit niet meer de spleet tussen achterhaar en nek in. Keuring A11 en het proefverslag ("het dikkere haar zit dichter op de nek", raakranden bij de nek-snede "waar het haar de snede raakt") wijzen naar die spleet.

**git apply --check (GEZIEN):**
- Op een losse kopie (lege git-map met alleen `gesloten.py` van HEAD): `Checking patch ... CHECK OK`, daarna toegepast. De uitkomst is regel voor regel gelijk aan de bewerkte kopie (diff zonder CR leeg). `ast.parse`: syntaxis OK.
- `git apply --check` tegen de repo-werkboom: exit 0 (alleen gecontroleerd, niet toegepast).

**Andere paden ongewijzigd (GEZIEN, AST-vergelijking voor en na):**
- Alleen `dichte_kopie` verandert. `schil_erbij`, `samen_mesh`, `dicht_mesh`, `_remesh`, de operators en alles op moduleniveau (`SCHIL_VOXELS = 2.0`, `MAX_VLAKKEN_EXACT`) zijn gelijk.
- Tak met één deel (`if len(delen) == 1`, de route van maak_kit.py en de printkit): de test en de inhoud zijn gelijk.
- In de tak met meer delen is het enige extra stuk het `if o is not bron:`-blok. De rest van de lus en de regels buiten de lus zijn gelijk.
- Gesloten delen (`is_gesloten(m)[0]`) gaan nog steeds vóór het blok met `continue` uit de lus: geen schil, net als nu.
- Rig_dicht.py roept `dichte_kopie` aan met `[bron]` (één deel), dus ook ongewijzigd.

**Proefscript (GEZIEN):** `toets_reis_schaal.py` (Codex, 25fe59494) slaagt op de huidige code. Op de gepatchte kopie stopt het met `NameError: name 'bmesh' is not defined`. Oorzaak: het script laadt alleen enkele functies in een eigen omgeving met alleen `np`, terwijl `gesloten.py` zelf `import bmesh` heeft (r2). Dit is een beperking van het proefscript, geen fout in Blender. Het script heb ik niet aangepast. Met `mesh.flip_normals()` in plaats van bmesh zou het script wel slagen, maar of die methode in elke ondersteunde Blender (vanaf 4.2) bestaat heb ik niet nagekeken; bmesh.ops.reverse_faces bestaat zeker. Keuze voor de keurder.

**Regressierisico voor haar, kraag en strik:**
- Haar (los deel): even dik (2 voxels), dus de gaten in pony en haar zouden net zo dicht moeten gaan (GOK). Wel komt het haar 1 voxel (±0,5 mm op 300 mm) verder van het hoofd te staan. Bij een kaart met de normaal naar binnen groeit de schil juist wel naar de nek; VRoid-haarkaarten kunnen beide kanten op wijzen (niet nagekeken).
- Gezicht (Face, ook een los deel): groeit nu 2 voxels naar buiten in plaats van het hoofd in. Mogelijk een randje van ±1 mm bij de naad tussen gezicht en hoofd, en neus en lippen iets voller. Dit is het grootste zichtbare risico (GOK).
- Kraag en strik: alleen ongewijzigd als ze in de mesh Body zitten (de bron). In VRoid zitten kleren meestal in Body (GOK, niet nagekeken in het .vrm-bestand). Zitten ze in een los deel, dan groeien ook zij naar buiten, wat de kraaggaten zou moeten sluiten maar de kraag 1 mm dikker maakt.
- De schilproef van 16 dec (haar, kraag en strik dicht) liep via maak_kit.py, de tak met één deel. Die tak verandert niet, dus de printkit en die proef blijven gelijk. De samen_mesh-route had in de proef geen beeldcontrole; daar is de haarwinst nooit gezien.
- Omgedraaide vlakken in de schil: GOK is dat de voxel remesh van Blender de richting van vlakken negeert (teken via vullen van buitenaf). Doet hij dat niet, dan kan een omgekeerde schil gaten of holtes geven.

**Wat onbewezen blijft zonder Blender:**
1. Of de nek in de kopersreis terugkomt (3 maten, 5.2.3 en 5.3.0). De oorzaak "haarschil in de nekspleet" is een vermoeden: in de route met één deel staat het haar ook met een schil naar binnen en wordt de nek wel geplaatst (±15°). Het verschil met de reisroute (eenheid, schaal niet toegepast, KIJK tegen CURSOR) is niet verklaard (uitslag-c.md).
2. Of pony, haar en eventuele losse kraagdelen in deze route dicht blijven.
3. Hoe het gezicht eruitziet.
4. Of de remesh de omgedraaide schil goed vult.
5. Of `[cj-vroid-heup]` en de andere e2e-stappen met meer delen gelijk blijven (Human Base Meshes, MPFB met pak, issue 675).

Beslissende proef (niet gedaan, niet toegestaan nu): de reisproef plus toetsen_vroid_haar met deze patch, en een beeld van pony, kraag en gezicht naast `watertight-voor-na.jpg`.

## 6. Normalen van haar en gezicht in AvatarSample_D (risico R3 uit nek-schil-keuring.md)

Ma 21 dec ±13:30 NL. Geen Blender, niets gedownload. Bestand: `C:/Users/thijs/dortus-lokaal/pro-schouder/a/d/AvatarSample_D.vrm` (16,1 MB, sha256 begint met 9adf1b44e959d268), lokaal gevonden met find. GOK: dezelfde avatar als `avatarsample_d_0.zip` in CI; de hash heb ik niet met de zip vergeleken.

**Methode.** Script `organisatie/codex/team/rollen-2112/vrm_normalen.py`, draaien met `python -I vrm_normalen.py PAD.vrm` (alleen numpy). Het leest de glTF-JSON en de binaire buffer, en per primitive POSITION, NORMAL en indices, in wereldcoördinaten via de knoopmatrices. Per driehoek de vlaknormaal uit de windingsvolgorde, want die gebruikt Solidify in Blender. Daarnaast de gemiddelde opgeslagen vertexnormaal. De as is de lijn van bot `J_Bip_C_Neck` (y 1,315 m) naar `J_Bip_C_Head` (y 1,388 m), doorgetrokken tot de kruin. Een vlak "wijst naar de as" als de normaal naar het dichtstbijzijnde punt op die as wijst. Percentages zijn naar oppervlak, tenzij anders vermeld. Schaal: Body is 1598 mm hoog, bij Body 300 mm is 1 mm figuur 5,3 mm model.

**Uitslag (GEZIEN, uitvoer van het script):**

| Mesh | Driehoeken | Normaal naar de as (hele mesh) | Rond de nek (tussen nek- en hoofdbot) | Opgeslagen normaal gelijk aan winding |
|---|---|---|---|---|
| Hair001.baked | 19.564 | 49,4% (vertexnormaal 50,2% van de driehoeken) | binnen 10 cm van de as: 351 driehoeken, **66,5%** naar de as; kleinste afstand tot de as **8,9 cm** (±16,7 mm op het figuur) | 100% |
| Face.baked | 3.150 | 10,3% (vertexnormaal 10,8%) | 444 driehoeken, 26,1% naar de as; binnen 6 cm 28 driehoeken, 41,7% | 97,4% |
| Body.baked (ter vergelijking) | 11.645 | niet zinvol (benen, armen) | binnen 3 cm boven of onder het nekbot: 1.167 driehoeken, per afstandsband 20 tot 27% naar de as | 93,0% |

Haar: 0 plekken met een voor- en achterkant op dezelfde plek, dus enkelzijdige kaarten (geen dubbele vlakken). Het haar loopt tot y 1,324 m, net boven het nekbot, en komt rond de nek niet dichter bij de as dan 8,9 cm. De nek zelf is ±19,5 mm breed op het figuur (reislog), straal ±9,8 mm, dus ±5,2 cm in het model. Tussen haar en nekhuid zit dus ±3,7 cm model, ±7 mm op het figuur.

**Wat dit betekent voor de patch:**
1. R3 is echt, en erger dan gedacht. De haarnormalen wijzen half naar binnen, half naar buiten (49,4%). Rond de nek wijst 66,5% naar de as. Met de huidige code (schil tegen de normaal in) groeit daar 33,5% naar de nek toe. Met nek-schil.patch (omgedraaid) wordt dat **66,5%**. Voor het haar bij de nek maakt de patch het dus slechter, niet beter.
2. Het gezicht wijst zoals huid hoort grotendeels naar buiten (89,7% niet naar de as). Met de huidige code groeit de schil daar het hoofd in, onzichtbaar. Met de patch groeit 90% van het gezicht 2 voxels naar buiten. Het risico van een zichtbaar randje bij de naad (punt 5) is daarmee bevestigd.
3. Belangrijker: de haarschil kan de nekspleet niet dichtzetten. 2 voxels is ±1 mm op het figuur, terwijl het haar rond de nekhoogte ±7 mm van de nekhuid zit. De hypothese "haarschil zet de nek dicht" (A11, verslag 16 dec) wordt hiermee onwaarschijnlijk (GOK, op grond van deze afstanden). Body heeft rond de nek wel veel vlakken die van de as af wijzen op 6 tot 12 cm (kraag en kleren, GOK). Hun schil naar binnen groeit naar de nek; die zit in de bron en blijft in de patch ongewijzigd.

**Is de mag-variant "offset +1 per los deel in schil_erbij" beter?** Voor de richting niet: offset +1 (langs de normaal) geeft precies dezelfde groeirichting als omgedraaide vlakken met offset -1, dus dezelfde 66,5% naar de nek en hetzelfde gezicht. Hij is alleen netter. Er is geen bmesh nodig in de lus, dus toets_reis_schaal.py struikelt niet. En de schil heeft geen omgekeerde vlakken, dus het risico van een remesh die de richting niet negeert valt weg.

**Advies (niet gebouwd):** nek-schil.patch niet naar een Blender-proef in deze vorm. Beter zijn twee varianten:
- (a) Offset 0 voor losse delen: de schil verdeeld over beide kanten. Dan groeit elk vlak hooguit 1 voxel naar elke kant, ongeacht de normaal. De dikte blijft 2 voxels, dus de dunne delen gaan even dicht.
- (b) Eerst de oorzaak toetsen. Draai één Blender-proef met de reis en de schil alleen op de losse delen, tegen de schil alleen op Body. Volgens deze telling is Body (kraag) de waarschijnlijkere boosdoener dan het haar.

Beide vragen een Blender-proef en die is nu niet toegestaan.
