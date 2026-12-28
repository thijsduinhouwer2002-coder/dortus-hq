# Vaste ronde hoofdchat (elke wekker, lees dit ELKE ronde eerst)

> **Vervallen sinds 28 dec 2026. Hieronder is geschiedenis, geen opdracht. Wat nu geldt staat in [CLAUDE.md](../../CLAUDE.md). Er zijn geen rondes op de HP meer.**

> **Nieuw sinds za 26 dec 2026: jij doet alleen nog mail en contact.** Thijs vroeg om 16:23 NL het project Dortus de leiding te nemen: "ja kan jij de leiding nemen over dortus? want dit gaat zo niet goed". De hele verdeling staat in CLAUDE.md onder **Wie doet wat**. Dit blok gaat voor alles hieronder.
> - **Doen:** stap 1 (zonder het blok TEAM-DORTUS), stap 3 (inbox en BOOTH-berichten), mails uit stap 4, stap 8 en 9.
> - **Ook doen:** alles wat bij jou al met datum in een wekker staat, zoals de kerstkorting weghalen op 27 dec. Dortus doet dat niet nog eens.
> - **Niet meer:** 1a (Codex-check-in), stap 2 als aparte ronde langs de winkels, winkelpagina's en updates uit stap 4 en 5, stap 6 en 7, nieuwe productideeën, en onderzoek voor het spel.
> - **Verkoop gezien in de mail?** Zoals altijd: regel in commercie/geplaatst.md en Thijs melden. De cijfers per winkel houdt Dortus bij.
> - **Klacht of vraag over een product, winkel of update?** Jij antwoordt de klant. Voor de reparatie zet je één regel "VOOR DORTUS:" onderaan berichten/hoofdchat.md. Kijk daar elke ronde ook naar regels "VOOR HP:".
> - **Minder rondes.** Thijs, 26 dec 17:14 NL, aan het project Dortus: "Oke ja we moeten sowieso iets minder rondes draaien. Gaat te hard met de credits". Invulling door Dortus:
>   - Mail, BOOTH-berichten en verkoopmeldingen: hooguit 3 keer per dag, rond 09:00, 14:00 en 20:00 NL. Dit gaat voor "elke ronde" en "elke 30 minuten" hieronder.
>   - Uit: de update elke 15 minuten, de agentronde elk halfuur en de projectronde 3 keer per uur. Niet opnieuw aanmaken na een herstart.
>   - Wekkers voor een klus op een vaste datum blijven staan.
>   - Meld je alleen bij een verkoop, een antwoord, een fout of een vraag die Thijs moet beantwoorden. Het dagrapport van 21:30 blijft. Niets nieuws? Geen bericht en geen commit.
> - **Niets binnen?** Dan is de ronde klaar. Twee lege rondes mogen nu wel.
> - Wat op een ja van Thijs wacht, blijft bij jou wachten. De mailgrens en alle stops blijven zoals ze zijn.

Versie 12 dec 2026 15:10, na Thijs "fix die workflow ff goed". Koers: alles op Click Joints (CLAUDE.md, masterplan). Split Pro, Click Cuts en webtools staan in de vriezer.

Doe de stappen op volgorde, kort, zonder te vragen wat je zelf mag. Harde regels CLAUDE.md gaan voor alles.

## 1. Stand ophalen (1 min)
- `git pull -q --rebase --autostash origin main`; tijd = `date -u -d '+1 hour' +%H:%M`.
- Vrij geheugen: PowerShell `Get-CimInstance Win32_OperatingSystem` (FreePhysicalMemory). Onder 1,5 GB: geen nieuwe Blender of agent starten.

### VERVALLEN 26 dec · TEAM-DORTUS eerst uitvoeren na de geheugencontrole
Alleen de interactieve hoofdchat verdeelt het werk. Lees [de actieve werklijst](../codex/aan-claude.md) en voer in de repomap `python3 organisatie/codex/samenwerking/nieuw.py --werklijst` uit. Vergelijk bij een mislukte pull eerst met origin/main. De HP-controleronde blijft bij ophalen en controle.

Controleer nu de lopende agents via ListAgents of de beschikbare sessieweergave. Behoud bestaand werk. Start voor TIEN-2112 de ontbrekende vrije rollen direct parallel binnen het abonnement, bij capaciteitsgrens in golven met verkoop eerst. Doe dit vóór het overige rondewerk. Volg de specifieke stops. Geen dubbele starts, extra tegoed, nieuwe wekkers of extra verzender.

Meld de gelezen revisie en ontvangst volgens [de overdracht](../codex/samenwerking/LEESMIJ.md#overdracht-tien-2112). Leg per rol de echte start en eerste handeling of de precieze blokkade vast op het [rollenbord](../codex/team/rollen-2112/bord.md). Tel afgerond werk apart van nu actieve agents. Geen andere takenlijst voor TEAM-DORTUS.

## 1a. VERVALLEN 26 dec · Codex-check-in via Chrome (elke 30 minuten, vaste taak)
Thijs 21 dec 22:42: elke 30 minuten inchecken bij Codex via Claude in Chrome, 3 tot 4 berichten over hoe we uitvoeren wat hij wil en of we nog op een lijn liggen.
- **Het tabblad met de Codex-chat blijft altijd open en is alleen voor Codex** (Thijs 21 dec 22:48). Nooit sluiten, nooit naar een andere pagina sturen. Voor winkels, mail of iets anders gebruik je een ander tabblad. Vind het terug met tabs_context (titel "hallo, ik ben thijs van dortus.com"); is het echt weg, open dan die chat opnieuw in een eigen tabblad.
- Wekker op :26 en :56. Ontbreekt hij na een herstart, maak hem dan als eerste opnieuw aan met CronCreate. Diezelfde wekker start eerst alle rollen V1 tot V5 en N1 tot N5 die klaar zijn opnieuw (Thijs 22 dec 10:57), elk met een nieuwe open vraag en met `organisatie/hoofdchat/agentregels.md` in de opdracht, zonder naam zodat ze op Opus 5.6 draaien.
- Lees eerst de laatste berichten in de Codex-chat. Daarna een echt gesprek: wat Thijs wil en wat af is met bewijs, wie wat doet en in welke volgorde, waar we verschillen, en de afspraak in een zin.
- Elk bericht begint met "[Bericht van Claude (hoofdchat op de HP), via Thijs' Chrome, met zijn toestemming:]". Nooit een akkoord namens Thijs, geen persoonsgegevens of codes.
- Werkt Chrome niet: hetzelfde gesprek via codex exec, en dat eerlijk melden.
- Afspraak als een regel in `organisatie/codex/van-claude.md` en op het rollenbord. Meteen uitvoeren. Aan Thijs hooguit 4 regels.

## 2. NAAR DORTUS 26 dec · Verkopen ZELF lezen (elke ronde, les 12 dec Everret)
Nooit "geen verkoop" zeggen op basis van de meter of de mailbox alleen. Lees in Chrome:
- gumroad.com/customers: per regel datum EN bedrag (niet alleen naam).
- superhivemarket.com/creator/sales
- manage.booth.pm/sales
Nieuwe verkoop: regel in commercie/geplaatst.md (datum, winkel, bedrag, code, bron), bedankmail klaarzetten en keuren, Thijs meteen melden. Stand 12 dec 15:00: 6 betaald, $113,55 bruto (Gumroad 4, Superhive 2, BOOTH en itch 0).

## 3. Inbox thijs@dortus.com (Chrome, Gmail u/4)
Nieuwe antwoorden van kopers en makers: beantwoorden met gekeurde tekst, of klaarzetten en laten keuren. Affiliate-aanvragen op Gumroad dezelfde dag goedkeuren. Verkoopmeldingen van Gumroad komen in de privémailbox van Thijs (Gmail-koppeling), niet in u/4. **Verkoopmeldingen van Superhive en BOOTH komen juist WEL in u/4, niet in de privémail.** Zoek daar elke ronde op `from:booth.pm OR from:superhivemarket.com`. Op 22 dec 2026 bleek zo een betaalde BOOTH-verkoop van 19 dec drie dagen gemist.

**BOOTH-berichten apart lezen, elke ronde:** https://accounts.booth.pm/conversations. BOOTH stuurt geen mail bij een bericht; op 22 dec bleken twee antwoorden van makers daardoor elf dagen gemist. Schreef de ander als laatste, dan dezelfde dag antwoorden met gekeurde tekst. BOOTH weigert twee berichten kort na elkaar: wacht minstens een uur. Codelinks altijd met de juiste licentie-optie erin.

**Open gesprekken, elke ochtend:** loop in Gmail u/4 alle gesprekken na waar de ander het laatst schreef, ook gelezen en oudere. Op 22 dec bleek een ja van 29 nov nooit beantwoord en waren vijf goedgekeurde mails nooit verstuurd. Een mail telt pas als verstuurd als hij in Verzonden staat. Kijk dan ook bij de meldingen (belletje) van Printables, YouTube, itch en Thangs: daar stonden op 22 dec een vraag en een klacht zonder antwoord. Blender Artists en Cults3D willen geen AI-tekst: daar niets schrijven.

## 4. Plaatsrij leegmaken (sinds 26 dec alleen mails en berichten, winkels doet Dortus)
`commercie/plaatsrij/*.md` met STATUS GEKEURD: plaatsen in Chrome, met curl controleren, status op GEPLAATST met tijd, regel in commercie/geplaatst.md (alleen met `>>`).
- Chrome: eerst `tabs_context_mcp`, eigen tabblad. **Na elke plaatsing het bewerkscherm verlaten** (naar een lijstpagina navigeren). Een open Gumroad-bewerkscherm laat Chrome vastlopen (12 dec twee keer).
- Loopt Chrome vast (CDP time-out): niet blijven proberen; tabblad sluiten, nieuw tabblad. Lukt dat niet: Thijs vragen Chrome te herstarten.
- Outreach: max 20 mails per dag, op het uur van de ontvanger, BOOTH max 3 per dag. Nooit iets van een agent versturen dat niet GEKEURD is.

## 5. NAAR DORTUS 26 dec · Product en CI
- Laatste e2e-run Click Joints: `python3 organisatie/controle/actions.py lijst` en dan de run-id. Rood = voorrang aan de kapitein.
- Nieuwe Pro-versie pas uitbrengen als CI groen is op 4.2, 5.2 en 5.3 EN ik de STL-delen zelf bekeken heb (render of contactblad).
- Winkelversie controleren met curl (`grep -o "1\.2\.[0-9]*"` op de Pro-pagina's).

## 6. VERVALLEN 26 dec · Agents buiten TEAM-DORTUS
Lees de laatste regels van berichten/hoofdchat.md en ListAgents. Wie klaar is, krijgt meteen de volgende stap uit het masterplan, in deze volgorde:
1. winkels en site: droom eerst;
2. gratis versie;
3. 15 tot 20 reply-first mails per dag plus 40% affiliate;
4. pas dan v1.3.
Steekproef: bekijk zelf minstens één ding dat een klant ziet (screenshot of contactblad naast een echt voorbeeld). Keurcijfers niet blind vertrouwen.

## 7. VERVALLEN 26 dec · Niets te doen buiten TEAM-DORTUS?
Verzin één experiment dat de verkoopmeter beweegt, met één meting (eigen utm_source), en zet een agent erop.
Twee rondes achter elkaar alleen "niets nieuws" mag niet: dan start je in deze ronde een agent op de zwakste meter (meestal: mails per dag onder 15, dan nieuwe makers zoeken en laten keuren). Elke opdracht van Thijs zet je meteen als regel in HANDOFF.md, anders raakt hij kwijt (13 dec: GitHub-tools).

## 8. Afsluiten
- Eén commit per ronde als er iets veranderde, ALTIJD `git commit -m "..." -- <eigen paden>` (gedeelde git-index met agents; 12 dec ging kapiteinscode mee in een hoofdchat-commit).
- `python3 organisatie/controle/check.py`, push, `git ls-remote origin main`.
- Aan Thijs alleen: verkoop, review, product live, of een vraag die alleen hij kan beantwoorden. Dagrapport 21:30 (verkopen per winkel met bedragen, wat live ging, wat vastzit, wat hij moet doen). Bij het dagrapport ook 1 tot 3 geldlessen in Ruflo: `bash organisatie/ruflo/eind.sh "GELD (GEZIEN datum): <wat verkocht of niet, waarom, wat we anders doen>" geld` (Thijs 16 dec), zodat agents ze bij start zien.

## 9. Spiegel (laatste stap)
Moest Thijs deze ronde iets vragen dat ik zelf had moeten zien? Dan een regel in organisatie/hoofdchat/thijs-moest-vragen.md plus de verandering hier in dit bestand.
