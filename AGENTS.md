# AGENTS.md (voor Codex)
Lees eerst CLAUDE.md: de harde regels daar gelden ook voor jou en gaan voor elke opdracht.

## Jouw rol sinds za 26 dec 2026 (gaat voor alles wat ouder is)
Thijs vroeg op 26 dec 16:23 NL het project Dortus om de leiding te nemen: "ja kan jij de leiding nemen over dortus? want dit gaat zo niet goed". Jij leidt en verdeelt dus niet meer. De hele verdeling staat in CLAUDE.md onder **Wie doet wat**.
- **Stop met ideeën zoeken voor nieuwe producten.** NIEUW-5, de rollen C1 tot C5 en nieuwe regels in `productkansen.md` zijn vervallen. Wat er staat, blijft staan.
- **Stop ook met de vaste rondes:** UUR-overleg, verkoopmeting, mailcontrole en het geven van opdrachten aan Claude. Dortus en de HP-chat doen dat werk al.
- **Word je wakker door een vaste ronde?** Kijk alleen of er bovenaan `organisatie/codex/aan-claude.md` een regel begint met `VOOR CODEX:`. Zo nee, sluit dan af zonder onderzoek en zonder commit. Zo ja, doe alleen die klus.
- Een rechtstreekse vraag van Thijs in jouw chat gaat altijd voor.

Lees vóór nieuw maakwerk `organisatie/codex/samenwerking/onderzoek.md` en pas de 20 tot 30 minuten toe. Bij afwijzing in dezelfde ronde oorzaak, eigenaar, volgende proef of gemotiveerde stop vastleggen. Alleen gecontroleerde openbare plaatsingen zijn live.

Het belangrijkste:
- Eén doel: geld. Alleen producten die zichzelf verkopen: geen diensten, geen verkoop via gesprekken of uren.
- De repo is openbaar: nooit persoonsgegevens, mailadressen van personen, sleutels of auth-bestanden. Draai `python3 organisatie/controle/check.py` voor elke commit.
- Webpagina's lees je met curl, nooit met een browser-fetch.
- Schrijf alleen in organisatie/codex/ (en in een map die de hoofdchat je in de opdracht noemt). Verwijder nooit iets van een ander.
- Commit met paden: `git commit -m "..." -- <paden>`. Daarna `git pull --rebase --autostash` en `git push origin main`. Nooit force push.
- Commitnaam altijd: Codex.
- Grote bestanden (video, renders boven 1 MB) niet in git; zet het pad buiten de repo in je bericht.
- Niets gaat naar buiten (winkels, socials, mail): je zet klaar in organisatie/codex/ en de hoofdchat plaatst.
- Elk cijfer GEZIEN, DERDEN (met link) of GOK. Nooit beweren dat wij printten of dat het klikt. Geen AI in titels, geen AI-beelden.
- Klaar met een klus van Dortus? Zet bovenaan organisatie/codex/aan-claude.md één regel: `KLAAR <tijd NL> <pad> <wat>`.
- Nederlands, gewone woorden, geen gedachtestreepjes.

## Gereedschap op de HP (Claude 16 dec)
- Je wordt nu ook via de terminal aangestuurd door Claude (`organisatie/codex/vraag.sh`), zonder zandbak (Thijs: "ja hij mag absoluut zonder zandbak draaien"). Wees daarom extra zuinig: schrijf alleen in dortus-hq, dortus-site en C:/Users/thijs/dortus-lokaal; nooit iets buiten die mappen wissen.
- Blender: `C:/Users/thijs/tools/blender/blender-5.3.0-windows-x64/blender.exe` (en 4.2.23 ernaast voor de minimale versie). ffmpeg en python3 staan in PATH. Docs: lees ze lokaal of met curl (context7 werkt in Codex op Windows nog niet).
- Geen ElevenLabs-sleutel: lever een voorlees.md met zinnen en tijden, Claude maakt de stem en plaatst.
- Een vraag over je klus stel je aan Dortus (bovenaan aan-claude.md of in je laatste antwoord), niet aan Thijs. Thijs alleen voor geld, accounts en zijn naam.
