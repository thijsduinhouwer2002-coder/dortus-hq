# Keuring vraag aan gratis gebruikers (feedbackpagina), 14 dec 2026, keurder (aparte Claude, niet de bouwer)
Wat ik keurde: lokaal, niet live. dortus-site `click-joints/feedback/index.html` en `feedback.js` (nieuw), diff in `click-joints/docs/index.html` en `avatar/free-kit/index.html`; dortus-hq diff in `producten/blender-gewrichten/gratis-kit/gratis_readme.py`, `meters/bronnen.py`, `meters/LEESMIJ.md`, nieuw `commercie/plaatsrij/2026-12-14-feedback-gratis.md`; schermafdrukken fb-start.png, fb-klik.png, fb-m2.png.
Akkoord: nee (twee kleine Moet-punten, daarna alleen die punten nakeuren)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De vraag staat letterlijk als kop, zes aanklikbare antwoorden, daarna een vrij tekstveld (max 450). Elke keuze is een eigen Amami-event `feedback-<keuze>` met `bron` = utm_source; tekst is `feedback-tekst`. Geen geld, geen account, geen formulierdienst. Klopt met de opdracht. | feit (code en schermen) | hoog | |
| A2 | **"Thank you, we got it." kan onwaar zijn.** `spoor()` geeft `true` zodra `window.umami.track` bestaat. Het Amami-script (curl van analytics.amami.dev/script.js) verstuurt niets en geeft geen fout als `data-domains` niet past, als `umami.disabled` in localStorage staat of als alleen het verzoek naar `/api/send` geblokkeerd wordt: de `fetch` zit in een `try{}catch{}` die alles slikt. Bewijs: fb-klik.png is gemaakt op localhost; `data-domains="dortus.com"` sluit localhost uit, dus er ging niets weg, en toch staat er "Thank you, we got it." De fallback (mailto) werkt alleen als het hele script geblokkeerd is. | feit (code tracker plus scherm) | hoog | een test op dortus.com met een blocker die alleen `/api/send` tegenhoudt |
| A3 | **Verkeerde lezer vanaf de gratis printkit.** De links op `/avatar/free-kit/` (`free-kit-feedback`) en in de kit-README (`kit-readme-feedback`) sturen mensen die een STL-kit downloadden naar een pagina die zegt "You downloaded the free Click Joints add-on for Blender" en vraagt of ze vastliepen in Blender. Die bewering klopt voor hen niet, en hun antwoorden vervuilen de telling per keuze. | feit (tekst) | hoog | |
| A4 | Fallback bij geblokkeerd script: `window.umami` bestaat niet, `ok` = false, de mailto-regel verschijnt met onderwerp en tekst ingevuld via `encodeURIComponent`. Klopt. No-JS: `site.js` haalt `no-js` weg; zonder JS staat een mailto met de zes antwoorden. Klopt. | feit (code) | hoog | |
| A5 | XSS: gebruikerstekst komt nooit in de DOM; `help.innerHTML` vult alleen vaste teksten uit `VRAGEN`; titels via `textContent`; `utm_source` gaat alleen in eventdata en is op 60 tekens afgekapt. Veilig. | feit (code) | hoog | |
| A6 | CSP: geen inline script, alleen `/site.js`, `feedback.js` en analytics.amami.dev (in `script-src` en `connect-src`). Inline `style=` mag door `'unsafe-inline'` in `style-src`. Compatibel. | feit (code) | hoog | |
| A7 | Telling: event per klik, niet per persoon. Wie twee antwoorden probeert, telt twee keer; herladen telt opnieuw. LEESMIJ noemt het eerste deels, maar "aandeel = event gedeeld door som van de zes" overschat dan wat mensen echt bedoelen. Bij 20+ antwoorden klein effect. | feit (code) | midden | |
| A8 | `bronnen.py --droog` draait zonder fout; nieuwe BRONNEN en KNOPPEN staan erin; de vrije tekst wordt nergens naar de repo geschreven (alleen event-namen tellen, `event-data/values` alleen voor `koop-gumroad-pro`). Lokaal geen AMAMI_API_KEY, dus nieuwe rijen niet gezien; logica is dezelfde als voor bestaande knoppen. | feit | hoog | eerste run van de workflow Bronnen na live zetten |
| A9 | Citaten Blender-voorwaarden kloppen woordelijk (curl 14 dec: 4.4, 6.1, 6.3, "Last updated: 10 August 2026"). Conclusie "niet in de extensions-add-on, wel eventueel in de beschrijving" is redelijk: 6.1 gaat over "inside the Blender UI" en noemt de beschrijving alleen voor funding-links. De pagina zelf heeft geen Pro, geen prijs, geen koopknop. | feit | hoog | |
| A10 | Linkdoelen bestaan: `/click-joints/prints/` 200, Extensions reviews 200, `#first-figure` in docs aanwezig, www.dortus.com stuurt door naar dortus.com (dus `data-domains` klopt live). | feit (curl) | hoog | |
| A11 | Tip bij "not sure it works on my model": "in step 1 the button Load sample character". Sinds 0.1.9 staat die knop bovenaan het paneel (CHANGELOG), live is 0.1.11. Kleine onjuistheid in plaats. | feit | midden | blik op het paneel van 0.1.11 |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen persoonsgegevens in de repo; vrije tekst alleen in Amami; `check.py`: "Controle openbare repo: OK". De GitHub-link bevat de accountnaam die al openbaar is. | feit | hoog | regel 2 |
| B2 | Geen Pro-reclame in de extensions-add-on (er verandert niets in de add-on); direct-zip-knop alleen als voorstel. | feit | hoog | 6.1 en 6.3 |
| B3 | Engels op de site, geen gedachtestreepjes gevonden, geen beelden (dus geen AI-beeld), elke link naar buiten met eigen utm_source. | feit | hoog | regels 5 en 8, meten |
| B4 | Eerlijkheid: A2 ("we got it" zonder bewijs) en A3 ("You downloaded the free add-on" tegen kit-downloaders) zijn beweringen die niet altijd waar zijn. | feit | hoog | regel 5 |
| B5 | "What we count" noemt antwoord, tekst en link, maar Amami telt ook het bezoek zelf (land, browser, apparaat). Niet onwaar ("no name, no email"), wel onvolledig. | feit | midden | regel 5 |
| B6 | `avatar/free-kit/index.html` (dortus-site) en `gratis_readme.py` (dortus-hq) zijn van LF naar CRLF gezet: de diff toont het hele bestand als gewijzigd terwijl er één regel bij kwam. Verbergt de echte wijziging voor latere keurders. | feit (od -c) | hoog | leesbare commits |
| B7 | Amami bewaart 7 dagen; LEESMIJ laat de hoofdchat de teksten "elke week" lezen. Bij een dag te laat zijn de oudste teksten weg, en juist die zijn de opbrengst. | feit | midden | meten |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Rustig en duidelijk: kop, zes grote knoppen, op 375 px niets afgekapt (fb-m2.png). De vervolgvraag per keuze ("Where did you get stuck?") voelt persoonlijk. | | |
| C2 | Na een klik springt de focus naar het tekstveld; op een telefoon schuift dan het toetsenbord omhoog terwijl "one click is enough" belooft. | focus alleen op desktop, of geen focus en alleen scrollen | klein |
| C3 | Na Send is de knop uitgeschakeld maar ziet er hetzelfde uit (fb-klik.png). | stijl voor `:disabled` of de knop verbergen na verzenden | klein |
| C4 | Na een klik zonder tekst krijgt de bezoeker geen teken dat de klik al telde. | onder de keuze kort "Counted. Add a line if you like." | klein |
| C5 | Kop "What stopped you?" leest raar voor wie wel printte; het eerste antwoord vangt dat op. Is de vraag van de opdracht, laten staan. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Netjes in de huisstijl, op het niveau van een eenvoudige Tally- of Typeform-vraag (tally.so) zonder hun voortgangsgevoel; geen hoofdbeeld, dus geen blinde test nodig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ik zou één knop klikken: het kost vijf seconden en voelt niet als verkooppraatje. |
| Zou Thijs er trots op zijn? | 8 | Ja, mits de bedankregel eerlijk is (A2); een "we got it" die niet klopt zou hem storen. |

## Moet (blokkeert akkoord)
- **M1 (A2):** "Thank you, we got it." niet tonen zonder bewijs dat het verzoek aankwam. Bijvoorbeeld zelf naar `https://analytics.amami.dev/api/send` posten en pas bij `response.ok` bedanken, of de tekst eerlijk maken ("Thank you." met altijd daaronder klein: "Using an ad blocker? It may not reach us, [email it] instead."). Daarna testen: op localhost moet de pagina niet meer "we got it" zeggen.
- **M2 (A3):** de pagina mag mensen van de gratis printkit niet vertellen dat ze de add-on downloadden. Of de lede algemener ("You tried Click Joints or our free print kit..."), of de links op `/avatar/free-kit/` en in de kit-README weghalen tot er een eigen variant is.

## Kan (mag later)
- K1 (A11): "in step 1" wordt "at the top of the panel".
- K2 (B6): LF terugzetten in `avatar/free-kit/index.html` en `gratis_readme.py` voor de commit, zodat de diff één regel is.
- K3 (B7): teksten elke 3 dagen lezen in plaats van elke week, of dit in de vaste ronde van de hoofdchat zetten.
- K4 (A7): in LEESMIJ zeggen dat het aandeel per klik is, niet per persoon; eventueel alleen de laatste keuze tellen bij Send (`feedback-tekst` heeft `keuze`).
- K5 (B5): "What we count" aanvullen met "and an anonymous page visit (country, browser)".
- K6 (C2, C3, C4): focus niet forceren op mobiel, uitgeschakelde Send-knop zichtbaar maken, korte bevestiging na de klik.

## Nakeuring M1 en M2, 14 dec 2026, dezelfde keurder
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| M1 | Opgelost. Na Send staat altijd "Thank you." (geen "we got it" meer) en altijd de regel "Using an ad blocker? Then your answer may not reach us. To be sure, send it by email instead." met een ingevulde mailto (`feedback.js`, `thanks.hidden = false; fallback.hidden = false;`). Er wordt niets meer beweerd wat de pagina niet kan weten. Te zien in fb-klik2.png. | feit (code plus scherm) | hoog |
| M2 | Opgelost. Lede: "You tried the free Click Joints add-on for Blender, or downloaded one of our free print kits." Klopt voor mensen van de docs, van de free-kit-pagina en uit de kit-README. | feit (index.html r. 54, scherm) | hoog |
| extra | Tip "at the top of the Click Joints panel" klopt met 0.1.9+; geen autofocus meer; free-kit en gratis_readme.py weer LF (diff 1 en 5 regels). | feit | hoog |

Nieuwe Kan: `meters/LEESMIJ.md` toont nu 82 gewijzigde regels; met `--ignore-cr-at-eol` zijn het er 8. Een deel van de regels is CRLF geworden. Zet voor de commit alles terug naar LF. De punten K4 tot en met K6 uit de eerste keuring blijven Kan.
