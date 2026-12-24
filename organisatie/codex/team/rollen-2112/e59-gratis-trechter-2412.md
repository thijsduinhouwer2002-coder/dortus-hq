# E59 · Van gratis Click Joints naar ons · do 24 dec 2026
1. Bijna iedereen die de gratis versie downloadt, zien wij daarna nooit meer: van elke 100 downloads komen er hooguit 12 op onze pagina, waarschijnlijk 1 tot 5.
2. Wie wel komt, landt op de verkooppagina van Pro, terwijl hij net een gewricht maakte of vastliep.
3. De nieuwe hulppagina past beter, maar op 23 dec, de eerste dag, kwam er niemand: de link op Blender Extensions wijst er nog niet heen. Die link omzetten doet meer dan elke tekst.
4. De patch vraagt nu bovenaan "Where are you now?" en geeft per melding een oplossing; of dit verkopen oplevert, kunnen we met deze aantallen niet bewijzen.

GEZIEN = zelf gelezen in zip, broncode, live pagina of meter. GOK = schatting. Patch: `e59-landing.patch`, op site b54c9a6 (gelijk aan live, met curl vergeleken). Concept: nog keuren en in een browser bekijken.
## 1. De weg nu (GEZIEN)
| Waar hij klikt | 0.1.14 (live) | 0.1.15-c en 0.1.16 | Waar hij uitkomt |
|---|---|---|---|
| Report a problem | GitHub | zelfde | meldformulier met de versies al ingevuld; tot nu 0 meldingen |
| Rate Click Joints (na Good fit) | reviews op Extensions | zelfde | 0 beoordelingen |
| Hulp in het paneel | geen | "First steps", tekst zonder link | blijft in Blender |
| Visit Website, versie van Extensions | platformpagina | zelfde (Blender 5.2, `bl_extension_ui.py` r1994) | komt dus niet bij ons |
| Visit Website, los geinstalleerde zip | `/click-joints/` | `/click-joints/free/` | geen utm |
| Veld Website op de platformpagina | `/click-joints/` | manifest zegt `/free/`; of het veld meegaat is niet nagekeken | geen utm, telt als direct |
| Eigen zip (dortus.com, Gumroad, itch, BOOTH): Get Pro, 3 slotjes | Gumroad Pro, `utm_source=free-addon` | hoort er bij de eigen zip van 0.1.16 weer in | 0 verkopen via die utm |
| Eigen zip: Tell us, na export | `/feedback/`, `free-addon-feedback` | idem | 0 bezoeken in de meter |

**Eerste scherm:** op `/click-joints/` "Your avatar. In moving parts.", film, Get Pro $19. De regel "Already have the free version?" staat pas onder alle koopknoppen. Op `/free/` een kop, een lang stuk over negen stappen en een Pro-link; hulp bij vastlopen staat pas na de stappen.
## 2. Trechter
| Stap | Aantal | Bron |
|---|---|---|
| Downloads, 17 tot 24 dec | 205 (1.126 naar 1.331; updates tellen mee) | GEZIEN |
| Bezoekers `/click-joints/`, 17 t/m 23 dec, alle bronnen en automaten | 25, dus hooguit 12 per 100 | GEZIEN |
| Bron `blender`, 10 t/m 23 dec | 11 bezoeken op 471 downloads (M6: meet vooral oude versies) | GEZIEN |
| `/click-joints/free/`, live sinds 23 dec 06:55 | 0 op 23 dec | GEZIEN |
| Kliks op een koopknop van Pro, 10 t/m 23 dec, alle bezoekers | 12 | GEZIEN |
| Bekende koper die eerst gratis gebruikte | 1 (Studio, $36,75), op 1.331 downloads | GEZIEN (E17) |

**Per 100 downloads (alles GOK):** 60 mensen, 40 openen het paneel, 15 maken een gewricht, 4 op hun eigen figuur, 1 tot 5 komen op onze site, minder dan 1 klikt op Pro.
**Grootste verlies:** gemeten is dat van Blender naar onze site. Waarschijnlijk zijn de meesten al in Blender kwijt, maar daar meten we niets. Enige echte aanwijzing: de ene reactie op itch gaat over "Too thin here", waar de gebruiker ook klikte. Die staat daarom bovenaan de hulplijst.
## 3. Wat mag op Extensions
- 6.1: geen "links to commercial and funding websites" en geen teksten "prompting users to purchase anything" "inside the Blender UI". 6.2: beschrijving en beelden tonen "only ... features that are available in the version that is available on the platform". 6.3: niet "promote its updates, commercial versions, or other extensions". Vastgelegd in `m6-gratisnaarpro-2312.md`.
- **Mag:** hulp in het paneel, voorbeeldfiguur, probleem melden (4.4). Het veld Website op het platform staat niet in dit verbod en wijst nu al naar ons; `/free/` is minder verkoop dan het huidige adres.
- **Niet:** Pro, prijs, winkel, "3 joints placed by hand", Pro in de beschrijving. Ook geen knop in het paneel naar dortus.com: daar staat Pro, dus twijfel, dus nee. De beoordelingsknop wordt nergens genoemd; laten staan, niet groter maken.
## 4. Drie wijzigingen
1. **Hulppagina (patch klaar).** Drie knoppen op het eerste scherm: "I just installed it", "I'm stuck", "My first joint worked". Zes nieuwe antwoorden bij "Stuck?": Too thin, Not watertight, limb is joined, voorbeeld niet te zien, knop grijs, STL kwijt. Bij het eigen figuur: "nine rounds", vlak boven het bestaande stuk "Skip the rounds". Pro-knop en Pro-links zijn niet aangeraakt.
2. **Eigen zip, bij 0.1.16 (`direct.py`).** Knop "Stuck? Open the free guide" naar `/click-joints/free/?utm_source=free-addon-hulp&utm_medium=addon`. Slotjes pas als `met_de_hand(scene) >= 1`; de regel over Pro pas na drie gewrichten en alleen met een skelet in het bestand (voorstel E30). Klein publiek: 9 zipkliks in 14 dagen, 0 downloads op Gumroad, itch en BOOTH onbekend.
3. **Sneller succes, alle gratis versies.** Load sample character zet de 3D-cursor meteen op een knie, zodat de eerste klik op Place joint raak is. Nu staat hij bij de voeten en krijg je "Too thin" (E30). In `invoke` van `voorbeeld.py`, na `execute`: `ob.closest_point_on_mesh(Vector((11, -20, 26)) * eenheid_per_mm(scene))`, dan `scene.cursor.location = ob.matrix_world @ plek`. Tip wordt "The cursor is on a knee. Click Place joint." Niet getest; proef in 4.2 en 5.3, met ook een tweede keer laden.

**Plaatsen:** patch, sitemapdatum, dan browser op 390 en 1200 breed. Hij past voor en na `d45-hulppagina` met dezelfde uitkomst en voor `d82-demo-weg`; de twee zinnen die D47 op 29 dec wisselt, staan er nog. Zet `hulp-begin`, `hulp-vast`, `hulp-verder` in `meters/bronnen.py` en bron `free-addon-hulp` bij 0.1.16. Op `/free/` loopt een proef (60 bezoeken of 20 jan): grens laten staan, plaatsdatum noteren. Nu plaatsen kost weinig, want er is nog bijna geen bezoek.
**Eerst doen:** kijken of het veld Website op Extensions los te wijzigen is en het op `/click-joints/free/` zetten; anders na 0.1.15 nakijken.
## 5. Over vier weken (21 jan)
- **Wel te zien:** bezoek aan `/free/` uit gewone landen, vanaf 0. Onder 10: de weg erheen is het probleem, niets meer aan de pagina doen. 10 tot 29: alleen lezen. Vanaf 30, met minstens 10 kliks op de drie knoppen: is "I'm stuck" de helft of meer, dan eerst vastlopers oplossen.
- **Een los signaal, geen bewijs:** een antwoord op de feedbackvraag, een beoordeling, een klik op Pro.
- **Niet te meten:** hoeveel mensen in Blender vastlopen, of wijziging 3 helpt, hoeveel gebruikers achter 1.331 downloads zitten, en of een koper op Superhive of BOOTH eerst gratis gebruikte. Een of twee verkopen meer is toeval. Vraag dus elke koper: "Did you use the free version first?"
