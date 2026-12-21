# Superhive-actie Click Joints Pro 30%: controle vooraf (rol 2 Kooproute)

Gemaakt ma 21 dec 12:40 NL (date -u 11:39 plus 1 uur). Alleen gelezen, niets gewijzigd, niet ingelogd.
Bronnen: `commercie/geplaatst.md` r229, r459, r826, r878; `commercie/plaatsrij/2026-12-22-kerstkorting-pro.md` (kaart) en `keuring-2026-12-16-kerstkorting-pro.md`; `meters/winkeltekst/superhive-click-joints-pro.txt`; `commercie/plaatsrij/2026-12-14-winkeltekst-pro-kort/superhive.html`; `commercie/filmpjes/week-1218/A1/bron.md`; `organisatie/codex/team/reis-d/uitslag.md`; git log.

## 0. Wat ontbreekt: Superhive blokkeert curl vanaf deze machine

- `curl -sL https://superhivemarket.com/products/click-joints-pro` gaf ma 21 dec 11:31 UTC **HTTP 403**, 5218 bytes, Cloudflare-pagina "Sorry, you have been blocked". Ook `https://support.superhivemarket.com/article/315-creator-sale-campaigns` gaf 403 (11:39 UTC). GEZIEN.
- Gisteren werkte het nog: `meters/winkeltekst/superhive-click-joints-pro.txt` is GEZIEN met curl op 20 dec 14:23 NL.
- Ik heb de blokkade niet omzeild (geen andere headers of omwegen). Daarom kon ik vandaag niet lezen: paginadata (`"on_sale"`, `"price"`, `min_price`, `max_price`), versie in de pagina, kooplink en de helptekst over de tijdzone. Alles hieronder over de live pagina komt uit de repo, met datum.
- Gevolg voor de controle om 00:05 en 00:30: de curl-regels uit de kaart (S5) werken waarschijnlijk niet. Nodig: Chrome op de HP (Thijs, punt 1 op het bord) of een curl vanaf een andere verbinding. Eerst om 23:00 NL één keer proberen of curl weer 200 geeft.

## 1. Start en einde in NL-tijd

Ingevuld in het dashboard (r878, GEZIEN door de hoofdchat 16 dec 22:41): start `2026-12-21 17:00`, einde `2026-12-26 23:59`, label CDT. Help 315 zegt "Central Daylight Time (CDT)" (keuring A1, GEZIEN 16 dec).

| Lezing | Start NL | Einde NL |
|---|---|---|
| Superhive rekent in Central Time van de kalender (december = CST, UTC-6) | **di 22 dec 00:00** | **zo 27 dec 06:59** |
| Superhive rekent vast in CDT (UTC-5) | ma 21 dec 23:00 | zo 27 dec 05:59 |

- Welke het is: **GOK**. Geen bewijs in de repo. De intro-campagne van 3 dec (r229) is met 7 uur verschil ingevuld (20:30 NL = 13:30 "CDT"), dus de hoofdchat rekende toen al met CST, maar niemand heeft gemeten op welk moment die campagne echt aanging.
- Zeker onder beide lezingen: korting loopt van di 22 dec 00:00 tot zo 27 dec 05:59 NL. Daarbij komt tot 30 minuten herindexering (help 315, keuring A1), dus zichtbaar uiterlijk 22 dec 00:30 NL.
- Te beslissen met één meting: staat `"on_sale":true` al om ma 21 dec 23:30 NL, dan is het CDT. Zo niet, en wel om 00:30, dan CST. Daarna één regel in geplaatst.md, zodat de volgende actie geen GOK meer is.
- In alle teksten "Dec 22 to Dec 26" (kaart) klopt onder beide lezingen voor Europa en de VS; geen wijziging nodig.

## 2. Ingepland, zichtbaar en prijs

- Ingepland: ja, campagne 2151 "Christmas 2026 Pro 30", alleen Click Joints Pro, 30% (r878, GEZIEN 16 dec). Sindsdien niet meer nagekeken in het dashboard (geen latere regel in geplaatst.md).
- Zichtbaar nu: kon ik niet zien (403). Op 16 dec 22:41 nog geen korting live (curl, r878), zoals bedoeld.
- Prijs straks: Personal $19 min 30% = **$13.30** (`"price":1330`). Studio $49 min 30% = **$34.30**: GOK, de help zegt niet dat de korting ook op de licentie-upgrade werkt (keuring A12).
- **Grootste risico:** "Sitewide Sales: Always Participate" staat AAN (r459, GEZIEN 9 dec). Kondigt Superhive alsnog een sitebrede wintersale aan, dan zet Superhive onze campagne stil uit (rood kruisje in de lijst, help 315). Stap S1 van de kaart ("op ma 21 dec nog eens") moet dus vandaag nog in het dashboard (`https://superhivemarket.com/creator/sitewide_settings`). Dat kan alleen via Chrome (ingelogd); niet gedaan door mij.

## 3. Juiste Pro-versie

- Laatste uitgebrachte Pro: **1.2.30** (nekfix VRoid). Op Superhive geplaatst 15 dec 22:14 NL voor Personal en Studio, "Version was successfully created." (r826, GEZIEN door de hoofdchat). `PRO_VERSIE: "1.2.30"` in `.github/workflows/blender-gewrichten-e2e.yml` r33 (GEZIEN).
- Geen nieuwere Pro-versie uitgebracht: na r845 (16 dec) noemt geplaatst.md geen Pro-zip meer. `betaald/glad.py` ("Pro 1.2.31") is niet geregistreerd (`architectuur.md:203`).
- Of de pagina vandaag 1.2.30 toont: niet gezien (403). Controle hieronder.

## 4. Kooplink

- dortus.com/click-joints/ geeft 200 en heeft 5 Superhive-knoppen, alle naar `https://superhivemarket.com/products/click-joints-pro?...` met eigen utm (GEZIEN curl 21 dec 11:4x UTC). Eén daarvan heeft `utm_source=blender&utm_medium=addon-prefs` op de dortus-pagina zelf (utm_content `blender-landing-superhive`); telt dan als bezoek uit de add-on. Klein meetgat, geen koopprobleem.
- Of de Superhive-pagina zelf koopt (knop Add to cart, licentiekeuze): niet te zien met curl, ook niet zonder blokkade. Laatst bekende stand: pagina bestond 20 dec 14:23 (snapshot), laatste Superhive-verkoop 13 dec (r803).
- dortus.com: geen kerstbanner (`kerst-sale` 0 keer in `/click-joints/`, GEZIEN). De kaart plant die banner, met tekst "Applied automatically on Gumroad and Superhive". Niet mijn plek; wel melden, want zonder banner ziet een dortus-bezoeker de actie pas op Superhive.

## 5. Nek: eerlijk of niet?

- Op Superhive staat (geplaatste tekst 14 dec, r746): "joints at the shoulders, neck and hips", "Ball joints at the shoulders and neck", "on the VRoid sample avatar Pro placed 9 of 9 joints; results differ per model", en "A joint that does not fit is skipped, and the list tells you why".
- Klopt dat met wat de koper krijgt (1.2.30)? **Ja, voor zover bekend.** De verkochte zip 1.2.30 op VRoid AvatarSample_D, 300 mm, Make watertight, Figure from rig: 9 gewrichten, met "Neck / Ball / ±20°" (`commercie/filmpjes/week-1218/A1/bron.md`, GEZIEN 17 dec door de maker van dat filmpje; A2 idem met nek ±30°).
- De overgeslagen nek uit reis-d zit in de huidige main, niet in 1.2.30: de oorzaak is waarschijnlijk d6b13b70a (16 dec 21:10 NL, schil van 2 voxels), en die commit is van na de Superhive-upload van 1.2.30 (15 dec 22:14 NL). Reis-d zag de reisproef nog slagen op bacb2b21 (code 1.2.30). GEZIEN met git log; de koppeling d6b13b70a = oorzaak is "sterk, niet bewezen" (reis-d).
- Dus: **geen aantoonbaar probleem in de Superhive-tekst, geen tekstwijziging voorgesteld.** Wel een harde voorwaarde: geen nieuwe Pro-versie uit main uploaden (op Superhive of elders) tijdens de actie zolang de nek in de reisproef wordt overgeslagen. Dan zou "9 of 9" voor nieuwe kopers niet meer kloppen.
- Kanttekening: het VRoid-pad met "Body + 2 parts" (gezicht en haar mee) is in 1.2.30 alleen door CI gedekt (reis-d, stap 14 OK op bacb2b21), niet door een eigen proef van mij.

## 6. Nakijklijst hoofdchat

**Vandaag, vóór 22:00 NL (Chrome nodig):**
1. Dashboard Sale Campaigns: campagne 2151 staat er, actief, start 2026-12-21 17:00, eind 2026-12-26 23:59, alleen Click Joints Pro, 30%, geen rood kruisje.
2. Sitewide Sale Settings: geen sitebrede sale tussen 21 en 27 dec. Staat er een: campagne gaat niet aan; dan "on Superhive" uit banner en Shorts houden.
3. Product Click Joints Pro, Versions: 1.2.30 staat bovenaan bij Personal en Studio.

**ma 21 dec 23:00 en 23:30 NL (tijdzonetest):** curl op de productpagina. Geeft hij 200: noteer `"on_sale"` en `"price"`. `true` en `1330` om 23:30 = Superhive rekent in CDT. Geeft hij 403: hetzelfde in Chrome, privévenster, uitgelogd.

**di 22 dec 00:05 NL:**
1. Pagina laden (curl als hij 200 geeft, anders Chrome uitgelogd): `"on_sale":true`, `"price":1330`. Nog `false` is om 00:05 geen fout (tot 30 min herindexering).
2. Doorgestreepte $19 en $13.30 zichtbaar bij Personal.
3. Versie op de pagina 1.2.30.

**di 22 dec 00:30 NL:**
1. `"on_sale":true` en `"price":1330`. Nog steeds `false`: dashboard, campagnestatus (rood kruisje = sitebrede sale). Dan banner en Shorts zonder "Superhive".
2. Studio kiezen: $34.30 of $49? Noteer het; bij $49 blijft "Studio $34.30" uit alle teksten (die GOK uit de kaart vervalt).
3. Kooproute: Add to cart, winkelwagen toont $13.30 (Personal) zonder code. Niet afrekenen.
4. Lijst `https://superhivemarket.com/products?on_sale=true`: staat Click Joints Pro erin, op welke plek.
5. Eén regel in geplaatst.md met tijd (date), prijs, on_sale, Studio-prijs en de tijdzone-uitslag.

**zo 27 dec ±08:00 NL:** `"on_sale":false` en `"price":1900` (kaart, terugzetplan).

## 7. Tekstwijziging

Geen. Er is geen aantoonbaar probleem met de nektekst of de prijs in de huidige Superhive-tekst. De kaart zegt bovendien: beschrijving op Superhive niet aanpassen, de doorgestreepte prijs toont Superhive zelf.
