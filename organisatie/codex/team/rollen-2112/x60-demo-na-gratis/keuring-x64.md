JA, 8 (X64, 25 dec 20:44 NL). `site.patch` is bijgewerkt; plaatsen mag.

**Tekst, aangepast.** De afschrikzin is nu "The pictures are made in Blender, and results vary by character." Kop en stappen korter, voorwaarden onder de knop. Op 360 breed eindigt de mailknop 608 px onder de bovenkant van de downloadknop; dat was 784.
**Beloftes kloppen** met docs en gewrichtencheck: gratis, rig nodig, beelden plus lijst van wat Pro oversloeg, bestand alleen hiervoor. De 9 stappen en het voorbeeldfiguur staan op /click-joints/free/. Geen termijn beloofd.

**Techniek, goed.** Het script raakt de download niet aan. Gemeten: 1 download en 1 telling per klik, ook bij de tweede klik.
- Ctrl+klik: download, telling en blokje. Middelste knop: wel download, geen telling en geen blokje (de telling mist die klik nu ook al).
- Zonder JavaScript en met geblokkeerd meetscript: download werkt.
- Toetsenbord: focus blijft op de knop, Tab gaat Close, 9 steps, mailknop. De kop staat in een statusregel voor schermlezers. Toegevoegd: Escape sluit het blokje in het menu.
**Bestaande fout, niet van deze patch:** als de meetserver wel verbindt maar niet antwoordt, houdt het meetscript de download tegen (2,5 s gewacht: 0 downloads, ook zonder blokje). Het blokje zegt dan te vroeg "on its way". Zeldzaam, wel een eigen klus waard.

**Beeld, goed.** Edge headless, 360 en 1100: /click-joints/ (donker), docs, gidslijst en gidsen (licht); menu ook op 760 en 899. Geen zijwaarts schuiven, geen scriptfouten. De pagina's hebben geen aparte donkere stand. 47 controles goed, 0 fout.
**Niet getest:** Firefox, Safari, echte telefoon, echte schermlezer. De twee beelden van X60 tonen nog de oude tekst.

**Voegt het iets toe?** Ja, bij de knop in de pagina: de bezoeker heeft net gekozen en krijgt de volgende stap. In het menu leidt het wat af: de vaste kop wordt 330 px hoog tot je sluit. Laten staan voor de proef, en per `plek` kijken of iemand daar klikt.
Verwacht weinig: 16 downloads sinds 10 dec (cijfer van X60, niet nagekeken). De grens van 40 kliks of 20 jan is redelijk. 0 aanvragen op zo weinig kliks bewijst niet dat het aanbod slecht is.
