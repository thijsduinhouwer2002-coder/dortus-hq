# Plaatsblok definitief, ma 21 dec avond tot di 22 dec (rol 2, UUR-1833)

Gemaakt ma 21 dec 18:35 NL (date -u 17:35 plus 1 uur). Alleen gelezen, niets geplaatst of gecommit. Vervangt `plaatsblok-vanavond.md` als werkvolgorde voor de plaatser.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Superhive geeft curl 403 (Cloudflare). Omzeilen doen we niet: Superhive alleen in Chrome.
Na elk stuk één regel onderaan `commercie/geplaatst.md` met de tijd uit `date`. Testkliks alleen met `utm_content=hoofdchat-test`.
**Gumroad-korting (G1, XMAS30) blijft erbuiten** zolang Thijs niet heeft geantwoord (bord r100). Daarom geldt voor dortus.com alleen de variant "Superhive only", tenzij Gumroad om 00:30 toch zelf korting toont (zie 1b).

## ONTBREEKT (niet zelf gemaakt)
1. **OPGELOST en GEKEURD (nakeuring A2-3 akkoord, onderaan winkel-a2.md): itch Pro, derde A2-zin.** Vervanging staat nu in `winkel-a2.md`, blok "A2-3 itch Pro snapshot r54" (stap 2a). Oorspronkelijke melding: Live (curl 21 dec 17:3x UTC, `grep -c 'list tells you'` = 3) staat behalve r82 en r90 ook in de alinea "Results differ per model..." (snapshot `meters/winkeltekst/itch-click-joints-pro.txt` r54): "...and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why." `winkel-a2.md` heeft daar geen gekeurde vervanging voor. Gevolg: stap 2a op itch maakt de pagina niet A2-schoon; de nacontrole `list tells you` = 0 haalt hij niet (wordt 1). Nodig: één vervangzin in winkel-a2.md plus nakeuring. Voorstel voor de maker (niet gekeurd, niet plaatsen): dezelfde slotzin als op Superhive, "Some joints may be skipped, so check every joint before you print, even if you see no warning."
2. **Antwoordkaarten voor nieuwe klantreacties in thijs@dortus.com (stap 4a).** Die bestaan pas als iemand de inbox gelezen heeft. Per reactie eerst een kaart en een keuring, dan pas versturen.
3. **Gumroad-only kerstvariant** voor dortus.com. Alleen nodig als Superhive om 00:30 geen korting toont en Gumroad wel. Zonder G1 is dat niet te verwachten.
4. **OPGELOST en gekeurd: Superhive-tabbladen FAQ en Documentation.** Keuring "A2-TABS Superhive" onderaan `winkel-a2.md`: FAQ AKKOORD, Documentation AKKOORD. Toetsscript `organisatie/codex/samenwerking/groei/superhive-a2-tabs.py`. De drie vervangingen staan in stap 2a.

## Volgorde

| Stap | Stuk | Plaatser | Wanneer (NL) |
|---|---|---|---|
| 1 | Superhive-controle, dan de kerstregel op /click-joints/ en /yt/ | hoofdchat (Chrome) | dashboard vóór 22:00; 23:00 en 23:30 tijdzonetest; 00:05; besluit en plaatsen 00:30 |
| 2a | Superhive Pro: beschrijving (2 zinnen), FAQ (1), Documentation (2); itch Pro: r54, r82 en r90 | hoofdchat (Chrome) | vanavond, vóór 00:00 |
| 2b | Pro-alinea op itch gratis | hoofdchat (Chrome) | vanavond |
| 2c | Antwoord "Too thin" op itch gratis | hoofdchat (Chrome) | vanavond |
| 2d | Strip-regel vervangen (K3): itch gratis, Gumroad gratis, BOOTH | hoofdchat (Chrome) | alle drie vanavond |
| 3 | Short Neck | Roep (Metricool) | gewone versie nu; xmas-versie pas na 1 |
| 4 | Inbox, daarna 3 vervolgmails | hoofdchat (Chrome, Gmail) | zodra thijs@dortus.com werkt; mails di 22 dec 18:00, 18:20, 19:40 |
| 5 | Bambu-forum 264124/6 | hoofdchat | alleen na een ja van Thijs |

---

## 1. Superhive-actie en kerstregel op dortus.com

### 1a. Controle in Chrome (bron `superhive-actie.md` §6)
- **Vóór 22:00:** dashboard Sale Campaigns: campagne 2151 actief, start 2026-12-21 17:00, eind 2026-12-26 23:59, alleen Click Joints Pro, 30%, geen rood kruisje. `https://superhivemarket.com/creator/sitewide_settings`: geen sitebrede sale tussen 21 en 27 dec. Product, Versions: 1.2.30 bovenaan bij Personal en Studio.
- **23:00 en 23:30:** `https://superhivemarket.com/products/click-joints-pro`, privévenster, uitgelogd: prijs en doorgestreept ja of nee. Korting al om 23:30 = Superhive rekent in CDT, anders CST.
- **00:05:** zelfde pagina. Nog geen korting is dan nog geen fout (tot 30 min herindexering).
- **00:30, beslismoment:**
  1. Personal doorgestreept $19 met $13.30? Studio-licentie $34.30 of $49?
  2. Add to cart: winkelwagen $13.30 zonder code. Niet afrekenen.
  3. Gumroad, privévenster, de echte hero-knop-URL: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=dortus&utm_medium=click-joints&utm_campaign=hero&utm_content=hoofdchat-test`. Verwacht zonder G1: $19, dus Gumroad = nee.
  4. Regel in geplaatst.md: tijd, Superhive Personal en Studio, Gumroad, tijdzone-uitslag.

### 1b. Variant kiezen
Alle patches staan in `organisatie/codex/team/rollen-2112/`. Steeds één variant per pagina.

| Superhive-korting om 00:30 | Gumroad $13.30 via knop-URL | Studio $34.30 in beide | Plaats | Keuring |
|---|---|---|---|---|
| ja | nee (verwacht, G1 uit) | n.v.t. | `superhive-banner.patch` + `yt-xmas.patch` | `superhive-banner-keuring.md` nakeuring v2 AKKOORD; `yt-xmas-keuring.md` AKKOORD |
| ja | ja | ja | `superhive-banner-beide-studio.patch` + `yt-xmas-beide-studio.patch` | `kerst-beide-keuring.md` nakeuring AKKOORD |
| ja | ja | nee | `superhive-banner-beide.patch` + `yt-xmas-beide.patch` | idem |
| nee | ja | n.v.t. | niets (ONTBREEKT 3) | |
| nee | nee | n.v.t. | niets; ook Short-xmas niet (stap 3) | |

Studio op Superhive $49 bij de variant "Superhive only": plaats de patch zoals hij is. Mag-punt 2 ("Pro Personal is 30% off") is niet als patch gekeurd en is geen blokkade (nakeuring v2: "Open, geen blokkade").

**Plaktekst variant Superhive only** (letterlijk uit de patches):
- /click-joints/ r96 en r118, knoptekst: `Get it on Superhive, $19` wordt `Get it on Superhive, 30% off`.
- /click-joints/ nieuwe regel onder de hero-note (r121):
  `<p class="note sale-xmas">Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26. <a href="https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=superhive-xmas-30&amp;utm_content=hero-note" data-umami-event="koop-superhive-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="xmas-30">See it on Superhive</a></p>`
- /yt/ nieuwe regel onder de vat-note (r48):
  `<p class="small sale-xmas">Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26. <a href="https://superhivemarket.com/products/click-joints-pro?utm_source=youtube&amp;utm_medium=short&amp;utm_campaign=superhive-xmas-30&amp;utm_content=yt-note" data-umami-event="koop-superhive-pro" data-umami-event-pagina="yt" data-umami-event-plek="xmas-30">See it on Superhive</a></p>`

**Toepassen:** bestemmingen `dortus-site/click-joints/index.html` (https://dortus.com/click-joints/) en `dortus-site/yt/index.html` (https://dortus.com/yt/). In dortus-site: `git -c core.autocrlf=false apply --check <pad>/<patch>`, dan `apply`, dan live zetten zoals gewoonlijk.

**Vooraf nagekeken (21 dec 17:34 UTC):** verse curl /click-joints/ (200, 31681 bytes, byte voor byte gelijk aan dortus-site) en /yt/ (200, 6789 bytes). In een losse map met `core.autocrlf=false`: alle zes patches `apply --check` OK, toegepast en daarna `apply -R --check` OK. In dortus-site `--check` OK voor `superhive-banner.patch` en `yt-xmas.patch`. `yt/index.html` heeft een ongecommitte wijziging van een ander (utm_campaign=sample_joint op de Gumroad-links, r44 en r72). De Superhive-only-patch raakt die regels niet. De beide-patches veranderen r44 wel: daar eerst `--check` in dortus-site; faalt hij, dan die andere wijziging eerst laten afronden.

**Curl-controle na plaatsen:**
- Superhive only: `curl -sL https://dortus.com/click-joints/` geeft voor `grep -c 'superhive-xmas-30'` 1, voor `grep -c 'Get it on Superhive, 30% off'` 2 en voor `grep -c 'Get it on Superhive, \$19'` 0. `curl -sL https://dortus.com/yt/` geeft voor `grep -c 'superhive-xmas-30'` 1.
- Beide winkels: /click-joints/ `gumroad-xmas-30` 1, `Get it on Gumroad, 30% off` 2, `Get it on Superhive, 30% off` 2; /yt/ `gumroad-xmas-30` 1.
- Testklik in Chrome op de nieuwe regel, met `utm_content=hoofdchat-test`: komt op de Superhive-pagina met de korting zichtbaar.

**Terugdraaien:** hoofdchat, zo 27 dec 07:00 NL met een wekker. Eerder, en meteen, als de korting op Superhive verdwijnt. In dortus-site `git -c core.autocrlf=false apply -R` met dezelfde patch, live zetten. Controle: `grep -c '30% off'` 0 op beide pagina's, `grep -c 'Get it on Superhive, \$19'` 2 op /click-joints/. Bij de beide-variant ook `grep -c 'Normally'` 0 en `grep -c 'Get Click Joints Pro, \$19'` 3.

## 2. Winkelteksten

### 2a. Superhive Pro en itch Pro (bron `winkel-a2.md`, keuring `kerst-beide-keuring.md` item 2, nakeuring AKKOORD)
**Superhive**, https://superhivemarket.com/products/click-joints-pro, makerdashboard, beschrijving (Overview). Alleen de beschrijving; tijdens de actie geen nieuwe versie uploaden.
- Stap 5. Oud: `5. Look and bend: drag Bend. Past the stop, the parts turn red. A skipped joint tells you why.`
  Nieuw: `5. Look and bend: drag Bend. Past the stop, the parts turn red. Check every joint before you print.`
- Onder "Honest when it cannot". Oud: `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why. No rig? Use the six body-part buttons.`
  Nieuw: `Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our Mixamo test figure 7, on one buyer's own Mixamo model only the two elbows. Some joints may be skipped, so check every joint before you print, even if you see no warning. No rig? Use the six body-part buttons.`
- Controle (Chrome, uitgelogd): op de beschrijvingspagina zoeken naar "tells you why" geeft 0 treffers en "even if you see no warning" 1. Screenshot.

**Superhive Pro, tab FAQ** (keuring A2-TABS in `winkel-a2.md`, AKKOORD). Bestemming: Superhive-makerdashboard, product Click Joints Pro bewerken, tab FAQ. Live: https://superhivemarket.com/products/click-joints-pro/faq.
- Oud (1 keer): `A joint that does not fit is skipped, and the list tells you why.`
- Nieuw: `Some joints may be skipped, so check every joint before you print, even if you see no warning.`
- De zin ervoor blijft: "Results differ per model: on the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7, and on one buyer's own Mixamo model only the two elbows."
- Controle op /faq (Chrome, of curl als die 200 geeft): `tells you why` gaat van 1 naar 0, `says why` blijft 0, `even if you see no warning` gaat van 0 naar 1.
- Terug: de nieuwe zin weer vervangen door de oude; de tellingen worden dan weer 1, 0, 0.

**Superhive Pro, tab Documentation** (keuring A2-TABS, AKKOORD). Bestemming: hetzelfde bewerkscherm, tab Documentation. Live: https://superhivemarket.com/products/click-joints-pro/docs.
- Vervanging 1. Oud (1 keer): `The list shows each joint with its type and range. A joint that does not fit is skipped, and the list says why.`
  Nieuw: `Check the type and range of each listed joint. Some joints may be skipped, so check every joint before you print, even if you see no warning.`
- Vervanging 2, in de lijst "Figure printing checklist". Oud (1 keer): `Every joint in the list placed, or skipped with a reason you have read.`
  Nieuw: `Compare your model with the joints you expected. Check for missing joints even if you see no warning.`
- De Pro-testknoppen blijven staan ("Print the Fit test strip first ... click Fit test: ball or Fit test: hinge" en "Fit test strip printed").
- Controle op /docs: `says why` gaat van 1 naar 0, `with a reason` van 1 naar 0, `tells you why` blijft 0, `even if you see no warning` gaat van 0 naar 2 en `Fit test` blijft 5.
- Terug: beide nieuwe zinnen weer vervangen door de oude, in omgekeerde volgorde; de tellingen worden dan weer 1, 1, 0, 0, 5.
- Vooraf, als er een verse kopie is: `python3 -I organisatie/codex/samenwerking/groei/superhive-a2-tabs.py <faq.html> <docs.html>`. Dat moet "faq 1 ..." en "docs 2 vervangingen lokaal getest" geven. Een fout ("Herbeoordelen") betekent dat de live tekst veranderd is: dan niet plaatsen.

**itch Pro**, https://thijs-dortus.itch.io/click-joints-pro, Edit game, beschrijving.
- r82. Oud: `Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try.`
  Nieuw: `Honest when it can not. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning.`
- r90. Oud: `Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).`
  Nieuw: `Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may be skipped, so check every joint.`
- r54 (blok A2-3 in `winkel-a2.md`, GEKEURD, nakeuring A2-3 akkoord). Oud: `Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. A joint that does not fit is skipped, and the list tells you why.`
  Nieuw: `Results differ per model. On the VRoid sample avatar Pro placed 9 of 9 joints, on our test figure with a Mixamo rig 7 (the hips sat too close to other joints at 30 cm), and on one buyer's own Mixamo model only the two elbows. Some joints may be skipped, so check every joint before you print, even if you see no warning.`
- Curl-controle (alle drie geplaatst): `curl -sL https://thijs-dortus.itch.io/click-joints-pro` geeft voor `grep -c 'list tells you'` 0, voor `grep -c 'even if you see no warning'` 2, voor `grep -c 'tells you which'` 0 en voor `grep -c 'and what to try'` 0. Nu (vóór plaatsen): 3, 0, 1, 1. Blijft A2-3 nog liggen (keuring niet klaar), dan na r82 en r90: 1, 1, 0, 0.

### 2b. Pro-alinea op itch gratis (bron `verkoop-2112/itch.md`, keuring `verkoop-2112/PRO-2112-B-keuring.md`: nakeuring AKKOORD en wijziging A2 AKKOORD)
- **Bestemming:** https://thijs-dortus.itch.io/click-joints, Edit game, beschrijving. Onder de kop "Want a whole figure that moves?" vervangt dit de alinea die begint met "Want your whole character as a poseable figure? Click Joints Pro (paid) does it with one button...". Plek: direct vóór de regel "Click Joints Pro: duinhouwer8.gumroad.com/l/click-joints-pro". Die regel en de gif blijven staan.
- **Plaktekst (HTML):**
```html
<p>Picture your own character standing on your desk, posed the way you like. Click Joints Pro gets you there with one button, Figure from rig: it reads the rig and places the joints in one click: ball joints at the shoulders and neck, a ball joint or a hinge at the hips, and hinges at the elbows and knees that stop where your rig stops (or at 135° when the rig has no limit). The free version above places ball and pin joints one at a time; the hinges with an end stop are Pro. It reads VRoid avatars (.vrm), Mixamo and VRChat FBX, Rigify, MMD, CATS and Unity humanoid bone names. No Blender experience needed. Results vary by model: check every joint before you print. See exactly how it works: <a href="https://dortus.com/click-joints/docs/?utm_source=itch&amp;utm_medium=store-page&amp;utm_campaign=free-to-pro#from-rig">Figure from rig in the guide</a></p>
```
- **Curl-controle:** `curl -sL https://thijs-dortus.itch.io/click-joints` geeft voor `grep -c 'free-to-pro'` 1, voor `grep -c 'check every joint before you print'` 1, voor `grep -c 'Want your whole character as a poseable figure'` 0 en voor `grep -c 'utm_source=itch-free'` 3 (gelijk aan nu). Nu (vóór plaatsen): 0, 0, 1, 3.

### 2c. Antwoord "Too thin" (bron `verkoop-2112/forum.md` "Vraag 1", keuring `verkoop-2112/PRO-2112-E-keuring.md`: nakeuring AKKOORD)
- **Bestemming:** https://thijs-dortus.itch.io/click-joints, Comments, Reply onder de reactie met "Too thin here for a ball joint" (rond 8 dec), account thijs_dortus. Nu nagekeken: 1 reactie en geen antwoord eronder (`Sorry this sat here` 0). De nieuwste gratis versie is nog 0.1.14 (`curl -s https://extensions.blender.org/add-ons/click-joints/`, eerste treffer 0.1.14, 21 dec 17:3x UTC). Staat er bij het plaatsen al een antwoord, of is er een nieuwere versie: niet plaatsen.
- **Plaktekst:**
```
Sorry this sat here without an answer. I make Click Joints, so here is what that message means and what fixes it.

"Too thin" means the wall around the ball would be thinner than 0.8 mm, or the ball would stick out of the mesh, so nothing is cut. A red wire sphere marks the spot.

When you get it on every spot, the cause is almost always the size of the model, not the spot:

1. Update to the latest free version (0.1.14). Download the zip from this page, then in Blender go to Edit > Preferences > Get Extensions, click the arrow at the top right and choose Install from Disk. If you installed it from Blender Extensions instead, you can update it there.
2. If you clicked "Convert to mm" in an older version, first set Scene properties > Units > Unit Scale back to 1.0.
3. Scale the figure to about 30 cm: select the armature, press S and scale until the mesh is about 0.3 m tall. Check it with N > Item > Dimensions Z on the mesh. Smaller figures have arms that are too thin for a ball.
4. Then look at the size line in step 1 of the panel. If it still shows a "Convert to mm" button, click it.
5. If you typed a Diameter in step 2, make it smaller or click Auto to turn Auto back on.
6. Try a thick spot first, like the shoulder or the hip, before wrists and ankles.

If it still says Too thin after that, reply here with a screenshot of the panel and I'll take a look.
```
- **Curl-controle:** `curl -sL https://thijs-dortus.itch.io/click-joints` geeft voor `grep -c 'Sorry this sat here without an answer'` 1. Plus een screenshot van het antwoord onder de vraag.

### 2d. Strip-regel vervangen, PRO-2112-K3 (bron en controle `verkoop-2112/strip-winkel-k3.md`, curl 21 dec 17:3x en 17:41 UTC)
Waarom: alle drie verwijzen naar https://dortus.com/click-joints/#fit-test, en daar staat geen download meer ("The free fit test strip is being updated..."). Keuring: onafhankelijke controle rol 2 in strip-winkel-k3.md. EN akkoord, getoetst aan de claimlijst (B3, C2, C3, C5). JA: taalkeuring **AKKOORD** (blok "Taalkeuring JA" onderaan strip-winkel-k3.md); we nemen de aanbevolen variant met プリント en 1か所, die volgens dezelfde keuring zonder nieuwe keuring mag.
Nieuwe EN-zin (zonder link): `Before printing the whole figure, print one joint from your model and check how it fits.`

**itch gratis**, https://thijs-dortus.itch.io/click-joints, Edit game, beschrijving. Gaat samen met 2b in één bewerking.
- Oud, het stuk vóór de regelbreuk: `Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test` (de URL is de link). Nieuw: de EN-zin. `Works best on figures ...` blijft direct erna, na de regelbreuk.
- Controle: `curl -sL https://thijs-dortus.itch.io/click-joints` geeft voor `grep -c 'fit-test'` 0, voor `grep -c 'Fit test strip'` 0, voor `grep -c 'print one joint from your model'` 1 en voor `grep -c 'Works best on figures with separate arms and legs'` 1. Nu: 1, 1, 0, 1.
- Terug: de oude tekst met de link terugzetten, dan weer 1, 1, 0, 1.

**Gumroad gratis**, https://duinhouwer8.gumroad.com/l/click-joints-free, producteditor, Description. Het is een eigen alinea, tussen "Install: drag the zip into Blender, ..." en "Works best on figures ...".
- Oud: `Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test` (de URL is de link). Nieuw: de EN-zin.
- Controle: `curl -sL https://duinhouwer8.gumroad.com/l/click-joints-free` geeft voor `grep -c 'fit-test'` 0, voor `grep -c 'Fit test strip'` 0, voor `grep -c 'every printer is different'` 0, voor `grep -c 'print one joint from your model'` 2 en voor `grep -c 'Works best on figures with separate arms and legs'` 2. Nu: 2, 2, 2, 0, 2. Daarna nakijken of titel en prijs niet veranderd zijn (opslaan kon eerder een titel terugzetten, geplaatst.md 16 dec 19:10).
- Terug: de oude alinea met de link terugzetten, dan weer 2, 2, 2, 0, 2.

**BOOTH**, https://dortus.booth.pm/items/9296940, beschrijving (BOOTH-beheer, artikel 9296940), regel 25 van 39.
- Oud: `プリンターごとに差があるので、まず Fit test strip をプリントしてください：https://dortus.com/click-joints/#fit-test`
- Nieuw: `フィギュア全体をプリントする前に、ご自身のモデルの関節を1か所だけプリントして、はめ合いを確認してください。`
- Controle: `curl -s https://booth.pm/ja/items/9296940.json` geeft voor `grep -c 'fit-test'` 0, voor `grep -c 'Fit test strip'` 0 en voor `grep -c 'はめ合いを確認してください'` 1 en voor `grep -c '関節を1か所だけプリントして'` 1. De beschrijving houdt 39 regels en `"price":"¥ 0"` blijft. Nu: 1, 1, 0, 0.
- Terug: de oude regel 25 letterlijk terugzetten, dan weer 1, 1, 0, 0.

## 3. Short Neck (bron `rollen-2112/short-neck.md` r39 tot r59, keuring `rollen-2112/short-neck-keuring.md`: slot AKKOORD, klikroute AKKOORD, A2-correctie AKKOORD zonder nakeuring)
De A2-blokkade uit `plaatsblok-vanavond.md` is opgelost. Nagekeken met grep: in short-neck.md staat geen `search "Click Joints Pro"` meer, en `tells you why` alleen in de ingetrokken bijvangst (r106). Regel 48 zegt nu "Results vary by model: some joints may be skipped, so check every joint before you print."
- **Bestemming:** YouTube Shorts @Dortusapps via Metricool. Vinkje Altered or synthetic content aan (ElevenLabs-stem).
- **Gewone versie** (mag nu): `commercie/filmpjes/codex-vroid-af/vroid-neck-pro.mp4`. Titel: `What holds her head on? A ball joint in Blender`. Beschrijving: het codeblok in short-neck.md r43 tot r56, **zonder** de regel "Click Joints Pro is 30% off on Superhive until Dec 26: ...".
- **Xmas-versie** (alleen tussen di 22 dec 00:00 en zo 27 dec 06:59 NL, en pas als de korting in Chrome zichtbaar is op de Superhive-pagina, tijd met `date`): `vroid-neck-pro-xmas.mp4`. Zelfde titel, het hele codeblok r43 tot r56. Is Studio dan niet zichtbaar afgeprijsd, dan wordt r50 `Pro Personal is 30% off on Superhive until Dec 26: superhivemarket.com/products/click-joints-pro`. Niet zo inplannen dat hij na de actie verschijnt.
- Geen klikclaim ("link below"). Geen Pro-zip uit main uploaden tijdens de actie.
- **Controle:** Metricool-status Published (GEZIEN). `curl -s "https://www.youtube.com/feeds/videos.xml?channel_id=UCTspMNCOwnBkGT2LZ7tB2dg" | grep -c "What holds her head on"` geeft 1; bij 503 de Shorts-URL uit Metricool met curl (200). Label synthetische inhoud aan in YouTube Studio (screenshot).

## 4. Inbox thijs@dortus.com, dan 3 vervolgmails
- **4a:** Gmail thijs@dortus.com: Inbox, Verzonden, Gepland, archief, spam. Elke klantreactie sinds 18 dec: eerst een antwoordkaart en een keuring (ONTBREEKT 2). BOOTH-bestelmelding 19 dec nakijken in het BOOTH-verkopersoverzicht (status, bedrag, valuta). Geen namen of ordernummers in git. Controle: per reactie één regel in geplaatst.md.
- **4b:** tekst letterlijk uit `verkoop-2112/mail.md`, de codeblokken "### 1. maker R9-2", "### 2. maker R17-22" en "### 3. maker R6-3", elk in hun eigen draad (Re:). Keuring `verkoop-2112/PRO-2112-D-keuring.md`: Akkoord ja. De STATUS-regel in mail.md ("nog niet gekeurd") is verouderd.
  - Vooraf per draad: kwam er iets van hen, dan eerst daarop antwoorden. Staat er al iets gepland: niets sturen. Code opnieuw met curl: `valid true` = versturen, `sold_out` = deze mail vervalt.
  - Tijden NL: 18:00 en 18:20 van vandaag zijn voorbij. Mail 2 gaat di 22 dec 18:00, mail 3 di 22 dec 18:20, mail 1 vroegst di 22 dec 19:40. Minstens 20 min ertussen, ze tellen mee in de 20 per dag.
  - Controle: in Verzonden of "Verzending gepland voor ..." (GEZIEN). Eén regel per mail in geplaatst.md.

## 5. Bambu-forum 264124/6
Alleen na een ja van Thijs. Tekst: `verkoop-2112/forum-kopers.md`, blok "DEFINITIEF voor t/264124/6". Keuringen `PRO-2112-H-keuring.md` (nakeuring AKKOORD) en `PRO-2112-J-keuring.md` (AKKOORD). Codex zei eerder "niet plaatsen". Vooraf `curl -s https://forum.bambulab.com/t/264124.json`: nog 7 berichten, draad open. Na plaatsen: `posts_count` 8.

## Buiten dit blok
- PRO-2112-L (meter, `meters/bronnen.py`): intern, na keuring en vrijgave door Codex; zie `plaatsblok-vanavond.md` "Intern".
- /yt/ hero zegt "a joint at every shoulder, elbow, hip, knee and neck" (live, curl 21 dec). Dat valt onder de claimlijst voor rol 6 Site, niet onder dit blok.
