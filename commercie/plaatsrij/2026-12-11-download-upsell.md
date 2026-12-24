STATUS: GEKEURD; GEPLAATST 11 dec 09:01 op Gumroad click-joints-free (beide "Changes saved" GEZIEN; achter inloggen, dus geen curl). Bon: max 500 tekens, dus bedankje plus reviewvraag plus regel 1 (496); Pro-demo-zin niet in de bon. Content-tab: regel 1 en 2 boven de zip, links volledig. itch: geen veld, niets veranderd.

# Pro laten zien op het moment van de gratis download (experiment hoofdchat 11 dec)

**Waarom (geld):** wie de gratis Click Joints binnenhaalt, heeft net laten zien dat hij een figuur wil maken. Op dat moment zien ze nu op Gumroad hooguit één oude Pro-zin in de bon (27 nov) en op itch niets (directe download). Effect: GOK, daarom per plek een eigen utm.

## Wat er nu staat (nagegaan, 11 dec)
| Winkel | Wat de downloader ziet | Gezien |
|---|---|---|
| Gumroad `click-joints-free` | 1) de Content-pagina na "kopen" ($0) met de zip; 2) de bon per mail, met een eigen tekst in **Receipt, Custom message**: sinds 27 nov een vraag om feedback, een review op Blender Extensions en een Pro-zin. | Veld Receipt, Custom message: GEZIEN door de hoofdchat 27 nov (`commercie/geplaatst.md` 27 nov 18:45, "Changes saved"). Content-tab met tekst boven de bestanden: het veld bestaat (de zips staan er, `geplaatst.md` 30 nov; tekst plus zip in de Content-tab bij Click Cuts, `geplaatst.md` r. 98). De huidige tekst van bon en Content-pagina is achter inloggen: niet met curl te lezen. |
| itch `click-joints` | Geen download- of bedankpagina: de pagina staat op "No payments", de knop downloadt direct (GEZIEN met curl 11 dec: `direct_download_btn`, bestand `click_joints_direct-0.1.9.zip`). | Een bedankpagina komt er alleen bij "$0 or Donate" (dan eerst een betaalvenster met "No thanks, just take me to the downloads", itch-docs creators/pricing, GEZIEN met curl). Een eigen tekstveld voor die pagina staat niet in de docs: niet gegokt. |

## De tekst (Engels, 2 regels)
```
Picture your whole character as a figure you can pose: Click Joints Pro reads your rig and places the joints and hinges for you. Get Pro ($19 once): {LINK}
Not sure it works on your character? Email your rigged model to thijs@dortus.com with the subject "Pro demo" and we'll send you pictures of Pro on your own figure, free.
```
Geen kortingscode: CJT[code staat bij Thijs] is één keer bruikbaar en is het bedankje voor één koper (`geplaatst.md` 10 dec 18:50), dus niet voor iedereen.

## Waar (hoofdchat plaatst)
1. **Gumroad, `click-joints-free`, Receipt, Custom message:** vervang de oude Pro-zin van 27 nov door de twee regels hierboven, met `{LINK}` = `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-download&utm_medium=receipt`. De vraag om feedback en de review op Blender Extensions laten staan. Staat er nog een verlopen CYBER25- of saleregel in de bon: die weg.
2. **Gumroad, `click-joints-free`, Content-tab:** dezelfde twee regels als tekstblok boven de zip, met `{LINK}` = `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=gumroad-download&utm_medium=content`. Staat er al tekst boven de zip: deze erboven, de rest laten staan.
3. **itch, `click-joints`:** er is nu geen plek. Op de bewerkpagina nagaan of er bij "Downloads" of "Pricing" een veld voor een download- of bedanktekst is. Zo ja: de twee regels, met `{LINK}` = `https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=itch-download&utm_medium=download-page`, en dit hier noteren. Zo nee: niets veranderen (niet overstappen naar "$0 or Donate": een extra venster voor elke gratis downloader kost downloads, en het veld is dan nog steeds niet zeker). De Pro-zin op de itch-pagina zelf (conversie-3) blijft de plek op itch.

## Onderhoud
- "$19 once" staat nu in bon en Content-pagina: bij elke prijs- of salewijziging daar ook aanpassen.

## Meten
- Bronnen `gumroad-download` en `itch-download` in `meters/bronnen.py` (uitslag in `meters/bronnen.md`) (Gumroad-verkopen met die utm_source). Nulmeting 11 dec: 0 en 0.
- `utm_medium` (receipt of content) staat per verkoop in `organisatie/meten/verkopen.csv`: zo is te zien of de bon of de Content-pagina verkoopt.
- Gumroad geeft geen kliks; alleen verkopen tellen.
