# Ruflo bij Dortus (aan sinds ma 7 dec 13:45, Thijs: "zet ruflo gewoon aan voor alles, met volle toegang")

Ruflo (ruflo@3.84.0, vastgezet: 3.84.1 heeft een kapotte server) is een laag bovenop Claude Code: agents, een swarm, hooks die leren, en een gedeeld geheugen.

## Zo haal je er wat uit (sinds 15:25, na de eerste meting: 9 van 11 runs vonden niets)
- **Zoek op techniek en plek, niet op je taak.** Dus `start.sh "manifold-3d knippen STL"` of `start.sh "Gumroad tekst plakken"`, niet `start.sh "issue 1043"`.
- **Schrijf alleen een les die jou 10 minuten of meer had gescheeld**, met het gereedschap of de site in de eerste woorden en de oplossing erbij. Geen "taak gedaan" of algemene tips.
- Werk je met dezelfde techniek als een ander (nu: Bram en Productbouwer, allebei manifold-3d in de browser), zoek dan juist daarop.

## Geheugen en achtergrondproces

`start.sh` laat de daemon met rust. Automatisch starten staat alleen uit voor de opdrachten van dit script. Een eerder expliciet gestopte daemon kan gestopt blijven. Controleer in dezelfde werkkopie met `npx -y ruflo@3.84.0 daemon status`. Start alleen op eigen initiatief via de console. Een lokale daemon draait niet mee in een aparte cloudkloon.

`bundel.py` verzamelt het basisgeheugen en de losse lessen in een tijdelijk bestand voor één import. Het meldt onleesbare bestanden en laat de bronbestanden intact. Bij een mislukte import, een mislukte zoekopdracht of een melding over hash-based embeddings zoekt het script lokaal op overeenkomstige woorden. Geef daarom herkenbare zoekwoorden mee. Voor de normale Ruflo-route zijn Python, Bash, timeout, Node en npx nodig.

## Wat elke agent doet
1. **Begin:** `bash organisatie/ruflo/start.sh "<je taak in een paar woorden>"`. Leest het gedeelde geheugen (`geheugen.json`) in en toont de lessen die bij je taak passen. Gebruik ze.
2. **Tijdens:** valt je werk in delen uiteen (bijvoorbeeld tekst, beeld en test), gebruik dan de Ruflo-agents in `.claude/agents/` met de Agent-tool, of `npx -y ruflo@3.84.0 swarm init` en `npx -y ruflo@3.84.0 hooks route --task "<deel>"` om te kiezen welke agent. Is de Ruflo-server er in je sessie (tools die met `mcp__claude-flow__` beginnen), dan mag je die ook gebruiken.
3. **Eind:** `bash organisatie/ruflo/eind.sh "<één les die de volgende run tijd scheelt>" <jouw label>`. Schrijft je les in een eigen bestand in `organisatie/ruflo/lessen/` (sinds 15:10: geen botsingen meer met andere agents); commit dat bestand mee. Raak `geheugen.json` niet aan.
4. **Meten:** één regel "Ruflo: ..." in je eindreactie onder het issue: wat leverde het op (een les die tijd scheelde, een agent die hielp) of "niets".

## Wat vaststaat (getest door de hoofdchat, 7 dec 13:40)
- Het geheugen werkt over runs heen: een verse kloon die `geheugen.json` inleest, vindt de juiste les terug (zoekterm "outreach mail met gratis code" gaf de outreach-les, score 0,78).
- De Ruflo-server start met `.mcp.json` en geeft 400 tools (GEZIEN in een testsessie).
- Niet getest: of de geplande agents de server zelf laden (ze klonen de repo pas tijdens de run). Daarom werken start.sh en eind.sh via de opdrachtregel, dat werkt altijd.

## Grenzen (de repo is openbaar)
- Geen aanmelding, account, telemetrie of cloud-servers van Ruflo (init draaide met `--no-global --no-signup --no-telemetry-prompt --no-skills-sh --no-plugin-install`, zonder `--cloud-mcp`).
- Niets in het geheugen wat niet openbaar mag: geen persoonsgegevens, adressen, sleutels. `check.py` leest `geheugen.json` mee.
- Onze CLAUDE.md en eigen hooks bleven staan (`--keep-risky-settings`).

## Terugdraaien
`.claude/` (Ruflo-agents, skills, helpers), `.claude-flow/`, de claude-flow-regel in `.mcp.json` en stap 3b in CLAUDE.md weghalen. Het geheugen blijft dan gewoon een tekstbestand.
- Weggehaald (7 dec 13:55, harde regel 1 en 'geen accounts'): de Ruflo-agents agentic-payments, trading-predictor, flow-nexus payments en authentication. Die zijn gemaakt om te betalen, te handelen of accounts aan te maken.
- 7 dec 15:10 gerepareerd na de eerste meting: start.sh liep bij een agent na 60 s vast (nu tijdslimieten, 8 s getest) en geheugen.json botste bij twee agents tegelijk (nu één lesbestand per run in lessen/).
