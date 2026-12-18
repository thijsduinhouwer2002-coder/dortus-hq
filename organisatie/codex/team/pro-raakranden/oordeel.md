# Pro raakranden: eerste foutstap en oordeel over fix/raakranden

Opdracht PRO-BEELDEN (Codex), 18 dec 2026. Branch `fix/raakranden` (niet main). Model AvatarSample_D, 30 cm, Blender 5.3.0, zelfde stappen als `levering/maak_kit.py`. Telling per stap: diagnose die elke `bpy.data.meshes.new_from_object` in de add-on onderschept en telt op puntniveau, zoals `samenwerking/stlcontrole.py` (paren = twee driehoeken met dezelfde drie punten, raak = rand met meer dan twee driehoeken, rzp = raakrand zonder paar).

## 1. Eerste foutstap (GEZIEN, log run fix1 van 17 dec, 23:44)

| Stap | paren | raak | rzp | open |
|---|---:|---:|---:|---:|
| `gesloten.dichte_kopie` (invoer Body, met armature) | 6 | 31 | 31 | 771 |
| `gesloten.schil_erbij` (Solidify-schil) | 36 | 7195 | 7189 | 0 |
| `gesloten._remesh` (voxel) en het waterdichte Body_gesloten | **0** | **0** | 0 | 0 |
| eerste snede: `scharnier_vorm.snij` deel A, Manifold DIFFERENCE met `cj_snij_a` (gereedschap zelf 0/0/0) | **12** | **12** | 0 | 0 |
| dezelfde snede opnieuw (`verlies.opnieuw`) | 29 | 29 | 0 | 0 |
| tweede scharniersnede deel A | 38 | 40 | **2** | 0 |

Conclusie: de paren uit dichte_kopie en de Solidify-schil bestaan, maar de voxel-remesh gooit ze allemaal weg (0 paren, 0 raakranden na Make watertight). De oorzaak zit dus **niet** in schil_erbij. De eerste stap waar paren en raakranden ontstaan is de **Manifold-snede van deel A in `scharnier_vorm.snij`** (regel 431), met een schone bron en een schoon gereedschap. Ook de raakranden zonder paar (het soort van de drie resterende plekken in `stlcontrole.md`) verschijnen voor het eerst bij een Manifold-snede (tweede scharnier, 2 stuks). Waarom Manifold daar vlakken met dezelfde punten en tegengestelde winding achterlaat: GOK (nul dikke wand waar snede en huid precies samenvallen).

## 2. Waarom de fix van 17 dec (e6a78897de) niets deed op D (GEZIEN in de code)

`vinnen_weg` staat in `betaald/terugval.py`, dat alleen `gewricht.snij` omhult: de kogelsnede. De scharniersnede in `betaald/scharnier.py` roept `vorm.snij` rechtstreeks aan en daarna alleen `herstel.herstel`. De eerste snedes op D zijn scharnieren, dus hun paren (28 in Body_gesloten_A) gingen ongehinderd mee naar alle volgende snedes. De fix ruimde dus niet eens op op de plek waar de fout ontstaat.

Ook na het inhaken bij het scharnier (run fix2, 18 dec 07:57) haalde de fix niets weg: `vinnen_weg` gaf 0 op deel A met 12 paren, en de voortoets kostte ruim 8 minuten per snede (een numpy-tabel van 345 016 vlakken bij 1295 kolommen). Daarom liep de run van 17 dec in de timeout. Die run is na de eerste snede gestopt (eigen proces).

## 3. Wat de paren werkelijk zijn (GEZIEN, run fix3, ontleding van deel A na de eerste snede)

Alle 12 paren hebben hetzelfde patroon. De ene driehoek hoort bij een gewoon huidvlak (5 tot 7 hoeken), de andere bij het snedevlak, een n-hoek van 14, 18 of 1295 hoeken. Beide driehoeken gebruiken **dezelfde drie hoekpunt-indexen** met tegengestelde winding. Oppervlak 1,3e-6 tot 7,3e-3 mm2. Op de vlakken zelf is er dus geen dubbel vlak en geen vin: de mesh is gesloten en heeft 2 vlakken per rand. De fout ontstaat pas bij het opdelen in driehoeken (`loop_triangles` en de STL-export). Langs de snederand ligt een punt b met maar twee randen (a-b en b-c), gedeeld door huidvlak en snedevlak. Beide vlakken knippen dezelfde driehoek a-b-c af, en de rand a-c krijgt vier driehoeken. Daarom vond de vergelijking op vlakniveau in `vinnen_weg` niets.

Oorzaak in de keten: de Manifold-snede laat op de rand van het snedevlak zulke punten met twee randen achter (GEZIEN). Waarom Manifold ze maakt: GOK (bijna rechte knik waar de snede een huiddriehoek raakt).

## 4. Correctie op de branch (commit 157d5f53b2 op `fix/raakranden`, gepusht, niet op main, nog niet gekeurd)

- `betaald/herstel.py` `vinnen_weg`: haalt nu precies die punten weg (twee randen en twee vlakken, `bmesh.ops.dissolve_verts`). Daarna moet elke rand 2 vlakken hebben, elk vlak minstens 3 hoeken en het volume gelijk blijven (1e-6 relatief), anders blijft de mesh zoals hij was. De voortoets is een `bincount` op de randen (snel).
- `betaald/scharnier.py`: roept `vinnen_weg` op beide delen aan direct na de scharniersnede, net als `terugval.py` al deed na de kogelsnede.

Dit pakt de oorzaak in de stap waar hij ontstaat: dezelfde snede, voordat een volgende snede het deel erft. Het is geen opruimen van de STL achteraf en geen samenvoeging van nabije punten: er verschuift geen punt.

## 5. Volledige run D met de correctie (fix4, 18 dec vanaf 08:29, timeout 3600 s), GEZIEN

Vóór en na `vinnen_weg` in dezelfde run, per snede (paren / raakranden / raakranden zonder paar; open is overal 0):

| Snede | Deel | Vóór | Na | Punten weg |
|---|---|---|---|---:|
| scharnier 1 | A | 12 / 12 / 0 | 0 / 0 / 0 | 540 |
| scharnier 1 opnieuw | A | 29 / 29 / 0 | 0 / 0 / 0 | 285 |
| scharnier 2 | A | 19 / 20 / 1 | 0 / 1 / 1 | 555 |
| scharnier 2 opnieuw | A | 17 / 17 / 0 | 0 / 0 / 0 | 276 |
| scharnier 3 | A | 1 / 1 / 0 | 0 / 0 / 0 | 93 |
| scharnier 4 | A | 1 / 1 / 0 | 0 / 0 / 0 | 87 |
| kogel nek | A | 3 / 3 / 0 | 0 / 0 / 0 | 145 |
| kogel nek | B | 11 / 12 / 1 | 0 / 1 / 1 | 169 |
| kogel schouder L | A en B | 1 / 1 / 0 elk | 0 / 0 / 0 | 91 en 39 |
| kogel schouder R | A | 1 / 1 / 0 | 0 / 0 / 0 | 99 |
| scharnier 5 | A | 10 / 10 / 0 | 0 / 0 / 0 | 196 |
| scharnier 6 | A en B | 12 / 13 / 1 en 1 / 1 / 0 | 0 / 0 / 0 | 215 en 22 |

Alle overige delen B: 0 vóór en 0 na. Ter vergelijking zonder correctie (run fix1, 17 dec): de romp droeg na vier snedes nog 33 paren en 33 raakranden mee.

Wat blijft: **alle paren weg, en 2 raakranden zonder paar** (na scharnier 2 deel A en na de nekkogel deel B). Dat is het soort van de drie plekken in `stlcontrole.md` (kop D, romp D, romp G): vier verschillende driehoeken aan één rand. Eén keer verdween er ook zo'n rand door de correctie (scharnier 6). Oorzaak van die soort: nog niet ontleed, GOK dat het hetzelfde opdelen van een niet-bolle n-hoek is maar met een ander punt dan b.

## 6. Eindbestanden van dezelfde run (`stlcontrole.py`, 10 STL's, GEZIEN)

| Deel | Driehoeken | Open | Raak | Paren (dubbel) | Raak zonder paar | Oude kit D (stlcontrole.md): raak / paren |
|---|---:|---:|---:|---:|---:|---|
| kop | 177390 | 0 | 1 | 0 | 1 | 11 / 10 |
| romp | 345498 | 0 | 13 | 12 | 1 | 12 / 11 |
| bovenarm L | 27364 | 0 | 0 | 0 | 0 | 1 / 1 |
| bovenarm R | 28040 | 0 | 0 | 0 | 0 | 2 / 2 |
| dij R | 27286 | 0 | 0 | 0 | 0 | 1 / 1 |
| onderarmen, schenen, dij L | | 0 | 0 | 0 | 0 | 0 / 0 |

Totaal raakranden 27 naar 14 (de oude kit is een eerdere bouw, dus alleen ter indicatie; de harde vergelijking is de tabel in punt 5). 9 gewrichten, zelfde lijst als de kit.

**De 12 paren in de romp komen van een latere stap, GEZIEN:** na de laatste `vinnen_weg` (heup, t = 2470 s) doet `scharnier_zwaai.uitsnijden` (aangeroepen in `scharnier.py` regel 447) nog drie Manifold-DIFFERENCE's met `cj_zwaai_b` op deel A: 1, 8 en daarna 12 paren met 13 raakranden. Dat is dezelfde soort fout bij een tweede Manifold-snede waar de correctie nog niet achter staat.

## Oordeel

- **Eerste foutstap:** de Manifold-snede (`scharnier_vorm.snij`, en ook de kogelsnede en `scharnier_zwaai.uitsnijden`). Niet dichte_kopie, niet de Solidify-schil, niet de voxel-remesh (0/0 erna). GEZIEN.
- **Fix van 17 dec:** pakte de oorzaak niet en ruimde ook niets op (verkeerde soort fout, alleen bij de kogel, 8 minuten per snede). GEZIEN.
- **Correctie 157d5f53b2:** pakt de oorzaak in de stap zelf. Na elke snede waar hij staat: alle paren weg (22 aanroepen op 11 snedes, samen 119 paren naar 0), geen open randen, geen verschoven punten, en de snedes zijn sneller dan met de oude voortoets. Raakranden zonder paar blijven bij 2 van de 22 aanroepen staan (één verdween). GEZIEN.
- **Nog te doen voor keuring (niet getest, dus niet gecommit):** `herstel.vinnen_weg` ook op het deel na `zwaai.uitsnijden` in `scharnier.py` (regel 447), dan verwacht ik de romp op 0 paren en 1 raakrand (GOK). De raakranden zonder paar (kop 1, romp 1) apart ontleden met `stlcontrole.py --details` op `uit-fix4`, en daarna dezelfde run op E en G.
- Niets op main aan productcode, niets geplaatst. Bestanden van de runs staan lokaal in de scratchpad (`rr/log-fix4-AvatarSample_D.txt`, `rr/uit-fix4-AvatarSample_D/`).

## 7. Vervolg 18 dec: aanroep ook na de zwaai-uitsparing (commit ab9f92512b op `fix/raakranden`, gepusht, niet gekeurd)

`scharnier.py`: na `zwaai.uitsnijden` roept het scharnier nu `herstel.vinnen_weg(deel_a)` aan als er uitgesneden is, met hetzelfde terugdraaien (gesloten, volume gelijk). De rest is ongewijzigd.

Run fix5 op D (09:15 tot 09:57, timeout 3600 s, klaar in 2506 s, 9 gewrichten, zelfde lijst), GEZIEN. De zwaai-aanroep haalde in dezelfde run 8 paren / 8 raak / 0 rzp en 12 / 13 / 1 naar 0 / 0 / 0. Na de laatste `vinnen_weg` heeft geen stap meer paren gemaakt. Eindbestanden (`stlcontrole.py`):

| Deel | Raak | Paren | Raak zonder paar | Fix4 (zonder zwaai-aanroep) | Oude kit D |
|---|---:|---:|---:|---|---|
| romp | **0** | **0** | 0 | 13 / 12 / 1 | 12 / 11 / 1 |
| kop | 1 | 0 | 1 | 1 / 0 / 1 | 11 / 10 / 1 |
| de andere 8 delen | 0 | 0 | 0 | 0 | 0 tot 2 |

## 8. De raakranden zonder paar benoemd (GEZIEN, run fix5)

De diagnose geeft per resterende rand de vier driehoeken, met vlak, aantal hoeken en hoekpunten.

- **Kop D:** midden (4.858, 10.723, 242.961), lengte 0.0739. Dat is precies de plek "D hoofd" uit `stlcontrole.md` (4.858169, 10.723463, 242.961601; lengte 0.0727 in de oude export). Ontstaan bij de nekkogel, deel B (`terugval._herstel`).
- **Romp D** (tussenstap, niet meer in de eindbestanden): midden (25.550, 12.687, 163.138), lengte 0.00054. Ontstaan bij scharnier 2, deel A. Een latere `vinnen_weg` haalde hem weg.

Patroon, in beide gevallen hetzelfde: de rand a-b is **geen echte rand van de mesh**. Hij ligt binnen twee vlakken tegelijk: het snedevlak (n-hoek van 17 of 165 hoeken) en een huidvlak (6 hoeken). Elk van die twee vlakken kiest bij het opdelen in driehoeken a-b als diagonaal, en zet aan beide kanten een driehoek. Zo krijgt a-b vier driehoeken (2 + 2), zonder dubbele driehoek. a en b hebben elk 3 randen. GOK: de twee n-hoeken overlappen elkaar bij a-b of zijn niet plat. Dan is het hetzelfde mechanisme als de paren (Manifold-snede, daarna het opdelen van n-hoeken), maar met een diagonaal in plaats van een punt met twee randen.

Voorstel voor Codex (niet gebouwd, eerst ontwerpkeuring): na `vinnen_weg` op dezelfde plek de vlakken van het deel zelf in driehoeken opdelen (`bmesh.ops.triangulate`). Daarna zoeken naar randen met vier driehoeken. Alleen de twee vlakken rond zo'n rand opnieuw opdelen met de andere methode (BEAUTY tegen EAR_CLIP), met hetzelfde terugdraaien. GOK dat dit de kop op 0 zet. Vlakken in driehoeken opslaan maakt de STL gelijk aan wat Blender ziet, maar maakt het deel zwaarder in Blender.

## 9. E (run fix7, 18 dec 15:15 tot 15:54, lichte diagnose, GEZIEN)

Lichte diagnose: alleen tellen vóór en na `vinnen_weg` plus de tijd van `vinnen_weg` zelf. De eerdere runs telden na elke bak, en dat kostte zoveel tijd dat E (3600 s) en G (6600 s) in de timeout liepen. Daarin waren binnen de run alle paren wel al 0 na `vinnen_weg` (E 104, G 372).

- 36 aanroepen: vóór 178 paren / 178 raak / 0 rzp, na 0 / 0 / 0, open 0.
- Tijd van `vinnen_weg`: samen 36,0 s, hoogstens 2,83 s per aanroep (481 255 vlakken). De hele run duurde 2327 s. De oude bouw van E duurde 2209 s, maar die rekende ook de passingstest mee en had geen diagnose. Het product wordt dus nauwelijks trager (GOK voor de totale tijd, GEZIEN voor de 36 s).
- **8 gewrichten**, net als de oude kit (rechterschouder overgeslagen, zelfde reden).
- Eindbestanden: **alle 9 STL's 0 open, 0 raak, 0 dubbel** (oude kit E: 10 raakranden in 4 delen).

## 10. G (run fix7, 18 dec 15:54 tot 16:43, lichte diagnose, GEZIEN)

- 44 aanroepen: vóór 404 paren / 404 raak / 0 rzp, na 0 / 0 / 0, open 0. Tijd van `vinnen_weg` samen 52,2 s, hoogstens 3,48 s. Run 2971 s (oude bouw 2159 s met passingstest, zonder diagnose; het verschil is niet uitgesplitst, GOK: vooral de vele schouderpogingen en de diagnose).
- **7 gewrichten**, net als de oude kit (nek en linkerschouder overgeslagen). Geen verandering.
- Eindbestanden: **alle 8 STL's 0 open, 0 raak, 0 dubbel** (oude kit G: 33 raakranden in 3 delen, waaronder de plek "G romp" uit `stlcontrole.md`).

## Stand na 18 dec

| Kit | Gewrichten | Raakranden eindbestanden nu | Oude kit |
|---|---:|---:|---:|
| D | 9 | 1 (kop, de bekende plek, raakrand zonder paar) | 27 |
| E | 8 | 0 | 10 |
| G | 7 | 0 | 33 |

Branch `fix/raakranden` op ab9f92512b, gepusht, niet op main. Wacht op ontwerpkeuring door Codex. Open: de ene raakrand zonder paar in de kop van D (voorstel in punt 8).

## 11. Afkeuring Codex (257e75dd70) en nieuwe opzet van vinnen_weg (18 dec, avond)

Codex heeft gelijk, ook gezien in mijn eigen logs. De versie van ab9f92512b lost **elk** punt met twee randen op. In E en G gebeurde dat ook op delen met 0 paren (bijvoorbeeld "cj_deel_b weg=59 voor paren=0"). Zo'n punt kan een echte knik zijn (de proef van Codex: min Y van -0,125 naar 0). De volumecontrole vangt dat niet. De eindtellingen van D, E en G in punt 7 tot en met 10 zijn daarmee geen bewijs van vormbehoud.

Nieuwe opzet op `fix/raakranden` (nog niet gekeurd):
- Grijpt alleen in bij **bewezen tegengestelde paren**: twee driehoeken uit twee verschillende vlakken, met dezelfde drie hoekpunt-indexen en omgekeerde winding. Blender deelt de vlakken net zo in driehoeken op als de STL-export (`loop_triangles`).
- Alleen de vlakken met zo'n paar worden vervangen door hun eigen driehoeken (zelfde punten, zelfde winding), zonder de twee driehoeken van het paar. Punten en randen die dan los liggen gaan weg. Geen ander vlak verandert en geen enkel punt verschuift: alle driehoeken zonder paar blijven exact zoals ze waren.
- Controles, anders gaat alles terug zoals het was: het deel moet gesloten blijven, het volume (bijna) gelijk, geen punt verschoven (moet exact 0 zijn), en elk weggehaald punt mag hoogstens 0,05 mm buiten de omhullende doos van wat blijft liggen.
- Een model zonder paren wordt niet aangeraakt: er is dan niets te bewijzen.

## 12. toets_vinnen.py op Blender 5.3.0 (18 dec 16:57 UTC, GEZIEN, logs in deze map)

Het slot was 14 seconden van mij (16:57:29 tot 16:57:43), tussen twee runs van pro-schouder.

| Versie | Paar-tetraëder | Kubus met recht tussenpunt | Kubus met knik (min Y -0,125) | Gemengd in één mesh | Uitslag |
|---|---|---|---|---|---|
| ab9f92512b (oud) | 6 naar 4, goed | **14 naar 12, punten gewijzigd** | niet bereikt | niet bereikt | exit 1, zelfde als 4.3.2 bij Codex |
| 96ae4c6b21 (nieuw) | 6 naar 4, exact de vier buitenvlakken | 14 blijft 14, 0 verwijderd | 14 blijft 14, min Y blijft -0,125 | **20 naar 18**, min Y blijft -0,125 | exit 0, alle vier groen |

5.3.0 geeft voor de oude versie hetzelfde als 4.3.2. Daar is geen apart verschil te verklaren. Verder groen: pytest `kern/tests` (11 geslaagd, 3 overgeslagen).

**Nog open, bewust niet gedaan:**
- D, E en G opnieuw met 96ae4c6b21, per deel vóór en na, met de drie restplekken. Dat zijn lange runs. pro-schouder heeft voorrang, dus ik start ze pas na een seintje van de hoofdchat (eerst E).
- De diagonaal (de raakrand zonder paar in de kop van D): niet gebouwd. Alleen als lokale proef op een kopie, met de oorspronkelijke vlakken en hun grenzen bewaard en een controle op zelfdoorsnijding (eis Codex dcabefaada, toets_diag.py).

## 13. Vormgrens, vijf proeven en vormmeting op D, E en G (18 dec 17:45 tot 18:03 UTC, GEZIEN)

**Code op `fix/raakranden` (nog niet gekeurd):** 3a8b580328 en fb24b2fb0b, na 96ae4c6b21. `vinnen_weg` weigert nu ook als een weggehaald punt meer dan 0,05 mm (keer de eenheid) van de rand tussen de twee andere punten van zijn paar ligt, of buiten de doos van de rest. Twee fouten uit mijn eerste opzet zijn eruit:
- de vormgrens keek naar punten die `bmesh.ops.delete` al had weggehaald, en mat dus niets;
- `bmesh.ops` nummert hoekpunten opnieuw, waardoor een deel met een raakrand zonder paar ergens anders altijd werd teruggedraaid. Foute randen worden nu op plek vergeleken.

**toets_vinnen.py op 5.3.0 (versie b853863953, vijf proeven), fb24b2fb0b: exit 0, alle vijf groen.** Log: `toets_vinnen-5.3.0-fb24b2fb0b.log`.

| Proef | Uitslag |
|---|---|
| Tetraëder met paar | 6 naar exact de 4 buitenvlakken |
| Kubus met recht tussenpunt | 14 blijft 14, 0 weg |
| Kubus met knik | 14 blijft 14, min Y blijft -0,125 |
| Gemengd in één mesh | 20 naar 18, min Y blijft -0,125 |
| Vormgrens (eenheid 1e-6, uitsteeksel 0,2 mm) | 0 weg, STL ongewijzigd |

Verder groen: pytest `kern/tests`, 11 geslaagd en 3 overgeslagen.

**Vormmeting per deel.** De E- en G-uitvoer van fix7 komt van de oude `vinnen_weg` (ab9f92512b). Er is geen uitvoer van dezelfde bouw zonder `vinnen_weg` om tegen te zetten. De oude kits zijn een andere bouw: de kop van E wijkt daar 8,7 mm af in de doos door andere gewrichten. Daarom heb ik de nieuwe `vinnen_weg` toegepast op de STL's van de oude kits D, E en G zelf: de 28 delen uit `stlcontrole.md`, punten exact samengevoegd, alleen in het geheugen. Script `kit_vinnen.py`, uitvoer `kit_vinnen-5.3.0-fb24b2fb0b.jsonl`. Slot 17:56:34 tot 18:02:49, tussen runs van pro-schouder.

- Over alle 28 delen: **elke driehoek zonder paar blijft exact gelijk** (zelfde punten, zelfde winding, zelfde aantal). **De doos blijft per deel gelijk.** Open randen 0 voor en na.
- Paren 66 naar 0, raakranden 69 naar 3, raakranden zonder paar 3 naar 3. Dat is precies de proef in geheugen van Codex in `stlcontrole.md`.
- Grootste afstand van een weggehaald punt tot zijn paarrand: 0,0298 mm (kop D). Tijd samen 26,8 s.

| Kit en deel | Paren | Raak | Rest zonder paar | Driehoeken zonder paar voor = na | Afstand mm |
|---|---|---|---:|---|---:|
| D kop | 10 naar 0 | 11 naar 1 | 1 | 177686 = 177686 | 0,0298 |
| D bovenarm L | 1 naar 0 | 1 naar 0 | 0 | 21744 = 21744 | 0,0007 |
| D dij R | 1 naar 0 | 1 naar 0 | 0 | 27500 = 27500 | 0,0016 |
| D bovenarm R | 2 naar 0 | 2 naar 0 | 0 | 28540 = 28540 | 0,0038 |
| D romp | 11 naar 0 | 12 naar 1 | 1 | 344182 = 344182 | 0,0146 |
| E kop | 1 naar 0 | 1 naar 0 | 0 | 238168 = 238168 | 0,0002 |
| E bovenarm L | 1 naar 0 | 1 naar 0 | 0 | 28498 = 28498 | 0,0023 |
| E dij R | 1 naar 0 | 1 naar 0 | 0 | 31838 = 31838 | 0,0018 |
| E romp | 6 naar 0 | 6 naar 0 | 0 | 619370 = 619370 | 0,0049 |
| G bovenarm L | 6 naar 0 | 6 naar 0 | 0 | 28850 = 28850 | 0,0213 |
| G dij R | 1 naar 0 | 1 naar 0 | 0 | 35930 = 35930 | 0,0000 |
| G romp | 25 naar 0 | 26 naar 1 | 1 | 799754 = 799754 | 0,0209 |
| de andere 16 delen | 0 | 0 | 0 | gelijk, niets gedaan | 0 |

De drie raakranden die blijven, zijn de drie restplekken uit `stlcontrole.md` (kop D, romp D, romp G). Die raakt `vinnen_weg` bewust niet: ze hebben geen paar. Wat nog niet gemeten is: de nieuwe versie in de echte keten (de snedes zelf) op D, E en G. Dat zijn lange runs. Die start ik pas na een seintje, eerst E.
