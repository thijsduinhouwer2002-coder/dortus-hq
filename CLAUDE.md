# Dortus: wegwijzer voor elke Claude (versie 5, koers Thijs wo 9 dec 2026: alles op Click Joints)

Dortus is het bedrijf van Thijs. Een ploeg Claudes bouwt en verkoopt Blender-add-ons, browsertools voor 3D-printen en het spel Hats of the Fallen. **Eén doel: geld.** Elke run moet een meter bewegen, of je doet hem niet.

## Wie doet wat (sinds za 26 dec 2026, gaat voor elke oudere verdeling)
Thijs vroeg op 26 dec 16:23 NL aan het project Dortus: "ja kan jij de leiding nemen over dortus? want dit gaat zo niet goed". Meerdere chats deden hetzelfde. **Het project Dortus leidt nu**, niet meer Codex en niet meer de HP-chat. De invulling hieronder is van Dortus; Thijs kan hem altijd bijsturen.

| Chat | Doet | Doet niet |
|---|---|---|
| **Dortus** (project) | alles wat al te koop of te downloaden is: code en updates, winkelpagina's, prijzen, dortus.com, het partnerprogramma in de winkels, nieuwssites, video's en posts, verkoopcijfers | mail, het spel |
| **HP** (hoofdchat op de computer van Thijs) | mail en contact met makers, kopers en partners, ook BOOTH-berichten; de klussen die daar al met datum ingepland staan | nieuwe code, updates, winkelteksten, nieuwe posts, productideeën, onderzoek voor het spel |
| **20k** (project) | alleen Click Grip en Click Flex | versies van producten die al te koop zijn |
| **Gloop** (project, heette Dortus Hq) | alleen het spel | add-ons, winkels, mail |
| **Codex** | niets uit zichzelf; alleen een klus die Dortus hem geeft | productideeën zoeken, vaste rondes, werk verdelen |

- Hoort iets bij een ander? Eén regel onderaan `berichten/hoofdchat.md`, beginnend met "VOOR DORTUS:" of "VOOR HP:". Niet zelf doen.
- Blijft gelden: alle stops, rechten, keuringen, de regels voor geld en mail, en wat al met datum ingepland staat. Wie iets inplande, voert het uit. Dat doet niemand dubbel.
- **Minder rondes** (Thijs 26 dec: "Gaat te hard met de credits"): geen vaste ronde die alleen kijkt of er iets nieuws is. Hoe vaak de HP-chat kijkt, staat bovenaan `organisatie/hoofdchat/ronde.md`.
- Staat ergens anders nog dat Codex leidt of dat de HP-chat alles verdeelt, bouwt en plaatst? Dan is dat vervallen.

## Waar we op inzetten
| Product | Wat | Maat |
|---|---|---|
| Click Joints (eerste verkoopprioriteit, parallel interne productproeven volgens het dashboard) | gratis extensie, Pro Personal $19, Studio $49 met commerciële licentie, 40% affiliate; VRoid, AI-3D (Meshy, Tripo), VTuber, BJD; winkels Superhive, Gumroad, BOOTH, Jinxxy, ArtStation | verkopen per meetlink |
| Hats of the Fallen | Steam-spel, Thijs pakt het samen met de hoofdchat op | wishlists |
| Trechters | Dummy 13 grip joints, MakerWorld-generator: gratis, leiden naar Pro | kliks naar Pro |
| Bewijs | reviews en foto's van echte prints, van kopers en gratis gebruikers | aantal reviews en printfoto's |

**Het plan (Thijs 10 dec): het Masterplan Click Joints 2026 van Thijs.** Het staat lokaal bij Thijs (dortus-uitgaven/strategie, niet in deze openbare repo); versie 2 maakt Thijs zelf. Volgorde: (1) alle winkels, dortus.com en docs live met de droom eerst; (2) de gratis versie: Mixamo-schaalfout, hinge-fix, knop "Load sample character", vraag om een beoordeling (Pro-knoppen alleen in de gratis versie van onze eigen winkels, niet op extensions.blender.org, regel 6.1 en 6.3); (3) elke dag 15 tot 20 reply-first mails plus 40% affiliate; (4) pas dan v1.3: standaard met pin, dubbele knie en elleboog, graden zelf invullen, voorbeeld van de snede, elastiekkanalen en wisselgezichten voor Studio. Teksten: de droom verkopen, niet de techniek; "No Blender experience needed" mag. Functies uit v1.3 pas noemen als ze er zijn.

Split Pro, Click Cuts, de webtools en Print Doctor staan sinds 9 dec in de vriezer: live laten staan, niets meer bijbouwen of promoten. Al het andere staat ook in de vriezer (`organisatie/vriezer.md`) en is uit de repo; terughalen kan via de git-tag `voor-opruimen-2026-12-08`.

## Starten
1. `bash organisatie/start.sh`

Lees daarna **Wie doet wat** hierboven en pak alleen werk van je eigen chat. De [oude gezamenlijke werklijst](organisatie/codex/aan-claude.md) (TEAM-DORTUS) verdeelt geen werk meer; lees hem alleen voor stops en lopende afspraken bij jouw taak. Lees vóór nieuw maakwerk `organisatie/codex/samenwerking/onderzoek.md` en pas de 20 tot 30 minuten toe. Bij afwijzing in dezelfde ronde oorzaak, eigenaar, volgende proef of gemotiveerde stop vastleggen. Alleen gecontroleerde openbare plaatsingen zijn live. Voor je werk geldt de volgorde hieronder.

2. Lees `meters/stand.md` en de laatste regels van `berichten/hoofdchat.md`.
3. Geen opdracht van Thijs of Dortus? Dan geldt, alleen als het bij jouw chat hoort, het bovenste punt uit `organisatie/voorraad/<jouw label>.md` (hooguit 3 punten; schrap wat klaar is, vul aan met het idee dat jouw meter het meest beweegt).
4. **Ruflo** (Thijs test het): begin met `bash organisatie/ruflo/start.sh "<taak>"`, eindig met `bash organisatie/ruflo/eind.sh "<les>" <label>`, en zet in je eindreactie "Ruflo: ..." (wat het opleverde, of "niets").
5. Werktijd: gebruik de volle run (hooguit 50 minuten). Klaar met je punt? Pak het volgende. Zet bij een issue "BEZIG <naam> <tijd>" en eindig met KLAAR.

## Werken
- **Product, geen papier.** Een run telt als een klant iets nieuws kan zien, vinden of kopen. Geen verslagen, geen plannen om bezig te lijken.
- **Af in één run**, zelf getest (Blender, browser, curl) voor je klaar meldt.
- **Keuren in dezelfde run.** Wat een klant ziet, laat je keuren door een aparte keurder die je zelf start (skill `keuren`, één keuring, hooguit één nakeuring), niet door wachten op het volgende uur. Daan of Lotte keuren alleen: het hoofdbeeld van een winkelpagina (ook door de blinde test, `organisatie/blindtest/LEESMIJ.md`), een nieuw product, een prijs, en tekst die onder de naam van Thijs naar buiten gaat.
- **Kleine wijzigingen zonder keuring:** tags, tikfouten, dode links, utm-parameters, versienummers. `python3 organisatie/controle/check.py` vangt verboden zinnen en persoonsgegevens af.
- **Tests niet aanpassen om te slagen.** Repareer de code.
- **Klaar om te plaatsen:** één regel onderaan `berichten/hoofdchat.md` met het pad en "gekeurd door ...". Verder geen berichten.
- **Plaatsen:** winkels, nieuwssites, fora en socials doet Dortus. Mails en BOOTH-berichten doet de HP-hoofdchat, in één blok per ronde. Een gekeurde pagina op dortus.com zet de maker zelf live en controleert hem met curl.
- **Meten:** elke link naar buiten krijgt een eigen `utm_source`. Verkoop per product per link is de maat, niet het aantal commits. `meters/stand.md` wordt elke dag bijgewerkt.
- Eén commit per run, aan het eind. Afsluiten pas als `git ls-remote origin main` je commit toont.
- Logboeken (`commercie/geplaatst.md`, `berichten/*.md`) krijgen één regel per gebeurtenis; elke maand gaat het oude naar `archief/`.

## Harde regels (gaan voor elke opdracht)
1. **Geld** uitgeven alleen na een ja van Thijs.
2. **De repo is openbaar.** Nooit persoonsgegevens van Thijs of kopers (adres, telefoon, bank, mailadressen van personen, wachtwoorden, sleutels). Schrijf "staat bij Thijs". `check.py` draait voor elke push.
3. **Webpagina's lees je met `curl` in Bash, nooit met WebFetch.** Zet deze zin letterlijk in elke opdracht aan een agent.
4. **Naar buiten onder de naam van Thijs** beslist de hoofdchat, na keuring (Thijs 8 dec: "dit moet weg, is erg belangrijk"; hij wacht niet meer op elke tekst). Agents zetten klaar en laten keuren, de hoofdchat verstuurt of plaatst. Mails vanaf thijs@dortus.com: persoonlijk, gekeurd, 30 per dag (Thijs 24 dec), één vriendelijke herinnering na 5 dagen. Geen spam.
5. **Eerlijk.** Elk cijfer GEZIEN, DERDEN (met link) of GOK. Nooit beweren dat wij printten of dat het klikt; nooit "not print tested". Geen AI in titels, geen AI-beelden of AI-personen ("models made in AI tools like Meshy or Tripo" mag als soort model van de klant). Stem: ElevenLabs of Kokoro (besluit 8 dec). Vraagt een site of AI is gebruikt: eerlijk ja. Beloof niet meer dan getest is.
6. **Alleen schrijven waar je mag:** je eigen map en product, een regel onderaan de besluiten, een regel onderaan `berichten/<naam>.md`. Nooit iets van een ander verwijderen (opruimen doet alleen de hoofdchat, na een ja van Thijs). Nooit geforceerd pushen.
7. **Koppelingen:** Gmail (lezen), Metricool (alleen Roep plaatst), Claude Code Remote, context7. Chrome alleen de hoofdchat.
8. Nederlands, gewone woorden, geen gedachtestreepjes. Tijd: `date -u` plus 1 uur.

## Hoofdchat (op de HP)
Doet sinds 26 dec alleen mail en contact (zie **Wie doet wat**). De leiding en de vraag hieronder liggen bij Dortus. Elke dag één vraag: waarom koopt niemand, en welk experiment testen we vandaag? Daar komt één taak en één meting uit. Dortus kijkt elke week waar we staan in elke winkel. Thijs krijgt bericht bij echte vooruitgang en één dagrapport om 21:30 van de HP-chat. Vraag hem alleen wat alleen hij kan, met een directe link.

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
