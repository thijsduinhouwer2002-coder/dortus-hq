STATUS: GEPLAATST 16 dec (Lotte ja 8/8/8): Superhive-titel A live (curl GEZIEN), site-knoppen live met K2 (Get Pro/Get Studio on Superhive, curl GEZIEN), mail NIET verstuurd (kopers niet bereikbaar), add-on-regel bij volgende release. Was: STATUS: NIET GEKEURD (keuring loopt)

# Superhive: stap 1, 3 en 4 klaar om te plaatsen (wo 16 dec 2026)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

Uit het onderzoek `commercie/vindbaar/2026-12-16-superhive-bovenaan.md`. Niets op een winkel of de site veranderd. De hoofdchat plaatst na de keuring.

## Nieuwe nulmeting (GEZIEN, wo 16 dec 19:15 tot 19:21 NL, curl, Most Relevant, 1,6 s pauze)
Gemeten na de titel- en tagwijziging van de hoofdchat (±19:05). De zoekkaart toont de nieuwe titel al (curl op "poseable", 19:22), en de pagina heeft de tag `3d-print` (GEZIEN).

| Zoekwoord | Pro | Uitslagen gelezen | Nr 1 | Onderzoek 16 dec 19:03 |
|---|---|---|---|---|
| 3d print | **151** | 925 (40 pagina's, nog geen lege pagina) | surface-lab | 152 |
| 3d printing | **341** | 927 (40 pagina's, nog geen lege pagina) | cleave | niet in 189 |
| action figure | **1** | 97 (lege pagina 6) | click-joints-pro | 1 |
| vroid | **2** | 52 (lege pagina 4) | groupfix | 2 |

Wat opvalt: bij "3d print" en "3d printing" houdt de lijst niet op; na ±190 echte treffers volgen fuzzy uitslagen tot ver over 900. Het onderzoek las tot 185 en 189; "niet" bij "3d printing" was dus plek 341. De nieuwe titel (met "3D Print" op woord 8) en de tag `3d-print` hebben de plek binnen 15 minuten niet verschoven. Of Superhive de index al bijwerkte: GOK. Opnieuw meten over 24 uur en na stap 1.

## Stap 1: titel
Nu: "Click Joints Pro: Your VRoid as a Poseable 3D Print Action Figure" ("3D Print" op woord 8 en 9).

**Voorkeur, A:** `Click Joints Pro: 3D Print Your VRoid as a Poseable Action Figure`
- "3D Print" op woord 4 en 5, merknaam blijft vooraan, "Poseable" en "Action Figure" blijven. Dezelfde woorden als nu, alleen anders gezet: de droom blijft ("your VRoid ... action figure"), geen woord minder.
- Wat het kost: de vaste reeks "3D Print Action Figure" valt uit elkaar. Op "3d print action figure" en "action figure" staan we nu 1; of de rangschikking woorden naast elkaar zwaarder weegt: GOK. Daarom na plaatsen ook die twee meten.

**B:** `Click Joints Pro: 3D Print Action Figure from Your VRoid, Poseable`
- "3D Print Action Figure" als reeks op woord 4 tot 7, dus beide zoekwoorden vooraan. Wat het kost: leest stroever (", Poseable" achteraan), minder droom.

Niet gekozen: de merknaam weg ("3D Print Action Figure: ..."). Die kost de herkenning op dortus.com en in mails, en we zouden het toch niet nodig hebben: met merknaam staat "3D Print" al op woord 4.

Meten na plaatsen: "3d print" (nu 151), "3d printing" (341), "action figure" (1), "3d print action figure" (1 in het onderzoek), "poseable" (1), "vroid" (2).

## Stap 3: Superhive-knop op dortus.com/click-joints/
Nu op de pagina: 9 Gumroad-links naar Pro, 1 Superhive-link (tekstlink in de vergelijking, GEZIEN in `dortus-site/click-joints/index.html`). Superhive heeft geen affiliate-tag van ons nodig (wij zijn de verkoper); de links krijgen dezelfde vorm van utm als de Gumroad-knop ernaast, met `utm_content=superhive` of `blender-landing-superhive`. Umami-gebeurtenis `koop-superhive-pro` bestond al; `koop-superhive-studio` is nieuw.

Wat verandert:
1. Blok "from-blender" (bezoekers die uit de gratis add-on komen, precies de groep die het onderzoek naar Superhive wil sturen): een gelijke gouden knop "Get it on Superhive, $19" naast "Get Click Joints Pro, $19".
2. Hero: dezelfde gouden knop naast de Gumroad-knop, voor "Try it free". Onder de knoppen de zin "Already on Superhive? Buy it there, same Pro."
3. Vergelijking: in de kaart Pro Personal en de kaart Studio onder de gouden Gumroad-knop een gewone knop "Get it on Superhive" (8 px ruimte erboven, omdat `.plan .btn` `margin-top: auto` heeft). Superhive verkoopt ook Studio voor $49 (GEZIEN, productpagina toont $19 en $49).

Gecontroleerd: de Superhive-link met utm geeft 200 (curl 19:22). Na de wijziging 5 Superhive-links tegen 10 Gumroad-links naar Pro. De pagina zelf niet in een browser bekeken (opdracht: geen browser); de maker of hoofdchat bekijkt hem na plaatsen op telefoon- en desktopbreedte (bij smal scherm staan de knoppen onder elkaar, `.cta .btn { flex: 1 1 100% }`).

```diff
--- a/click-joints/index.html
+++ b/click-joints/index.html
@@ -93,6 +93,7 @@
       <p>Coming from the free version: just enable Pro. It turns the free Click Joints off for you and removes nothing. Your joints and settings stay in the .blend file.</p>
       <div class="cta">
         <a class="btn gold big" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=blender&amp;utm_medium=addon-prefs&amp;utm_campaign=pro&amp;utm_content=blender-landing" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="blender-landing">Get Click Joints Pro, $19</a>
+        <a class="btn gold big" href="https://superhivemarket.com/products/click-joints-pro?utm_source=blender&amp;utm_medium=addon-prefs&amp;utm_campaign=pro&amp;utm_content=blender-landing-superhive" data-umami-event="koop-superhive-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="blender-landing">Get it on Superhive, $19</a>
         <a class="btn only-phone" data-umami-event="mail-link" data-umami-event-plek="blender-landing" href="mailto:?subject=Click%20Joints%20Pro&amp;body=https%3A%2F%2Fdortus.com%2Fclick-joints%2F">On your phone? Email yourself the link</a>
       </div>
       <div class="film">
@@ -114,9 +115,10 @@
       <p class="demo-line"><strong>See your own character as a poseable figure, before you pay.</strong> Email us your rigged model and we run Pro on it, free. You get pictures of the joints Pro placed and an honest note on what it skipped. <a href="mailto:thijs@dortus.com?subject=Pro%20demo&amp;body=Hi%2C%0D%0A%0D%0AMy%20character%20%28attached%2C%20or%20a%20download%20link%29%3A%0D%0A%0D%0AWhat%20I%20want%20to%20make%20with%20it%3A%0D%0A" data-umami-event="pro-demo-mail" data-umami-event-pagina="click-joints" data-umami-event-plek="hero">Email my character</a></p>
       <div class="cta">
         <a class="btn gold big" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=hero" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="hero">Get Click Joints Pro, $19</a>
+        <a class="btn gold big" href="https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=hero&amp;utm_content=superhive" data-umami-event="koop-superhive-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="hero">Get it on Superhive, $19</a>
         <a class="btn big" href="#install" data-umami-event="naar-gratis" data-umami-event-pagina="click-joints" data-umami-event-plek="hero">Try it free</a>
       </div>
-      <p class="note">$19 once, 14-day money back guarantee on Gumroad. Selling what you make? <a href="#compare">Studio, $49</a>. <a class="only-phone" data-umami-event="mail-link" href="mailto:?subject=Click%20Joints%20Pro&amp;body=https%3A%2F%2Fdortus.com%2Fclick-joints%2F">On your phone? Email yourself the link.</a></p>
+      <p class="note">$19 once, 14-day money back guarantee on Gumroad. Already on Superhive? Buy it there, same Pro. Selling what you make? <a href="#compare">Studio, $49</a>. <a class="only-phone" data-umami-event="mail-link" href="mailto:?subject=Click%20Joints%20Pro&amp;body=https%3A%2F%2Fdortus.com%2Fclick-joints%2F">On your phone? Email yourself the link.</a></p>
     </section>
 
     <section id="quick-start" aria-labelledby="quick-start-title">
@@ -227,6 +229,7 @@
             <li>Fit test strip, body-part buttons</li>
           </ul>
           <a class="btn gold" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&amp;utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=compare" data-umami-event="koop-gumroad-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="compare">Get Pro, $19</a>
+          <a class="btn" style="margin-top: 8px" href="https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=compare&amp;utm_content=superhive" data-umami-event="koop-superhive-pro" data-umami-event-pagina="click-joints" data-umami-event-plek="compare">Get it on Superhive</a>
         </article>
         <article class="plan">
           <h3>Studio</h3>
@@ -238,6 +241,7 @@
             <li><a href="/click-joints/merch/" data-umami-event="naar-merch" data-umami-event-pagina="click-joints">Sell your character as a poseable figure</a></li>
           </ul>
           <a class="btn gold" href="https://duinhouwer8.gumroad.com/l/click-joints-pro?option=Lzd8uGgbNKd3Wcu8rV1RBQ%3D%3D&amp;utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=compare&amp;utm_content=studio" data-umami-event="koop-gumroad-studio" data-umami-event-pagina="click-joints" data-umami-event-plek="compare">Get Studio, $49</a>
+          <a class="btn" style="margin-top: 8px" href="https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=compare&amp;utm_content=superhive-studio" data-umami-event="koop-superhive-studio" data-umami-event-pagina="click-joints" data-umami-event-plek="compare">Get it on Superhive</a>
         </article>
       </div>
       <p class="plans-note">Pay once, no subscription. All Pro 1.x updates and a 14-day money back guarantee on Gumroad. Price excl. tax; VAT or sales tax is added at checkout where required. Personal to Studio later: $30, <a href="mailto:thijs@dortus.com?subject=Studio%20upgrade" data-umami-event="faq-studio-upgrade" data-umami-event-pagina="click-joints">email us</a> your order number. Also on <a href="https://superhivemarket.com/products/click-joints-pro?utm_source=dortus&amp;utm_medium=click-joints&amp;utm_campaign=pro" data-umami-event="koop-superhive-pro" data-umami-event-pagina="click-joints">Superhive</a>, with its own update terms. <a href="docs/#compare-table">Full comparison</a>.</p>
```

## Stap 4: ratingvraag aan de Superhive-kopers (S1 26 nov, S2 10 dec, S3 13 dec)
**Let op, eerst kijken of het kan:** op 11 dec bereikte Superhive "Email Customers" voor Click Joints Pro 0 kopers, want geen mailtoestemming (GEZIEN, `commercie/geplaatst.md` 11 dec 09:53). S3 gaf ook geen mailadres (`geplaatst.md` 13 dec 13:43). De hoofdchat kijkt in Superhive (Email Customers en berichten) of er nu wel een koper bereikbaar is. Is het er 0: niets sturen en dat noteren; de tekst blijft klaar voor als een koper ons zelf schrijft. Een gewone mail vanaf thijs@dortus.com kan alleen als het adres van die koper bij Thijs staat. Het gaat over Pro; Click Cuts heeft geen Superhive-kopers (alleen Gumroad, G5). Wie het zijn, staat bij Thijs.

Per koper een eigen `utm_source`: `review-s1`, `review-s2`, `review-s3`. Geen herinnering op deze mail. Niets in ruil; hulp hangt er niet van af.

Onderwerp: `Click Joints Pro: did it work for you?`

```
Hi,

Thank you for getting Click Joints Pro on Superhive. I'm Thijs, I make it.

Did it work on your character? If something went wrong, just reply and tell me what you tried. I'll help you get it working.

Whether it worked for you or not, an honest rating on Superhive helps other Blender users decide. Right now the page has none, so yours would be the first:
https://superhivemarket.com/products/click-joints-pro/ratings?utm_source={bron}&utm_medium=mail

You get nothing for it and owe me nothing. Busy? No need to reply.

Thanks,
Thijs
```
(88 woorden, link meegeteld. "Right now the page has none": GEZIEN 16 dec, 0 ratings op de productpagina en /ratings geeft 200.)

## Regel voor in de add-on (alleen tekst, niets gebouwd)
Pro toont nu na het eerste gewricht met Good fit de regel "Happy with it?" met de knoppen Superhive en Gumroad (`producten/blender-gewrichten/click_joints/meld.py` regel 183, winkels uit `click_joints/betaald/__init__.py` regel 152). Voorstel: die labeltekst vervangen door

`Rate it where you bought it:`

met dezelfde twee knoppen. De Superhive-knop kan dan naar `https://superhivemarket.com/products/click-joints-pro/ratings` (nu de productpagina; /ratings geeft 200, /reviews stuurt door naar de voorpagina, curl 16 dec). Let op voor de bouwer: de zijbalk is smal (vandaar nu "Happy with it?"); testen in Blender of de regel past, anders "Rate it where you got it:".

## Meten
- Zoekplek: zie nulmeting, over 24 uur en na stap 1 opnieuw met dezelfde methode.
- Site: Umami `koop-superhive-pro` en `koop-superhive-studio` per plek; Superhive-verkopen nu 3 (GEZIEN, `geplaatst.md` 16 dec 12:42).
- Ratings Superhive nu 0.
