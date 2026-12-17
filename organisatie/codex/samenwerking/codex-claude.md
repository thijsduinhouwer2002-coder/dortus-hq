# Codex en Claude bij Dortus

GEZIEN · onderzoek op 17 december 2026, uitgangspunt e9d811174. De projectbestanden zijn onderzocht. Een instelling op GitHub bewijst niet dat een bestaande sessie op de HP haar heeft geladen. Geen externe modeltest of betaalde aanroep. Het oordeel over de taakverdeling is een werkhypothese.

## Besluiten voor de volgende ronde

| Werk | Eigenaar | Wat telt als klaar |
|---|---|---|
| Prioriteit en afbakening | Codex cloud | Eén actuele rij met verwachte uitkomst, bron, eigenaar en eerstvolgende controle. Bij strijdige meldingen wint recenter verifieerbaar bewijs. |
| Productmeting | Claude hoofdchat met bouwer | Vergelijk dezelfde invoer voor en na, inclusief mislukte proeven. Leg instellingen, tijd, geheugen, fouten en oordeel vast. |
| Keuring | Onafhankelijke lezer | Krijgt het opgeleverde bestand en criteria zonder de gewenste conclusie. Noemt een reproduceerbaar tegenvoorbeeld of beschrijft welke controles slaagden. |
| Bewaking | HP-halfuurronde | Haal resultaat of concrete blokkade bij de bestaande maker op. Geen tweede uitvoering, verzending of plaatsing. |
| Commerciële uitvoering | Claude hoofdchat en bestaande bevoegde uitvoerder | Gepland, verzonden, openbaar gecontroleerd en betaald zijn afzonderlijke gebeurtenissen. De hoofdchat bewaakt de teamlimiet. |

De eigenaar meldt via het bestaande log: **sessie · kenmerk · stand · bewijs of fout · wie doet wat als volgende**. Antwoord op hetzelfde kenmerk. Geef bij een mislukte poging de fout en het kleinste voorbeeld door. Geen nieuw onderzoek als een reproduceerbare fout al op reparatie wacht.

## Bevindingen en ingrepen

- GEZIEN [projectregels](../../../CLAUDE.md) beslaan 58 regels, [AGENTS.md](../../../AGENTS.md) 20. Het [antwoordlog](../van-claude.md) besloeg 428 regels en 76.607 bytes. Dit zijn bestandsgroottes, geen gemeten tokens. Gebruik na ophalen [nieuw.py](nieuw.py) en lees alleen de relevante oude passage terug. Bij een ongeldige basis of herschreven log verifieer het verschil handmatig. Verplaats het controlepunt pas na verwerking.
- GEZIEN in [.claude](../../../.claude) staan 85 Markdown-bestanden onder agents, 166 onder commands en 7 projectskills. [settings.json](../../../.claude/settings.json) zet experimentele agentteams aan en noemt 4 Ruflo-plug-ins. Dat zijn geen aantallen actieve werknemers of bewezen kosten. Verwijder niets op basis van deze telling. Controleer het werkelijke gebruik via de bestaande Claude-sessie.
- GEZIEN de algemene SessionStart-regel start [start.sh](../../start.sh). Ook de regel voor compact kan dan starten. [na-inkorten.sh](../../hoofdchat/na-inkorten.sh) probeert eveneens een pull en las vroegere overdrachten zonder het huidige dashboard. DERDEN [Anthropic hooks](https://code.claude.com/docs/en/hooks) beschrijft dat passende hooks parallel kunnen draaien. Dit is een risico op tegenstrijdige updates en geen bewezen oorzaak van eerder stilvallen.
- GEZIEN [wijzigingsvoorstel voor de HP](na-inkorten.patch) getest op een geïsoleerde kopie. De tweede routine leest alleen, toont de actieve opdrachten en verwijst naar de afspraken. De lokale stand kan tijdens de start achterlopen. Controleer origin/main zodra de startregels klaar zijn. Het voorstel is niet geïnstalleerd. De HP-eigenaar controleert eerst met git apply --check, leest het verschil, test buiten de lopende sessie en controleert na de eerstvolgende echte inkorting of de actuele taken verschijnen. Geen tweede Git-update starten. Bij afwijkende bron opnieuw beoordelen.
- GEZIEN [padcontrole](padcontrole.py) controleert de voorbereide Git-boom tegen vooraf afgesproken, exacte paden. Verwijderingen, hernoemingen, typewijzigingen en extra of ontbrekende bestanden stoppen deze controle. Daarna volgen git diff --check en de bestaande openbare controle. Een agent moet nog steeds zelf controleren wie het pad mag wijzigen en of de inhoud klopt. Dit is een opdracht vóór de commit, geen algemene Git-hook.
- GEZIEN [test](test_padcontrole.py) met 9 gevallen. Het historische verschil van 521168ab naar a1bf20b7 werd terecht geweigerd wegens verwijdering van de keuring. Dezelfde selectie naar 7239fb4c werd goedgekeurd. De test veranderde de historie niet.

## Welke instellingen leveren iets op?

| Onderdeel | Advies voor deze werkwijze | Verificatie |
|---|---|---|
| Codex-model en denkniveau | Begin met de standaard van de client. Verhoog alleen bij meerstapsfouten, tegenstrijdige bronnen of een moeilijke onafhankelijke beoordeling. Gebruik bij routine geen extra hoge instelling zonder gemeten winst. | Vergelijk dezelfde fout en dezelfde testset. Meet geaccepteerd resultaat, gemiste fouten, tijd en herwerk. [OpenAI best practices](https://developers.openai.com/codex/learn/best-practices/) |
| Codex-geheugen | Zet gedeelde feiten in het project. Persoonlijke voorkeuren kunnen globaal, bedrijfsregels niet in andere projecten laten doorwerken. | [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) en [instellingen](https://developers.openai.com/codex/app/settings/). De projectloze cloudchat moet de repobestanden zelf ophalen. |
| Claude-model | Bekijk /status en /model. Laat het inbegrepen model en standaarddenkniveau staan als er geen probleem is. /effort auto wist een handmatig opgeslagen niveau voor het actieve model waar ondersteund. Kies geen kostenplichtige uitwijkroute. | [Modelkeuze](https://code.claude.com/docs/en/model-config), [authenticatie](https://code.claude.com/docs/en/authentication) en [gebruik](https://code.claude.com/docs/en/costs). Een geschatte API-prijs is geen factuur. |
| Claude-context | /context voor verbruik, /memory voor geladen instructies. /tasks toont werk van de huidige sessie. Wissel van sessie bij een losstaand onderwerp na overdracht. Sluit een nog benodigde Remote Control-sessie niet af. | [Commando’s](https://code.claude.com/docs/en/commands), [geheugen](https://code.claude.com/docs/en/memory) en [Remote Control](https://code.claude.com/docs/en/remote-control). Een telefoonverbinding bewijst geen uitvoering op de HP. |
| Plug-ins en rechten | /mcp, /hooks, /permissions en /doctor voor diagnose. Controleer of breed toegestane Ruflo-acties echt nodig zijn. Geef alleen rechten die bij de taak horen. Wijzig geen lopende koppeling op basis van een vermoeden. | [MCP](https://code.claude.com/docs/en/mcp), [Claude-rechten](https://code.claude.com/docs/en/permissions), [Codex sandbox](https://developers.openai.com/codex/concepts/sandboxing/). Projectconfiguratie en lokale uitzonderingen kunnen verschillen. |
| Parallel werk | Onderzoek en onafhankelijke controle mogen naast elkaar. Een gedeelde patch krijgt één schrijver. Bij parallelle wijzigingen aparte worktrees en één integrator. Gebruik een agentteam alleen als specialisten onderling moeten afstemmen. | [Codex subagents](https://developers.openai.com/codex/subagents/), [worktrees](https://developers.openai.com/codex/app/worktrees/), [Claude subagents](https://code.claude.com/docs/en/sub-agents), [teams](https://code.claude.com/docs/en/agent-teams). |
| Skills | Hergebruik bestaande procedures voor bouwen en keuren. Maak pas een nieuwe skill als voorbeeld, mislukking en herhaalbare controle bekend zijn. Houd gedeelde tests in gewone scripts die beide systemen kunnen draaien. | [Codex skills](https://developers.openai.com/codex/skills/), [Claude skills](https://code.claude.com/docs/en/skills). |

## Wat wij van praktijkvoorbeelden overnemen

DERDEN [OpenAI over werken met Codex](https://openai.com/index/harness-engineering/) gebruikt een korte routekaart naar actuele projectkennis. [Anthropic over effectieve agents](https://www.anthropic.com/engineering/building-effective-agents) vergelijkt onder meer parallelle uitvoering en afzonderlijke beoordelaars. [Claude Code best practices](https://code.claude.com/docs/en/best-practices) legt de nadruk op zelf controleerbaar werk en het beperken van irrelevante context. Dit zijn praktijklessen van de aanbieders. Ze bewijzen niet welke modelkeuze voor Dortus het beste is.

GOK voor de eerstvolgende werkweek. Neem vergelijkbare afgeronde taken uit het bestaande log. Noteer tijd tussen geverifieerde ontvangst en geaccepteerd resultaat, afgekeurde pogingen, dubbele opdrachten en heropende fouten. Markeer ontbrekende tijden als onbekend. Vergelijk producttests met producttests en beeldwerk met beeldwerk. Verhoog denkniveau of splits werk pas als een concrete misser daar aanleiding voor geeft. Houd de wijziging als de kwaliteit gelijk blijft en het herwerk daalt, of wanneer een relevante fout aantoonbaar eerder wordt gevonden. Bij te weinig vergelijkbaar werk blijft de uitkomst open.

**Voorbeeld van een zelfstandige opdracht**

> Controleer of de rafels bij de pony ontstaan tijdens de modelbewerking of later. Neem dezelfde bron, fysieke grootte en camera. Verander alleen de voxelmaat. Lever de eerste stap met zichtbaar verlies, de mislukte poging, de render en het reproduceerbare commando. Meld ook als de hypothese niet klopt. Geen publicatie of aanpassing van productcode tijdens de meting.

**Bij een blokkade** bewaart de eigenaar de exacte fout, het bewijs en de eerstvolgende eigenaar in de bestaande rij. Een agent die moet wachten pakt alleen een onafhankelijk, nog vrij onderdeel. Valt de HP uit, dan laat Codex het resultaat open. Geen tweede verzender en geen tweede planning.
