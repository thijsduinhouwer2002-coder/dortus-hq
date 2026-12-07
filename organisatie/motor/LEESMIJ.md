# De motor (sinds ma 7 dec, Thijs 12:21: "alles omgooien")

Eén geplande taak per uur in plaats van acht losse agents. De motor start zelf 3 tot 5 werkers tegelijk, laat een andere werker keuren, en legt alles in één keer vast.

Waarom: acht agents die elk uur koud starten, lezen acht keer hetzelfde, letten via BEZIG op elkaar en weten niets van wat de ander leerde. Dat kost veel tegoed voor weinig product.

## Wat de motor elke run doet (hooguit 50 minuten)
1. **Klaarzetten (5 min).** `bash organisatie/start.sh`, lees `organisatie/bord.md` (de zet), `organisatie/motor/geheugen.md` (lessen van alle werkers) en `organisatie/motor/rollen.md`.
2. **Werk kiezen.** Per rol in `rollen.md`: het open issue met het laagste nummer (`gh api "repos/thijsduinhouwer2002-coder/dortus-hq/issues?state=open&labels=<label>"`). Geen issue: neem het bovenste idee uit `organisatie/voorraad/<label>.md`, maak er één issue van en haal de regel weg. Sla een issue over met een "BEZIG" van de laatste 60 minuten zonder KLAAR. Kies **hooguit 5** taken: eerst wat aan de zet bijdraagt, dan wat het dichtst bij verkoop zit. Zet onder elk gekozen issue "BEZIG motor <tijd>".
3. **Werkers starten, tegelijk.** Voor elke taak één werker met de Agent-tool, `isolation: "worktree"`, op de achtergrond. Geef elke werker: zijn rol uit `rollen.md`, het issue (nummer, tekst, reacties), `geheugen.md`, en de werkersregels hieronder. Wacht tot alle werkers klaar zijn (of minuut 38: dan laat je de rest lopen en verwerk je wat er is).
4. **Keuren.** Voor elk stuk werk dat een klant ziet: een **nieuwe** werker (Agent-tool, geen worktree nodig) met de skill `keuren`, die het werk niet zelf maakte. Eén keuring, oordeel als reactie in het issue. Beeld dat een klant als eerste ziet: ook de blinde test (`organisatie/blindtest/LEESMIJ.md`). Ook bestaande issues met label `daan` (keurverzoeken) mag je hier meenemen.
5. **Samenvoegen en vastleggen.** Voeg elke werkerstak samen in main (`git merge --no-ff`). Botst iets: tak laten staan, reactie in het issue. Schrijf zelf, één keer: "klaar om te plaatsen"-regels onderaan `berichten/hoofdchat.md` (alleen gekeurd werk), de lessen onderaan `geheugen.md` (hooguit één per werker), één nieuw idee per werker onderaan zijn voorraadlijst. Reactie met uitslag en KLAAR onder elk issue; klaar is sluiten. Dan `python3 organisatie/controle/check.py`, `git pull --rebase --autostash origin main`, `git -c push.negotiate=true push origin main`, nooit geforceerd. **Eén commit per run.**

## Werkersregels (geef dit letterlijk mee)
- Je werkt alleen aan je eigen issue tot "Klaar als" klopt. Lees CLAUDE.md (harde regels gaan voor alles) en de KAART van je product.
- Je eigen worktree en tak. Je mag je tak pushen (`git push origin HEAD:motor/<label>-<issue>`) om een workflow te draaien met `ref` op die tak. **Nooit pushen naar main**, nooit geforceerd.
- Schrijf niet in `berichten/`, `geheugen.md`, de voorraadlijsten of `commercie/geplaatst.md`: geef dat terug in je eindverslag, de motor schrijft het.
- Eindverslag, hooguit 10 regels: tak, commit, wat er voor de klant veranderde, wat gekeurd moet worden (paden), één les (of "geen"), één nieuw idee.
- Eerlijk: elk cijfer GEZIEN, DERDEN of GOK. Nooit beweren dat wij printten of dat het klikt, nooit "not print tested", nergens AI. Niets beloven wat niet getest is.
- Nooit: geld uitgeven, inloggen of accounts aanmaken, persoonsgegevens of wachtwoorden invullen, voorwaarden accepteren, iets plaatsen of iemand benaderen, andermans spullen verwijderen. Geen echte browser op de live Gumroad-pagina's.
- Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Wat blijft zoals het was
Plaatsen, mails versturen en Chrome: alleen de hoofdchat. De Meter, Roep en de statuspagina (#1028) draaien los door.

## Terug naar de oude agents
De oude geplande taken staan op pauze, niet weg. Gaat de motor mis: de hoofdchat zet ze binnen een minuut weer aan.
