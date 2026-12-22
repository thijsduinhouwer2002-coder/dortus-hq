# Koperronde Click Joints, di 22 dec 2026, 02:04 tot 02:20 NL

Als koper nagelopen met curl: Gumroad (profiel, Free, gratis figuur, Pro, bundel), dortus.com (/, /click-joints/, /yt/, /click-joints/docs/, /avatar/, support, terms) en alle links daarop. De 7 Pro-covers en de filmpjes op de site zijn gedownload en bekeken. Elke bevinding is om 02:12 opnieuw opgehaald. Niets aangepast. Volgorde: wat het meeste geld kan kosten staat bovenaan.

**Wat klopt:** XMAS30 staat vanzelf aan op Pro voor alle drie de opties. Alle Gumroad-knoppen op de vier dortus-pagina's kiezen de juiste licentie. Geen dode links. **Niet te controleren:** Superhive en blender.org/download geven 403 op curl.

## 1. Gumroad Pro vertelt een VRoid-maker niet hoe weinig schouders en heupen bewegen
- **Waar:** https://duinhouwer8.gumroad.com/l/click-joints-pro . "Swing an arm." en in de FAQ "A ball bends up to 30 degrees". Heupen: "ball joints at the shoulders and neck, and at the hips where a ball fits".
- **Mis:** de titel belooft "your VRoid character". Op ons eigen VRoid-voorbeeld halen de schouders 20°, geen 30°. Dat voorbeeld staat met de armen recht opzij, dus de bovenarmen kunnen niet langs het lichaam hangen. De heupen krijgen daar geen kogel maar een scharnier dat alleen naar voren gaat. Een koper ontdekt dat pas na het printen en vraagt dan zijn geld terug.
- **Bewijs:** "20°", "±20" en "sideways" staan 0 keer op Gumroad Pro. Op /avatar/ staat het wel: "Neck and shoulders: ball joints (±20°)" en "The leg does not move back or sideways" (Pro 1.2.25, 30 cm). Pro-cover 1 en 2 tonen de armen opzij.
- **Oud (FAQ):** `A ball bends up to 30 degrees; knees and elbows that bend one way and stop are a Pro hinge (90, 115 or 135 degrees).`
- **Nieuw:** `A ball bends 20 to 30 degrees each way, depending on your model; knees and elbows that bend one way and stop are a Pro hinge (90, 115 or 135 degrees). On our VRoid sample (30 cm, arms straight out) the shoulders tilt 20 degrees each way, so the upper arms stay out to the side and do not hang down. Its hips swing the leg forward, up to about 60 degrees, not back or sideways.`
- **Eerst nakijken:** de hoeken komen uit 1.2.25; verkocht wordt 1.2.30. Ik heb geen meting van schouders en heupen in 1.2.30 gevonden.

## 2. "Support" op de voorpagina brengt een koper bij Jira en Confluence
- **Waar:** https://dortus.com/ , menu en voettekst; https://dortus.com/click-joints/ , voettekst. Allebei naar /support.html.
- **Mis:** die pagina gaat over MailView, Mermaid en AskSpace. Bij "How do I cancel or get a refund?" staat "Refunds follow Atlassian's policy". Dat botst met de 14 dagen geld terug op Gumroad. Wie voor het betalen de hulp of het terugbetalen nakijkt, denkt dat hij verkeerd zit. /terms.html heeft hetzelfde probleem: alleen Atlassian- en Shopify-apps.
- **Bewijs:** op support.html staan "Blender" en "Gumroad" 0 keer; "Click Joints" alleen als link in menu en voet.
- **Oud (voorpagina, 2 keer):** `<a href="/support.html">Support</a>` **Nieuw:** `<a href="/click-joints/#support">Support</a>` (dat blok bestaat).
- **Oud (voet van /click-joints/):** `<a href="/support.html">Support</a>` **Nieuw:** `<a href="#support">Support</a>`
- **Ook, bovenaan het antwoord over terugbetalen op support.html:** `Click Joints on Gumroad: 14-day money back guarantee. Email thijs@dortus.com with your order number.`

## 3. "The $30 difference" klopt niet tijdens de actie, en de betere koop blijft onbenoemd
- **Waar:** Gumroad Pro, optie Personal: "Upgrade to Studio anytime for the $30 difference". Ook "to upgrade for $30" (beschrijving), "Personal to Studio later: $30" (/click-joints/) en "for the difference ($30)" (docs).
- **Mis:** het verschil is nu $21 ($34.30 min $13.30). Wie nu Personal neemt en later opwaardeert, betaalt samen $43.30, dus $9 meer dan nu Studio. Dat hoort een twijfelaar te weten, en het verkoopt Studio.
- **Bewijs:** prijsverschil in de pagina 3000 cent, XMAS30 30% op Personal en Studio.
- **Oud (optie Personal):** `Want to sell what you make later? Upgrade to Studio anytime for the $30 difference: email your order number to thijs@dortus.com.`
- **Nieuw tot en met 26 dec:** `Planning to sell what you make? Studio is $34.30 until Dec 26. Upgrading later costs $30: email your order number to thijs@dortus.com.`
- **Na 26 dec:** oude tekst terug. In docs `for the difference ($30)` vervangen door `for $30`; dat klopt altijd.

## 4. De bundel is tijdens de actie bijna geen voordeel meer en belooft een andere garantie
- **Waar:** https://duinhouwer8.gumroad.com/l/pose-and-print-bundle ($27, staat op het profiel naast Pro voor $13.30) en https://dortus.com/click-bind/ .
- **Mis:** los kosten de twee nu $28.29 ($13.30 + $14.99). De bundel scheelt dus $1.29, terwijl er staat "$19 on its own" en "Both add-ons for $27 instead of $33.99 separately". Daarnaast: bundel en Click Bind geven 30 dagen geld terug, Pro los 14 dagen. Dezelfde Pro heeft zo twee garanties.
- **Bewijs:** bundelprijs 2700 cent, geen kortingscode in de bundelpagina; "within 30 days" staat daar 1 keer, Pro heeft "14-day money back guarantee".
- **Oud (/click-bind/):** `Both add-ons for $27 instead of $33.99 separately.` **Nieuw tot en met 26 dec:** `Both add-ons for $27.`
- **Oud (bundel):** `Click Joints Pro, Personal licence ($19 on its own)` **Nieuw tot en met 26 dec:** `Click Joints Pro, Personal licence (regular price $19)`
- **Voor de hoofdchat (prijs, dus daar beslissen):** bundel ook 30% korting geven, of één garantietermijn kiezen.

## 5. Verkeerd bijschrift: de kale testman heet "VRoid sample avatar"
- **Waar:** https://dortus.com/click-joints/ , blok "Preview how far the knees bend", beeld pro-rig.jpg.
- **Mis:** onder een grijze kale man staat dat dit de VRoid-avatar is. In beeld staan kogels van ±20° op de heupen, knieën tot 120° en ellebogen tot 140°. De VRoid-uitslag op dezelfde site is anders: scharnieren op de heupen, knieën 135°, ellebogen ongeveer 130°. Voor een VRoid-maker oogt het bewijs daardoor verzonnen.
- **Bewijs:** beeld bekeken; de lijst in beeld zegt "Left hip · Ball · ±20°". De gids articulated-figure noemt dezelfde lijst een opname uit Pro 1.1.
- **Oud:** `Pro in Blender 5.3 placed 9 of 9 joints on the VRoid sample avatar. Results vary by model.`
- **Nieuw:** `Our own test figure in Blender 5.3, with an earlier Pro version: 9 joints placed. Results vary by model.`
- **Beter:** een opname van de VRoid-avatar in 1.2.30, dan mag de oude zin blijven. Hetzelfde beeld staat ook op /yt/ en bij stap 5 van de Quick Start, daar zonder verkeerd bijschrift.

## 6. Docs en /avatar/ noemen de kerstkorting nergens
- **Waar:** https://dortus.com/click-joints/docs/ (4 keer $19, 2 keer $49) en https://dortus.com/avatar/ (knoppen "Get Pro · $19", "Personal · $19", "Studio · $49").
- **Mis:** dit is niet het bekende punt van lopende tekst naast een afgeprijsde knop. Hier is ook de knop zelf vol geprijsd en ontbreekt de actie helemaal. De beginner die de docs leest en de VRoid-maker die van de gratis figuur komt, zien geen reden om voor 26 dec te kopen.
- **Bewijs:** "30% off", sale-xmas en sale-2212.js staan op beide pagina's 0 keer.
- **Nieuw:** op beide pagina's dezelfde kerstregel als op /click-joints/ (`Pro Personal and Studio · 30% off on Gumroad and Superhive · Dec 22–26`, class sale-xmas) plus `<script src="/sale-2212.js" defer></script>`. Het script werkt alleen als die regel er staat en zet de knopprijzen zelf om en terug. Eigen utm per pagina.

## 7. De sleeplink geeft gratis versie 0.1.11, terwijl 0.1.14 uit is
- **Waar:** https://dortus.com/click-joints/ , "The free version": "Or drag this link into Blender; that version updates itself."
- **Mis:** één regel hoger staat "Download free (zip, 0.1.14)". Wie sleept, begint drie versies terug, met de oude gewrichtsvorm. De eerste indruk, en dus de stap naar Pro, is dan slechter dan nodig.
- **Bewijs:** de link bevat `add-on-click-joints-v0.1.11.zip` en geeft 200. Blender Extensions toont 0.1.14 van 15 dec; de zip op dortus.com is ook 0.1.14.
- **Oud:** `https://extensions.blender.org/download/sha256:6213fb5b9f9ebec46b9cff6369d4e6ad45d2c60c99843e833c9aa61cc09a2047/add-on-click-joints-v0.1.11.zip?repository=%2Fapi%2Fv1%2Fextensions%2F&amp;blender_version_min=4.2.0`
- **Nieuw:** `https://extensions.blender.org/download/sha256:00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c/add-on-click-joints-v0.1.14.zip?repository=%2Fapi%2Fv1%2Fextensions%2F&amp;blender_version_min=4.2.0`

## 8. Gumroad Pro raadt Blender 4.5 aan, maar noemt die niet bij de versies
- **Waar:** Gumroad Pro, kenmerk naast de prijs: "Blender: 4.2 LTS, 5.2 LTS, 5.3". In de tekst: "Blender 4.2 or newer, best in 4.5 and newer".
- **Mis:** wie 4.5 heeft, ziet zijn versie niet staan en twijfelt. Wie 4.2 heeft, ziet die vooraan staan en leest pas in de FAQ dat sommige gewrichten daar met de hand moeten.
- **Bewijs:** het kenmerk in de pagina is letterlijk `4.2 LTS, 5.2 LTS, 5.3`.
- **Oud:** `4.2 LTS, 5.2 LTS, 5.3` **Nieuw:** `4.2 or newer (best in 4.5 and newer)`

## 9. Docs: onder de Pro-knop voor de pasproef staat dat de strip nog wordt aangepast
- **Waar:** https://dortus.com/click-joints/docs/#fittest , kop "Fit test strip PRO", daaronder "The free fit test strip is being updated to the current joint shape. Until then, test one joint from your own model".
- **Mis:** de pasproef is een reden om Pro te kopen (Quick Start stap 2 en het citaat van Digital Production). Hier lijkt het alsof ook de Pro-strip verouderd is. Nergens staat of de Pro-strip wel de huidige vorm heeft.
- **Bewijs:** de zin staat 3 keer in de docs, een keer direct onder de uitleg van de Pro-knoppen.
- **Oud (alleen bij #fittest):** `The free fit test strip is being updated to the current joint shape. Until then, test one joint from your own model before printing the whole figure.`
- **Nieuw, alleen als de bouwer bevestigt dat 1.2.30 de huidige vorm maakt:** `The Fit test buttons in Pro make the current joint shape. The separate free download is being updated. Before printing the whole figure, also test one joint from your own model.`

## Zou ik kopen?
Vandaag nog niet direct. Ik zou eerst mijn eigen avatar insturen voor de gratis Pro-demo. Voor $13.30 met 14 dagen geld terug is het risico klein, en dat de site eerlijk zegt wat Pro overslaat, geeft vertrouwen. Ik twijfel om punt 1: ik wil een figuur die gewoon kan staan met de armen omlaag, en op Gumroad lees ik niet dat dit bij het VRoid-voorbeeld niet kan. Laat de demo een goede houding zien, dan koop ik voor 26 dec.

## Uitvoering (V5, 22 dec, live om 02:33 NL)
Gekeurd in `site/koperronde-keuring.md` (één moet-punt, letterlijk verwerkt). Curl na 80 s: alle 7 pagina's gelijk aan de commit, elke oude tekst 0 keer.

**dortus-site 68274e2, blijft staan:**
- **Punt 2, /**: Support in menu en voet gaat naar `/click-joints/#support` in plaats van de Jira- en Confluence-pagina.
- **Punt 2, /click-joints/**: Support in de voet gaat naar `#support`.
- **Punt 2, /support.html**: Click Joints bovenaan en bij de vraag over terugbetalen, met 14 dagen geld terug op Gumroad.
- **Punt 2, /terms.html**: alleen een verwijzing naar de licenties en support van Click Joints, geen nieuwe belofte.
- **Punt 3, docs**: `for the difference ($30)` is nu `for $30`.
- **Punt 5, /click-joints/**: bijschrift is nu "A rigged test figure in Blender 5.3, with an earlier Pro version: 9 joints placed. Results vary by model." Niet "our own", want van wie het model is, is niet nagekeken.
- **Punt 7, /click-joints/**: sleeplink naar 0.1.14 (curl 302 en dan 200, `add-on-click-joints-v0.1.14.zip`, zelfde hash als de API van Blender Extensions).
- **Punt 9, docs**: bewezen in de zip van 1.2.30. `betaald/testkaart.py` r115 en r117 roepen `click_joints.plaats` en `click_joints.plaats_scharnier` aan, dezelfde operators als de gewone knoppen; `eigenschappen.py` r30 tot 33 zet Opening standaard op 0.98. Code gelezen, niet in Blender gedraaid.
- **Uit de keuring, docs**: de slotknop noemt geen $19 meer ("See Click Joints Pro") en de prijstabel zegt "Regular price", anders sprak de pagina zichzelf tegen naast $13.30.

**dortus-site b9710d4, TERUGDRAAIEN op 27 dec 07:00 NL met `git revert b9710d4`:**
- **Punt 6, docs en /avatar/**: kerstregel (class sale-xmas) en `sale-2212.js`. De prijzen gaan op 27 dec 05:59Z vanzelf terug (nagespeeld in de browser), maar de regel zelf blijft staan tot de revert.
- **Punt 4, /click-bind/**: "Both add-ons for $27."; na de actie komt "instead of $33.99 separately" terug.

**/yt/**: nagelopen, niets te wijzigen (kerstregel staat er al, geen supportlink, geen verkeerd bijschrift).
`koperronde-codex-paginas.patch` is geplaatst na akkoord van Codex (02:30, via de hoofdchat): niet opnieuw toepassen.
