Akkoord: ja

# Keuring kop "Pro: joints from your rig" in acht mediabestanden, ma 21 dec 2026 22:33 NL, losse keurder (Claude)
Wat ik keurde: de acht nieuwe `gratis-vs-pro*`-bestanden (scratchmap `v5-uit`: 3 jpg, 2 gif, 3 mp4) naast de originelen. De originelen zijn byte voor byte gelijk aan wat nu live staat op https://dortus.com/click-joints/media/ (sha256 na curl, alle acht). Recept: `kop_media.py`. Het akkoord geldt voor deze bestanden (sha256, eerste 16 tekens):

| Bestand | sha256 | bytes oud | bytes nieuw |
|---|---|---|---|
| gratis-vs-pro.jpg | c277e56619e3b247 | 99.369 | 112.634 |
| gratis-vs-pro-2x1.jpg | 42965674103c1a20 | 115.882 | 129.035 |
| gratis-vs-pro-staand.jpg | d0fe2648fbb42c77 | 103.468 | 117.005 |
| gratis-vs-pro.gif | a15386b0474af8f3 | 3.098.785 | 3.028.687 |
| gratis-vs-pro-staand.gif | d73263832190dd00 | 3.438.696 | 3.357.370 |
| gratis-vs-pro.mp4 | 34e966764e88b06d | 825.506 | 1.137.880 |
| gratis-vs-pro-staand.mp4 | 25c39daee803b6fa | 940.571 | 1.336.979 |
| gratis-vs-pro-staand-geluid.mp4 | d8e038ca53f500f4 | 1.412.529 | 1.526.829 |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Hoe gemeten, of wat het zou weerleggen |
|---|---|---|---|---|
| 1 | De nieuwe kop staat in alle acht bestanden en over de hele duur; geen resten van "the whole figure" | Feit | hoog | Alle 3 x 362 mp4-frames en 2 x 145 GIF-frames doorgemeten. In het mp4-bandje buiten de letters blijft de helderheid 35 tot 37. Zelf bekeken: de drie jpg's, mp4's op 0, 5 en 11,9 s, GIF-frames 0, 72 en 144, plus een overzicht van 12 frames bij twee van de drie mp4's (liggend en staand met geluid) |
| 2 | Geen flikkering. GIF: kop in alle frames pixelgelijk. Mp4: alleen gewone codecruis langs letterranden, bij alle drie minder dan in het origineel | Feit | hoog | Gemiddelde sprong per frame in het bandje hooguit 0,34 nieuw tegen 0,54 oud (schaal 0 tot 255) |
| 3 | Bandje niet zichtbaar. In de mp4's is het 1 grijswaarde lichter dan de omgeving; pas zichtbaar als ik het contrast 8 keer opvoer. In de liggende jpg en de staande GIF ook dan niet te zien (de andere jpg's en GIF niet met extra contrast bekeken) | Feit | hoog | Mediaan 36 tegen 35 |
| 4 | Zelfde letter, gewicht, kleur en bovenlijn als de oude kop, midden hooguit 1 px verschoven. Even breed als "Free: one joint at a time" | Feit | hoog | Liggend: inkt x 1087 tot 1795 (oud 1127 tot 1754), y 34 tot 96 (oud 34 tot 97) |
| 5 | In de staande GIF is de nieuwe kop een fractie groter dan de Free-kop: 385 tegen 377 px breed. In de staande jpg en mp4 klopt het wel | Feit | hoog | Afronding op hele lettergrootte; valt niet op |
| 6 | Afmetingen, aantal frames en duur gelijk: mp4 362 frames, 30 fps, 12,067 s, zelfde tijdstempels; GIF 145 frames, zelfde tijd per frame, 12.080 ms, eindeloze lus | Feit | hoog | ffprobe en PIL. Het punt over frametijden uit `n5-gif-keuring.md` speelt hier niet |
| 7 | Geluid is een exacte kopie | Feit | hoog | md5 van de audiostroom gelijk (3e00eaae...), zelfde pakkettijden |
| 8 | Beeld buiten de kop zichtbaar even goed | Feit | hoog | Mp4: PSNR gemiddeld 54,8 tot 55,6 dB, slechtste frame 50,2 dB. GIF: verschil hooguit 3 waarden. Jpg: gemiddeld verschil onder 0,09, piek 15. Slechtste plek van de liggende mp4 (frame 307) uitvergroot naast het origineel: geen verschil te zien |
| 9 | Alle drie de mp4's spelen in Chrome tot het eind: 362 frames, 0, 0 en 1 gemist, geen fout | Feit | hoog | Zelf afgespeeld in Chrome zonder venster, vanaf een lokale server. H.264 High 4.0, yuv420p, moov voor mdat (faststart), gelijk aan het origineel. Safari en telefoon niet getest |
| 10 | Bestandsgroottes redelijk. Mp4 stijgt 8 tot 42 procent door opnieuw coderen op crf 18; de docsfilm is 1,1 MB | Feit | hoog | De docs laden met `preload="metadata"`, maar `autoplay` haalt hem toch op |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Op het beeld zelf staat niets meer uit A1, A2 of A3. "Pro: joints from your rig" met "One click on your rigged character" is de toegestane vorm van A1. De graden en "Left knee: bends 0° to 120°" gaan over de getoonde robot | Feit | hoog | A1, A2, A3 |
| 2 | Bijschrift onder de docsfilm (r156): "Pro places the joints on your rigged figure in one click (Mixamo, VRoid, Rigify and more)". Niet letterlijk A1 tot A3, wel A5: "the joints" leest als alle, en de beperking staat pas in stap 3 verderop. Stond er al, hoort niet bij deze bestanden | Feit | hoog | A5 |
| 3 | `aria-label` van de docsfilm (r155): "every joint gets a bend range in degrees". Beschrijft deze robot, maar "every joint" ligt dicht bij A3 | Feit; dat iemand het als belofte leest is een vermoeden | midden | A3 |
| 4 | Gesproken tekst: "Click Joints Pro reads your rig and places the joints and hinges for you." Geen A1, A2 of A3, wel A5 zonder beperking. Tekst gelezen in `2026-12-10-social-film.md`; de stem zelf niet beluisterd. Geluid onveranderd en alleen via de directe link te openen | Feit | hoog | A5 |
| 5 | Klaargezette posttekst in `2026-12-10-social-film.md` bevat nog A1 (YouTube-titel "or the whole figure?") en A2 ("the panel tells you why"). Status is AANGEHOUDEN | Feit | hoog | A1, A2 |
| 6 | De oude kop staat nog in de repo (`commercie/plaatsrij/beelden/2026-12-10-gratis-vs-pro/`). Volgens `commercie/geplaatst.md` r496 staat de oude 2x1 ook in de Superhive Pro-galerij; `2026-12-14-artstation-portfolio.md` r71 noemt hem voor ArtStation | Feit dat het zo in de bestanden staat; of het nu live is, heb ik niet gecontroleerd | midden | A1 |
| 7 | Geen AI-beeld toegevoegd, "Recorded in Blender" staat er nog, geen persoonsgegevens, niets over printen of klikken | Feit | hoog | CLAUDE.md regels 2 en 5, C3 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Verschil Free en Pro blijft in één blik duidelijk; de twee koppen zijn nu even breed, dat oogt rustiger dan eerst | niets nodig | |
| 2 | Gradenlabels lopen aan het eind over elkaar ("±20°" achter het been, twee keer "120°"). Stond er al | meenemen bij een nieuwe opname | midden |

## Deel C: is het goed genoeg?
Geen hoofdbeeld van een winkelpagina, dus geen blinde test. Vergeleken met de live originelen, en met de banner van Cleave (`commercie/plaatsrij/hoofdbeeld-pro/contactblad-cleave.jpg`). Die banner is een hoofdbeeld en dit is een uitlegfilm, dus dat zegt alleen iets over de afwerking.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Strak, goed leesbaar, niet van het origineel te onderscheiden op de kop na. Minder sfeer dan Cleave, maar voor uitleg in de docs helder |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Je ziet meteen wat Pro extra doet |
| Zou Thijs er trots op zijn? | 8 | Eerlijker en niets ingeleverd |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Docs r156: direct achter het bijschrift de slotzin van A2 en A5 zetten: "Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning." Dit is het belangrijkste, want het staat bij een koopknop.
2. Docs r155, `aria-label`: "every joint gets a bend range in degrees" vervangen door "the placed joints show their bend range in degrees".
3. Superhive Pro-galerij en ArtStation nalopen op de oude 2x1 en die vervangen door deze.
4. `gratis-vs-pro-staand-geluid.mp4` niet op socials plaatsen met de klaargezette titel en beschrijving; eerst A1 en A2 eruit en de beperking erbij.
5. De oude kopieën in `commercie/plaatsrij/beelden/2026-12-10-gratis-vs-pro/` vervangen of als verouderd merken, zodat niemand ze opnieuw plaatst.
