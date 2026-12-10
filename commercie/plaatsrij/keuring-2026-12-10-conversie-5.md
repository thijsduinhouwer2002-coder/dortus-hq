# Keuring conversie 5 (gratis ingangen, plakkaarten A en B), 10 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-10-conversie-5.md` (overzicht plus plakkaart A voor dortus.com/avatar/ en plakkaart B voor dortus.com/avatar/free-kit/)
Akkoord plakkaart A: nee (één moet-punt, klein)
Akkoord plakkaart B: nee (één moet-punt, klein)
Na de twee moet-punten hieronder: ja, zonder nakeuring van de rest.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Zo gedaan: alle pagina's hieronder met curl op 10 dec.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Avatar 55 weergaven 5 t/m 10 dec klopt: 24+4+11+12+0+4 = 55 in de Amami-tabel van `organisatie/scorebord.md`. Click Joints 30 klopt: 2+7+6+3+5+7. Let op: de tabel noemt het per-pagina-getal "het getal dat Amami per pad geeft", niet uitdrukkelijk weergaven. | feit | hoog | scorebord.md regels 127 tot 135 |
| 2 | Kit-zips: figuur-zip 8 en fit-test-zip 8 downloads klopt (GitHub-API `download_count`, 10 dec). | feit | hoog | api.github.com releases/tags/printkit-d-30cm |
| 3 | Gumroad: free VRoid sample figure 0, kitdienst `yttrsb` 0, `click-joints-free` 0, klopt met scorebord. `uelwya` en `free-vroid-figure` geven dezelfde pagina (zelfde grootte), `utm_source=gumroad-free` staat erop, `yttrsb` heeft `gumroad-kit`. README-link `utm_source=kit-readme` naar /avatar staat in `gratis_readme.py`. | feit | hoog | curl op de drie /l/-pagina's |
| 4 | /avatar linkt niet naar `/click-joints/docs/` (alleen naar `/click-joints/`), en het enige over Blender is techniek (rename .vrm, Bone Dir Temperance). Het lek in A is echt. | feit | hoog | curl dortus.com/avatar/ |
| 5 | A belooft "from your VRoid file to printable parts in 4 steps, with every menu named". De gids `#first-figure` doet dat: 4 stappen, eigen VRoid-regel (rename naar .glb, File > Import > glTF 2.0, Bone Dir Temperance), S en N met de Item-tab, de tab Click Joints, Check mesh, Make watertight, Figure from rig, Export STL/3MF. Het anker bestaat. "No Blender experience needed" is verdedigbaar: de gids zegt zelf "You do not need to know Blender: these are the only menus you need". | feit | hoog | curl dortus.com/click-joints/docs/ regels 86 tot 118 |
| 6 | Plek van A botst: de nieuwe regel "No Blender experience needed: ..." komt direct boven de bestaande regel "No Blender? We make the kit for you ($29)". Twee regels na elkaar die met "No Blender" beginnen en het tegenovergestelde zeggen (jij kunt het zelf zonder ervaring / wij doen het omdat jij geen Blender hebt). Dat verwart precies de bezoeker die we willen geruststellen, en de kop krijgt vier kleine regels onder de knop. | feit (plek), vermoeden (verwarring) | hoog | lees de kop van /avatar met de nieuwe regel erin |
| 7 | B: "Click Joints Pro made this kit from the VRoid rig with one button, Figure from rig." De pagina zegt al "Figure from rig (the whole figure in one click) that made this kit" en "The joints were made with Click Joints Pro" (gekeurd door Daan, #987). De kit kwam uit de kitstraat (`levering/maak_kit.py`, voorbereiding: delen samenvoegen, rokpanelen weg, watertight) en dan Figure from rig; de gewrichten kwamen uit die ene knop (architectuur.md: 9 van 9 op 300 mm sinds 1.2.15). Dus waar voor de gewrichten, iets te ruim voor "de kit". | feit | midden | `producten/blender-gewrichten/gratis-kit/kit_vroid.py`, architectuur.md regel 78 |
| 8 | B: "Do the same with yours" zonder voorbehoud belooft meer dan getest. Gemeten: op AvatarSample_E gaf Pro 7 gewrichten, linkerelleboog en rechterschouder vielen af (architectuur.md, GEZIEN); /avatar zegt zelf "Every avatar is different: a joint that does not fit is skipped". Dat voorbehoud zit nu alleen achter de link "see how it works". | feit | hoog | architectuur.md regel 78 (AvatarSample_E), /avatar sectie #tested |
| 9 | B zegt "no Blender experience needed" maar linkt niet naar de beginnersgids; "see how it works" gaat naar /avatar, waar #how juist de technische stappen geeft. | feit | hoog | curl /avatar/ |
| 10 | De gids (stap 3) zegt "ball joints at the shoulders, hips and neck", terwijl /avatar en de free-kit-pagina zeggen dat de heupen op een VRoid-avatar een scharnier krijgen (0 tot 60 graden). Bestond al, niet uit deze plakkaarten, maar A stuurt er nu verkeer heen. | feit | hoog | docs regel 109, free-kit #joints |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Elk cijfer in het overzicht heeft GEZIEN met bron. In de klantteksten staan alleen "4 steps" en "$19", beide waar. | feit | hoog | regel 5 |
| 2 | Geen persoonsgegevens; `check.py` op het bestand: "Controle openbare repo: OK". | feit | hoog | regel 2 |
| 3 | Eigen utm: B `utm_source=dortus-free-kit-top` komt nergens anders voor. A is een interne link met Umami-event `beginnersgids`, pagina en plek; goed. De tweede link in B ("see how it works", event `naar-avatar`) heeft geen `data-umami-event-plek`, terwijl de bestaande `naar-avatar` onderaan plek `tekst` heeft: die twee zijn dan niet uit elkaar te houden. | feit | hoog | meten |
| 4 | Opmaak past: A gebruikt `lede enter enter-3` zoals `kit-line` en `free-kit-line` (de klasse `guide-line` bestaat niet in de css, net als `kit-line`, onschuldig). B gebruikt `honest` met een inline marge zoals de regel "Also on ..." erboven (.9rem); de Pro-link volgt de vorm van de bestaande free-kit-link (zonder `option=`). | feit | hoog | opmaak |
| 5 | Niets over zelf printen of klikken, geen v1.3, geen AI. De free-kit-pagina zegt eerlijk "we did not print this figure ourselves"; B spreekt dat niet tegen. | feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | B staat op de juiste plek: net na de download is de wens het grootst, en nu staat de stap naar je eigen avatar pas na de hele bouwhandleiding. | zet B eventueel vóór "Also on Printables ...", zodat hij direct onder de knop staat | klein |
| 2 | A haalt de angst weg met een echte gids, niet met een belofte. Goed idee; alleen de buurregel maakt het rommelig. | zie moet 1 | klein |
| 3 | B "see how it works" naar /avatar leidt naar techniek. Een VRoid-maker zonder Blender wil de gids zien. | laat de tweede link naar `/click-joints/docs/#first-figure` gaan ("beginner guide") | klein |

## Deel C: is het goed genoeg? (zou een VRoid-maker hierdoor eerder Pro kopen?)
| Vraag | A | B | Waarom |
|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | 8 | A: idee sterk, maar twee "No Blender"-regels onder elkaar ogen tegenstrijdig. B: korte droomzin met bewijs, past in de bestaande stijl. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | 7 | A: ik klik door naar de gids, ja; maar ik weet even niet of ik nu zelf moet of de $29-dienst moet nemen. B: "Do the same with yours" zonder voorbehoud; een maker die het probeert en twee gewrichten mist, voelt zich bedrogen, en de koop komt dan als terugbetaling terug. |
| Zou Thijs er trots op zijn? | 7 | 8 | |
Elk cijfer onder 8: Akkoord nee voor beide. Met de twee moet-punten verwacht ik A 8 en B 8.

## Moet (blokkeert akkoord)
1. **A: de botsing met "No Blender? We make the kit for you" weghalen.** Bijvoorbeeld de regel laten beginnen met "New to Blender? The beginner guide takes you from your VRoid file to printable parts in 4 steps, with every menu named." (zelfde link en events), of hem onder de regel van de kitdienst zetten. Niet twee regels na elkaar die met "No Blender" beginnen.
2. **B: kort voorbehoud bij "Do the same with yours".** Bijvoorbeeld: "Do the same with yours, no Blender experience needed (every avatar is different: a joint that doesn't fit is skipped, and Pro tells you why)". Getest is één kit en vier VRoid-avatars, en op AvatarSample_E vielen twee gewrichten af.

## Kan (mag later)
1. B: "made this kit ... with one button" scherper als "placed all 9 joints of this kit with one button, Figure from rig" (dat is precies wat die knop deed; de voorbereiding van de mesh was meer).
2. B: tweede link naar de beginnersgids (`/click-joints/docs/#first-figure`) in plaats van /avatar, en geef hem `data-umami-event-plek="onder-download"`.
3. B vóór de regel "Also on Printables ..." zetten.
4. Gids stap 3: "hips" bij de kogels klopt niet met VRoid (heupen worden scharnieren). Melden aan de eigenaar van de docs, los van deze plakkaarten.
5. Overzicht: "weergaven" per product noemen als "per pad (Amami)", zoals het scorebord het noemt.

## Nakeuring
Nakeuring van de 2 moet-punten, 10 dec 2026, dezelfde aparte keurder. Gelezen: de nieuwe versie van `commercie/plaatsrij/2026-12-10-conversie-5.md`, en met curl de README van de kit in release printkit-d-30cm.
Akkoord plakkaart A: ja
Akkoord plakkaart B: ja

| # | Punt | Oordeel |
|---|---|---|
| Moet 1 (A) | Begint nu met "New to Blender? The beginner guide takes you ... with every menu named." Geen twee regels meer na elkaar die met "No Blender" beginnen; de link en de events zijn dezelfde. | opgelost |
| Moet 2 (B) | Voorbehoud staat in de zin zelf: "(every avatar is different: a joint that doesn't fit is skipped, and Pro tells you why)". Komt overeen met /avatar en met de meting op AvatarSample_E. | opgelost |
| Kan 1 | "placed all 9 joints of this kit with one button, Figure from rig": klopt. `kit_vroid.py` roept `figuur_uit_rig` één keer aan, en de README van de kit zegt "Nothing was skipped" (GEZIEN, curl). | verwerkt |
| Kan 2 | De tweede link gaat naar `/click-joints/docs/#first-figure`, met event `beginnersgids`, pagina free-kit en plek onder-download: los te tellen van A (pagina avatar). | verwerkt |
| Kan 5 | Het overzicht zegt nu "weergaven per pad". | verwerkt |
| Nog open (kan) | B staat nog na "Also on Printables ..." (kan 3). Stap 3 van de gids noemt nog kogels in de heupen (kan 4, aan wie de docs beheert). Geen van beide houdt het plaatsen tegen. | blijft kan |

`check.py` op het plaatsbestand: OK. Deel C na de fixes: A 8/8/8, B 8/8/8. Mag live; de maker controleert na het plaatsen met curl.
