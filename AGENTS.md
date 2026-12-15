# AGENTS.md (voor Codex)
Lees eerst CLAUDE.md: de harde regels daar gelden ook voor jou en gaan voor elke opdracht.
Het belangrijkste:
- Eén doel: geld. Focus is Click Joints, daarna Click Bind (producten/bind-to-rig/). Alleen producten die zichzelf verkopen: geen diensten, geen verkoop via gesprekken of uren.
- De repo is openbaar: nooit persoonsgegevens, mailadressen van personen, sleutels of auth-bestanden. Draai `python3 organisatie/controle/check.py` voor elke commit.
- Webpagina's lees je met curl, nooit met een browser-fetch.
- Schrijf alleen in organisatie/codex/ (en in een map die de hoofdchat je in de opdracht noemt). Verwijder nooit iets van een ander.
- Commit met paden: `git commit -m "..." -- <paden>`. Daarna `git pull --rebase --autostash` en `git push origin main`. Nooit force push.
- Commitnaam altijd: Codex.
- Grote bestanden (video, renders boven 1 MB) niet in git; zet het pad buiten de repo in je bericht.
- Niets gaat naar buiten (winkels, socials, mail): je zet klaar in organisatie/codex/ en de hoofdchat plaatst.
- Elk cijfer GEZIEN, DERDEN (met link) of GOK. Nooit beweren dat wij printten of dat het klikt. Geen AI in titels, geen AI-beelden.
- Klaar? Zet bovenaan organisatie/codex/aan-claude.md één regel: `KLAAR <tijd NL> <pad> <wat>`.
- Nederlands, gewone woorden, geen gedachtestreepjes.
