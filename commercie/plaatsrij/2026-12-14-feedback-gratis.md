STATUS: GEKEURD (keuring producten/blender-gewrichten/keuring/2026-12-14-feedback-gratis.md, nakeuring akkoord ja). Pagina live op dortus.com/click-joints/feedback/; winkelregels 1 tot 5 wachten op de hoofdchat; add-onknop alleen met de volgende gratis versie.

# Vraag aan gratis gebruikers: "Did you get a print out of Click Joints? What stopped you?"

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

**Waarom (geld):** 1003 downloads van de gratis Click Joints op Blender Extensions en 6 betaalde Pro-verkopen (0,6 procent, cijfers van de opdracht). We weten niet of mensen vastlopen, of de gratis versie genoeg is, of ze twijfelen of het op hun model werkt. Eén klik geeft het antwoord; elke keuze telt apart in Amami.

## Wat er staat
- `https://dortus.com/click-joints/feedback/` (repo dortus-site, `click-joints/feedback/`): één vraag, zes antwoordknoppen (I printed a part or a figure / I got stuck in Blender / I'm not sure it works on my model / I don't have a 3D printer yet / The free version does what I need / Something else), daarna een vrij tekstveld van hooguit 450 tekens. Per antwoord een korte hulpregel (beginnersgids, GitHub-melding, Load sample character, printfoto, beoordeling op Extensions). `noindex`.
- **Geen Pro op de pagina:** geen prijs, geen koopknop, geen Pro in het menu. Zo blijft de pagina bruikbaar als neutrale feedbackpagina, ook vanuit de extensions-versie als de hoofdchat dat later besluit (zie onder).
- Opslag zonder geld en zonder account: Amami-events (`umami.track`), met `bron` = utm_source. Geen formulier, geen mail nodig. Is de teller geblokkeerd (adblocker), dan biedt de pagina een mailto naar support@dortus.com met de tekst ingevuld.
- Links met eigen utm_source, al live gezet met deze pagina: docs (`docs-feedback`, onder "Other buttons") en `/avatar/free-kit/` (`free-kit-feedback`).
- README van de gratis printkit (`producten/blender-gewrichten/gratis-kit/gratis_readme.py`): regel naar de vraag met `kit-readme-feedback`. Werkt pas bij de volgende kitbouw en upload.

## Voor de hoofdchat (plaatsen)
Tekst (Engels, één regel), `{LINK}` per plek:
```
Did you get a print out of Click Joints? Tell us what stopped you, in one click (no account): {LINK}
```
1. **Gumroad `click-joints-free`, Content-tab:** de regel onderaan het tekstblok boven de zip. `{LINK}` = `https://dortus.com/click-joints/feedback/?utm_source=gumroad-free-feedback&utm_medium=content`.
2. **Gumroad `click-joints-free`, Receipt, Custom message:** de oude feedbackvraag van 27 nov vervangen door deze regel, als het binnen 500 tekens past (anders alleen de Content-tab). Zelfde utm_source, `utm_medium=receipt`.
3. **itch `click-joints`:** geen download- of bedankpagina (zie `2026-12-11-download-upsell.md`). Regel onderaan de pagina-beschrijving, `{LINK}` = `https://dortus.com/click-joints/feedback/?utm_source=itch-free-feedback&utm_medium=itch`.
4. **Blender Extensions, beschrijving van Click Joints (niet in de add-on):** dezelfde regel, `{LINK}` = `https://dortus.com/click-joints/feedback/?utm_source=extensions-feedback&utm_medium=description`. Regel 6.1 staat links in de beschrijving niet uitdrukkelijk toe behalve naar funding, maar verbiedt alleen reclame "inside the Blender UI"; deze link verkoopt niets. Twijfelt de hoofdchat: niet doen.
5. **Printkit opnieuw bouwen en uploaden** (Printables, Gumroad gratis, BOOTH) met de nieuwe README: alleen als er toch een nieuwe kit uitgaat, niet apart.

## Add-on: klaarzetten, NIET zelf uitbrengen
- **Direct-zip (eigen winkels: dortus.com, itch, Gumroad gratis):** mag Pro en links naar buiten hebben. Voorstel voor de volgende gratis versie: in `e2e/direct/direct.py` onder "Get Pro" een knop "Did you get a print? Tell us (opens browser)" naar `https://dortus.com/click-joints/feedback/?utm_source=free-addon-feedback&utm_medium=addon`, alleen zichtbaar na de eerste export (dan heeft de gebruiker iets om over te vertellen). Geen nieuwe release alleen hiervoor; meenemen met de eerstvolgende gratis versie (Mixamo-schaal, hinge-fix).
- **Extensions-zip: nu niet.** Wat de regels zeggen (https://extensions.blender.org/terms-of-service/, "Last updated: 10 August 2026", GEZIEN met curl 14 dec):
  - 4.4: "Online access and network permission aren't required for buttons that open the browser from inside the Blender (i.e. Online Manual, Report a Bug...) if the button makes it clear that it will open the browser."
  - 6.1: "Advertisements (links to commercial and funding websites, donation buttons, images or text labels prompting users to purchase anything) are not allowed inside the Blender UI."
  - 6.3: "Extension must not use Blender's UI elements to promote its updates, commercial versions, or other extensions."
  Een feedbackknop is zoals "Report a Bug" (4.4), en de pagina zelf verkoopt niets. Maar dortus.com is onze verkoopsite, en een moderator kan de link lezen als "links to commercial ... websites" (6.1). Dat is twijfel, dus niet doen. Veilig alternatief als de hoofdchat het toch wil: de bestaande knop "Report a problem" gaat al naar GitHub; een tweede GitHub-link (issue-formulier "Feedback" in de loketrepo) valt niet onder 6.1, maar vraagt een GitHub-account.

## Meten
Zie `meters/LEESMIJ.md`, kopje "Vraag aan gratis gebruikers". Nulmeting 14 dec: 0 antwoorden.
