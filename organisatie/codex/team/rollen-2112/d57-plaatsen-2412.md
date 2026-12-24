# D57 · Site in één keer bijwerken: partnerpagina, Japans, gidsen · do 24 dec 2026
**Uitslag:** Beide partnerpatches en het plaatsscript werken op kopieën van de live site. Niets live gezet of gepusht.
## Commando's (Git Bash)
```bash
R=C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112
bash $R/d57-plaats.sh nu-ja          # Thijs zegt ja: partner krijgt op verzoek gratis Pro
bash $R/d57-plaats.sh nu-nee         # Thijs zegt nee: aanbod overal tegelijk weg
bash $R/d57-plaats.sh nu-ja bind     # met Click Bind van D56, NOG NIET: D64 zegt nee tot D56 de patch aanpast
bash $R/d57-plaats.sh japans gidsen  # los, zolang Thijs nog niet koos
KOPIE=C:/Users/thijs/AppData/Local/Temp/site-0115 bash $R/d57-plaats.sh 29dec   # opdracht 2 en de commit van stap 3 in d47; daarna verder met de push en stap 4 daar
```
Duurt 4 tot 5 minuten. Het haalt altijd eerst de nieuwste live site op en stopt als een patch niet past; het voegt niets zelf samen. Aan het eind toont het de commit en de drie opdrachten voor bekijken, pushen en opruimen. Wordt de push geweigerd, dan opnieuw draaien.
Volgorde in het script: kopie, patches, sitemapdatums op vandaag, links en ankers en testcijfers, kerstscript m61, `check.py`, commit. Een datum verandert alleen als de tekst boven de voettekst anders is.

## Wat ik zelf koos, graag weten
1. **D49 en D52 pasten niet meer** op de live site. Vervangen door `d57-japans.patch` en `d57-gidsen.patch` (met de 7 moet-punten van keuring-d52; D52 heeft de gidsen nagekeken, prikbord 01:52).
2. **Partnerpagina:** de drie moet-teksten staan er letterlijk in. Extra, ongekeurd: "On six others, all with clothes, it placed 8, 6, 3, 3, 2 and 0", overgenomen van de live site.
3. **Bij nee** ook weg uit het perskit (gratis Pro voor recensenten). Het mailadres blijft overal staan. Het script stopt als het aanbod ergens overblijft.
4. **Bij nee blijft geldig:** wie zich al meldde of een code kreeg, en de zes mails van 17 dec. Codes in Gumroad dus niet uitzetten. De maandelijkse gratis Studio op `/click-joints/prints/` is een andere belofte en blijft.

## Waar het cloudproject en wij dezelfde zin wijzigden (hun cijfers staan er nu)
| Pagina | Wij | Cloudproject | Nu |
|---|---|---|---|
| vroid-figure-3d-print, bijschrift | alleen 9 van 9 | 9, en 8, 6, 3, 3, 2, 0 bij zes andere; rokzoom kan scheuren | hun cijfers, onze uitleg over Thin clothing |
| zelfde gids, ogen | gezicht wordt glad vlak | ogen blijven leeg, haar kan gaten krijgen | hun zin, in onze stappen |
| vroid-figure-after-pixivfactory, bijschrift | alleen 9 van 9 | zelfde cijfers erbij | hun cijfers, onze verwijzing |
| zelfde gids, Make figurine | regel erboven gewijzigd | voetje kan verdwijnen | allebei |
| ja/click-joints/free (nieuw) | "8 bij een ander" | staat er niet | hun cijfers |
| partners (nieuw) | 9 en 7 van 9 | staat er niet | hun cijfers erbij |
Click Bind: D56 overschrijft de 98 figuren niet, maar vult aan met de voxelkopie. Eén zin moet anders: "We built it from its public source code" slaat nu op de voxelkopie; bedoeld is Surface Heat. Het script stopt als 8, 6, 3, 3, 2 of 98 ergens verdwijnt.

## Getest op kopieën
- **Goed, commit klaar:** `nu-ja bind` en `nu-nee` op de nieuwste live site (6071a4a, 24 dec 03:20); `29dec` na partner en kerst; `nu-nee bind 29dec` in één keer; `nu-ja` op 28 dec (kerstregel gaat er dan vanzelf uit). Alles SCHOON bij m61.
- **Passen (git apply):** 48 combinaties van partner, Japans, gidsen, D56 en D45 op 6d95451: 36 goed, 12 geweigerd omdat de gidsen zonder de Japanse pagina gekozen waren. Op 6071a4a past alles in volgorde, met ja en met nee.
- **Stopt met een leesbare reden:** patch past niet, staat er al, kerst nog live na 27 dec, 29dec te vroeg, winkelzip mist, hulp zonder uitgave, ja en nee samen, "up to 40% off", dood anker, telefoonnummer, weggehaald testcijfer.
## Open
- **Keuring:** `d57-japans.patch` is nog nooit gekeurd (D51 viel stil) en moet voor de gidsen live zijn. D56 moet eerst punt 1 tot en met 3 van `keuring-d56-2412.md` verwerken; het script pakt daarna vanzelf de nieuwe patch.
- **Thijs:** gratis Pro ja of nee, plus de voorwaarden en het gebruik van beelden uit d46-partner-2312.md.
- **29 dec:** eerst m61, de winkelzip en de groene upload; kijk de prijzen na, want het perskit krijgt die dag als controledatum.
- Niet gedaan: in een browser bekeken, echt gepusht, op de echte map `dortus-site` gedraaid.
