# Welke openbare plekken kunnen kopers naar Gumroad sturen? (V1, 22 dec 2026, CONCEPT)

**Uitslag:** bijna alles wijst al naar Gumroad. Het echte lek is de gele kortingsregel op vier pagina's van dortus.com: daar staat "30% off on Gumroad and Superhive", maar de link gaat alleen naar Superhive.
**Korting op Gumroad (GEZIEN, curl):** geldt voor iedereen, zonder code in de link. XMAS30 staat vanzelf op Personal en Studio, tot 27 dec 06:59 NL. Ook de oude links met /FREE2PRO en /CYBER25 geven nu XMAS30. Beste link: `?option=...` plus utm, zonder code.
**Prijzen op de site kloppen:** `sale-2212.js` maakt van $19 in de browser $13.30. Curl toont $19; dat is geen fout. Het script zoekt de klasse `sale-xmas`: die laten staan.

## Top 3, direct te plaatsen (site-repo `dortus`, hoofdchat; getest op een kopie, elke oude link staat er 1 keer)
In de regel met `sale-xmas`, op elke pagina: (a) vervang de link, (b) `koop-superhive-pro` wordt `koop-gumroad-pro`, (c) de zichtbare tekst wordt:
`Pro Personal and Studio · 30% off on Gumroad · Dec 22–26`
**1. /click-joints/ (r134), bezoek 101**
- Oud: `https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=superhive-xmas-30&amp;utm_content=hero-note`
- Nieuw: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-kerst-cj&amp;utm_medium=click-joints&amp;utm_campaign=xmas30`
- Haal ook r99 weg: de gouden knop "Get Pro Personal on Superhive, 30% off". Die staat naast de Gumroad-knop voor wie uit de gratis add-on komt (bron `blender`, 10 bezoeken sinds 10 dec, GEZIEN).
**2. Voorpagina (r117), bezoek 65**
- Oud: `https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=home&amp;utm_campaign=superhive-xmas-30&amp;utm_content=hero-note`
- Nieuw: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-kerst-home&amp;utm_medium=home&amp;utm_campaign=xmas30`
**3. /avatar/ (r116), bezoek 33, en /click-joints/docs/ (r138), bezoek 7**
- Oud: dezelfde Superhive-link met `utm_medium=avatar` en `avatar-note`, of `utm_medium=docs` en `docs-note`.
- Nieuw avatar: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-kerst-avatar&amp;utm_medium=avatar&amp;utm_campaign=xmas30`
- Nieuw docs: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus-kerst-docs&amp;utm_medium=docs&amp;utm_campaign=xmas30`

Bezoek = paginaweergaven 9 t/m 22 dec, GEZIEN in `organisatie/scorebord-data.csv`; /click-joints/ telt gidsen mee, /avatar/ ook. Hele site: 392 bezoeken.

## Overige plekken
| Plek | Nu | Voorstel met utm_source | Bezoek | Wie |
|---|---|---|---|---|
| YouTube-kanaalkop | dortus.com/yt, plus 2 links die curl niet toont | Eerste link "Click Joints Pro, 30% off" rechtstreeks: `...click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=yt-kanaal&utm_medium=kanaallink&utm_campaign=xmas30` | 23 bezoeken van youtube.com in 14 dagen (GEZIEN) | hoofdchat, Studio |
| Short k4GDnbR9Yxs (22 dec) | noemt 2 keer alleen Superhive | Regel 1: `Add a ball joint like this one with Click Joints Pro, 30% off on Gumroad and Superhive through Dec 26: dortus.com/yt`. Regel "Click Joints Pro on Superhive: ..." weg. De yt-neck-d-link blijft. | 810 weergaven (GEZIEN), maar links onder Shorts zijn niet klikbaar | hoofdchat, Studio |
| dortus.com/yt/ | koopknoppen Gumroad; kortingsregel noemt beide | " or on Superhive" met link weg; `utm_source=youtube` blijft | 14 (GEZIEN) | hoofdchat |
| itch Click Joints Pro | verkoopt zelf voor $19; Studio al naar Gumroad | Regel bovenaan: `Pro Personal is 30% off on Gumroad through December 26.` met `utm_source=itch-pro-xmas&utm_medium=winkel&utm_campaign=xmas30`. Eerst itch-regels over buitenlinks lezen (niet gedaan). | enkele per week (GOK) | hoofdchat |
| GitHub click-joints, README r40 | Gumroad 2 keer, Superhive 1 keer | r40 weg; r13 en r38 met `option=` en `utm_source=github-readme-pro` | enkele per week (GOK) | hoofdchat |
| itch gratis, devlogs, STL splitter | al Gumroad of dortus.com | niets | 3 naar dortus.com (GEZIEN) | n.v.t. |
| Lange video's en andere Shorts | dortus.com/yt, /avatar of Gumroad, een deel zonder link | niets voor Shorts | weinig kliks (GOK) | n.v.t. |
| Digital Production (artikel) | dortus.com en Superhive | niet van ons, niet navragen | 3 (GEZIEN) | redactie |
| Gidsen, talen, tools, persmap, 3d-resources | Gumroad (persmap noemt alle winkels) | niets | in "overig" 142 (GEZIEN) | n.v.t. |

**Niet gekeken (site weigert curl, 403):** Superhive, Printables, Thangs, MakerWorld, Thingiverse, Cults3D, ArtStation, Ko-fi, AlternativeTo. TikTok-bio niet leesbaar. Superhive had 308 bezoeken op 1 t/m 21 dec, 223 direct (GEZIEN, meters/); waar die vandaan komen weten we niet.
**Eerlijk:** dortus.com stuurde sinds 10 dec maar 1 gemeten klik naar Superhive en 6 naar Gumroad Pro. De gele regel staat er pas sinds vannacht, dus zijn effect is nog niet te zien. Dit dicht een lek, maar brengt geen nieuw bezoek. **27 dec 07:00:** kortingsregels weg.
