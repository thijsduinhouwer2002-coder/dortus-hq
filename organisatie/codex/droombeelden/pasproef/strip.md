# Pasproef voor Click Joints | interne kandidaat voor keuring

GEZIEN 17 december 2026, 15:32 NL. [Click Joints](https://dortus.com/click-joints/), [Avatar](https://dortus.com/avatar/) en [VRoid](https://dortus.com/avatar/vroid-figure/) verwijzen alle naar [dezelfde strip](https://dortus.com/click-joints/fit-test-strip.stl). Bij alle vijf kommen meet ik ongeveer 9,91 mm opening op een kogel van 12 mm, dus circa 82,5%. Methode voor deze specifieke STL in [strip.py](strip.py). Bolpassing op de bovenkant, minimale radiale afstand van de punten aan de mondzijde van de kom vanaf de as van de basis. Dit is een benadering op meshpunten.

GEZIEN de vijf standaardparen uit [de proefset van D](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/printkit-d-30cm/AvatarSample_D_fit_test.zip) meten 97,85 tot 97,88%. De losse set bevat ook scharnieren en drie andere proefparen om de opening te vergelijken. De meegeleverde uitleg gaat over de hele figuur en noemt de elleboog op 135°. Daarom een eigen [korte uitleg](fit-readme.txt) bij dezelfde proefstukken. Geen fysieke print of voorspelling van de benodigde kracht.

## Herhalen met Python en NumPy

Download de strip als strip.stl en de losse proefset als D.zip. Download AvatarSample_D_free_poseable_figure_30cm.zip van [dezelfde release](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm) als figuur.zip. Gebruik een nieuwe uitvoernaam.

    python3 strip.py strip.stl D.zip proef.zip
    python3 fitcheck.py figuur.zip proef.zip

GEZIEN alle 26 STL-bestanden bytegelijk aan de volledige kit. SHA256 van de lokale kandidaat 715a638f94a1e44ba6bf3d856542d933c011c5405fc0bfdb01b5e3eb2eba4646. Alleen de bronbestanden en het recept staan in git.

## Besluit

GOK minder kans op verkeerde kalibratie als de knop direct naar de juiste proefset leidt. Laat eerst onafhankelijk controleren of een nieuwe gebruiker het goede paar kiest en de uitleg klopt. Bij akkoord apart besluiten over een nieuwe ZIP-link en aangepaste knoptekst op alle drie routes. Geen ZIP onder de oude STL-naam. Houd oude links bruikbaar. Meet per route het aandeel Pro-klikken na de download ten opzichte van de voorgaande week. Zonder herleidbare sessies geen uitspraak over conversie.
