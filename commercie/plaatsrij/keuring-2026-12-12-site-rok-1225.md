# Keuring site-tekst rok 1.2.25, za 12 dec 2026, keurder (aparte agent)
Wat ik keurde: `git -C dortus-site diff` (9 pagina's, niet live), schermbeeld `dortus-uitgaven/concurrentie/2026-12-12/mail-betaling/lokaal-vroid-vrm-1225-crop.png`, bron `producten/blender-gewrichten/winkel/plak-1.2.25.md`
Akkoord: nee (twee kleine Moet-punten, alleen tekst; daarna nakeuring van die twee punten)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De oude zin "can be lost" is op alle 9 plekken weg (EN 8, JA 2 inclusief index). | feit | hoog | diff |
| A2 | 0,75 mm op 30 cm, rok blijft in de delen, twee kleine sneden in de voorzoom door de heupgewrichten op de VRoid-voorbeeldavatar, keuze Leave it out onder Thin clothing: klopt met de bron (Tests en Gumroad-blok). | feit | hoog | plak-1.2.25.md |
| A3 | Haar: de tekst belooft geen dikte voor haar ("For hair ... a Solidify modifier by hand still works"). Goed. Ribbons: in de MMD-lijst staan "ribbons" naast haar en rok; Pro geeft alle dunne vellen dikte maar vellen kleiner dan ±9 mm gaan weg. De tekst belooft niets over linten, dus geen fout. | feit | midden | bron, regel over vellen < 9 mm |
| A4 | **Moet 1.** In de drie gidsen staat nu: "They have no thickness, so a printer cannot print them. For thin clothing such as a skirt, Click Joints Pro 1.2.25 does this for you." Direct na "a printer cannot print them" leest "does this for you" als: Pro maakt de rok printbaar. De bron zegt juist: niet beweren dat een rok nu goed printbaar is (0,75 mm is dun voor FDM, niet geprint). Ook verwijst "this" nergens naar (de oude zin "Add a Solidify modifier" is weg). | feit | hoog | bron "Niet beweren" |
| A5 | **Moet 2.** Op het schermbeeld staat de figuur in een kort broekje, zonder rok (1.2.21 verloor de rok). Het bijschrift zegt nu "thin clothing such as a skirt ... stays in the parts" naast een beeld zonder rok. "These images come from an older version" is eerlijk maar te vaag: de lezer snapt niet dat juist de rok op dit beeld ontbreekt en denkt dat de rok die "blijft" dit broekje is. Zeg het met zoveel woorden. | feit (beeld zelf bekeken) | hoog | Read op het schermbeeld |
| A6 | Algemene zin "Since Pro 1.2.25, thin clothing such as a skirt gets a little thickness and stays in the parts" (avatar/index en JA index) past bij de goedgekeurde winkeltekst ("Skirts are no longer lost"); er staat niet "every VRoid", en "Every avatar is different" volgt. Mag. | feit | midden | Gumroad-blok in de bron |
| A7 | 9 van 9 op D blijft waar in 1.2.25 (bron: 9 van 9 na de nekfix), dus het oude cijfer uit 1.2.21 is niet misleidend. | feit | hoog | bron Tests |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen capes, geen v1.3-functies, geen "print tested", geen "we printed", nooit "not print tested", geen AI. "Renders in Blender, not prints" blijft staan; dat is eerlijk en geen verboden zin. | feit | hoog | harde regel 5, bron |
| B2 | Geen gedachtestreepjes in EN of JA (〜 in 0〜135度 is een bereik, bestond al). | feit | hoog | regel 8 |
| B3 | Japans is beleefd (です/ます), natuurlijk: "厚みのない服には少しだけ厚み…が付き、パーツに残ります", "前の裾に小さな切れ込みを2か所作ります". Goed. | feit | midden | |
| B4 | Geen persoonsgegevens. | feit | hoog | regel 2 |

## Deel C (kort, alleen tekst)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Duidelijk voor een koper? | 7 | Na Moet 1 en 2: 8. Het bijschrift is lang (± 110 woorden) maar leest logisch; het nieuwe deel is één heldere stap. |
| Zou ik het kopen hierop? | 8 | "Skirt stays" is precies het bezwaar dat een VRoid-koper heeft. |
| Trots? | 7 | Door het beeld zonder rok naast "skirt stays". |

## Moet (blokkeert akkoord)
1. **Gidsen (mmd, vrchat-avatar-3d-print, vroid-vrm-to-3d-print), bullet "thin sheets":** geen "does this for you" direct na "a printer cannot print them". Voorstel:
   "They have no thickness, so a printer cannot print them. Click Joints Pro 1.2.25 gives thin clothing such as a skirt a little thickness (about 0.75 mm at 300 mm tall), so it stays in your parts (Thin clothing: Add thickness). For hair, or for a sturdier print, add a Solidify modifier by hand (1 to 2 mm at 300 mm tall)."
2. **Bijschrift op de 6 EN-gidsen en de JA-gids:** zeg dat de rok op deze beelden ontbreekt. Voorstel: vervang "These images come from an older version." door "In these images (1.2.21) the skirt was lost." JA: 「この画像（1.2.21）ではスカートが失われています。」 Daarna de bestaande zin "Since Pro 1.2.25 ..." ongewijzigd.

## Kan (mag later)
- K1: Het bijschrift is lang. Wie wil inkorten: "Elbows and knees got hinges ... (±20°)" kan weg op de gidsen waar de tekst erboven dat al uitlegt (vroid-vrm-to-3d-print, schermbeeld).
- K2: Nieuw beeld van D met rok uit 1.2.25 (de render `dortus-uitgaven/click-joints-pro-1.2.25/stl-render-D.png` bestaat) maakt Moet 2 overbodig en is sterker verkoopbeeld. Dat is een nieuw beeld: dan keuring door Daan of Lotte.
- K3: De bullet "Many separate meshes ... Thin cloth without thickness can disappear in that step" gaat over remeshen met de hand en klopt nog, maar staat nu vlak onder "Pro doet het". Eventueel "If you do this by hand," ervoor.
- K4: "Long skirts and coats cover the hips, so there is no room for a hip joint" (Good to know op vroid-vrm-to-3d-print, niet in de diff) klopt nog voor lange rokken; op D (korte rok) passen de heupen wel. Geen actie nodig.

## Nakeuring (za 12 dec 2026, alleen Moet 1 en 2)
Akkoord: ja

- Moet 1 opgelost: de drie gidsen (mmd, vrchat-avatar-3d-print, vroid-vrm-to-3d-print) hebben letterlijk de voorgestelde zin; "does this for you" komt nergens meer voor (GEZIEN, git diff). Geen printbelofte, 0,75 mm op 300 mm klopt met de bron.
- Moet 2 opgelost: alle 6 EN-bijschriften beginnen het nieuwe deel met "In these images (1.2.21) the skirt was lost.", de JA-gids met 「この画像（1.2.21）ではスカートが失われています。」; "older version" en 以前のバージョン zijn weg (GEZIEN, git diff).
- Geen gedachtestreepjes in de toegevoegde regels. Diff blijft 9 bestanden.
- Kan-punten uit de eerste keuring blijven open, blokkeren niet.
