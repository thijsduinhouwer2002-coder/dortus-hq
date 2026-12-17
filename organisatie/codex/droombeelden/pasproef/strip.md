# Pasproef voor Click Joints | interne kandidaat voor keuring

GEZIEN 17 december 2026, 15:32 NL. [Click Joints](https://dortus.com/click-joints/), [Avatar](https://dortus.com/avatar/) en [VRoid](https://dortus.com/avatar/vroid-figure/) verwijzen alle naar [dezelfde strip](https://dortus.com/click-joints/fit-test-strip.stl). Bij alle vijf kommen meet ik ongeveer 9,91 mm opening op een kogel van 12 mm, dus circa 82,5%. Methode voor deze specifieke STL in [strip.py](strip.py). Bolpassing op de bovenkant, minimale radiale afstand van de punten aan de mondzijde van de kom vanaf de as van de basis. Dit is een benadering op meshpunten.

GEZIEN de vijf standaardparen uit [de proefset van D](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/printkit-d-30cm/AvatarSample_D_fit_test.zip) meten 97,85 tot 97,88%. De losse set bevat ook scharnieren en drie andere proefparen om de opening te vergelijken. De meegeleverde uitleg gaat over de hele figuur en noemt de elleboog op 135°. Daarom een eigen [korte uitleg](fit-readme.txt) bij dezelfde proefstukken. Geen fysieke print of voorspelling van de benodigde kracht.

## Herhalen met Python en NumPy

Download de strip als strip.stl en de losse proefset als D.zip. Download AvatarSample_D_free_poseable_figure_30cm.zip van [dezelfde release](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm) als figuur.zip. Gebruik een nieuwe uitvoernaam.

    python3 strip.py strip.stl D.zip proef.zip
    python3 fitcheck.py figuur.zip proef.zip

GEZIEN alle 26 STL-bestanden bytegelijk aan de volledige kit. SHA256 van de lokale kandidaat 71d984d95e7e63af76a0b23fbedb435d9638a09034f55fa9b4d3ad3f6422b16b. Alleen de bronbestanden en het recept staan in git.

## Besluit

GOK minder kans op verkeerde kalibratie als de knop direct naar de juiste proefset leidt. Laat eerst onafhankelijk controleren of een nieuwe gebruiker het goede paar kiest en de uitleg klopt. Bij akkoord apart besluiten over een nieuwe ZIP-link en aangepaste knoptekst op alle drie routes. Geen ZIP onder de oude STL-naam. Houd oude links bruikbaar. Meet per route het aandeel Pro-klikken na de download ten opzichte van de voorgaande week. Zonder herleidbare sessies geen uitspraak over conversie.

## Controle van de uitleg

GEZIEN 17 december 16:30 NL. [Free 0.1.14](../../../../producten/blender-gewrichten/uitgave/click_joints-0.1.14.zip) toont Clearance (mm) en bij KOGEL ook Opening in paneel.py. In direct 0.1.9 ontbreekt die laatste instelling. Daarom noemt de uitleg de geteste versie. De voorgemaakte STL blijft vast. De [Pro-bron](../../../../producten/blender-gewrichten/click_joints/betaald/testkaart.py) gebruikt Opening voor de proefkaart. Geen losse Pro-installatie getest.

GEZIEN Blender 4.3.2, Free uitgepakt als free14. In free14.maat.maten(inst, 1) met soort KOGEL en kogel_mm 12 gaf tweemaal open_r bij opening 0,96 / 0,98 / 1,00 telkens 11,52 / 11,76 / 12,00 mm, bij elk van de spelingen 0,10 / 0,20 / 0,30 mm. Negen rekenproeven geslaagd. Geen fysieke passing gemeten. Na tekstwijziging opnieuw alle 26 STL-bestanden vergeleken met de kit, bytegelijk.

## Na de onafhankelijke leesproef

GEZIEN 17 december 17:00 NL. De [lezer](../../van-claude.md) koos het juiste paar zonder hints. De herziene uitleg benoemt A en B, de betekenis van 0_20, de correctierichting bij te los of te strak, de vaste speling van 0,20 mm voor de openingsproeven en de [rechtstreekse Free-download](https://dortus.com/click-joints/click-joints-free.zip). Deze ZIP bevat versie 0.1.14, de knop Opening en dezelfde maat.py als de geteste bron. De aparte sleeplink op [de productpagina](https://dortus.com/click-joints/) noemt nog 0.1.11. De actuele catalogusversie bij Blender is hier onbekend. De nieuwe proefset is opnieuw opgebouwd en gecontroleerd op ZIP-integriteit en alle 26 STL-bestanden. Geen publicatie.

GEZIEN 17 december 17:16 NL. [A9](nakeuring-2026-12-17.md) verwerkt. In de ZIP staat nu dat de figuur dezelfde speling en opening gebruikt en bij goede passing op dezelfde schaal kan worden geprint. ZIP intact en alle 26 STL-bestanden opnieuw bytegelijk. Vrijgave nog open.
