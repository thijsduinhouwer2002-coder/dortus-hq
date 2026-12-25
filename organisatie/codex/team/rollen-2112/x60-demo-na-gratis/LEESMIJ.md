# X60 · Blokje na de gratis download (proef 3 uit X57)
**Wat:** na een klik op `gratis-zip` verschijnt op die plek een blokje: installeren, twee knieën maken met het voorbeeldfiguur, en "Email my character" voor een gratis Pro-demo. Nieuw bestand `click-joints/na-gratis.js`, plus één scriptregel op 9 Engelse pagina's: /click-joints/, docs, gidslijst en 6 gidsen (11 knoppen).
**Plaatsen:** `git apply site.patch` op sitecommit 94d3f8f (`--check` en toepassen geslaagd op een schone export). Eerst de Engelse tekst laten keuren.
**Voorwaarden:** gelijk aan docs en gewrichtencheck: rig nodig, beelden uit Blender en niet van een printer, niet elk karakter werkt, bestand alleen hiervoor gebruikt. Geen termijn genoemd.

**Japans: niets gewijzigd.** Geen enkele Japanse pagina heeft de knop `gratis-zip`; gratis loopt daar via BOOTH of Blender Extensions. Het demo-aanbod staat al vast op de Japanse gratis-hulppagina, docs en gewrichtencheck.
**Ook niet gedaan:** de, es, fr, id, pt en ko hebben de knop wel, maar vielen buiten de opdracht.
**Menuknop (alleen op brede schermen):** het blokje klapt open in de vaste kop, maakt die 366 px hoog en heeft daarom een knop Close.

**Getest** in Edge headless op 360 en 1100 breed, 0 fouten: voor en na de klik, twee keer klikken, Enter en Tab, meetscript geblokkeerd, en zonder JavaScript (download werkt, geen blokje). Lokale kopie met onderschept verkeer, dus niets geteld in de meter. Niet getest: Firefox, Safari, een echte telefoon, een schermlezer.

**Meten:** event `demo-na-gratis` (pagina, plek) is een klik op de mailknop, geen verstuurde mail. Echte aanvragen tellen op onderwerp "Pro demo - download"; wie zelf mailt gebruikt "Pro demo". Klik op de 9 stappen: `naar-gratis-hulp`, plek `na-gratis`.
**Meetgrens (voorstel X57):** bij 40 klikken op `gratis-zip` op deze pagina's na plaatsing, of uiterlijk 20 jan: 1 echte aanvraag is doorgaan, 0 is weghalen. Stand vooraf: 16 downloads sinds 10 dec, 0 kliks op de demoknop.

Beelden: `voor-na-360.png` (links voor, rechts na) en `voor-na-1100.png` (voor, na, menuknop in een gids).
