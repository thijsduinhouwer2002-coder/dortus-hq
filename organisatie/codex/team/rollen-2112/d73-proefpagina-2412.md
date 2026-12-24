# Proefpagina Click Joints voor /click-joints/try/ · D73 · do 24 dec 2026, 05:00 NL
**Klaar om te bekijken. Nog niet in een echte browser gezien (mocht niet), dus eerst punt 5, dan pas live.** Niets geplaatst of gecommit.

## 1. Lokaal bekijken
`python -m http.server 8073 --bind 127.0.0.1 --directory C:/Users/thijs/AppData/Local/Temp/claude/s/124162530576/scratchpad/D73/temp/d73-site-24045201`
Dan http://127.0.0.1:8073/click-joints/try/ openen (telt niet mee in de meter). Alle bestanden van de pagina gaven daar 200.

## 2. De zes punten van D69
| Punt | Gedaan |
|---|---|
| Eerste scherm | "This robot is our sample and it works well: Pro placed all 9 joints. VRoid avatars with clothes often get fewer." Met link naar de uitleg. De zes losse cijfers staan lager, anders duwt de tekst op een telefoon de robot uit beeld |
| Oude cijfers en beelden | Mixamo 7 gemarkeerd als oudere Pro. Uitslag van de koper eruit, net als live (commit 3ec0ce4). Het avatarbeeld is **niet** oud: `vroid-g.log` noemt Pro 1.2.30 met 8 gewrichten, dus "earlier version" van D69 niet overgenomen |
| Start over | De wachtende gewrichten stoppen nu |
| Slecht bereik | Volgende tik laadt opnieuw, ook als het 3D-script zelf wegviel |
| Toetsenbord | Gebruikte stip is te zien zodra je erop staat; na Start over blijf je bij de knoppen |
| Meten | Tikken op de robot zelf telt mee, elk gewricht een keer; Add all telt niet als negen |

- **Toetsen:** 8 nieuwe. 7 daarvan faalden op de oude code en slagen nu; 1 is een gewone controle. Alles samen 12 van 12. Rooktoets op de gebouwde bestanden: 3 van 3.
- **Extra fout gevonden:** snel weg en terug scrollen kon het beeld laten stilstaan. Ook gemaakt, met toets.
- **Aanbod:** geen belofte meer dat wij een figuur gratis proberen. Wel de gratis versie en 14 dagen geld terug op Gumroad.

## 3. Bestanden (map d73-proefpagina/)
- `d73-plaats.sh`: verse kopie van de live site, pagina erin, links controleren. Commit en pusht niet. Geoefend op ddcca92: 171 pagina's zonder nieuwe fout.
- `d73-site.py`: zet pagina, sitemap, llms.txt en de link onder de film op /click-joints/. Canonical en deelbeeld zitten in de pagina.
- `try/`: de gebouwde pagina, zonder bouwstap te plaatsen. **E22 later:** zijn stuk als `try/eigen-figuur.html` erbij, dan komt het onder de robot.
- `bron.patch`: voor het project, past op tak pt/7fu7cl. `meters-bronnen.patch`: past op main van 04:07; twee bronnen, zes knoppen en de plek "demo".
- Kerst: de regel van 30% gaat er op 27 dec vanzelf uit met het script van D68 (geoefend: SCHOON).

## 4. Komt de robot van Pro 1.2.30? Van Pro: ja. Van precies 1.2.30: niet te bewijzen
- GEZIEN: het is onze robot uit `commercie/filmpjes/studio/figuur_robot.py`, op 300 mm. Ons eigen bestand (`winkelset-2212/figuren/robot.blend`, 220 mm) heeft dezelfde 9 gewrichten: 4 scharnieren, 5 kogels, dezelfde assen. Omgerekend liggen de scharnieren tot op 0,01 mm gelijk, met dezelfde stops (120 en 140 graden).
- Klein verschil bij de kogels, past bij de andere maat: nek 30 in plaats van 20 graden, schouders 20 in plaats van 25.
- Het bestand bewaart geen versienummer. Alleen de leesmij van het project noemt 1.2.30. De pagina zegt daarom: "Click Joints Pro made these nine joints in our own 30 cm robot".

## 5. Moet nog voor live
1. Bekijken op 1280, 390x667 en liggend: past de robot onder de tekst, buigen, scrollen, Tab en Enter, "Start over" meteen na "Add all".
2. Mijn nieuwe zinnen laten keuren. Daarna `bash organisatie/codex/team/rollen-2112/d73-proefpagina/d73-plaats.sh` en de twee regels die hij toont.
3. Meterpatch tegelijk vastleggen. `meters/echt_test.py` had al een fout (KeyError 2026-12-15), ook zonder deze patch.
- Niet onderzocht: wat er gebeurt als een telefoon het 3D-beeld uit zijn geheugen gooit.
