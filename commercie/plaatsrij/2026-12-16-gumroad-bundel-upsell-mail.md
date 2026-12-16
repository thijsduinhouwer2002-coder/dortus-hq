STATUS: GEKEURD door keurder-gumroad-extra (rol Daan, bundel en upsell: akkoord na nakeuring, 8/8/8) en keurder-bind-d3 (rol Daan, mail bind-d3: akkoord na nakeuring, 8/8/8), 16 dec 2026. Workflow pas aan na $100 omzet plus eerste uitbetaling.

# Gumroad: bundel, upsell bij het afrekenen, kopersmail (16 dec 2026)

Opdracht Thijs 16 dec: een bundel, een upsell bij het afrekenen en een automatische mail aan kopers op Gumroad. Klaargezet door agent gumroad-extra; plaatsen doet de hoofdchat. Alleen de Engelse blokken kopiëren.

Producten (GEZIEN met curl, 16 dec):
- Click Joints Pro: https://duinhouwer8.gumroad.com/l/click-joints-pro, varianten Personal $19, Studio (commercial licence, up to 5 people) $49, Supporter $24 (uitverkocht). Pro-tekst belooft "Your money back within 14 days".
- Click Bind: https://duinhouwer8.gumroad.com/l/clickbind, $14.99, belooft volle terugbetaling binnen 30 dagen als het resultaat niet bruikbaar is.

## 1. Bundel

### Afgekeken (GEZIEN met curl op gumroad.com/products/search en de productpagina's, 16 dec)
| Bundel | Los samen | Bundelprijs | Korting |
|---|---|---|---|
| Hard Ops / Boxcutter Ultimate Bundle, https://masterxeon1001.gumroad.com/l/hopscutter (937 beoordelingen) | Hard Ops $19 + Box Cutter $19 = $38 | $37 | 3% |
| Painterly + Animately Bundle, https://doughyanimation.gumroad.com/l/paint-animate-bundle | $39 + $49 = $88 | $69 | 22% |
| Wij: Click Joints Pro Personal + Click Bind | $19 + $14.99 = $33.99 | **$27** | 21% |

Keuze $27: 21%, gelijk aan Painterly + Animately, en een rond bedrag onder $30. Hard Ops / Boxcutter is geen echte Gumroad-bundel maar een product met licentievarianten; het laat zien dat grote makers ook met weinig korting verkopen. (AniMate Forge, https://nda.gumroad.com/l/animate_forge, viel af: dat is een jaarabonnement, geen eenmalige bundel.) Gumroad zet zelf de som van de losse prijzen doorgestreept naast de bundelprijs (DERDEN, https://gumroad.com/help/article/339-product-bundles). Superhive kon ik niet doorzoeken op "bundle" (zoekpagina gaf 500), daarom alleen Gumroad als bron.

### Zo zet je hem neer (velden Gumroad, uit de hulp hierboven)
- Products, New product, type **Bundle**, prijs **$27**.
- Producten toevoegen: Click Joints Pro, bij "configure" variant **Personal** kiezen (een bundel kan maar één variant per product hebben), en Click Bind.
- Geen versies op de bundel zelf, anders toont Gumroad de doorgestreepte prijs niet.
- Thumbnail: nog geen beeld; tot er een is het hoofdbeeld van Pro (open punt voor de beeldmaker).
- Meetlink: https://duinhouwer8.gumroad.com/l/<url-van-de-bundel>?utm_source=gumroad-bundel-profiel (en per kanaal een eigen utm_source).

### Name
Click Joints Pro + Click Bind | Pose your character, then print it

### Price
$27 (one-time)

### Summary
Two Blender add-ons for one rigged character: Click Bind is made for rigs where Blender's Automatic Weights fail, Click Joints Pro turns it into a poseable figure you can 3D print.

### Description
Your character, posed on your screen. Then standing on your desk, with knees that bend and arms that swing.

This bundle is both steps for a character that has a rig.

**Click Bind** ($14.99 on its own)
Blender says "Bone Heat Weighting: failed to find solution" and the arm stays put when you raise the bone? Select your meshes and the armature, press **Bind to rig**, and pose your character. Click Bind always shows a report, and you may still need to paint some weights by hand.

**Click Joints Pro, Personal licence** ($19 on its own)
Pro reads your character's rig and gives it joints that move: hinges at the elbows and knees that stop where the rig says, and ball joints at the shoulders and neck, and at the hips where a ball fits. No Blender experience needed: the Quick Start shows every click.

**A good fit**
A character with two arms and two legs and a skeleton that already lines up with it. Neither add-on builds the rig for you. Blender 4.2 or newer.

**Will it work on my model?**
Every model is different. On the VRoid sample avatar Pro placed 9 of 9 joints, on one buyer's Mixamo model only the two elbows. Click Bind gave every vertex a weight on a VRoid avatar where Blender's Automatic Weights failed; we have not tested Mixamo, Meshy or Tripo models with it yet. Each product page says what we tested: [Click Bind](https://duinhouwer8.gumroad.com/l/clickbind?utm_source=gumroad-bundel-bind), [Click Joints Pro](https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-bundel-pro).

**Licence**
Personal: one person, your own projects. Selling the figures, prints or STLs you make? Get Click Joints Pro Studio ($49) instead, plus Click Bind.

**Refund**
Not usable for your character? Reply to your Gumroad receipt within 30 days and we refund the bundle in full.

(Veld refund policy van de bundel: ook 30 dagen. Upsell B vervangt Click Bind, dat 30 dagen belooft, door de bundel; korter zou die belofte breken.)

## 2. Upsell bij het afrekenen

### Hoe het werkt (DERDEN, https://gumroad.com/help/article/331-creating-upsells)
Checkout, tab **Upsells**, **New upsell**. Velden: naam van het aanbod, verkooptekst, "Apply to these products", "Product to offer", en bij een extra product een korting. Drie soorten: (a) extra product erbij, met korting; (b) de producten in de kar vervangen door een ander product, bedoeld om naar een bundel op te waarderen; (c) een betere versie van hetzelfde product. De koper ziet het aanbod nadat hij betaalgegevens invult en op Pay drukt. Of de korting in procenten of als vast bedrag gaat, zegt de hulp niet (GOK: beide; kijk in het formulier).

### Upsell A: Pro-koper krijgt Click Bind aangeboden
- Soort: (a) extra product erbij.
- Naam van het aanbod: Click Bind for Pro buyers
- Apply to these products: Click Joints Pro
- Product to offer: Click Bind
- Korting: vast $6.99, dus Click Bind voor $8.00 (Pro Personal $19 + $8 = $27, gelijk aan de bundel, zodat een Pro-koper nooit meer betaalt dan een bundelkoper). Kan het veld alleen procenten: 47% ($7.94), en zet dan "$7.94" in de verkooptekst.
- Waarom niet de bundel als vervanging: de bundel heeft alleen Personal; een Studio-koper zou bij "vervangen" zijn commerciële licentie verliezen.
- Verkooptekst:

> Raise the arm bone and nothing moves? Add Click Bind for $8 (instead of $14.99): made for characters where Blender's Automatic Weights fail.

### Upsell B: Click Bind-koper krijgt de bundel aangeboden
- Soort: (b) vervangen door een ander product.
- Naam van het aanbod: Upgrade to the bundle
- Apply to these products: Click Bind
- Product to offer: de bundel uit punt 1 ($27)
- Korting: geen (de bundel is al de korting: Pro komt zo op $12.01 erbij in plaats van $19).
- Verkooptekst:

> Want to hold your character in your hands? For $12 more, get Click Joints Pro too: it reads the same rig and gives your character joints that move, as a figure you can 3D print. Bundle $27 instead of $33.99.

## 3. Kopersmail Click Bind via Gumroad Workflows

**Bijsturing hoofdchat 16 dec 10:30:** de Pro-workflow bestaat al als concept ("Click Joints Pro: after purchase", 3 mails, en "Click Joints free: onboarding", 5 mails; kaart `commercie/plaatsrij/2026-12-13-gumroad-workflows.md`). Hier dus alleen één nieuwe mail voor Click Bind-kopers, in dezelfde stijl (aanhef "Hi,", ondertekend "Thijs", links met `utm_source=gumroad-workflow&utm_content=<mailnaam>`). Geen extra Pro-mail.

### Hoe het werkt (DERDEN, https://gumroad.com/help/article/131-using-workflows-to-send-automated-updates)
Workflows, New workflow, naam, trigger **Purchase**, filters **Has bought** en **Has not yet bought** (één product), eventueel bedrag, en "send to previously eligible". Daarna Create email met wachttijd. Na de eerste keer publiceren kun je alleen de naam nog veranderen, de mailtekst wel. Afzender is de profielnaam (nu "Dortus", GEZIEN op de live pagina) met een @gumroad.com-adres; antwoorden gaan naar het support-mailadres. Testen met een kortingscode en een ander mailadres, niet met een testaankoop (zie de testregel hieronder: laat $1 over).

**Kan nog niet aan:** Gumroad stuurt pas mails na $100 omzet en een eerste uitbetaling; volgens de hoofdchat nu $98,09 van $100 (GEZIEN 16 dec 10:30). Dus als concept opslaan, samen met de Pro-workflows aanzetten.

### Wanneer: 3 dagen na aankoop
Gumroad stuurt zelf een review-herinnering na 5 dagen (DERDEN, https://gumroad.com/help/article/344-rate-and-review-your-purchase). Op dag 3 komt onze persoonlijke vraag eerst. Click Bind is één knop: na drie dagen heeft een koper het geprobeerd, en een probleem komt ruim binnen de 30 dagen voor terugbetalen boven, zodat we eerst kunnen helpen. De Pro-reeks begint op dag 2; dag 3 past daarnaast.

### Workflow "Click Bind: after purchase"
- Trigger: Purchase. Has bought: Click Bind. Has not yet bought: Click Joints Pro (wie via Upsell A beide kocht, krijgt alleen de Pro-reeks; bundelkopers vallen onder de Pro-reeks als Gumroad de bundel als Pro telt, GOK: testen met een code die $1 overlaat). Bedrag: minimaal $1 (geen review-vraag aan wie het gratis kreeg). Send to previously eligible: **nee**.
- Testen vóór publiceren (filters liggen daarna vast): niet met een 100%-code, want $0 valt buiten het filter. Gebruik een code die $1 overlaat (korting $13.99) en een ander mailadres; doe ook een bundelkoop met zo'n code ($26 korting) om te zien in welke workflow een bundelkoper valt. Controleer dat het support-adres in Gumroad op het adres van Thijs staat, want antwoorden landen daar.
- 1 mail, wachttijd 3 dagen.

### bind-d3 (wachttijd: 3 dagen)

**Subject:** Did your character bind?

Hi,

Thanks for getting Click Bind. I'm Thijs, I make it.

Quick question: did your character bind, and does it pose the way you hoped?

If not, reply to this mail with the report Click Bind showed you and a few words about your model. I read every answer and help where I can. And if the result is not usable for your character, just say so: the full refund within 30 days still stands.

Whether it worked or not, an honest rating on Gumroad helps the next person stuck on "Bone Heat Weighting: failed to find solution". Open the product page from your Gumroad receipt email (or your Gumroad library, if you have an account: https://gumroad.com/library?utm_source=gumroad-workflow&utm_content=bind-d3) and click the stars.

And if you pose, render or print your character: I'd love to see a picture. Tell me if I may show it on dortus.com (with your name or handle, or anonymous).

Thijs
Dortus, thijs@dortus.com

Geen beloning, korting of code in ruil voor een review (regel).

## Meten
| utm_source | Waar |
|---|---|
| gumroad-bundel-profiel | link naar de bundel vanaf het eigen profiel of de productpagina's |
| gumroad-workflow (utm_content=bind-d3) | library-link (review) in de Click Bind-mail |
| gumroad-upsell | niet nodig: Gumroad telt upsells zelf |
| gumroad-bundel-bind, gumroad-bundel-pro | links in de bundeltekst naar de losse pagina's |

Upsells meet Gumroad zelf (Checkout, Upsells: aantal en omzet per aanbod). Maat na 14 dagen: aantal upsells aangenomen, bundels verkocht, en nieuwe Gumroad-beoordelingen op Click Bind.

## Keuring
Keuring bundel, upsell, kopersmail, 16 dec 2026, keurder-gumroad-extra (rol Daan)
Wat ik keurde: deze kaart (stand 16 dec 10:20), getoetst met curl tegen de live pagina's van Pro en Click Bind, de drie bundels, de vier Gumroad-hulpartikelen en `producten/bind-to-rig/winkel/tekst/gumroad.md`.
Akkoord: nee (vijf kleine moet-punten, daarna alleen die nakeuren)

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het bevestigt of weerlegt |
|---|---|---|---|---|
| A1 | Hulpartikelen kloppen met de kaart: bundel met één variant per product, doorgestreepte som alleen zonder versies op de bundel; drie soorten upsell, aanbod na Pay; workflows met Has bought, filter op bedrag, $100 na kosten plus een uitbetaling nodig, testen met 100%-code; Gumroad-herinnering na 5 dagen. | feit (curl) | hoog | |
| A2 | Bronnentabel: Painterly + Animately klopt ($39 + $49, bundel $69). Hard Ops / Boxcutter $37 en los $19 + $19 klopt, maar het is geen Gumroad-bundel (gewoon product met licentievarianten). **AniMate Forge klopt niet**: het is een jaarabonnement (membership, €89 per jaar, €140 per twee jaar), geen eenmalige bundel van $89 met $140 doorgestreept; los kost €120 volgens de pagina. Staat als GEZIEN, dus fout. Keuze $27 blijft verdedigbaar (21%, gelijk aan Painterly). | feit (curl, native_type membership) | hoog | |
| A3 | Prijslogica klopt: $19 + $14.99 = $33.99, $27 = 21% korting; Upsell A $19 + $8 = $27 gelijk aan bundel; Studio-koper houdt zijn licentie; Upsell B "$12 more" is $12.01. | feit | hoog | |
| A4 | Dubbele mail: Upsell A maakt een koper van Pro en Click Bind in één afrekening. Die valt in beide workflows en krijgt op dag 3 twee mails van "Thijs" tegelijk. De kaart dekt alleen de bundel af. | vermoeden (logica filters) | hoog | Testaankoop Pro + upsell met 100%-code |
| A5 | Afzender: Gumroad zet de profielnaam als afzender. Die is nu "Dortus" (creator_profile op de live pagina). De opdracht vraagt afzender Thijs; de kaart noemt dit niet. | feit | hoog | |
| A6 | Pro-mail linkt "The Quick Start" naar dortus.com/click-joints/docs/; die pagina heet "Click Joints docs" en het woord Quick Start staat er niet (curl). De Quick Start staat op de Gumroad-pagina. | feit | midden | |
| A7 | Bundelclaims kloppen met de live pagina's (9 van 9 VRoid, Mixamo alleen ellebogen, Blender 4.2+, rapport, handwerk aan gewichten, Mixamo/Meshy/Tripo niet getest met Click Bind, Personal versus Studio). | feit | hoog | |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Upsell A: "it binds your character to its rig when Blender's Automatic Weights fail" en de bundelsamenvatting "Click Bind gets it moving when Automatic Weights fail" beloven het voor elk model. De Click Bind-pagina zegt "We can't promise that for every character". | feit | hoog | 5: niet meer beloven dan getest |
| B2 | Review alleen vragen aan wie tevreden is ("If Pro helped you", "If it worked"), terwijl ontevreden kopers naar terugbetalen gaan (en een terugbetaalde aankoop kan niet beoordelen). Dat is selectief om reviews vragen; onder de naam van Thijs liever iedereen hetzelfde vragen. | feit | hoog | 5: eerlijk |
| B3 | Upsell B "ready to 3D print" is net sterker dan Pro zelf ("a poseable figure you can 3D print"). Geen "klikt", geen "wij printten". | feit | midden | 5 |
| B4 | Geen gedachtestreepjes (gecontroleerd), check.py OK, geen persoonsgegevens, geen beloning voor review, elke link een eigen utm_source, Engels kort. GOK en DERDEN netjes gemerkt. | feit | hoog | 2, 4, 5, 8 |
| B5 | Terugbetalen: bundel 30 dagen is verstandig, want Upsell B vervangt Click Bind (30 dagen beloofd) door de bundel; 14 dagen zou die belofte breken. Wel ongelijk met Pro (14). Zet de 30 dagen ook in het refund-veld van de bundel (Pro heeft daar "14-day money back guarantee", Click Bind niets). | feit | midden | 5 |

### Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Bundel opent met de droom ("Your character, posed on your screen. Then standing on your desk"). Goed. Kopje "Be honest with yourself about your model" klinkt belerend. | "Will it work on my model?" | klein |
| C2 | Mails zijn kort, persoonlijk, vragen eerst hoe het ging, vragen om een screenshot en een printfoto. Dat verkoopt vertrouwen. Pro-mail mengt "I" en "We"; prima. | | |
| C3 | Bundelbeschrijving heeft geen link naar de twee losse pagina's. | links met utm_source gumroad-bundel-pro / -bind | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | 8 | Eerlijker en duidelijker dan Hard Ops/Boxcutter (alleen "both in one easy bundle") en Painterly; prijslogica sluit. |
| Zou ik kopen of antwoorden op basis hiervan? | 7 | Ja, maar twee mails tegelijk na Upsell A en een afzender "Dortus" halen het persoonlijke onderuit. |
| Zou Thijs er trots op zijn? | 7 | Na B1 en B2 wel; nu belooft de upsell meer dan Click Bind zelf. |

### Moet
1. Upsell A en de bundelsamenvatting: geen belofte voor elk model. Bijv. "built for when Blender's Automatic Weights fail" / "Click Bind is made for rigs where Automatic Weights fail".
2. Review-vraag aan iedereen, niet alleen bij succes: "Whether it worked or not, a short rating on Gumroad helps other makers decide."
3. Workflow Click Bind: filter "Has not yet bought: Click Joints Pro" (of een andere vaste oplossing), zodat een Upsell A-koper één mail krijgt; testen met 100%-code.
4. Afzender: op de kaart zetten dat de mail van "Dortus" komt, en kiezen (profielnaam bijv. "Thijs at Dortus", of het accepteren). De opdracht vraagt Thijs.
5. Bronnentabel: AniMate Forge-regel corrigeren (jaarabonnement €89, €140 per twee jaar, los €120) of weghalen.

### Kan
- Upsell B "ready to 3D print" vervangen door "that you can 3D print".
- Pro-mail: "The docs show every click" in plaats van "The Quick Start", of naar de Quick Start op de Gumroad-pagina linken.
- Upsell A: tekst naar $7.94 als het veld alleen procenten kan.
- Bundel: 30 dagen ook in het refund-veld; later overwegen Pro ook op 30 dagen te zetten (één regel overal).
- Kopje C1 en links C3.
- Vóór publiceren het support-mailadres in Gumroad controleren, want "just reply" landt daar.

### Nakeuring (16 dec, keurder-gumroad-extra)
Akkoord: ja
| Moet | Nu | Oordeel |
|---|---|---|
| 1 belofte Click Bind | samenvatting "is made for rigs where...", Upsell A "made for characters where..." | opgelost, klopt met live pagina |
| 2 review aan iedereen | beide mails "Whether it worked (for you) or not" | opgelost |
| 3 dubbele mail | Click Bind-workflow "Has not yet bought: Click Joints Pro", testen met 100%-code | opgelost |
| 4 afzender | alinea met profielnaam "Thijs at Dortus" of bewust accepteren, plus support-mailadres checken | opgelost (keuze bij de hoofdchat) |
| 5 AniMate Forge | uit de tabel, als abonnement genoemd | opgelost |
Kan-punten verwerkt: "as a figure you can 3D print", "The docs show every click", kopje "Will it work on my model?", links met eigen utm_source, refund-veld 30 dagen, $7.94-regel. Geen gedachtestreepjes, check.py OK.
Cijfers deel C: 8 / 8 / 8.
Kan nog: tabel Meten aanvullen met gumroad-bundel-bind en gumroad-bundel-pro, en "Quick Start-link" daar hernoemen naar "docs-link"; bij de testaankoop ook een bundelkoop doen, om te zien of die in beide workflows valt (staat nu als GOK).

### Nakeuring 2: herschreven punt 3, mail bind-d3 (16 dec, keurder-gumroad-extra)
Akkoord: ja
- Stijl: gelijk aan de gekeurde reeks van 13 dec (aanhef "Hi,", "I'm Thijs, I make it", korte vraag, ondertekening "Thijs / Dortus, thijs@dortus.com", utm_source=gumroad-workflow&utm_content=bind-d3). Geen dubbele Pro-mail meer.
- Eerlijk: klopt met de live Click Bind-pagina (rapport, 30 dagen volle terugbetaling als het niet bruikbaar is). Geen belofte dat het lukt, geen beloning voor een review, review-vraag aan iedereen ("Whether it worked or not, an honest rating").
- Filters: Has bought Click Bind, Has not yet bought Click Joints Pro, minimaal $1, niet naar eerder in aanmerking komende kopers. Klopt met de hulp (één product in "Has not yet bought"). Bundelkopers blijven GOK, testen met een 100%-code staat erbij.
- Geen gedachtestreepjes, check.py OK.
Cijfers deel C: 8 / 8 / 8.
Kan: "Open the product page and click the stars" aanvullen met "(or open it from your Gumroad receipt)", zoals free-d9, want zonder Gumroad-account beoordeel je via de link in de bon.

### Keuring bind-d3
Keuring punt 3 (mail bind-d3 en workflow), 16 dec 2026, keurder-bind-d3 (rol Daan, aparte agent)
Wat ik keurde: punt 3 van deze kaart, met curl getoetst tegen https://duinhouwer8.gumroad.com/l/clickbind, `producten/bind-to-rig/winkel/tekst/gumroad.md`, de reeks `2026-12-13-gumroad-workflows.md` en de hulpartikelen 131 en 344.
Akkoord: nee (twee kleine moet-punten)

Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| A1 | Rapport en "full refund within 30 days" kloppen met de live pagina ("If the result is not usable for your character, reply to your Gumroad receipt within 30 days") en gumroad.md. | feit (curl) | hoog |
| A2 | Filters kloppen met hulp 131: Has bought, één product in Has not yet bought, filter op bedrag, previously eligible. Wachttijd in dagen kan. | feit | hoog |
| A3 | Dag 3 klopt met hulp 344: Gumroad stuurt zelf een herinnering na 5 dagen als er nog geen review is, dus onze vraag komt eerst. | feit | hoog |
| A4 | Testplan botst met het eigen filter: testen met een 100%-code geeft een aankoop van $0, en het filter "minimaal $1" sluit die uit. De test faalt dan altijd, en na de eerste keer publiceren kun je filters niet meer wijzigen (hulp 131). | feit (logica plus hulp) | hoog |
| A5 | "Open the product page and click the stars": hulp 344 noemt de productpagina als plek, maar alleen voor wie Gumroad als koper herkent. Een koper zonder account (veel Gumroad-kopers) ziet daar geen sterren; de gekeurde reeks (free-d9, pro-d7) wijst daarom naar de bon of de library. | feit (hulp) plus vermoeden (koper zonder account) | midden |
| A6 | Bundelkopers: of een bundel telt als "Has bought: Click Bind" is GOK, netjes zo gemerkt. | vermoeden | midden |

Deel B: regels
| # | Bevinding | Zekerheid | Regel |
|---|---|---|---|
| B1 | Geen belofte dat het lukt, geen "klikt", geen "wij printten"; "you may still need to paint" wordt niet tegengesproken. | hoog | 5 |
| B2 | Review-vraag aan iedereen ("Whether it worked or not, an honest rating"), geen beloning, korting of code. | hoog | 5 |
| B3 | Stijl gelijk aan de reeks: "Hi,", "I'm Thijs, I make it.", "I read every answer", ondertekening "Thijs / Dortus, thijs@dortus.com" (als free-d0), utm_source=gumroad-workflow&utm_content=bind-d3. Engels, kort. | hoog | opdracht |
| B4 | Geen gedachtestreepjes in punt 3 (grep), check.py OK, geen persoonsgegevens (thijs@dortus.com staat ook in de gekeurde reeks). | hoog | 2, 8 |

Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op het niveau van de beste? | 8 | Persoonlijk, vraagt eerst hoe het ging, biedt hulp met het rapport, noemt de terugbetaling zonder drama; korter en eerlijker dan de standaard Gumroad-herinnering. |
| Zou ik antwoorden of beoordelen? | 7 | Antwoorden ja; beoordelen strandt voor een koper zonder account op een productpagina zonder sterren (A5). |
| Zou Thijs er trots op zijn? | 8 | Toon en eerlijkheid kloppen; alleen de praktische stappen haperen. |

Moet
1. Testplan: niet testen met een 100%-code zolang het filter minimaal $1 vraagt. Test met een code die $1 overlaat (bijv. $13.99 korting), of zet het bedragfilter op $0,01 en test met een $1-code. Pas daarna publiceren, want filters zijn daarna vast.
2. Review-route zoals de gekeurde reeks: "Open the product page from your Gumroad receipt email (or your Gumroad library, if you have an account: https://gumroad.com/library?utm_source=gumroad-workflow&utm_content=bind-d3) and click the stars." De link naar de productpagina mag blijven als extra.

Kan
- Bij de foto, zoals pro-d7: "and tell me if I may show it on dortus.com (with your name or handle, or anonymous)".
- "Reply to this mail" naast het rapport noemen, en checken dat het support-adres in Gumroad op thijs@dortus.com staat (antwoorden landen daar).
- Bij de test ook een bundelkoop doen (A6).

### Nakeuring bind-d3
Nakeuring 16 dec 2026, keurder-bind-d3 (rol Daan). Akkoord: ja
| Moet | Nu | Oordeel |
|---|---|---|
| 1 testplan | test met code die $1 overlaat ($13.99 korting), bundeltest met $26 korting ($1 over), filters vast na publiceren genoemd | opgelost |
| 2 review-route | via de Gumroad-bon of library, link met utm_content=bind-d3, gelijk aan free-d9 | opgelost |
Kan-punten verwerkt: "reply to this mail", foto-toestemming voor dortus.com, support-adres checken. Geen gedachtestreepjes in punt 3, check.py OK.
Cijfers deel C: 8 / 8 / 8.
Kan nog: in punt 3 staan nog twee oude zinnen met "100%-code" (alinea "Hoe het werkt": "Testen met een kortingscode van 100%", en de GOK bij de trigger: "testen met een 100%-code"). De testregel eronder gaat voor, maar die twee zinnen beter gelijktrekken zodat de hoofdchat niet de verkeerde test doet.
