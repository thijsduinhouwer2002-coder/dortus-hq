# N4 kerstposts 24 en 25 dec · Click Joints Pro 30% (campagne superhive-xmas-30), versie 2

Gemaakt ma 21 dec 21:17 NL door N4 (Claude-agent). Versie 2 (21:30 NL) verwerkt de 3 moet-punten en de kan-punten 1, 3, 4, 5 en 6 uit `n4-kerstposts-keuring.md`. Plaatsen doet de hoofdchat. Niets geplaatst, niets gecommit.

## Waarom deze momenten
- CatPin stopt zijn 35%-actie op do 24 dec 11:00 UTC, dus 12:00 NL en 05:00 CST (GEZIEN, `priceValidUntil` op https://alexsokol.gumroad.com/l/catpin, zie `n4-2112.md`). Onze actie loopt tot za 26 dec 23:59 CST (kaart `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md`).
- Wie op 24 en 25 dec rondkijkt naar print-add-ons, ziet bij de grootste afgeprijsde concurrent dus geen korting meer. Wij zeggen het rustig: "ends Dec 26" en "two days left". We noemen CatPin niet: het is een ander soort product (splitsen), en een andere maker noemen staat niet in de claimlijst als toegestaan.
- Tijdstippen in NL-tijd, gekozen op de ochtend in Amerika (CST = NL min 7 uur).

## Kanalen
- **X via Metricool kan niet.** Metricool heeft één merk (screencuts.co) met alleen TikTok en YouTube, geen X (GEZIEN, `getBrandSettings`, 21 dec 21:15 NL).
- **Blender Artists valt af.** Het forum verbiedt tekst die grotendeels door AI is geschreven (DERDEN, https://blenderartists.org/t/1598841, al GEZIEN in `v1-forumvraag.md`); deze tekst komt van een Claude en zou onder de naam van Thijs gaan. Geen tweede forum in de plaats: daar gelden vergelijkbare regels (GOK).
- Blijven over: **itch devlog** (24 dec) en **Superhive** (25 dec). In /posts op Superhive stond op 16 dec een bericht van een maker ("Christmas Gifts"-bundel, kaart sectie 1), dus makers kunnen er waarschijnlijk iets plaatsen (GOK, in Chrome nakijken in het makerdashboard). Kan het niet, dan vervalt post 2. De productbeschrijving niet aanpassen (kaart: "niet aanpassen").

## Welke variant (claimlijst E1 tot E5)
Plaats pas als de controle van di 22 dec 00:30 NL de korting op Superhive GEZIEN heeft (`"on_sale":true`). Anders geen van deze posts.
Post 1 bovendien pas als de kerstknoppen op dortus.com live staan: `curl -sL https://dortus.com/click-joints/ | grep -c 'Get it on Superhive, 30% off'` geeft 2 (nakeuring, kan-punt 1). Anders ziet de lezer daar knoppen met $19.
- **Standaard:** tekst zoals hieronder ("on Superhive").
- **Ook Gumroad GEZIEN via de knop-URL** (`kerst-beide.md`): alleen in post 1 "on Superhive" vervangen door "on Gumroad and Superhive". De link blijft gelijk (dortus.com, waar dan beide knoppen staan). Post 2 staat op Superhive en verandert niet: geen link weg van Superhive.
- **Studio ook GEZIEN op 30% in alle genoemde winkels:** "Pro Personal is 30% off" mag dan "Click Joints Pro is 30% off" worden. Anders laten staan (E3).
- Geen bedrag noemen (E2): geen $13.30 of $34.30.

---

## Post 1 · itch devlog op de gratis Click Joints · do 24 dec 16:00 NL (09:00 CST)

Plek: https://thijs-dortus.itch.io/click-joints , Devlog, type Update. Lezers hebben de gratis versie al.
utm_source: `itch-devlog-xmas`. De link landt op dortus.com, zodat Umami het bezoek ziet; daar staat de knop "Get it on Superhive, 30% off" (als `superhive-banner.patch` of een `-beide`-variant live staat; anders de gewone knoppen).

**Titel:** Your character as a poseable figure: Pro 30% off, ends Dec 26

**Tekst:**
> Your VRoid character, standing on your desk as a figure you print and pose the way you like.
>
> The free Click Joints places ball and pin joints one at a time; the hinges with an end stop are Pro.
>
> Pro reads your character's rig and places the joints in one click. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning.
>
> Your character, from STL parts ready to print. Christmas sale: Pro Personal is 30% off on Superhive, ends Dec 26.
> https://dortus.com/click-joints/?utm_source=itch-devlog-xmas&utm_medium=social&utm_campaign=superhive-xmas-30

---

## Post 2 · Superhive nieuws (alleen als een maker daar kan posten) · vr 25 dec 16:00 NL (09:00 CST)

utm_source: `superhive-post-xmas` (alleen als label: deze link blijft op Superhive en is per bron niet meetbaar, zie Meten).

**Titel:** Two days left: Click Joints Pro 30% off

**Tekst:**
> Merry Christmas. Got a character you'd like on your desk?
>
> Click Joints Pro reads your character's rig and places the joints in one click. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning.
>
> Your VRoid or VRM character, as a poseable figure from STL parts ready to print. Pro Personal is 30% off until Dec 26.
> https://superhivemarket.com/products/click-joints-pro?utm_source=superhive-post-xmas&utm_medium=social&utm_campaign=superhive-xmas-30

---

## Meten
- **Post 1:** meetbaar. Bezoek op dortus.com met `utm_source=itch-devlog-xmas` in Umami, en daarna kliks op de knop `koop-superhive-pro` (of `koop-gumroad-pro`) vanaf die bezoekers. `itch-devlog-xmas` hoort als nieuwe bron in `BRONNEN` van `meters/bronnen.py` (eigenaar meters; niet door mij aangepast).
- **Post 2:** niet meetbaar per bron. Links die op Superhive landen ziet Umami niet, en Superhive toont geen verkoop per bron (`meters/LEESMIJ.md`). Alleen het totaal aan Superhive-verkopen van 22 tot 26 dec telt.
- Na plaatsen: één regel per post in `commercie/geplaatst.md`, met de link van de post.

## Keuring
Zie `n4-kerstposts-keuring.md` (keuring versie 1 en nakeuring).
