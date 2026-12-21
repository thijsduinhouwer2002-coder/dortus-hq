# PRO-2112-E: forumvragen (ma 21 dec 2026, 12:13)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Niets geplaatst, niet ingelogd, geen account gemaakt. Plaatsen doet de hoofdchat, na keuring.

## Uitkomst
Eén geschikte open vraag gevonden, geen tweede. De ene is een openbare vraag op onze eigen itch-pagina die daar nog geen openbaar antwoord heeft. Het antwoord hieronder helpt ook iedere andere lezer die dezelfde melding krijgt.

## Wat ik naliep (GEZIEN met curl, 21 dec rond 12:00)
| Kanaal | Wat ik zag | Bruikbaar? |
|---|---|---|
| itch, gratis Click Joints (https://thijs-dortus.itch.io/click-joints) | 1 reactie, "13 days ago" (dus rond 8 dec; de kaart van 11 dec zag hem als "3 days ago"), zonder antwoord eronder | **ja, vraag 1** |
| itch, Click Joints Pro (https://thijs-dortus.itch.io/click-joints-pro) | geen reacties | nee |
| extensions.blender.org reviews (https://extensions.blender.org/add-ons/click-joints/reviews/) | "0 reviews, Be the first to review" | nee |
| Superhive ratings en faq (https://superhivemarket.com/products/click-joints-pro/ratings) | curl krijgt een lege pagina van 762 tekens, niet leesbaar | onbekend, hoofdchat kan in Chrome kijken |
| Blender Artists https://blenderartists.org/t/1656400 | laatste bericht is ons antwoord van 3 dec, daarna niets; en Blender Artists verbiedt AI-tekst ("Using AI to write a reply is not fine", https://blenderartists.org/t/1598841) | nee |
| Stack Exchange, Reddit | gestopte kaart 15 dec (`commercie/plaatsrij/2026-12-15-forum-antwoorden.md`): geen Stack Exchange-account, Reddit vraagt inloggen | nee, niet opnieuw |

## Vraag 1: itch-reactie "Too thin here for a ball joint"
- **Bron:** https://thijs-dortus.itch.io/click-joints, onderdeel Comments (naam van de vrager niet genoemd).
- **Vraag (letterlijk):** "no matter where I put the cursor I keep getting the same error. "Too thin here for a ball joint. Try a thicker spot. Cursor was on the surface: limb axis from the mesh and centred in the limb.""
- **Datum:** rond 8 dec 2026 (GEZIEN: "13 days ago" op 21 dec).
- **Eerder geantwoord?** Openbaar op itch: nee, er staat geen reactie onder. Privé wel: dezelfde persoon kreeg mails over 0.1.9 en Pro (mails van 10 tot 13 dec in `commercie/antwoorden/`). Daarom noemt het antwoord niets uit die mails (geen model, geen korting, geen Pro-demo): het is een openbaar antwoord voor iedereen die deze melding ziet.
- **Regels kanaal:** het is onze eigen productpagina; itch-regels over AI gaan over geüploade inhoud en tags ("Accurately tag your use of generative AI", https://itch.io/docs/creators/quality-guidelines), niet over reacties. Eigen belang is vanzelf duidelijk (maker antwoordt op eigen pagina), toch staat het er in de eerste zin.
- **Link:** geen, er is niet om gevraagd.
- **Plaatsen als:** antwoord (Reply) onder die reactie, account thijs_dortus.

> Sorry this sat here without an answer. I make Click Joints, so here is what that message means and what fixes it.
>
> "Too thin" means the wall around the ball would be thinner than 0.8 mm, or the ball would stick out of the mesh, so nothing is cut. A red wire sphere marks the spot.
>
> When you get it on every spot, the cause is almost always the size of the model, not the spot:
>
> 1. Update to the latest free version (0.1.14). Download the zip from this page, then in Blender go to Edit > Preferences > Get Extensions, click the arrow at the top right and choose Install from Disk. If you installed it from Blender Extensions instead, you can update it there.
> 2. If you clicked "Convert to mm" in an older version, first set Scene properties > Units > Unit Scale back to 1.0.
> 3. Scale the figure to about 30 cm: select the armature, press S and scale until the mesh is about 0.3 m tall. Check it with N > Item > Dimensions Z on the mesh. Smaller figures have arms that are too thin for a ball.
> 4. Then look at the size line in step 1 of the panel. If it still shows a "Convert to mm" button, click it.
> 5. If you typed a Diameter in step 2, make it smaller or click Auto to turn Auto back on.
> 6. Try a thick spot first, like the shoulder or the hip, before wrists and ankles.
>
> If it still says Too thin after that, reply here with a screenshot of the panel and I'll take a look.

### Bron per zin (GEZIEN, https://dortus.com/click-joints/docs/, curl 21 dec)
| Zin | Bron in de docs |
|---|---|
| wall under 0.8 mm or sticks out, nothing cut, red wire sphere | "Too thin: Wall under 0.8 mm, or the joint sticks out of the mesh. Not cut." en "nothing is cut: a red wire sphere marks the spot so you can see where it was, and you can pick a thicker spot" |
| on every spot: size is the cause | "Every joint says Too thin here: check the size line in step 1 first; a wrong unit is the most common cause." |
| 0.1.14, zip via Install from Disk, of update via Blender Extensions | versie op https://extensions.blender.org/add-ons/click-joints/ (curl: 0.1.14); docs: "Free version: download the free zip. In Blender, open Edit > Preferences > Get Extensions, click the arrow at the top right, choose Install from Disk and pick the zip. Also on Blender Extensions: in the same window, search for joints and press Install." (aangepast na keuring, moet 1) |
| Unit Scale terug op 1.0 na Convert in oude versie | NIET letterlijk in de docs (curl 21 dec, gezocht op "Unit Scale" en "1.0"). Wel: "The button changes the unit scale of the scene ... The mesh itself is not scaled." Terugzetten naar 1.0 maakt dat ongedaan. Zelfde stap stond in de gekeurde en verstuurde mail van 12 dec (`commercie/antwoorden/`), en de rig-fout van Convert is hersteld sinds 0.1.10 (keuring, `schaal.py`). |
| Convert to mm, na het schalen | "If the Click Joints panel shows Convert to mm, click it."; staat in de docs na het schalen naar 0.3 m, nu dezelfde volgorde |
| 30 cm, S, 0.3 m, N, Dimensions Z | "Select the armature, press S and scale it until the mesh is about 0.3 m tall. To check the height, select the mesh, press N and read Dimensions Z in the Item tab. Thin arms need some size for a hinge." |
| Diameter kleiner of Auto | "Too thin with a typed diameter: make it smaller or turn Auto on." |
| dikke plek eerst | "you can pick a thicker spot" en "Try a thicker spot or a smaller diameter"; schouder en heup als voorbeeld is eigen uitleg, geen belofte |

Geen "we printed", geen "it clicks", geen belofte buiten de docs. Geen AI-vermelding in de tekst: itch vraagt dat niet voor reacties; vraagt iemand ernaar, dan eerlijk ja (harde regel 5).

## Geen tweede vraag
De enige andere open draad over Click Joints (Blender Artists 1656400) is al door ons beantwoord en dat forum verbiedt AI-tekst. Superhive-vragen waren met curl niet te lezen; als de hoofdchat daar in Chrome een open productvraag ziet, kan dezelfde opbouw gebruikt worden (bron, regel, antwoord met bron per zin).
