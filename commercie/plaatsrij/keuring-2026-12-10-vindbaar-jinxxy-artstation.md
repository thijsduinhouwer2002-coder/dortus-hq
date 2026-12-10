# Keuring vindbaar Jinxxy en ArtStation Click Joints Pro, do 10 dec 2026, aparte keurder (agent)
Wat ik keurde: `commercie/plaatsrij/2026-12-10-vindbaar-jinxxy.md` en `commercie/plaatsrij/2026-12-10-vindbaar-artstation.md` (werkboom, niet gecommit).
Bronnen: gekeurde kaart `producten/blender-gewrichten/winkel/plak-jinxxy-artstation.md`, `keuring-2026-12-10-vindbaar-winkels.md` (nakeuring ja), `2026-12-10-vindbaar-superhive.md`, `-gumroad.md`, `-itch.md`, `commercie/geplaatst.md` (7 dec), en curl (do 10 dec avond).

| Kaart | Akkoord |
|---|---|
| Jinxxy | **ja** |
| ArtStation | **ja** |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Jinxxy-stand nagedaan met curl: `jinxxy.com/Dortus/click-joints-pro` 404, `/click-cuts` 404, profiel `/Dortus` 200 met `"product_count":0`. Klopt met de kaart. | feit | hoog | |
| A2 | Zoekinstellingen Jinxxy nagedaan op `market/browse?search_query=ball+joint`: in de pagina staat `"search_fields":["name"]`, `"sort":"trending"`, `"tags":[]` als los filter en `"exclude_ai_generated"`. De bewering "zoekt alleen in de naam, tags zijn een filter" klopt. | feit | hoog | |
| A3 | Uitslagen nagedaan: ball joint 1 pagina met "Spring Joint Ball Pack V1 [VRChat]" en "Ball Jointed Doll Texture"; poseable met "poseable glasses"; 3d print met de Power Rangers-helm en "Power Sword ... STL File (3D Printing)"; vroid 3 pagina's. Gelijk aan de kaart. Twee kleine verschillen: "blender addon" geeft nu 3 pagina's (kaart: 2), en de zoek matcht losse woorden: op "action figure" staan ook "Lever Action Winchester" en "Selfie Stick with Action Camera". Dus geen printproduct op dat woord (klopt), maar wel meer namen dan "bijna alleen" doet denken, en de volgorde is trending, niet relevantie. | feit | hoog | zoek na plaatsen opnieuw (staat in deel 6 van de kaart) |
| A4 | Jinxxy-naam: "Ball Joints" en "Action Figure" kloppen met wat Figure from rig op een VRoid-avatar maakt (kogels aan schouders en nek, scharnieren met eindstop; gekeurde kaart 1e en "WHAT WE TESTED"). Geen v1.3, geen cijfers, niets over zelf geprint of "klikt", geen AI in de naam. | feit | hoog | |
| A5 | Jinxxy: geen VRM of VRChat in naam of tags; tags blijven `vroid`, `blender`, `blender-addon`, `3d-printing`. Moet-punt van het bezwaar van 7 dec (`geplaatst.md` 7 dec 20:49) blijft gerespecteerd. bjd terecht weggelaten. | feit | hoog | |
| A6 | Jinxxy: "niets plakken zonder vrijgave" en "geen tweede product" staan erin, met het advies als GOK. Goed. | feit | hoog | |
| A7 | ArtStation: 403 op `/marketplace` en `/dortus`, 200 op `robots.txt` (nagedaan). Botcontrole niet omzeild. Klopt. | feit | hoog | |
| A8 | ArtStation: titel is letterlijk de live Gumroad-naam (117, `-gumroad.md` rij 1); regels 3 en 4 zijn letterlijk de gekeurde en geplaatste zinnen van Superhive/Gumroad/itch (eerste zin en de Mixamo/VRChat-regel uit Moet 1 van die keuring); tags zijn letterlijk de itch-tags (`-itch.md` rij 3). De tweede alinea van de gekeurde kaart (`One button reads your rig: ... ball joints at the shoulders and neck`) blijft, dus geen heupkogel-belofte voor VRoid (Moet 2 van die keuring blijft opgelost). | feit | hoog | |
| A9 | ArtStation: "Hoe de zoek werkt: niet te zien (GOK)" en per zoekwoord "GOK" is eerlijk; de redenering leunt op gemeten winkels en zegt dat ook. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Lengtes (python): Jinxxy oude naam 89, nieuwe naam 113; ArtStation titel 117; eerste alinea ArtStation 263 (zelfde als live elders). In de Jinxxy-tabel staat "Naam (113 tekens)" in de kolom bij de oude naam; dat getal hoort bij de nieuwe. Een naamgrens op Jinxxy is niet bekend (GOK; er staan namen van 103 tekens live, GEZIEN). | feit | hoog | winkelregels |
| B2 | Cijfers en standen hebben GEZIEN of GOK; 404/403/product_count nagedaan. | feit | hoog | harde regel 5 |
| B3 | Geen persoonsgegevens: geen mailadres, geen Stripe-code (alleen dat er een mail was), belasting "staat bij Thijs". `check.py`: OK. Geen gedachtestreepjes (grep). | feit | hoog | harde regel 2, 8 |
| B4 | Geld: Search1API (402) niet bijgekocht; ArtStation-stap zegt "vraagt het om geld: niet doen, eerst melden". | feit | hoog | harde regel 1 |
| B5 | Stappen voor Thijs, Jinxxy: precies (dashboard, Products, status en reden letterlijk, support-ticket, één regel in hoofdchat). Goed. | feit | hoog | |
| B6 | Stappen voor Thijs, ArtStation: gratis account en PayPal/Payoneer zijn als GOK gemerkt; de menunamen "Sell", "Marketplace", "Start selling" niet, terwijl niemand ze gezien heeft. Klein. De STOP-voorwaarden van de gekeurde kaart (ja van Thijs op Studio $49, volgorde 2d) worden niet herhaald; "basis blijft de gekeurde kaart" dekt het, maar een lezer die alleen deze kaart leest mist het. | feit | midden | eerlijk over GOK |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Jinxxy-naam leest als droom en zoekwoord tegelijk: "Turn Your VRoid Avatar into a Poseable 3D Print Action Figure with Ball Joints". Beschrijving opent al met `Your avatar, as a poseable figure on your desk.` Niet braaf. | | |
| C2 | ArtStation opent met het beeld (`Your own character, standing on your desk, in any pose you like.`), daarna pas de techniek. Zelfde belofte als de andere winkels: goed voor wie vergelijkt. | | |
| C3 | ArtStation: `It reads Mixamo, CATS and Unity humanoid bone names.` en een alinea later `Recognises common bone names: Rigify, Mixamo, ...` zeggen bijna hetzelfde. | later één van de twee inkorten | klein |
| C4 | ArtStation: titel noemt nu VRChat en Mixamo, maar de slotregel (gekeurde kaart 2c punt 7) noemt alleen pixiv als merkhouder. | slotregel zoals Jinxxy: `VRoid, VRChat and Mixamo are trademarks of their owners. Dortus is not affiliated with the Blender Foundation, pixiv (VRoid), VRChat or Adobe (Mixamo).` | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | 8 | Op Jinxxy staat op ball joint, action figure en poseable geen enkel printgereedschap met het woord in de naam (GEZIEN); de nieuwe naam is daar de duidelijkste. ArtStation volgt de live Gumroad-tekst, die naast Pose to Print (superhivemarket.com/products/pose-to-print) de wens even helder opent en meer belooft wat klopt (gewrichten). |
| Zou ik het kopen op basis hiervan? | 8 | Als VRoid-speler op Jinxxy ja: naam zegt precies wat ik krijg. |
| Zou Thijs er trots op zijn? | 8 | Weinig nieuw, wel scherp, eerlijk en met een duidelijke stap voor hem. |

## Moet (blokkeert) / Kan (mag later)
**Moet**
Geen, voor beide kaarten.

**Kan**
- Jinxxy: in de tabel van deel 4 het getal 113 bij de nieuwe naam zetten (oude naam is 89).
- Jinxxy deel 3: "blender addon" geeft nu 3 pagina's, niet 2. En de zin `Wie "Ball Joints", "Poseable", "3D Print" en "Action Figure" in de naam heeft, staat daar bijna alleen.` iets voorzichtiger: de zoek matcht losse woorden ("Lever Action Winchester" op action figure) en sorteert op trending, dus een nieuw product zonder verkopen staat niet vanzelf bovenaan. Het is al GOK gemerkt in deel 5.
- Jinxxy: een terugvalnaam (de gekeurde van 89 tekens) als het formulier 113 tekens weigert.
- ArtStation stap 2: "Sell", "Marketplace", "Start selling" als GOK merken; en één regel "plakken pas na de STOP-voorwaarden en volgorde 2d van de gekeurde kaart".
- ArtStation: C3 (dubbele botnamenregel) en C4 (slotregel met VRChat en Mixamo als merk van hun eigenaar).
