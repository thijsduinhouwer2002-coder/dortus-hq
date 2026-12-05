# Keuring Click Joints Pro, VRoid met haar na #921, 5 dec 2026, Daan
Wat ik keurde: commit 52eb52a op main (rig.snipper_tekst, CHANGELOG, KAART), logs van e2e 47519926793 (jobs 5.2.3, 5.3.0, 4.2.23, gehaald met gh api). Issue #930.
Akkoord: nee (meldtekst en cijfers goed; de klanttekst belooft meer dan 4.2 doet)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Cijfers haartoets kloppen met de logs: 5.3.0 3:12.39 en 3.371.644 KB; 5.2.3 3:01.55 en 3.366.464 KB; 4.2.23 5:15.10 en 3.931.816 KB (onder 4 GiB = 4.194.304 KB). | feit (GEZIEN, log) | hoog | |
| A2 | "Helemaal groen, beide KLAAR 0 FOUT" klopt letterlijk, maar onder Blender 5.3 zijn de toetsen alleen log (`streng = bpy.app.version >= (5, 3, 0)`), en op **4.2.23 staan er NIET-regels**: haartoets 8 van 9 (Neck overgeslagen: "the cut gave no watertight parts here"), heuptoets zonder haar **7 van 9** (Left shoulder en Left hip overgeslagen). 5.2.3 en 5.3.0: 9 van 9. | feit (GEZIEN, log job 145673752683 en 145673752561) | hoog | log |
| A3 | Nieuwe e2e 47525187736 voor 52eb52a was om 14:39 nog niet klaar (alle drie jobs nog niet begonnen of bezig). De toets die de meldzin eist is dus nog niet op de runner gezien, alleen lokaal 4.2.23. | feit | hoog | uitslag van de run |
| A4 | Meldtekst: "9 joints. 717 loose bits thinner than the voxel left out (a thin skirt or frill: give it thickness or lower the voxel to keep it)." Eerlijk, zegt wat er mis is en wat je kunt doen. Het veld heet in het paneel "Voxel (mm)", dus "the voxel" is te vinden. | feit | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **CHANGELOG (klanttekst): "all 9 joints are placed"** zonder Blender-versie. Op 4.2.23 is dat 8 (met haar) of 7 (zonder haar). De winkel zegt "Blender 4.2 or newer, tested on 4.2 LTS". | feit | hoog | beloof nooit meer dan getest is |
| B2 | Hetzelfde staat al **live** in "What's new in 1.2.15": "Tested on one VRoid sample avatar at 300 mm: all 9 joints" (curl Gumroad 5 dec 14:40). Op 4.2.23 geeft die heuptoets 7 van 9. | feit | hoog | idem |
| B3 | KAART noemt "e2e groen op 4.2, 5.2 en 5.3" zonder de NIET-regels op 4.2. Wie dat leest denkt dat 4.2 alles haalt. | feit | hoog | eerlijk |

## Deel C: wat vindt de koper ervan?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | "717 loose bits" klinkt als een fout, en "left out" staat ver van het onderwerp. | Kan: "Left out 717 tiny loose pieces thinner than Voxel (mm), often a thin skirt or frill. Give it thickness, or lower Voxel (mm) to keep it." | klein |
| C2 | Een koper op 4.2 met een VRoid-avatar krijgt nu een kale schouder of nek, wel met nette reden in de lijst. Dat is eerlijk in de add-on, maar de winkel doet alsof alles werkt. | zie Moet | klein (tekst) |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | melding helder, beeld ongewijzigd en eerder gekeurd (#921) |
| Zou ik het kopen? | 7 | als 4.2-gebruiker voel ik me bedrogen bij 7 van 9 na "all 9 joints" |
| Thijs trots? | 7 | een terugbetaling of slechte review op 4.2 is het risico niet waard voor één zin |

## Moet
- **M1 (B1, B2):** in de CHANGELOG van deze versie en in de volgende "What's new" (ook de 1.2.15-regel op Gumroad, Superhive, BOOTH bij de volgende plak): "all 9 joints on Blender 5.2 and 5.3; on 4.2 LTS one or two joints (neck, a shoulder or a hip) can be skipped, with the reason in the list". Of 4.2 repareren tot 9 van 9 en de toets op 4.2 streng zetten. Kies één; tekst is de snelle weg.
- **M2 (B3, A3):** KAART: "groen" met "op 4.2 alleen log: 8 en 7 van 9". En e2e 47525187736 groen laten zien voor 52eb52a.

## Kan
- K1: C1 (meldzin).
- K2: Neck op 4.2 met haar: de reden noemt al "use a newer Blender such as 5.2"; prima zo.

Nakeuring: alleen M1 en M2.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
