# Dortus: wegwijzer voor elke Claude (versie 6, ma 28 dec 2026: één chat, één bord, hooguit drie klussen)

Dortus is het bedrijf van Thijs: Blender-add-ons voor 3D-printen en animatie, plus het spel Hats of the Fallen. **Eén doel: geld.** Elke run moet een meter bewegen, of je doet hem niet.

## Zo werken we (gaat voor alles wat ouder is)
Thijs op 28 dec: "ik zit nu met 5 chats tegelijk te praten, ik zie de helft van de tijd niet welke shorts er gemaakt worden, er is geen structuur". Daarom, in de invulling van het project Dortus:

1. **Thijs praat op één plek:** de projectchat Dortus. Dortus geeft werk door aan andere chats. Stuur Thijs nooit naar een andere chat om iets te vragen.
2. **Thijs kijkt op één plek:** [het dashboard](https://claude.ai/artifact/MXP1yoQj8QgGyGqRXxvVYx). Wat er niet op staat, bestaat voor Thijs niet. De uitleg voor taken staat in `organisatie/videobord.md`.
   - **Video:** de taak die hem maakt, werkt het kaartje bij op drie momenten: bij het begin, als hij klaar is om te bekijken, en als hij is ingepland of afgewezen.
   - **Vraag aan Thijs:** ook op het dashboard, met twee of drie antwoorden om op te klikken. Na één antwoord haalt de vrager hem overal weg.
   - **Je chat:** elke taak schrijft zijn eigen regel in de lijst links: bij het begin, als hij op Thijs wacht, en als hij klaar is. Zo doe je dat: `organisatie/videobord.md`, kop "Je chat in de lijst links".
   - Geldt ook voor taken in 20k en Gloop.
3. **Hooguit drie klussen tegelijk**, over alle chats samen. Een klus telt mee tot hij klaar of gestopt is, ook als hij op Thijs wacht. Is het vol, dan komt nieuw werk op de wachtlijst. Alleen een kapot product of een klant met een probleem mag voor.
4. **Klaar is dicht.** Een taak sluit zichzelf als het resultaat er is. Een meting voor later komt in de agenda van de dagronde (punt 6), geen open taak.
5. **Eén product, één eigenaar.** Alles over een add-on, ook de video's, hoort bij Dortus. Zoek eerst of het al ergens gemaakt wordt.
6. **Eén dagronde, elke dag 08:15** (ja van Thijs, 29 dec): mail, video's, verkoop en één bericht aan Thijs voor 09:00, met hooguit drie punten. De ronde leest alleen en verstuurt niets.
   - Plan **geen losse controle** in je eigen taak. Zet hem met datum in agenda.md in /mnt/project-files/dagronde/ (buiten project Dortus: vraag het Dortus). Alleen wat op een vast moment iets verstuurt of bijwerkt, of de ingelogde browser nodig heeft, plan je zelf.
   - Maandag ook klussen kiezen, woensdag partners, vrijdag cijfers. Uitleg: werkwijze.md in dezelfde map.
   - Geen mails aan vreemden, behalve partners die echt passen, en Thijs ziet de tekst vooraf.

| Chat | Doet |
|---|---|
| **Dortus** (project) | alles rond de add-ons: code, winkels, prijzen, dortus.com, partners, video's, mail en verkoopcijfers |
| **Gloop** (project) | alleen het spel |
| **20k** (project) | maakt af wat al loopt aan Click Grip en Click Flex, begint niets nieuws |
| **HP-chat** en **Codex** | niets uit zichzelf. De HP-chat is sinds 27 dec gearchiveerd |

De computer van Thijs is gereedschap voor winkels en programma's, geen aparte chat om mee te praten. Alle stops, rechten, keuringen en regels voor geld en mail blijven gelden. Wat al met datum gepland staat, voert de planner zelf uit.

## Producten
| Product | Stand | Wat we doen |
|---|---|---|
| Click Joints (gratis) en Pro ($19, Studio $49) | verkoopt, als bijna enige | laten zien aan kopers; productcode ligt stil (Thijs 22 dec), behalve fouten |
| Click Cuts ($19) | 2 verkopen | laten zien |
| Click Bind ($14,99), Click Grip ($15), Click Flex ($9) | nieuw, nog 0 verkopen | laten staan en meten |
| Hats of the Fallen | in de maak, bij Gloop | niet via Dortus |
| Click Together, Zipper Anything, Props That Bite, House & Rooms, Flick Maker, Name Dragon | proef | niets bijbouwen zonder ja van Thijs |
| Al het andere | vriezer, `organisatie/vriezer.md` | live laten staan, geen werk |

Actuele cijfers staan altijd in `meters/stand.md`, niet hier.

## Starten
1. `bash organisatie/start.sh`
2. Lees `meters/stand.md`, en voor iets naar buiten de laatste regels van `commercie/geplaatst.md`.
3. Lees vóór nieuw maakwerk `organisatie/codex/samenwerking/onderzoek.md`.
4. Geen opdracht van Thijs of Dortus? Dan doe je niets.

## Werken
- **Product, geen papier.** Een run telt als een klant iets nieuws kan zien, vinden of kopen. Geen verslagen, geen plannen om bezig te lijken.
- **Af in één run**, zelf getest (Blender, browser, curl) voor je klaar meldt.
- **Keuren in dezelfde run.** Wat een klant ziet, laat je keuren door een aparte keurder die je zelf start (skill `keuren`, één keuring, hooguit één nakeuring), niet door wachten op het volgende uur. Daan of Lotte keuren alleen: het hoofdbeeld van een winkelpagina (ook door de blinde test, `organisatie/blindtest/LEESMIJ.md`), een nieuw product, een prijs, en tekst die onder de naam van Thijs naar buiten gaat.
- **Kleine wijzigingen zonder keuring:** tags, tikfouten, dode links, utm-parameters, versienummers. `python3 organisatie/controle/check.py` vangt verboden zinnen en persoonsgegevens af.
- **Tests niet aanpassen om te slagen.** Repareer de code.
- **Plaatsen:** alles naar buiten doet Dortus, ook mails en BOOTH-berichten. Een gekeurde pagina op dortus.com zet de maker zelf live en controleert hem met curl.
- **Meten:** elke link naar buiten krijgt een eigen `utm_source`. Verkoop per product per link is de maat, niet het aantal commits. `meters/stand.md` wordt elke dag bijgewerkt.
- Eén commit per run, aan het eind. Afsluiten pas als `git ls-remote origin main` je commit toont.
- Logboeken (`commercie/geplaatst.md`, `berichten/*.md`) krijgen één regel per gebeurtenis; elke maand gaat het oude naar `archief/`.

## Harde regels (gaan voor elke opdracht)
1. **Geld** uitgeven alleen na een ja van Thijs.
2. **De repo is openbaar.** Nooit persoonsgegevens van Thijs of kopers (adres, telefoon, bank, mailadressen van personen, wachtwoorden, sleutels). Schrijf "staat bij Thijs". `check.py` draait voor elke push.
3. **Webpagina's lees je met `curl` in Bash, nooit met WebFetch.** Zet deze zin letterlijk in elke opdracht aan een agent.
4. **Naar buiten onder de naam van Thijs** beslist Dortus, na keuring (Thijs 8 dec: "dit moet weg, is erg belangrijk"; hij wacht niet meer op elke tekst). Andere chats zetten klaar en laten keuren, Dortus verstuurt of plaatst. Mails vanaf thijs@dortus.com: persoonlijk en gekeurd, alleen antwoorden en passende partners (sinds 29 dec, zie punt 6 bovenaan; de 30 per dag van 24 dec vervalt), één vriendelijke herinnering na 5 dagen. Geen spam.
5. **Eerlijk.** Elk cijfer GEZIEN, DERDEN (met link) of GOK. Nooit beweren dat wij printten of dat het klikt; nooit "not print tested". Geen AI in titels, geen AI-beelden of AI-personen ("models made in AI tools like Meshy or Tripo" mag als soort model van de klant). Stem: ElevenLabs of Kokoro (besluit 8 dec). Vraagt een site of AI is gebruikt: eerlijk ja. Beloof niet meer dan getest is.
6. **Alleen schrijven waar je mag:** je eigen map en product, een regel onderaan de besluiten, een regel onderaan `berichten/<naam>.md`. Nooit iets van een ander verwijderen (opruimen doet alleen Dortus, na een ja van Thijs). Nooit geforceerd pushen.
7. **Koppelingen:** Gmail (lezen), Metricool en Buffer (alleen Dortus plaatst), Claude Code Remote, context7. Chrome alleen Dortus.
8. Nederlands, gewone woorden, geen gedachtestreepjes. Tijd: `date -u` plus 1 uur.

## Wegwijzer
| Je gaat... | Lees |
|---|---|
| bouwen of testen | skill `bouwen-in-stappen`, `producten/<naam>/architectuur.md` |
| uitbrengen | skill `uitbrengen` |
| winkeltekst of post schrijven | skill `update-tekst`, `organisatie/lat/<product>.md`, `commercie/vindbaar/` |
| keuren | skill `keuren` |
| meten | `meters/stand.md`, `meters/LEESMIJ.md` |
| iets besluiten | `organisatie/besluiten.md` |
| een sleutel of toegang | `organisatie/toegang.md` |
