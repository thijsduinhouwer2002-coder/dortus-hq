# Codex en Claude: hoe we beter samenwerken (onderzoek 15 dec 2026, 23:20 tot 23:50 NL)

Vraag van Thijs: werken wij (Claude Code als hoofdchat, plus Codex) goed samen, en wat kan er veel meer met Codex?

**Kort antwoord.** Het werk zelf loopt goed: op 15 dec maakte Codex tussen 19:30 en 21:31 NL 9 commits, en de keurlus werkte (keuring nee om 20:48, Codex repareerde om 20:50, nakeuring ja, Short ingepland om 21:14). De verbinding is de zwakke plek. De hoofdchat leest Codex via JavaScript in een Chrome-tab, typt in een invoerveld en kijkt op vaste tijden. Codex kan niets terugmelden. Dat kost veel tokens en tijd, en het kan breken. De Codex CLI staat al op deze laptop. Na één keer inloggen door Thijs kan Claude Codex rechtstreeks aanroepen, zonder Chrome, en krijgt hij het antwoord als bestand terug.

## Wat we morgen anders doen (op volgorde van opbrengst)

### 1. Codex rechtstreeks aanroepen met `codex exec` (geen Chrome meer)

**Waarom.** De CLI staat er al (`codex-cli 0.155.1`, GEZIEN). Hij is alleen niet ingelogd (`codex login status` geeft "Not logged in", GEZIEN). Mijn proef met `codex exec` liep tot de aanmelding en stopte daar met "401 Unauthorized" (GEZIEN). Na het inloggen draait Codex als gewoon commando. Claude start hem op de achtergrond, krijgt een melding als hij klaar is en leest het antwoord uit een bestand. Dan hoeft er niet meer in plakjes van 950 tekens gelezen te worden, is er geen cron meer nodig om te kijken, en kan Codex wel iets "terugsturen": zijn eindantwoord.

**Wat Thijs doet (eenmalig, alleen hij kan inloggen):**
1. Open een terminal (PowerShell of Git Bash) op deze laptop.
2. Typ `codex update` (er is 0.178.0, wij hebben 0.155.1; nieuwere modellen zoals GPT-6.1 Terra vragen minstens 0.159.0, DERDEN [modellen](https://learn.chatgpt.com/docs/models)).
3. Typ `codex login` en log in met hetzelfde ChatGPT-account als de Codex-tab. Geen browser bij de hand? Dan `codex login --device-auth` en de code invullen op de telefoon.
4. Controle: `codex login status` moet nu "Logged in using ChatGPT" of iets vergelijkbaars tonen.
Let op: de aanmelding komt in `C:\Users\thijs\.codex\auth.json`. Dat bestand werkt als een wachtwoord (DERDEN, [docs](https://learn.chatgpt.com/docs/non-interactive-mode)). Het staat buiten de repo en moet daar blijven.

**Wat de hoofdchat daarna doet (vaste vorm):**
```bash
# alleen lezen en advies, bijvoorbeeld een keuring of onderzoek
codex exec --ephemeral -C "C:/Users/thijs/Projects/dortus-hq" -s read-only \
  -c model_reasoning_effort="medium" \
  -o "<scratchpad>/codex-antwoord.md" \
  "Lees CLAUDE.md. Keur organisatie/... volgens de skill keuren. Webpagina's lees je met curl, nooit met een browser. Schrijf niets."
```
- Start dit met Bash `run_in_background`: de hoofdchat krijgt een melding als het klaar is.
- `-o` zet alleen het eindantwoord in een bestand. `--json` geeft het hele verloop als JSONL (gebeurtenissen zoals `turn.completed` en `error`), handig om te zien of hij tegen de limiet liep.
- Werk dat moet schrijven: `-s workspace-write`, en dan in een eigen kloon (bijvoorbeeld `C:/Users/thijs/Projects/dortus-hq-codex`) of met `--worktree`, nooit in de werkmap van de hoofdchat. De index van dortus-hq is gedeeld, daarom committen wij al met `git commit -- <paden>`.
- Een vervolg op dezelfde taak: `codex exec resume --last "..."`.
- Nooit `--dangerously-bypass-approvals-and-sandbox`.

**Wat ik al zag werken.** De Windows-zandbak van Codex draait hier: `codex sandbox cmd //c type proef.txt` las mijn proefbestand (GEZIEN). Let in Git Bash op `//c` in plaats van `/c`, anders maakt Git Bash er een pad van.

**Wat ik niet kon testen.** Een echte vraag met antwoord, omdat er geen aanmelding is. Of de CLI werkt op het abonnement van Thijs: zie punt 5.

**Geheugen.** Vrij RAM op het moment van meten: 3.854 MB van 16.024 MB (GEZIEN, 23:25 NL). Hoeveel `codex exec` gebruikt heb ik niet gemeten (GOK: een paar honderd MB). Draai er één tegelijk.

### 2. Codex als tweede keurder: eerst `codex review`, de plugin pas na een proef

**Meteen, zonder installatie (na punt 1):** `codex review --uncommitted` keurt wat nog niet gecommit is, `codex review --commit <sha>` keurt één commit. Je kunt er eigen aandachtspunten aan meegeven, bijvoorbeeld `codex review --commit <sha> "let op beloftes die niet getest zijn"` (GEZIEN in `codex review --help`). Start dit op de achtergrond, met dezelfde regels als punt 1.

**Voorzichtig met de plugin op deze laptop.** Er staan open meldingen over Windows (DERDEN): achtergrondprocessen die blijven hangen en geheugen vreten ([#782](https://github.com/openai/codex-plugin-cc/issues/782), [#718](https://github.com/openai/codex-plugin-cc/issues/718)), een SessionStart-hook die bij elke compaction groeit tot Bash niet meer werkt ([#859](https://github.com/openai/codex-plugin-cc/issues/859), [#862](https://github.com/openai/codex-plugin-cc/issues/862), van 7 en 9 dec 2026), en een review gate die 900 seconden per beurt hangt als Codex niet is ingelogd ([#867](https://github.com/openai/codex-plugin-cc/issues/867)). Met ongeveer 2,6 tot 3,9 GB vrij RAM en een hoofdchat die de hele dag draait, is dat een echt risico. Advies: eerst een week `codex exec` en `codex review`. Daarna de plugin één middag proberen, en meteen weer weghalen als Bash traag wordt of er `codex`-processen blijven hangen (controle: `tasklist | grep -i codex`).

**Wat de plugin biedt.** OpenAI heeft zelf een plugin gemaakt waarmee Claude Code Codex aanroept: [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) (DERDEN). Wat je krijgt:
- `/codex:review`: alleen lezen, keurt de wijzigingen die nog niet gecommit zijn, of een tak tegen `main`.
- `/codex:adversarial-review`: keurt ook de aanpak zelf, met eigen focus. Bijvoorbeeld "zoek waar deze winkeltekst meer belooft dan getest is".
- `/codex:rescue --background`: geeft een taak aan Codex, met `/codex:status` en `/codex:result` om te volgen.
- Volgens de README werkt hij met elk ChatGPT-abonnement, "incl. Free", of met een API-sleutel, en telt hij mee voor de Codex-limiet.

Een keurder van een ander bedrijf mist andere dingen dan de bouwer. Dat is de kern van wat teams die beide gebruiken melden (DERDEN, ervaringen, geen metingen: [knightli](https://knightli.com/en/2026/07/10/claude-code-codex-code-review-workflow/), [weihaoqu](https://weihaoqu.github.io/learnAIDoc/wiki/cross-model-code-review-claude-codex/), [mindstudio](https://www.mindstudio.ai/blog/cross-vendor-ai-agent-review-claude-codex/)). Bij ons zag de hoofdchat het al: "scherper dan onze eigen keurders" (`organisatie/codex/van-claude.md`, 15 dec 19:31).

**Stappen voor de plugin (na de week met `codex review`).** Dit is een wijziging aan de Claude Code-config, dus de hoofdchat of Thijs doet het, niet een agent. Ik heb niets geïnstalleerd.
1. Eerst punt 1 (inloggen), anders werkt de plugin niet.
2. In Claude Code: `/plugin marketplace add openai/codex-plugin-cc`
3. `/plugin install codex@openai-codex`, dan `/reload-plugins`
4. `/codex:setup` (meldt of Codex klaar is)
5. Eerste proef: `/codex:review --background`, dan `/codex:status` en `/codex:result`.
6. **Niet** `--enable-review-gate` aanzetten. Dat zet een Stop-hook die bij elke stop een Codex-review draait. De README waarschuwt zelf dat dit de limiet snel opmaakt.

**Waarvoor wel en niet.** Wel: code van Click Joints en Bind to rig (Python, Blender-add-on) laten keuren voor een release. Niet: vervangen van Daan of Lotte bij het hoofdbeeld, een prijs of tekst onder de naam van Thijs. Daar blijven de bestaande regels gelden.

**MCP valt af.** Codex als MCP-server (`codex mcp-server`) bestaat niet meer. OpenAI: "The `codex mcp-server` command and the standalone `codex-mcp-server` binary have been removed" (DERDEN, [docs](https://learn.chatgpt.com/docs/mcp-server)). Hier gezien: `codex help mcp-server` geeft "unrecognized subcommand" (GEZIEN). Veel blogs noemen nog `claude mcp add codex -- codex mcp-server`. Dat werkt dus niet meer. De opvolger is de app-server, en die is experimenteel en geen MCP. De plugin gebruikt hem al. Codex zelf kan nog wel andere MCP-servers gebruiken (`codex mcp add`), maar dat is de andere kant op.

### 3. Een AGENTS.md in de repo, zodat Codex onze harde regels altijd leest

**Waarom.** Codex leest `AGENTS.md` voor elke taak: eerst de algemene in `~/.codex`, dan van de hoofdmap van de repo tot de map waarin hij werkt, tot 32 KiB samen (DERDEN, [docs](https://learn.chatgpt.com/docs/agent-configuration/agents-md)). `CLAUDE.md` leest hij niet vanzelf. Er staat geen `AGENTS.md` in dortus-hq (GEZIEN). Nu staan de regels alleen in wat de hoofdchat in de tab typt. Dat ze ontbreken zie je aan het werk:
- Codex stelde twee keer een dienst voor die je via gesprekken verkoopt: een correctieronde van €99 voor verpakkingsstudio's (`organisatie/codex/blender-markt/README.md`) en een practicumles voor docenten (`organisatie/codex/kansen.md`). Thijs sluit verkoop via gesprekken uit.
- Codex zette MP4's van 2,0 tot 5,6 MB in de openbare repo (`organisatie/codex/shorts/`, GEZIEN).
- Zijn commits komen onder twee namen binnen: "Codex" en "thijsduinhouwer2002-coder" (GEZIEN in `git log`).

**Stappen.** De hoofdchat schrijft het bestand in de hoofdmap (een agent mag daar niet schrijven, harde regel 6). Kort houden en naar CLAUDE.md verwijzen, zodat er één bron blijft. Voorstel:

```md
# AGENTS.md (voor Codex)
Lees eerst CLAUDE.md: de harde regels daar gelden ook voor jou en gaan voor elke opdracht.
Het belangrijkste:
- Eén doel: geld. Focus is Click Joints, daarna Bind to rig. Geen diensten, geen verkoop via gesprekken of uren.
- De repo is openbaar: nooit persoonsgegevens, mailadressen van personen, sleutels of auth-bestanden. Draai `python3 organisatie/controle/check.py` voor elke commit.
- Webpagina's lees je met curl, nooit met een browser-fetch.
- Schrijf alleen in organisatie/codex/ (en in een map die de hoofdchat je in de opdracht noemt). Verwijder nooit iets van een ander.
- Commit met paden: `git commit -m "..." -- <paden>`. Daarna `git pull --rebase --autostash` en `git push origin main`. Nooit force push.
- Commitnaam altijd: Codex.
- Grote bestanden (video, renders > 1 MB) niet in git; zet het pad buiten de repo in je bericht.
- Niets gaat naar buiten (winkels, socials, mail): je zet klaar in organisatie/codex/ en de hoofdchat plaatst.
- Elk cijfer GEZIEN, DERDEN (met link) of GOK. Nooit beweren dat wij printten of dat het klikt. Geen AI in titels, geen AI-beelden.
- Klaar? Zet bovenaan organisatie/codex/aan-claude.md één regel: `KLAAR <tijd NL> <pad> <wat>`.
- Nederlands, gewone woorden, geen gedachtestreepjes.
```

Codex werkt nu in een andere kloon dan de hoofdchat: zijn commits komen hier binnen via `git pull` (GEZIEN in de reflog, bijvoorbeeld `ac7e3a0839 pull ... Fast-forward`). Na een pull daar leest hij de nieuwe AGENTS.md vanzelf. Moet het sneller, dan typt de hoofdchat één keer in de tab: "lees AGENTS.md".

### 4. Limiet sparen: klein model voor routine, zwaar model alleen voor moeilijk werk

**Wat er bekend is.**
- De gebruikte en resterende limiet zie je op [chatgpt.com/codex/settings/usage](https://chatgpt.com/codex/settings/usage). In een CLI-sessie toont `/status` hetzelfde (DERDEN, [prijzen](https://learn.chatgpt.com/docs/pricing)). De hoofdchat mag die pagina in Chrome lezen. Dat is één blik per dag, en meteen het antwoord op welk abonnement Thijs heeft.
- Plus: geschat aantal lokale berichten per vijf uur, per model. GPT-6 Luna 350 tot 3.000, GPT-6.1 Terra 35 tot 285, GPT-6.2 Sol 17 tot 180, GPT-6.3 Astra 18 tot 150. Daarnaast een weeklimiet. Cloudtaken kosten meer dan lokale berichten (DERDEN, [prijzen](https://learn.chatgpt.com/docs/pricing)). Pro heeft geen vijfuurlimiet, alleen een weeklimiet (DERDEN, [OpenAI Help](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)).
- Hogere reasoning kost meer tokens. Begin standaard en ga alleen omhoog als het nodig is (DERDEN, [modellen](https://learn.chatgpt.com/docs/models)).

**Stappen.**
- Routine (samenvatten, een bestand nalopen, tikfouten, een lijst uit een pagina halen): `-m gpt-6-luna` of Terra, `-c model_reasoning_effort="low"`. Luna geeft ongeveer 10 tot 20 keer meer berichten dan Sol (DERDEN, tabel hierboven).
- Keuren en onderzoek: Sol met `medium`.
- Alleen voor moeilijke code (Blender-geometrie, bugs die Claude niet vindt): Astra of `high`.
- Zet de standaard in `~/.codex/config.toml` op de laptop (`model = "..."`, `model_reasoning_effort = "medium"`). Dat is Codex-config, niet Claude-config. Wel eerst een ja van de hoofdchat.
- Loopt Codex tegen de limiet (zoals vandaag tot 00:12), dan meldt `codex exec --json` een `error` of `turn.failed`. De hoofdchat ziet het dan meteen en plant het werk na de reset, in plaats van in de tab te blijven wachten.
- Op Plus en Pro kan Codex na de limiet doorgaan op credits die je al hebt (DERDEN, [prijzen](https://learn.chatgpt.com/docs/pricing)). Dat is geld: alleen na een ja van Thijs (harde regel 1). Controleer of auto-credits uit staan.

### 5. Vaste taakverdeling: Codex bouwt los of keurt, Claude houdt de lijn en plaatst

| Werk | Wie | Waarom |
|---|---|---|
| Lijn, keuzes, plaatsen naar buiten, mail, winkels | Claude (hoofdchat) | Harde regels 4 en 7; houdt het overzicht |
| Click Joints-code, releases | Claude bouwt, Codex keurt (`codex review --commit <sha>`) | Keurder van een ander bedrijf, ziet andere fouten |
| Afgebakende klussen met een duidelijk eind (renders, Shorts, scripts, teardown van concurrenten) | Codex via `codex exec` in een eigen kloon | Rechte lijn, past bij niet-interactief werk |
| Onderzoek met bronnen, tweede mening | Codex `read-only`, antwoord via `-o` | Goedkoop, schrijft niets |
| Keuren van hoofdbeeld, prijs, tekst onder Thijs' naam | Daan of Lotte (zoals nu) | Regel blijft |

Ervaringen van anderen: Claude Code voor werk dat een gesprek is (ontwerp, heen en weer), `codex exec` voor werk dat een rechte lijn is (DERDEN, [rapls op dev.to](https://dev.to/rapls/i-run-claude-code-and-codex-side-by-side-heres-the-division-of-labor-that-actually-works-4hkg)). Vaste regel overal: nooit tegelijk in dezelfde bestanden werken. Op benchmarks liggen ze ongeveer gelijk. Op Terminal-Bench 2.1 haalt Codex CLI met GPT-6 Astra 87,4% en Claude Code met Fable 5 83,8% (DERDEN, [Snorkel](https://snorkel.ai/leaderboard/terminal-bench-2-1/), met curl gelezen op 15 dec: Codex-rij van 3 sep 2026 ±1,8, Claude-rij van 9 jun 2026 ±2,3; nieuwere Claude-modellen staan er nog niet op). Geen van beide is dus "de betere bouwer". Het voordeel zit in de tweede blik.

## Onderbouwing

### 1. Staat de Codex CLI hier en werkt `codex exec`?
- GEZIEN: `/c/Users/thijs/AppData/Local/Programs/OpenAI/Codex/bin/codex` (`codex.exe` 293 MB, standalone, niet via npm). Versie `codex-cli 0.155.1`. `codex doctor` meldt dat 0.178.0 beschikbaar is.
- GEZIEN: `codex doctor`: "✗ auth no Codex credentials were found". Er is geen `~/.codex/auth.json` en geen `config.toml`, de sessiedatabases ontbreken, er zijn 0 MCP-servers en de app-server draait niet. De ChatGPT-server is bereikbaar ("ChatGPT inference URL reachable").
- GEZIEN: geen Codex- of ChatGPT-proces op deze laptop, en geen ChatGPT-app geïnstalleerd (Get-Process en Get-AppxPackage leeg). De commits van Codex komen binnen via `git pull`. Codex draait dus in een andere kloon: GOK op een andere computer van Thijs (die "Blender-opnames" maakt) of in een omgeving achter chatgpt.com/local. Daardoor kan de hoofdchat Codex nu alleen via de tab bereiken.
- GEZIEN, proef: in de scratchpad `codex exec --ephemeral --skip-git-repo-check -s read-only -C . -o antwoord.txt "Lees proef.txt ..."`. Hij startte, probeerde 5 keer via WebSocket en 5 keer via HTTPS en stopte met `401 Unauthorized: Missing bearer`. Er kwam geen antwoordbestand. Niets in de repo gewijzigd.
- Vlaggen die hier bestaan (GEZIEN in `codex exec --help`): `-s read-only|workspace-write|danger-full-access`, `--approve-for-me` (automatische keuring van verzoeken, met workspace-write), `-m`, `-C`, `--worktree`, `--add-dir`, `--ephemeral`, `--json`, `-o/--output-last-message`, `--output-schema` (antwoord in vaste JSON-vorm), `resume`, `review`. `--full-auto` bestaat niet meer (DERDEN, [docs](https://learn.chatgpt.com/docs/non-interactive-mode)). De docs noemen ook `--trust` voor projectconfig. Die zit niet in 0.155.1, nog een reden voor `codex update`.
- Standaard draait `codex exec` in een read-only zandbak (DERDEN, [docs](https://learn.chatgpt.com/docs/non-interactive-mode)).
- Werkt het met een ChatGPT-abonnement zonder API-sleutel? Ja: "`codex exec` reuses saved CLI authentication by default" (DERDEN, [docs](https://learn.chatgpt.com/docs/non-interactive-mode)). OpenAI raadt voor CI wel een API-sleutel aan. Voor één laptop met Thijs' eigen aanmelding is de ChatGPT-login prima.
- Ook handig, maar ongetest: `codex review --uncommitted` of `--commit <sha>` (keuring zonder plugin), `codex queue --thread <id> --message <tekst>` (bericht in een lopende sessie zetten), `codex cloud exec|list|diff|apply` (cloudtaken vanaf de terminal).

### 2. Codex als MCP-server
Kan niet meer, zie punt 2: verwijderd (DERDEN, [docs](https://learn.chatgpt.com/docs/mcp-server); GEZIEN: "unrecognized subcommand 'mcp-server'"). Met `codex mcp-server` als prompt startte de interactieve TUI en die stopte met "stdin is not a terminal" (GEZIEN). Wat er wel is: de plugin uit punt 2, die de app-server gebruikt, of `codex exec` uit punt 1. Wil Thijs het toch zonder plugin, dan kan er een Claude-skill komen die `codex exec` aanroept. Dat is een bestand in `.claude/skills/`, geen config, maar het blijft een besluit van de hoofdchat.

### 3. Codex Cloud en GitHub
- Wat het is: taken draaien op computers van OpenAI, ook als de laptop uit staat. Elke taak krijgt een eigen werkruimte. Je bekijkt de wijzigingen en maakt een commit of PR (DERDEN, [Codex Cloud](https://learn.chatgpt.com/docs/cloud)). Code review op GitHub met `@codex review` of automatisch (DERDEN, [code review](https://learn.chatgpt.com/docs/code-review)).
- Kosten: geen aparte VM-kosten bij de start. Het telt mee voor de gewone Codex-limiet, en een cloudtaak kost meer dan een lokaal bericht (DERDEN, [OpenAI Help](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan), [prijzen](https://learn.chatgpt.com/docs/pricing)).
- **Niet bij Free of Go**: "Codex Cloud is available to eligible Plus, all Pro tiers, Business ... It is not included with Free or Go" (DERDEN, [OpenAI Help](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)).
- Past het bij onze regels? Deels. Cloudtaken werken op een tak en een PR, en Thijs of de hoofdchat voegt samen. Dat past bij "nooit force push" en houdt main schoon. Maar het past slecht bij "één commit per run op main" en bij de hoofdchat zonder `gh` op deze laptop (geheugen "Hoofdchat op de HP"). De GitHub-koppeling vraagt ook dat Thijs de ChatGPT-connector toegang geeft tot de repo. Dat is een accountkoppeling, die alleen hij kan doen. Advies: nu niet. Pas als het abonnement Plus of hoger blijkt en punt 1 goed loopt.
- De GitHub Action (`openai/codex-action`) vraagt een API-sleutel, en dat is betalen per gebruik (DERDEN, [docs](https://learn.chatgpt.com/docs/github-action)). Niet zonder ja van Thijs.

### 4. AGENTS.md
Zie punt 3. Extra: met `project_doc_fallback_filenames = ["CLAUDE.md"]` in de Codex-config leest Codex `CLAUDE.md` als er geen AGENTS.md is (DERDEN, [docs](https://learn.chatgpt.com/docs/agent-configuration/agents-md)). Dat werkt alleen op de computer waar die config staat. Een AGENTS.md in de repo werkt overal: tab, CLI, cloud. Op deze laptop staat al een algemene `~/.codex/AGENTS.md` die alleen naar RTK.md verwijst (GEZIEN).

### 5. Limieten en welk abonnement
- Aanwijzingen in de repo: `organisatie/hoofdchat/HANDOFF.md` (14 dec 15:20) zegt "Thijs heeft geen ChatGPT Plus" (GEZIEN). Codex had vandaag een limiet die om 00:12 afliep. Dat wijst op een venster van een paar uur, en dus niet op Pro, want Pro heeft alleen een weeklimiet (GOK op basis van DERDEN). Codex maakte wel Blender-opnames en lange onderzoeken.
- Conclusie: GOK Free of Go, of sinds kort Plus. Kijk op [chatgpt.com/codex/settings/usage](https://chatgpt.com/codex/settings/usage). Daar staat de limiet, de reset en het plan, zonder het Thijs te vragen.
- Wat dat uitmaakt: Free en Go hebben volgens de prijspagina "GPT-6 Luna at Standard speed in the desktop app, subject to rollout" (DERDEN, [prijzen](https://learn.chatgpt.com/docs/pricing)). De help noemt de CLI wel als inlogroute voor alle plannen, ook Free en Go (DERDEN, [OpenAI Help](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)), en de plugin zegt "incl. Free". Of de CLI op Free of Go echt werkt, en met welk model, blijkt pas na het inloggen (GOK).
- Op elk plan delen de tab, de CLI en de plugin één limiet. Rechtstreeks aanroepen geeft dus niet meer Codex, wel minder verspilling. Bij de tab gaan nu ook tokens van Claude op aan het lezen in plakjes. Hoeveel heb ik niet gemeten (GOK).

### 6. Taakverdeling, bronnen
- OpenAI-plugin met review, adversarial review, rescue en transfer: [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc).
- Bouwen en keuren met twee bedrijven, met een mens die beslist: [knightli](https://knightli.com/en/2026/07/10/claude-code-codex-code-review-workflow/), [datanovia](https://www.datanovia.com/blog/codex-inside-claude-code), [dev.to, Claude ontwerpt en Codex bouwt](https://dev.to/bokuwalily/splitting-work-between-claude-code-and-codex-on-one-mac-claude-designs-codex-implements-1di2), [dev.to, driver en worker](https://dev.to/sebastian_chedal/claude-code-and-codex-together-driverworker-orchestration-in-production-20ml). Dit zijn ervaringen, geen gecontroleerde metingen.
- Parallel werken zonder botsingen: Codex-worktrees (DERDEN, [docs](https://learn.chatgpt.com/docs/environments/git-worktrees)). Hier staat de feature `worktrees` nog op "experimental false" (GEZIEN, `codex features list`). Een eigen kloon is daarom de veiligste route.
- Benchmarks: zie de tabel bij punt 5. De standen verschillen per bord en per datum (DERDEN, [Snorkel TB 2.1](https://snorkel.ai/leaderboard/terminal-bench-2-1/), [tbench.ai](https://www.tbench.ai/leaderboard/terminal-bench/2.1)).

## Wat ik niet deed
Niets ingelogd, geïnstalleerd of in een config gezet. Niets in de Codex-tab getypt, geen Chrome. De proef met `codex exec` draaide in de scratchpad. Eén schrijfproef van de zandbak naar de repo werd door de automodus geweigerd en is niet uitgevoerd. Er is dus geen bestand in de repo gekomen.
