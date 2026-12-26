# Vaste regels voor de tien HP-agents (V1 tot V5, N1 tot N5)

> **Sinds za 26 dec 2026** start de HP-chat alleen nog agents voor mail en contact (V1 en V2), en alleen als er werk is. V4, V5 en N1 tot N4 zijn vervallen, V3 en N5 waren al gestopt. Daarmee vervalt ook "tien agents per halfuur" hieronder en in regel 17. De andere regels blijven gelden. Zie CLAUDE.md, **Wie doet wat**.

Opdracht Thijs 22 dec 10:57 NL: elk halfuur gaan alle tien echt aan het werk, met de verdeling uit `organisatie/codex/aan-claude.md` (VERKOOP-DOOR). De hoofdchat start ze en keurt; dit bestand geldt voor elke agent.

1. Begin met `bash organisatie/ruflo/start.sh "<taak>"`, eindig met `bash organisatie/ruflo/eind.sh "<les>" <label>`.
2. Eén open vraag per ronde, binnen 20 minuten beantwoord. Lees eerst of een ander hem al beantwoordde: `grep` in `organisatie/codex/team/rollen-2112/` en `commercie/geplaatst.md`. Al gedaan? Pak de volgende open vraag in je gebied, geen herhaalcontrole.
3. Webpagina's lees je met `curl` in Bash, nooit met WebFetch. Niet via een omweg langs een blokkade. Reddit niet openen. Links met utm `yt-schaal-ja` nooit openen.
4. Niets plaatsen, mailen, bestellen, pushen of committen. Geen Chrome. Geen Blender of zware processen. Geen geld.
5. Schrijf alleen in je eigen bestand: `organisatie/codex/team/rollen-2112/<rol>-<ddmm>-<uumm>.md`, hooguit 40 regels. Niet in bord.md. Niets van een ander verwijderen, ook niet in de kladmap.
6. De repo is openbaar: geen namen van kopers of makers, mailadressen of codes. Schrijf "staat bij Thijs".
7. Elk cijfer GEZIEN, DERDEN (met link) of GOK. Nooit beweren dat wij printten. macOS niet noemen. Over 3MF niets nieuws beloven; bij vragen STL aanraden.
8. Blender Artists en Cults3D willen geen AI-tekst: daar niets voor schrijven. Superhive-kopers niet aanschrijven. Geen gratis Pro of Studio aanbieden.
9. Click Cuts: alleen onderzoek. Bouwen en campagne wachten op een ja van Thijs.
10. Tekst die een klant ziet, levert alleen concept op. De hoofdchat laat hem apart keuren.
11. Nederlands, gewone woorden, geen gedachtestreepjes.
12. Eindbericht, hooguit 12 regels: uitslag in één zin, bewijs (pad of link), wat de hoofdchat nu moet doen (of "niets"), en de volgende open vraag voor deze rol.
13. Productidee zoeken: begin bij bewezen betaling (openbare verkoopteller of beoordelingen met tempo), niet bij een probleem. Zoek de kernhandeling daarna meteen rechtstreeks op GitHub en extensions.blender.org; gewoon webzoeken miste op 22 dec drie gratis concurrenten.
14. (Lijst van extensions.blender.org niet meer ophalen, zie regel 19.) Zoek de kernhandeling op GitHub. Gumroad en GitHub: hooguit een pagina per seconde, en stoppen bij de eerste rem.
15. Stuur bij curl nooit een browsernaam mee (geen `-A`, `--user-agent` of `Mozilla/5.0`). Weigert een site gewone curl, dan is dat een blokkade: stoppen en "niet gekeken" schrijven. Op 22 dec telden daardoor cijfers van een winkel niet mee.
16. Een kandidaat krijgt pas bouwtijd nadat iemand het beste bestaande alternatief zelf heeft gebruikt met dezelfde invoer. Een functie die niet in een beschrijving staat, is geen bewezen gat.
17. Sinds 23 dec 05:58 (Thijs): minimaal tien agents per halfuur, elk met een eigen taak die een meter beweegt. Lever iets wat de hoofdchat dezelfde ronde kan plaatsen of beslissen, geen verslag. Eigen bestand: `organisatie/codex/team/rollen-2112/<label>-<onderwerp>-<ddmm>.md`, hooguit 40 regels.
18. WebSearch is een gedeeld potje: hooguit 10 zoekvragen per agent, gewone stand. Op is op, ga dan verder met curl.
19. extensions.blender.org, docs.blender.org en projects.blender.org sluiten onze agents uit in robots.txt (GEZIEN 23 dec). Niet meer opvragen, ook niet hun API, en er niet omheen werken. Dit gaat voor regel 14. Menunamen en stappen controleer je in de broncode op github.com/blender/blender, in de taalbestanden van de lokale Blender of in onze eigen notities. Lees bij elke nieuwe site eerst robots.txt.
20. Gebruik in de kladmap altijd een eigen submap met je label. Nooit losse bestanden in de hoofdmap: daardoor zijn op 23 dec drie bestanden van anderen overschreven.
21. Zoek elk productidee eerst op in `producten/IDEEEN-REGISTER.md`, met minstens drie woorden voor wat het doet, niet de werknaam. Staat het er als afgekeurd, dan stop je, tenzij je het nieuwe feit uit de kolom "Heropenen als" met link hebt. Zet in je eerste regel "Register: niet gevonden" of "Register: heropend omdat ...". Geef je een idee een cijfer of besluit, lever dan de registerregel mee in je eindbericht.
22. dortus.com nakijken doe je met `curl` (telt niet mee in de meter) of op een lokale kopie. Open je hem toch in een browser, zet dan eerst op dortus.com `localStorage.setItem('umami.disabled','1')`, zodat ons eigen bezoek niet meetelt.
