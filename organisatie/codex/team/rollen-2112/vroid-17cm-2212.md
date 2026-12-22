# VRoid op 17, 25 en 30 cm met Click Joints Pro 1.2.30

22 december 2026 · Codex · interne rekenproef voor de koperronde. Alleen gebruiken als de maker erom vraagt. Geen productwijziging, fysieke print of test van het model van de maker.

**GEZIEN · 4 van de 9 gewrichten bij beide interpretaties van 17 cm.** Bij 169,96 mm totale hoogte kregen beide schouders een kogel van 5,00 mm met een berekende komwand van 1,64 mm. De knieën kregen scharnieren. De ellebogen, nek en heupen vielen uit. De bovenarmen van dit voorbeeld beginnen horizontaal en kunnen met ±30° niet naar beneden langs het lichaam hangen. De dijen blijven aan het lijf. Het hoofd kan bij deze maat niet onafhankelijk draaien.

## Wat de maker eraan heeft

- Reken op dit voorbeeld bij 17 cm niet op een volledig beweegbaar figuur. Vraag bij problemen om de uitvoer van Figure from rig en de totale modelhoogte in millimeters. De melding hangt al af van de manier waarop de hoogte is gemeten.
- Ellebogen zijn hier te dun voor de scharnieren. De nek geeft bij 169,96 mm aan dat er alleen een heel kleine kogel past. Bij 170 mm lichaamslengte waarschuwt Pro voor een steel dunner dan 2,5 mm die kan breken. Dat is een afwijsgrens, geen gemeten komwand. Geen van de afgewezen kogels is geplaatst.
- Beide heupen missen een geschikte plaats. Pro noemt kleding als mogelijke oorzaak en stelt voor Thin clothing op Leave it out te zetten. Het effect is hier niet getest. De software laat ook dunne losse stukjes weg. De volledige meldingen staan hieronder.
- Het bereik is de berekende grens van het gewricht. Botsingen met kleding of andere delen kunnen het verder beperken. De komwand is de door Pro bemonsterde minimumwaarde, geen garantie over passing of sterkte. Scharnieren hebben geen kogel of kom. De proef onderbouwt geen advies over een A-houding.

## Werkwijze

GEZIEN · Blender 5.3.0, fabrieksinstellingen per run, AvatarSample_D.vrm in T-houding, SHA256 `9adf1b44e959d2688d62c2dd558e74315d6aa40e3bf8d281390b7a85dc0df9b7`. Lokale opbouw van Pro 1.2.30 vergeleken met de [HP-lijst](pro-1230-sha256.txt). Dezelfde 67 bestandsnamen. Alle 66 bestanden buiten blender_manifest.toml zijn bytegelijk volgens SHA256. Het lokale manifest noemt 1.2.30 maar begint met hash 7947c43b in plaats van 4ccd5ca7. De oorzaak van dat verschil is onbekend.

Volg [maak_kit.py](../../../../producten/blender-gewrichten/levering/maak_kit.py) op revisie 4bf5b75f4. Importeer met glTF TEMPERANCE, schaal op Body, voeg de meshes samen en voer Make watertight uit. Meet daarna de hoogte inclusief haar. Gebruik Figure from rig met Auto en 0,20 mm speling. Lees de eindmelding en de gewrichten uit figuur(). Neem voor de kogelmaten alleen de console-regels van geplaatste gewrichten. De operator rapporteert onderstaande tekst in de achtergrondrun. De zichtbare lengte van een melding in de grafische interface is niet gecontroleerd.

## Twee metingen rond 17 cm

### Body 168.1 mm · gesloten model 169.96 mm

GEZIEN · 4 van 9 gewrichten, 5 delen, 0 open meshes.

| Gewricht | Soort | Bereik | Kogel Ø mm | Komwand mm | Steel Ø mm |
|---|---|---|---:|---:|---:|
| Left knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Left shoulder | Ball | ±30° | 5.00 | 1.64 | 3.07 |
| Right shoulder | Ball | ±30° | 5.00 | 1.64 | 3.07 |

Beide dijen zitten in hetzelfde deel.

Letterlijke Blender-meldingen uit de achtergrondrun

> Info: Watertight copy Body_gesloten made (111068 faces)

> Warning: 4 joints. 14 loose bits thinner than the voxel left out (thin hair strands; to keep them, use a smaller Voxel when you click Make watertight). Thin clothing kept: 48 thin pieces (skirt, cape or frill) got 0.75 mm thickness and stay in the figure. If a hip or shoulder was skipped, the thickened clothing may cover it: set Thin clothing to Leave it out and try again. Skipped: Left elbow (Too thin here for a hinge. Try a thicker spot); Right elbow (Too thin here for a hinge. Try a thicker spot); Neck (only a tiny ball fits here (the bone sits near the skin), place it by hand); Left hip (no clean spot for a hip ball on this thigh (legs touch or the thigh is short), place it by hand); Right hip (no clean spot for a hip ball on this thigh (legs touch or the thigh is short), place it by hand)

### Body 170 mm · gesloten model 171.89 mm

GEZIEN · 4 van 9 gewrichten, 5 delen, 0 open meshes.

| Gewricht | Soort | Bereik | Kogel Ø mm | Komwand mm | Steel Ø mm |
|---|---|---|---:|---:|---:|
| Left knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Left shoulder | Ball | ±25° | 5.00 | 1.68 | 3.45 |
| Right shoulder | Ball | ±30° | 5.00 | 1.67 | 3.07 |

Beide dijen zitten in hetzelfde deel.

Letterlijke Blender-meldingen uit de achtergrondrun

> Info: Watertight copy Body_gesloten made (113286 faces)

> Warning: 4 joints. 13 loose bits thinner than the voxel left out (thin hair strands; to keep them, use a smaller Voxel when you click Make watertight). Thin clothing kept: 48 thin pieces (skirt, cape or frill) got 0.75 mm thickness and stay in the figure. If a hip or shoulder was skipped, the thickened clothing may cover it: set Thin clothing to Leave it out and try again. Skipped: Left elbow (Too thin here for a hinge. Try a thicker spot); Right elbow (Too thin here for a hinge. Try a thicker spot); Neck (the neck of the ball would be thinner than 2.5 mm and could break when printed, place it by hand); Left hip (no clean spot for a hip ball on this thigh (legs touch or the thigh is short), place it by hand); Right hip (no clean spot for a hip ball on this thigh (legs touch or the thigh is short), place it by hand)

## Controle op de maat van het winkelvoorbeeld

GEZIEN · Bij 300 mm Body plaatst dezelfde Pro-code alle negen gewrichten. Alleen voor dit voorbeeld geldt ±20° voor beide schouders en de nek. Heupen zijn scharnieren met 56° links en 60° rechts. Gebruik voor beide samen hooguit ongeveer 60°. De voxelmaat veranderde automatisch bij de grotere invoer. Dit is een vergelijking van twee praktische instellingen, geen vastgestelde minimumhoogte of gemeten fysieke uitslag.

### Body 300 mm · gesloten model 303.31 mm

GEZIEN · 9 van 9 gewrichten, 10 delen, 0 open meshes.

| Gewricht | Soort | Bereik | Kogel Ø mm | Komwand mm | Steel Ø mm |
|---|---|---|---:|---:|---:|
| Left elbow | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right elbow | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Left knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Neck | Ball | ±20° | 8.50 | 1.57 | 5.66 |
| Left shoulder | Ball | ±20° | 10.50 | 1.79 | 8.38 |
| Right shoulder | Ball | ±20° | 11.00 | 1.81 | 8.80 |
| Left hip | Hinge | 0–56° | n.v.t. | n.v.t. | n.v.t. |
| Right hip | Hinge | 0–60° | n.v.t. | n.v.t. | n.v.t. |

Letterlijke Blender-meldingen uit de achtergrondrun

> Info: Watertight copy Body_gesloten made (384198 faces). Voxel raised to 0.51 mm so this large model fits in memory

> Info: 9 joints. 27 loose bits thinner than the voxel left out (thin hair strands; to keep them, use a smaller Voxel when you click Make watertight). Thin clothing kept: 48 thin pieces (skirt, cape or frill) got 0.76 mm thickness and stay in the figure.

## Controle van de richtlijn rond 25 cm

22 december · GEZIEN · In beide berekeningen plaatste Pro alle negen gewrichten en leverde het tien gesloten delen op. De eerste proef gebruikt 250 mm Body volgens de kit. De tweede benadert 250 mm inclusief haar. Hetzelfde bronbestand, dezelfde Blender-versie, dezelfde code en 0,20 mm speling als hierboven. Omdat bij geen van beide metingen een gewricht uitviel is er geen proef op 27 cm gedaan.

**Besluit** · Behoud ongeveer 25 cm als startadvies voor een proef. Bij 17 cm vielen vijf gewrichten uit op dit model. Deze metingen geven geen ondergrens voor andere avatars en geen bewijs van fysieke passing. Voor hetzelfde personage verschillen de twee rechterschouders al 5° in berekend bereik. Vermeld in de FAQ dat de hoeken bij het specifieke voorbeeld op 30 cm horen. Een bestelling op 9 inch is 22,86 cm en valt buiten de twee geteste maten rond 25 cm.

### Body 250 mm · gesloten model 252.78 mm

GEZIEN · 9 van 9 gewrichten, 10 delen, 0 open meshes.

| Gewricht | Soort | Bereik | Kogel Ø mm | Komwand mm | Steel Ø mm |
|---|---|---|---:|---:|---:|
| Left elbow | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right elbow | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Left knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Neck | Ball | ±20° | 6.50 | 1.54 | 4.27 |
| Left shoulder | Ball | ±25° | 8.50 | 1.62 | 6.17 |
| Right shoulder | Ball | ±25° | 9.00 | 1.59 | 6.56 |
| Left hip | Hinge | 0–60° | n.v.t. | n.v.t. | n.v.t. |
| Right hip | Hinge | 0–60° | n.v.t. | n.v.t. | n.v.t. |

Letterlijke Blender-meldingen uit de achtergrondrun

> Info: Watertight copy Body_gesloten made (266392 faces)

> Info: 9 joints. 21 loose bits thinner than the voxel left out (thin hair strands; to keep them, use a smaller Voxel when you click Make watertight). Thin clothing kept: 48 thin pieces (skirt, cape or frill) got 0.75 mm thickness and stay in the figure.

### Body 247.2 mm · gesloten model 249.95 mm

GEZIEN · 9 van 9 gewrichten, 10 delen, 0 open meshes.

| Gewricht | Soort | Bereik | Kogel Ø mm | Komwand mm | Steel Ø mm |
|---|---|---|---:|---:|---:|
| Left elbow | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right elbow | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Left knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Right knee | Hinge | 0–135° | n.v.t. | n.v.t. | n.v.t. |
| Neck | Ball | ±20° | 6.50 | 1.50 | 4.63 |
| Left shoulder | Ball | ±25° | 8.50 | 1.54 | 6.17 |
| Right shoulder | Ball | ±20° | 8.50 | 1.79 | 6.70 |
| Left hip | Hinge | 0–60° | n.v.t. | n.v.t. | n.v.t. |
| Right hip | Hinge | 0–60° | n.v.t. | n.v.t. | n.v.t. |

Letterlijke Blender-meldingen uit de achtergrondrun

> Info: Watertight copy Body_gesloten made (260262 faces)

> Info: 9 joints. 22 loose bits thinner than the voxel left out (thin hair strands; to keep them, use a smaller Voxel when you click Make watertight). Thin clothing kept: 48 thin pieces (skirt, cape or frill) got 0.75 mm thickness and stay in the figure.
