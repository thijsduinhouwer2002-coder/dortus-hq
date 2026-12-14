# Keuring Pro Exact-snede in eigen assenstelsel, 14 dec 2026 14:55, keurder (agent, niet de bouwer)
Wat ik keurde: commit be281c3ee, `click_joints/betaald/scharnier.py` (regels 278 tot 347) en de nieuwe regel in `architectuur.md`. Alleen code gelezen, geen Blender gestart (opdracht).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Fout bij poging 2 of 3 (eps niet 0).** Na de lus staat nog `if eps: frame = frame_i` (regel 361 tot 363). Met `lokaal` is `frame_i` nu `Matrix.Translation((0, 0, eps*u))`, een matrix in het eigen assenstelsel, niet meer het wereldframe. Daarna rekent alles met dat verkeerde frame: `draaipunt = frame @ (0, -e, 0)` ligt dan bij de wereldoorsprong, dus `beweeg.bereik` en `zwaai.uitsnijden` draaien B om het verkeerde punt (vrijwel zeker "The parts overlap before they move", of een verkeerde stop), `cj_scharnier_punt` (Bend-schuif, `scharnier_boog`, `scharnier_kleur`) is fout, en `vorm.kant(frame, ...)` deelt oude scharnieren en de oude passing aan de verkeerde kant toe. Juist poging 2 en 3 zijn er voor de tweede knie op hetzelfde deel in 4.2 (commentaar regel 268). Vóór deze commit was `frame_i` daar het verschoven wereldframe en klopte dit. Oplossing (aan de bouwer): na de lus het wereldframe opnieuw maken, bijv. `frame = Matrix.Translation(Vector(lid) * (eps * u)) @ frame`, of in de lus een aparte `frame_wereld_i` bijhouden. | Feit (code gelezen) | hoog | Een toets op 4.2.23 die poging 1 laat mislukken (bijv. in een toets poging 1 laten falen, of een tweede knie die op eps uitkomt) en dan `cj_scharnier_punt` tegen de snijplek vergelijkt. Toetsen_pro_verschoven ziet dit niet, die slaagt al bij poging 1. |
| A2 | Frame is orthonormaal en rechtshandig: alle drie de bronnen (`scharnier.py` 225, `scharnier_om.gespiegeld`, `scharnier_buig._probeer`) gaan via `scharnier_assen`: lid genormaliseerd, h = projectie loodrecht op lid genormaliseerd, buig = lid x h genormaliseerd; h x buig = lid, det +1. Omdraaien en spiegelen draaien steeds twee assen om, det blijft +1. | Feit | hoog | |
| A3 | Eps-schuif: frame⁻¹ · T(lid · d) · frame = T(Rᵀ · lid · d) = T(0, 0, d) omdat kolom 3 van R het lid is. Gelijk aan de oude schuif langs `lid`. Deel A en B terug met `frame` (niet `frame_i`) is juist: de schuif zit al in de lokale geometrie. | Feit | hoog | |
| A4 | Normalen: det(frame) = +1, dus `mesh.transform` heen en terug houdt de windingsrichting; het spiegelen van `bron` is al vóór de lus op `me` gedaan. | Feit | hoog | |
| A5 | Code tussen snijden en terugzetten is frame-relatief of alleen geometrie: `een_lid.bereid` en `een_lid_diep` werken met `bm.transform(frame.inverted())` en de cursor op (0, 0) van het frame; `_samen`/`_voxel`/`_lid_buiten` met `frame` (nu `frame_i`) consequent; `vorm.snij` maakt al het gereedschap met `frame_i`, `g` uit `werk.dimensions` (lokaal kader, nog steeds ruim groot genoeg: 2x grootste zijde is meer dan de diagonaal); `snippers.ruim_snippers` (topologie, volume/oppervlak), `herstel.na_exact` (remove_doubles en dissolve op afstand, draai-onafhankelijk), `een_lid.STAND` wordt in `finally` gereset. Geen scene-objecten, cursor of `matrix_world` van andere objecten in de lus gevonden. Na de lus (`los_stuk`, `verlies` dat voor Exact toch overgeslagen wordt, beweegproef, zwaai, verhuis, kleur) krijgen de delen in wereldcoördinaten, behalve het frame uit A1. | Feit | hoog (op wat ik las; `boolean`/`prisma`/`bak` niet regel voor regel) | |
| A6 | Voxelrooster van `_voxel` (terugval van omhulsel H) ligt nu langs de assen van het scharnier in plaats van de wereld. Andere uitkomst, niet slechter te verwachten. | Vermoeden | midden | e2e 4.2.23 in Actions |
| A7 | Lek: `me_snij` blijft als wees achter bij de vier vroege returns in de lus (bereid weigert, RuntimeError op de laatste poging, los stuk, niet gesloten). Elders in dezelfde functie wordt `me_bron` op elke weg netjes weggehaald. Een wees zonder gebruikers verdwijnt bij opslaan of herladen, dus geen fout in het .blend, maar in één sessie stapelt het: Figure from rig op 4.2 probeert veel gewrichten met terugvallen, en met VRoid-figuren is zo'n mesh groot (geheugen is al krap, zie omhulsel `MAX_UNION_EXACT`). Klein om te maken: `me_snij` weghalen naast elke `bpy.data.meshes.remove(me_bron)` in de lus, of een try/finally. | Feit (lek), gevolg vermoeden | hoog / midden | Aantal `bpy.data.meshes` voor en na een geweigerd scharnier op 4.2 |
| A8 | Risico op de oorsprong en bij andere toetsen: met poging 1 geslaagd is de snede wiskundig hetzelfde als vroeger op de oorsprong met een frame dat al langs de wereldassen lag (dan is frame bijna eenheidsmatrix, alleen een verschuiving), dus weinig risico. Bij een schuin frame op de oorsprong (Figure from rig op echte figuren, testkaart, toetsen_los) verandert de afronding: beter volgens de bouwer, maar het blijft een andere boolean-uitkomst. Alle punten van de delen gaan nu twee keer door een draaiing (float32), ook ver van de snede; dat is ±1e-7 relatief en remove_doubles/dissolve gebeurt vóór het terugzetten. Een volgende snede op dat deel werkt weer in zijn eigen frame, dus ik verwacht geen gevolg. Grootste echte risico is A1 (tweede knie). | Vermoeden | midden | Volledige e2e 4.2.23 (loopt), en een toets die eps ≠ 0 forceert |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `e2e/toetsen_pro_verschoven.py` is niet aangepast: `git diff 777f13cea HEAD -- e2e/toetsen_pro_verschoven.py` is leeg, laatste commit op dat bestand is 777f13cea, en het staat niet in `git status` als gewijzigd. | Feit | hoog | Tests niet aanpassen om te slagen |
| B2 | `architectuur.md`-regel klopt met de code (frame-assen, eenheidsmatrix of schuif langs Z, terug met `frame` vóór los_stuk en beweegproef, Manifold ongewijzigd). Kleine onnauwkeurigheid: "vóór ... `verlies`" doet niets bij Exact (`verlies` draait alleen als `solver != "EXACT"`). Na de reparatie van A1 hoort er één zin bij dat het frame na een poging met eps weer in wereldcoördinaten wordt opgebouwd. | Feit | hoog | architectuur.md bijgewerkt |
| B3 | `scharnier.py` is 504 regels, boven de ±400 (was al 485 vóór deze commit). | Feit | hoog | Bestanden onder ±400 regels (kan, niet nieuw) |
| B4 | Cijfers in de architectuurregel en commit (4 FOUT naar 0, stop 150 tegen 114,96) zijn GEZIEN lokaal genoemd; ik kon ze niet nameten (geen Blender). Geen persoonsgegevens. | Feit | hoog | Eerlijk, persoonsgegevens |

## Deel C: is het goed genoeg?
Interne code, geen klantbeeld. Voor de koper telt: werkt de tweede knie op 4.2 nog. Door A1 kan die nu weigeren of een verkeerde Bend-as krijgen waar hij eerst slaagde. Pas na A1 goed genoeg.

## Moet (blokkeert akkoord)
1. A1: na de lus bij `eps != 0` het frame in wereldcoördinaten zetten (`frame = Matrix.Translation(Vector(lid) * (eps * u)) @ frame`), niet de lokale `frame_i`. Plus één toets of proef op 4.2.23 die poging 2 echt raakt en `cj_scharnier_punt` en het bereik controleert.
2. A7: `me_snij` ook weghalen bij de vier vroege returns in de lus (klein, maar geheugen is krap en Figure from rig herhaalt dit vaak op 4.2).

## Kan (mag later)
- B2: architectuurregel aanvullen na moet 1; "verlies" weglaten of zeggen dat het voor Exact niet draait.
- B3: `scharnier.py` onder de 400 regels brengen (bijv. de snijlus naar een eigen module).
- Uitslag e2e 4.2.23, 5.2.3 en 5.3.0 in Actions nalezen voor het uitbrengen.

## Nakeuring A1 en A7, 14 dec 2026 15:00, dezelfde keurder
Wat ik keurde: commit 4091af991 (`scharnier.py`, `e2e/toetsen_pro_verschoven.py`, `architectuur.md`). Alleen code gelezen, geen Blender.
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | A1 opgelost: na de lus `frame = Matrix.Translation(Vector(lid) * (eps * u)) @ frame`. Dat is het wereldframe met de schuif, voor Manifold precies de oude `frame_i`, voor Exact gelijk aan `frame @ frame_i(lokaal)`. `punt` schuift mee zoals vroeger. `draaipunt`, `cj_scharnier_punt` en `vorm.kant` krijgen nu wereldwaarden. | Feit | hoog |
| N2 | A7 opgelost: `me_snij` wordt nu weggehaald bij alle vier de returns in de lus (bereid weigert, RuntimeError op de laatste poging, los stuk, niet gesloten), alleen als `lokaal`; na de lus blijft het gewone weghalen. Geen dubbel weghalen: bij een `continue` blijft `me_snij` voor de volgende poging staan. | Feit | hoog |
| N3 | `toets_poging2` is een nieuwe toets, de bestaande stappen zijn niet veranderd (alleen toegevoegd in `toets`). Hij laat de eerste `vorm.snij` falen, eist precies 2 snedes, draaipunt 0,013 verder (tolerantie 0,002) en dezelfde eindstop (`TOL_GRADEN` 0,5). Hij zet `vorm.snij` in `finally` terug. Dit vangt A1: het draaipunt bij de oorsprong had de afstand en de stop laten mislukken (bouwer zag 2 FOUT met de oude regel, 0 met de fix, GEZIEN lokaal 4.2.23; niet door mij nagemeten). | Feit (code), uitslag GEZIEN door bouwer | hoog |
| N4 | Kan: de 0,013 in de toets is in scene-eenheden en klopt alleen als de toets in mm draait (u = 1); in een meterscène zou het 0,000013 moeten zijn. Nu geen probleem, want de toets slaagt lokaal. | Vermoeden | midden |
| N5 | Architectuurregel aangevuld met de wereldframe-regel en `toets_poging2`. Klopt met de code. | Feit | hoog |

Moet: geen. Kan: N4, en de punten B2 (verlies), B3 (504 regels) en de e2e-uitslag in Actions van hierboven.

## Keuring 8cb796eeb, 14 dec 2026 17:53, keurder (agent, niet de bouwer)
Wat ik keurde: commit 8cb796eeb (`betaald/scharnier.py`, `e2e/toetsen_pro_verschoven.py` toets_poging2, alinea `architectuur.md`), plus `git diff 6f147f3b4 8cb796eeb` op scharnier.py. Alleen code gelezen, geen Blender gestart (opdracht). CI-uitslag niet gezien (loopt nog).
Akkoord: nee

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| R1 | Wereldweg gelijk aan vóór 14 dec. Met `EIGEN_FRAME` uit is `lokaal` False: `me_snij` is `me_bron`, `werk` krijgt `me_snij.copy()` (= de oude `me_bron.copy()`), `frame_i` is de oude formule, `lok` slaat het terugzetten over, alle `remove(me_snij)` staan achter `if lokaal`. Na de lus is `frame = T(lid·eps·u) @ frame` precies de oude `frame_i`. Enige verschil zijn de drie haken. | Feit | hoog | |
| R2 | Haak 1 (geen gesloten delen na de laatste poging): `ruim_op(hulp)` is al gedaan, `me_bron` (en bij lokaal `me_snij`) weg vóór de redding, de bron is onaangeroerd. Opruimen klopt. Geen haak bij een RuntimeError of een los stuk op de laatste poging; past bij de alinea, zie Kan. | Feit | hoog | |
| R3 | Haak 2 (`voor is None`): `ruim_op(hulp)` en `me_bron` weg vóór de redding, opruimen klopt. Volgorde: redding vóór `scharnier_buig`. **Maar de redding loopt zelf de hele `scharnier_buig`-keten door** (en de ACHTER/TERUG-tak): binnen `execute(stil)` staat `EIGEN_FRAME` aan, dus faalt kandidaat k in het eigen frame, dan probeert de redding k+1, k+2 ... in het eigen frame vóórdat de wereldweg k+1 probeert. Gevolg 1: waar de oude code kandidaat k+1 in de wereld zou nemen, komt nu kandidaat k+1 uit het eigen frame, precies de delen die de commit wil vermijden (heup/schouder open randen, plaatje 17). Dat is niet "alleen als de wereld mislukt". Gevolg 2: kosten kwadratisch, met `KANDIDATEN_MAX` 4 tot 4 + 4+3+2+1 = 14 snedes (elk tot 3 eps-pogingen) in plaats van 4. Gevolg 3: een kandidaat in de redding die op `te_dicht` stuit zet `cj_te_dicht_mm` op de bron; dat wordt niet teruggezet (alleen `cj_weigering`). Oplossing (aan de bouwer): in de redding geen vervolgwegen, bij `EIGEN_FRAME[0]` in de `voor is None`-tak meteen CANCELLED (geen `scharnier_buig`-recursie), de wereldweg doet zelf de volgende kandidaat met een eigen redding. | Feit (code), gevolg 1 vermoeden | hoog / midden | Toets op 4.2.23 met buig_om (scharnier_buig) waar kandidaat 1 overlapt: tel snedes en kijk of `cj_solver`-delen uit het eigen frame komen |
| R4 | **Haak 3 (geen eindstop) neemt ook een redding zonder eindstop aan.** In de redding staat `EIGEN_FRAME` aan, dus daar geeft `_eigen_frame_opnieuw` None bij `geen_stop` en loopt `execute` door tot FINISHED met "Hinge placed, but no end stop was found". De buitenste haak ziet FINISHED, ruimt de eigen (wereld)delen op en levert de eigen-frame-delen, ook zonder stop. Strijdig met de docstring en architectuur ("alleen een geslaagde redding telt"); geen winst voor de koper, wel de eigen-frame-delen met het bekende risico voor latere kogels, en dubbele tijd. Oplossing: in de redding bij `geen_stop` ruim_op en CANCELLED (of de buitenste haak alleen FINISHED accepteren als de nieuwe delen een stop hebben). | Feit | hoog | Cilinder/staaf waar ook het eigen frame geen stop geeft |
| R5 | Haak 3 draait terwijl de eerste delen nog in `cj_hulp` in de scene staan. Ik vond in de snijweg geen opzoeking over de hele scene (`te_dicht`, `afstand.scharnieren`, `kogel_van` kijken naar de bron; `figuur.py` 184 telt alleen nieuwe objecten met `cj_deel`, dat krijgen de oude delen nooit). Bij een geslaagde redding ruimt de buitenste `ruim_op(hulp)` ze daarna op; namen botsen niet (de oude delen zijn nog niet verhuisd). Wel twee keer de delen in het geheugen tegelijk. | Feit (gelezen), geheugen vermoeden | midden | |
| R6 | Recursie: `EIGEN_FRAME` gaat in `finally` terug, ook bij een uitzondering; binnen de redding geeft elke geneste `_eigen_frame_opnieuw` None. Geen hangende vlag, geen redding in een redding. Wel herhaalde reddingen over de wereldweg heen (zie R3). | Feit | hoog | |
| R7 | Stilte: `_Stil` vangt alle meldingen; bij een mislukte redding gaan ze weg en meldt de buitenste weg zijn eigen tekst (ERROR "no watertight parts" of "overlap"), dus `figuur.py` 160 (knie met de oude as) en "Skipped: ..." kiezen hetzelfde. `cj_weigering` wordt goed teruggezet (ook "was er niet"). ERROR plus FINISHED uit de redding: elke ERROR-tak in `execute` eindigt in CANCELLED, ook via de geneste `scharnier_buig`/ACHTER-recursie die het resultaat direct teruggeeft, dus doorgestuurde berichten bij FINISHED zijn INFO/WARNING. Geen RuntimeError via bpy.ops te verwachten. | Feit | hoog (op wat ik las) | |
| R8 | toets_poging2 test nog A1: met `EIGEN_FRAME` aan geen redding, dus precies 2 snedes, draaipunt 0,013 verder, zelfde stop; eisen niet versoepeld (zelfde `teller == 2`, 0,002, `TOL_GRADEN`), vlag in `finally` terug. De wereldweg met eps wordt niet meer apart getoetst, maar die regel is wiskundig de oude `frame_i` (R1). Er is geen toets die de reddingsweg zelf raakt (dat de redding liep, en dat een mislukte redding melding en `cj_weigering` terugzet); de stappen staaf/cilinder/figuur slagen alleen via de redding maar zeggen dat niet. | Feit | hoog | |
| R9 | Kosten op 4.2: elke snede die na alle pogingen mislukt, overlapt of geen stop geeft, snijdt nog een keer helemaal (tot 3 eps-pogingen plus beweegproef). Weigeringen vóór de snede (Tight, te dicht, bereid) kosten niets extra. Figure from rig op 4.2 wordt trager op figuren met veel mislukte plekken; met R3 erbij tot ±3,5 keer bij buig_om. | Vermoeden | midden | Duur van de e2e 4.2.23 in Actions tegen de run vóór 14 dec |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Toets niet versoepeld: in toets_poging2 alleen de vlag aan/uit en docstring (R8). | Feit | hoog | Tests niet aanpassen om te slagen |
| B2 | Architectuuralinea klopt met de code (wereld eerst, drie redenen, eigen frame, frame na poging 2/3, `_Stil`, `cj_weigering`, toets), behalve "alleen een geslaagde redding telt" (R4) en "Figure from rig kiest hetzelfde vervolg" bij buig_om (R3). | Feit | hoog | architectuur.md bijgewerkt |
| B3 | `scharnier.py` 559 regels (485 vóór 14 dec), ver boven ±400. | Feit | hoog | Bestanden onder ±400 regels |
| B4 | Cijfers (8 gewrichten, 0 FOUT) GEZIEN door de bouwer lokaal, niet door mij nagemeten; geen persoonsgegevens. | Feit | hoog | Eerlijk |

### Deel C
Interne code, geen klantbeeld. Voor de koper telt dat Figure from rig op 4.2 niet minder gewrichten geeft dan vóór 14 dec; R3 en R4 laten juist daar eigen-frame-delen binnen waar de wereld (later) wel slaagde of waar de redding niets wint.

### Moet (blokkeert akkoord)
1. R3: in de redding (`EIGEN_FRAME[0]`) geen `scharnier_buig`-kandidaten meer aflopen; bij `voor is None` meteen CANCELLED, zodat de wereldweg de volgende kandidaat neemt.
2. R4: een redding zonder eindstop niet als geslaagd tellen (in de redding bij `geen_stop` opruimen en CANCELLED).

### Kan (mag later)
- R8: een toets die de redding raakt: een mislukte redding laat melding en `cj_weigering` gelijk aan de wereldweg.
- R2: ook redden bij RuntimeError of los stuk op de laatste poging, als de CI daar 4.2-fouten toont.
- R9: duur van Figure from rig op 4.2.23 in Actions vergelijken.
- B3: snijlus en haken naar een eigen module, onder 400 regels.
- CI 4.2.23, 5.2.3 en 5.3.0 nalezen vóór uitbrengen.

## Nakeuring R3 en R4 (commit 1ad5f6688), 14 Dec 2026 17:57, dezelfde keurder
Wat ik keurde: `git show 1ad5f6688` (scharnier.py, alinea architectuur.md). Alleen code gelezen, geen Blender.
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | R3 opgelost: bij `voor is None` eerst `ruim_op(hulp)`, dan met `EIGEN_FRAME[0]` meteen CANCELLED, vóór `_eigen_frame_opnieuw` en de `scharnier_buig`-recursie. `me_bron` was daar al weg. De redding probeert dus alleen deze plek; de wereldweg neemt de volgende kandidaat met een eigen redding. Daarmee zijn ook de kwadratische kosten en het blijvende `cj_te_dicht_mm` uit de redding weg. | Feit | hoog |
| N2 | R4 opgelost: bij `geen_stop` in de redding `ruim_op(hulp)` en CANCELLED; de buitenste haak houdt dan zijn eigen wereld-delen en gaat verder zoals vóór 14 dec ("no end stop"-melding). | Feit | hoog |
| N3 | toets_poging2 zet zelf `EIGEN_FRAME` aan: gaf die snede overlap of geen stop, dan wordt het nu CANCELLED en dus FOUT in plaats van verborgen. Geen eis versoepeld. | Feit | hoog |
| N4 | Architectuuralinea aangevuld met R3 en R4; klopt met de code. | Feit | hoog |
| N5 | Kan: de ACHTER/TERUG-tak (knie haalt de stand niet) mag in de redding nog één keer de oude as proberen, in het eigen frame. Dat is dezelfde plek en geen kandidatenreeks; toetsen_knie_achter 0 FOUT (GEZIEN door de bouwer, niet door mij nagemeten). | Feit (code), uitslag GEZIEN bouwer | midden |

Moet: geen. Kan: N5, en uit de keuring hierboven een toets voor de reddingsweg, de duur op 4.2.23, 559 regels, en de CI (4.2.23, 5.2.3, 5.3.0) nalezen vóór uitbrengen.
