# Keuring M53 · /click-joints/, bovenste twee schermen · wo 23 dec 2026 · aparte keurder
**GOEDGEKEURD, alleen met `keuring-m53.patch` (vervangt de patch van M53), en pas live na een geslaagde blinde test plus een ja van Daan of Lotte voor het hoofdbeeld.** De patch van M53 zelf: AFGEKEURD op de moet-punten hieronder. Niets geplaatst.

## Naast de live versie (360x640, 390x844 en 1366x768, zelf bekeken)
**Beter voor wie ons niet kent.** Live zie je een grijs Blender-venster met een figuur in T-houding, daarna een installatiehandleiding. Nieuw zie je meteen een figuur dat zwaait, en dan de vraag die een koper heeft. Slechter in M53: de film zakte op 390 breed van pixel 341 naar 1719, onder vier tekstblokken.
| Vraag | Live | Met keuringspatch | Waarom |
|---|---|---|---|
| Top uitzien | 6 | 8 | figuur groot; achtergrond is wat donker |
| Zou ik verder kijken of kopen | 5 | 8 | grens, inhoud en geld terug staan bij elkaar; echte printfoto ontbreekt |
| Trots | 6 | 8 | rustig, droom eerst |

## Moet, opgelost in de keuringspatch
1. **Aantal gewrichten.** Het figuur bovenaan kreeg er 8, de nek is overgeslagen (GEZIEN, live pagina en winkelset-plaatsplan). M53 noemde vlak eronder alleen "9 of 9". Nu: "On the avatar at the top Pro placed 8 of 9 joints and skipped the neck. Another VRoid sample got all 9, ..."
2. **"See yours before you pay" is niet houdbaar.** Elke mail vraagt een Blender-run van 5 tot 12 minuten, zelf kijken en antwoorden, zonder grens. Nu: kop "Try it on yours first", eerst de gratis versie, dan "We try a few each week, free, and send pictures of what Pro placed and skipped." Dezelfde grens staat in het oude blok lager (`#pro-demo`), waar de gidsen heen linken.
3. **Film te ver weg.** Nu link "Watch it in Blender, 30 seconds" onder de koopknop; film op 390 op pixel 1184, voor de tekst. Tab-volgorde klopt nu ook met wat je ziet.
4. **Blender-versie.** Onze eigen vraag onderaan zegt dat Pro in 4.2 veel gewrichten kan overslaan. Nu staat "(4.5 recommended)" ook boven. Updates 1.x: alleen voor Gumroad beloofd.
5. Klein: artikel boven de waarschuwing, lucht boven het tweede scherm, korter bijschrift (koopknop op 360x640 nu helemaal in beeld, 575 tot 625), meetplek van de gratis link op `yours`.

## Feiten
- **Artikel:** GEZIEN, helemaal gelezen. Digital Production, 10 dec, gaat over Click Joints en Pro. De schrijver heeft het nog niet zelf geprobeerd ("I'll be trying it over the Holidays"), dus "Read about it in" is goed en "tested by" of "recommended by" mag niet. Het noemt een oude Superhive-prijs ($12) en 200 mm; wij zeggen $19 en 30 cm. Let op: hun robots.txt weigert ClaudeBot. Ik haalde robots.txt en artikel in één keer op en zag dat pas daarna. Agents: niet opnieuw ophalen.
- **1,300+ downloads:** niet zelf gekeken (regel 19). Twee andere rollen noteerden vandaag 1.308 en 1.309. Het zijn downloads, geen gebruikers; zo staat het er ook.
- **Prijs en korting:** GEZIEN op Gumroad: $19, XMAS30 geldig, 30%, vanzelf toegepast op Personal en Studio, tot 27 dec 06:59 NL. Alle knoppen springen naar $13.30 en $34.30. Terug naar $19 gelezen in de code, niet met een andere klok getest. 14 dagen geld terug: GEZIEN op Gumroad. Superhive gaf 403: niet gekeken.
- Niets beweert dat wij printten; "3D render, not a print" staat onder het beeld.

## Techniek
- Beeld 83 KB in plaats van filmposter 199 KB; film laadt pas in beeld. Snelheid op een echte telefoon niet gemeten.
- Geen zijwaarts schuiven, geen dubbele id's, HTML sluit, koppen lopen op, beeld heeft een alt-tekst. Film speelt en hoofdstuk "Bend" springt naar 0:10 (390 en 1366).
- Patch past op aedc6ec en weer terug; beide bestanden LF, zoals in de site. De M53-patch gaf CRLF: niet gebruiken.

## Voor de hoofdchat: blinde test
Zet dit in `organisatie/blindtest/sets/dortus-click-joints-hero-pose-2312.json` en push; `blindtest.yml` draait vanzelf. Geslaagd = gemiddeld plek 2 of beter. "Live nu" is ter vergelijking; het nieuwe beeld moet ook hoger eindigen dan dat.
```json
{"titel":"dortus.com/click-joints, hoofdbeeld: geposeerd figuur tegen het huidige Blender-venster",
"rol":"You made an anime avatar in VRoid Studio or have a rigged character, and you want a small poseable figure of it to 3D print. You have little Blender experience. You are looking at the first image on each product's website. Based on this image alone, which product would you try or buy first?",
"ons":[{"naam":"Nieuw: geposeerd figuur","url":"https://dortus.com/click-joints/media/results/vroid-pose.jpg"},{"naam":"Live nu: filmposter","url":"https://dortus.com/click-joints/media/demo-pro.jpg"}],
"concurrenten":[{"naam":"Cleave","url":"https://public-files.gumroad.com/pzicqk6vp8tfimzqkzg2ef72jemg"},{"naam":"NB Figure Joints","url":"https://assets.superhivemarket.com/store/productimage/1402677/image/xlarge-3ed65939fcb82b756c3c2413b9e48521.png"},{"naam":"JointLab","url":"https://assets.superhivemarket.com/store/productimage/1286536/image/xlarge-02a6952858be27a5baa3e1ac76ed4439.png"}]}
```
Daan of Lotte: kijk op 390 breed, daar vallen voeten en plateau buiten beeld. Kan later: een lichtere achtergrond. "A few each week" is een grens die jij bewaakt; `dortus-cj-yours` moet nog in `meters/bronnen.py`.
