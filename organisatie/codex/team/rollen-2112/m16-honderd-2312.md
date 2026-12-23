# M16 · Drie acties voor de eerste Gumroad-verkoop voor 27 dec · wo 23 dec 2026 · CONCEPT, niet gekeurd, niets geplaatst
**Uitslag: 1) Click Cuts op eigen plekken (vraagt een ja van Thijs), 2) kortingsregel op 19 pagina's van dortus.com die hem missen (patch klaar), 3) een klikbare route onder de Shorts.** Geen van de drie kost geld of een Metricool-bericht. Twee dingen vooraf (GEZIEN):
- **Niet elke verkoop telt.** De Pro-verkoop van 16 dec ging via PayPal rechtstreeks naar PayPal en kwam niet in het saldo (`geplaatst.md` r847). Alleen een verkoop die in Payouts landt, haalt de $100. Na kosten blijft van $13.30 ongeveer $10.80 over (berekend uit de $19 van 16 dec, die $15.75 gaf): ruim genoeg.
- **$100 opent Discover niet meteen.** Daarna volgt een controle van gemiddeld 3 weken ([Gumroad](https://gumroad.com/help/article/79-gumroad-discover)). Voor deze kerst helpt Discover dus niet.
- **Kans:** 7 betaalde Gumroad-verkopen in 31 dagen is in dat tempo ongeveer 60% op minstens een verkoop in vier dagen. Sinds 16 dec was het 0, dus reken lager (GOK).
## Wat tot nu toe kopers gaf (GEZIEN, `verkopen.csv`, `bronnen.csv`, `scorebord-data.csv`)
| Route | Bezoek | Koopkliks | Betaald op Gumroad |
|---|---|---|---|
| Click Cuts-pagina op dortus.com, 9 t/m 21 dec | 16 weergaven | 5 (13, 15, 16, 18 dec) | **2** ($11.40 en $19), beide met dortus.com als bron |
| Click Joints, voorpagina en avatar samen, zelfde dagen | 199 weergaven | 8 (t/m 22 dec) | 0 met dortus.com als bron |
| Ons Gumroad-profiel | 15 weergaven van Pro | n.v.t. | 2 ($12 en $19) |
| Direct of mail, bron onbekend | 281 weergaven van Pro | n.v.t. | 3 ($19, $19, $36.75) |
| Shorts | rond 800 tot 1.100 weergaven per stuk | links niet klikbaar | 0 |

Op beide verkoopdagen van Click Cuts kwam er ook bezoek van de lange YouTube-video (71 weergaven nu). Of dat de kopers waren, weten we niet. De aantallen zijn klein, en eigen controles tellen mogelijk mee.
## 1. Click Cuts, alleen op eigen plekken · vandaag en do 24 dec 17:00 NL
**Vraag aan Thijs (regel 9):** "Mag Click Cuts t/m 26 dec mee op ons eigen itch en YouTube?" Volle prijs, geen korting. Zonder ja: overslaan.
- **a. itch, https://thijs-dortus.itch.io/stl-splitter, vandaag.** Staat op 1 bij "stl splitter" en "split stl", maar verkoopt Split Pro (0 betaald). Zet dit boven "Split Pro ($19 once)" en haal de laatste regel over Click Cuts weg:
> **Want to choose where it cuts?** Click Cuts is our Blender add-on for that. Pick your printer, click Split to fit, then draw your own cut where you want it. Thin walls, like a helmet, get a small boss on the inside for the pin where there is room. $19. [Get Click Cuts on Gumroad](https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=itch-split-cuts&utm_medium=itch-page&utm_campaign=cuts)
- **b. YouTube-communitybericht, do 24 dec 17:00**, beeld: eerste cover van Click Cuts. Klein bereik (het vorige gaf 1 bezoek).
> What would you print if your printer bed were twice as big? A helmet, a shield, a life-size sword? Click Cuts is our Blender add-on that splits a big model into parts that fit your bed, with pins, pin holes and part numbers: https://dortus.com/click-cuts/?utm_source=yt-community-cuts&utm_medium=community&utm_campaign=cuts-2412
- **Meten:** verkopen op `itch-split-cuts`; bezoek op `yt-community-cuts`, daarna knop `koop-gumroad-click-cuts` (nu 5).
## 2. Kortingsregel op 19 pagina's · vandaag, zodra gekeurd
**Bewijs (curl vanochtend):** de korting staat op 5 pagina's (voorpagina, Click Joints, docs, avatar, yt). De Engelse gidsen van Click Joints, `/tt/`, de gratis kit en de nieuwe hulppagina voor gratis gebruikers tonen nog $19. De groep "overig", waar de gidsen in zitten, had 142 weergaven in 13 dagen, waarvan 33 op 21 dec (ook tools en talen).
**Patch:** `m16-honderd-2312.patch`, op dortus.git 15daa19. Twee regels per pagina: deze regel onder de koopknop, plus `sale-2212.js`, dat $19 in de knop $13.30 maakt en op 27 dec vanzelf stopt.
> Christmas sale: Click Joints Pro is 30% off on Gumroad through December 26.

**Link:** Gumroad met Personal gekozen (bij merch Studio), `utm_source=dortus-kerst-gids&utm_medium=<pagina>&utm_campaign=xmas30`. **Meten:** verkopen op die bron, kliks met plek `xmas-30` per pagina. **Getest:** patch heen en terug, HTML-tags, links 200 met XMAS30. Niet in een browser bekeken. **Terug op 27 dec 07:00:** `git revert` van deze ene commit.
## 3. Klikbare route onder de Shorts · vandaag 16:10, do 24 en za 26 dec 16:10 NL
**Bewijs:** YouTube maakt links onder Shorts niet klikbaar, een "Related video" [wel](https://support.google.com/youtube/answer/13748639). De Shorts van 18 en 22 dec (WZE5xJTL2RQ, k4GDnbR9Yxs) hebben er geen, een deel van de oudere wel (GEZIEN in de paginabron). Verwacht weinig: 0 tot 3 bezoeken (GOK).
- **a. Eerst:** in Studio bovenaan de beschrijving van de VRoid-demo Yte--ysR1ZI (op 27 dec weer weg):
> 30% off on Gumroad through December 26: https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=yt-demo-xmas&utm_medium=video&utm_campaign=xmas30
> Results vary by model: some joints may be skipped, so check every joint before you print.
- **b.** Zet die demo als Related video bij beide Shorts, en bij Knie, Schaal en Arm zodra ze live zijn.
- **c.** Vastgezette reactie onder dezelfde vijf (op 27 dec de laatste zin weg):
> Want your own character like this? Tap our channel name: the first link goes to Click Joints Pro. 30% off through December 26.

**Meten:** verkopen op `yt-demo-xmas` en `yt-kanaal`, en weergaven van de demo (nu 29).
## Al gepland, wel aanpassen
itch-devlog do 24 dec 16:00 (`n4-kerstposts.md`, post 1) stuurt nog naar Superhive. Nieuwe zin: `Christmas sale: Click Joints Pro is 30% off on Gumroad, ends December 26.` Verwacht weinig: de devlog met 25% van 10 dec gaf 0 verkopen.
