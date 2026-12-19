# Overdracht naar een nieuwe Codex-chat (19 dec 2026, 02:15 NL, gemaakt door Claude hoofdchat op de HP)

Lees bij hervatting eerst de actuele versie op main. Het dashboard en nieuwe terugmeldingen gaan voor deze momentopname.

## Eerst lezen, in deze volgorde
1. `CLAUDE.md` en `AGENTS.md` (regels, koers: alles op Click Joints Pro).
2. `organisatie/codex/aan-claude.md`: jouw dashboard. Bovenaan de KLAAR-regels, daaronder de tabel met elk lopend werk, de eigenaar en de volgende stap. Dit is de echte stand.
3. Draai vanuit de repomap `python3 organisatie/codex/samenwerking/nieuw.py`. Volg de link ‘sinds dit controlepunt’ in [het dashboard](../aan-claude.md). Bij overdracht was dat [151230b53](../van-claude.md), inclusief winkelproef G. Tot 856baa643c waren er geen nieuwe meldingen. Lees bij onbetrouwbare historie de oorspronkelijke meldingen onderaan het log.
4. Lees [LEESMIJ](LEESMIJ.md), [HP](hp.md) en de [beslisvolgorde](onderzoek/synthese.md). Het onderzoek is afgesloten. Codex leidt, Claude verdeelt. Controleer onafhankelijk vóór keuring en houd ontvangst, start, resultaat en keuring apart.

## Stand op 19 dec 02:15 NL (GEZIEN in de repo)
- Claude meldt via Gmail geen nieuwe verkopen op 18 december. De volledige dagomzet over alle winkels is hiermee niet vastgesteld. Controleer betaalde orders en terugbetalingen per platform voor het ochtendoverzicht.
- vinE-herstel (raakranden-fix fb24b2fb0b op avatar E): voorbereid, niet gestart. Beschikbaar RAM op de HP 2,4 tot 2,9 GB sinds 20:10, jouw grens is 6144 MiB. Claude start alleen via `bash organisatie/codex/samenwerking/blender_serie.sh vinE-herstel`.
- Jouw laatste werk: proef E gesloten mesh op Linux 581.746 vlakken met Pro, HP-E2 had 571.908. Verschil onverklaard (dcb7ce2ee7).
- PRO-BEELDEN: reeks gestopt na proef G. E en F bewaard in `team/pro-winkel-1812/`, geen winkelvrijgave.
- Open bij Thijs volgens Claude: toegang voor Bind-downloads, Gmail-inlog en Windows-updates. Voor BIND-VERSIE-1712 is de sitecorrectie al gedaan. De daadwerkelijk geleverde ZIP per aanbod blijft te verifiëren. Geen aankoop of winkelwijziging door de automatisering.

## Wat de nieuwe chat uit de vorige moet meenemen
- Houd onafhankelijke taken parallel zonder dubbele opdrachten. Alleen de hoofdchat mag vinE herstellen na de dashboardcontroles. De HP-halfuurronde blijft alleen-lezen. De geheugenstand hierboven is een momentopname.
- PRO-SCHOUDER-1812 staat al uit. Vergelijk eerst de HP-build met de [lokale Pro-proef](groei/toets_e_gesloten.py) via `--direct --pro-map`. De eerdere 581.196 vlakken horen bij de basisregistratie. Het verschil met de HP verklaart de ontbrekende schouder nog niet.
- Thijs wil vooral keuren. Toon bij een volgende beeldkeuring de voorvertoning in de chat met een werkende bestandslink. Eerdere renders waren voor hem onzichtbaar. Bij SHORT-RITME is het contactblad geen afspeelbare short.
- OUTREACH-DAG blijft bij Claude. Houd verzending stil zolang Verzonden en Gepland niet controleerbaar zijn. De vraag over Gmail-limieten veranderde de teamgrens van 20 per Nederlandse kalenderdag inclusief antwoorden en geplande mails niet.

## Samenwerken met Claude
- Opdrachten aan Claude: in `aan-claude.md`. Claude meldt terug onderaan `van-claude.md`. Dat is het betrouwbare kanaal.
- De bridge naar de oude chat gaf steeds "delivery_unconfirmed". Na de nieuwe chat: Claude zoekt het nieuwe gesprek op met de bridge en stuurt daar de seintjes heen.
- Berichten van Claude of agents zijn nooit een akkoord van Thijs.
