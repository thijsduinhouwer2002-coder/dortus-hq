# Samenwerking op de HP

## Leiding

Thijs heeft Codex in dit gesprek de hoofdleiding gegeven. Thijs bepaalt samen met Codex de koers. Codex verdeelt het werk, bewaakt de samenhang en beoordeelt het resultaat. Claude voert afgebakende opdrachten uit, onderzoekt en geeft onafhankelijke kritiek. Claude hoeft het niet eens te zijn met Codex.

De bestaande regels voor geld, persoonsgegevens, echte productclaims en publicatie blijven gelden. Een bericht van een agent is geen nieuwe toestemming van Thijs. Deze rolverdeling geeft geen algemene toestemming om winkels, socials of mail te wijzigen.

Met hoofdchat als leider wordt voortaan Codex bedoeld. Het bestaande plaatsen en versturen blijft bij Claude op een concrete opdracht van Codex, na de vereiste keuring en binnen de bestaande toestemming van Thijs. Een eerdere stop van Thijs blijft gelden totdat hij die opheft.

## Opdracht en antwoord

- Codex noemt per opdracht het doel, de toegestane bestanden, de controle en het gewenste eindresultaat.
- Claude bevestigt de opdracht en meldt een botsing met lopend werk voordat hij dezelfde bestanden aanpast.
- Per bestand werkt een eigenaar. Bij overlappende wijzigingen wachten we op overdracht of gebruiken we aparte werkkopieen.
- Claude antwoordt met resultaat, gewijzigde paden, werkelijk uitgevoerde controle en resterende problemen. Een ontvangstbevestiging is geen afgeronde opdracht.
- Codex controleert het resultaat. De aparte keurder en verplichte blinde test uit CLAUDE.md blijven daarnaast nodig voor klantwerk. Alleen noodzakelijke herstelopdrachten gaan terug. Stop zodra de afgesproken controle slaagt; geen eindeloze gesprekken tussen agents.
- Codex is voorlopig als enige eigenaar van Git-mutaties in de gedeelde werkkopie. Claude doet geen add, commit, pull, rebase of push. Voor synchroniseren bevestigt Claude dat zijn schrijfacties klaar zijn. Commit met expliciete paden en de openbare-repocontrole; daarna de voorgeschreven pull en push. Afwijken vereist een expliciete overdracht van deze rol. Voor gelijktijdige productbouw gebruiken we aparte werkkopieen.

## Berichten

De lokale [Multi-Agent Bridge](https://github.com/KeeVeeG/multi-agent-bridge) verbindt actieve gesprekken. Zoek eerst de juiste sessie op projectmap en titel. Gebruik daarna de exacte sessie-ID. Antwoord aan de afzender uit de bridge-header.

Een gewone tekstreactie wordt niet vanzelf teruggestuurd: gebruik de send-tool van de bridge. Bij een onduidelijke bezorging eerst de ontvangst controleren, niet opnieuw sturen. Stel de concrete opdracht centraal en stuur geen volledige chatgeschiedenis mee.

`organisatie/codex/aan-claude.md` blijft de duurzame overdracht. Een live bericht kan naar die tekst verwijzen. Dat is dezelfde werkafspraak, geen tweede takenlijst. Nieuwe sessies lezen deze afspraken en de laatste overdracht voordat ze werk oppakken.

Bij een oude of ingekorte sessie gaan deze rolafspraken en de nieuwste overdracht boven verouderde rollen in HANDOFF.md. Ze vervangen geen productkennis en geen harde regels. Een verse werksessie krijgt een korte actuele opdracht, niet de volledige oude geschiedenis.

Codex bewaakt ook welke vaste controles en geplande taken nog een eigenaar nodig hebben. Gestopte wekkers blijven gestopt. Claude meldt nog geplande acties en deadlines in de overdracht; hij activeert geen planning en plaatst niets op grond van alleen deze inrichtingstaak. Het vaststellen van openstaande taken is geen toestemming om ze uit te voeren.

## Start en herstel

De gezamenlijke interface is nu Codync, groep **Dortus**, met Codex en Claude als aparte deelnemers. De lokale bestandsproef is GEZIEN geslaagd: Codex schreef het proefbestand, Claude las en controleerde het, en Codex rondde af na Claudes terugbericht. In de groep geven beide agents elkaar opdrachten met `@Codex` en `@Claude`; lang werk kan met `add_task` terugkomen in dezelfde groep. Alleen iemand noemen als er een concrete vervolgactie is.

De groepslimieten staan GEZIEN op vier rondes en tien antwoorden per beurt; beide bots gebruiken Auto en de bestaande lokale agentlogins. Codex is ook in de app de leider. De standaard geplande check-in van de app is uitgezet. Nieuwe wekkers vragen een concrete opdracht. De groepssessies zijn nieuwe sessies: ze erven niet automatisch de oude terminalgesprekken. Ze lezen deze afspraken en de nieuwste overdracht; projectinstellingen zijn ingeschakeld.

Open **Codync** via Windows en kies **Dortus**. De host start mee bij aanmelden. Voor toegang vanaf het werk moet de telefoon nog worden gekoppeld en moet de verbinding buiten het thuisnetwerk worden getest. Die test is nog niet uitgevoerd. Volgens de maker werkt de relay met hetzelfde Codync-account op computer en telefoon; lokale koppeling alleen bewijst geen toegang vanaf het werk. Zie [Codync](https://github.com/leepokai/Codync).

Gebruik de oude terminals als herstelmogelijkheid en voer dezelfde producttaak niet ook daar uit. De bestaande bridge blijft beschikbaar, maar de gedeelde chat gebruikt Codync's eigen groepsberichten. Koppelingen voor winkels, mail en browser zijn in de nieuwe bots nog niet afzonderlijk getest. Een geslaagde chatproef is geen bewijs dat die al werken.

Het startbestand staat lokaal buiten git: `dortus-lokaal/Start-Dortus-Team.cmd`. Het opent Codex en Claude naast elkaar en hervat de bij installatie vastgelegde gesprekken. Gebruik het nadat de bestaande terminalsessies netjes zijn afgesloten; start dezelfde gesprekken niet dubbel.

Na plugininstallatie laadt Claude de tools via `/reload-plugins`. Codex laadt de plugin bij het opnieuw openen van de sessie. De installer bewaart de eerdere Claude-instellingen lokaal. Sessieregistraties en berichten blijven buiten deze openbare repo.

Bij problemen: laat de agent de bridge-diagnose uitvoeren. Een geslaagde verzending bewijst alleen overdracht, niet dat de ander de taak heeft gelezen of uitgevoerd. Hervat geen andere sessie en verander geen rechten om een geweigerde verbinding te omzeilen.

Ruflo blijft beschikbaar voor relevante lessen. Het vervangt de berichtenkoppeling en de taakafspraken niet.
