# E34: Click Bind 0.3 als koper gelezen (do 24 dec)
Code 063ce8da2ed5, niets gewijzigd. "Nagespeeld" = GEZIEN met de echte code in de nagedane Blender van E11 (`e34-proeven/zonder_blender.py`). "Uit code" = gelezen in onze code en de broncode van Blender 4.2. De vijf proeven zijn nog nooit in Blender gedraaid.
**Oordeel:** 1 tot en met 5 herstellen voor 0.3 naar kopers gaat. 1 tot en met 4 zitten ook in de ingestuurde 0.2.4. De rooktest dekt ze niet. Pas herstellen na de meting op de 98 (GRENS.md).

## Eerst deze vijf (met proef)
1. **Eigen gewichten weg zonder kopie.** `kern.py:159-163` gooit alle groepen van vervormende botten weg, `kern.py:235-239` ook die van overgeslagen botten.
   - Geval: een geschilderd zwaard op `weapon_socket.R`. Die groep verdwijnt helemaal, het zwaard gaat naar de hand. Een figuur dat per ongeluk mee geselecteerd is, verliest ook alles.
   - Gevolg: Ctrl+Z helpt, na opslaan en sluiten is het weg. De winkeltekst zegt "save a separate copy", de knop en het paneel zeggen niets. Automatic Weights schrijft ook over, maar bewaart de groep van een uitgesloten bot.
   - Voorstel: zijn er al gewichten, bewaar dan eerst een kopie van de mesh met fake user, "<naam> before Click Bind", en zeg in de melding waar die staat en welke groepen van overgeslagen botten zijn verwijderd. Proef p1.
2. **De modifier van een andere rig wordt afgepakt.** `kern.py:288` pakt de eerste Armature-modifier, van wie hij ook is.
   - Geval: gezichtsrig en lichaamsrig op een figuur. Nagespeeld: beide wijzen daarna naar het lichaam. Gevolg: dubbele beweging, gezicht los.
   - Voorstel: eerst een modifier zoeken die al naar deze rig wijst, dan een lege, anders een nieuwe. Zo doet Blender het ook ongeveer (`object_relations.cc:649`). Proef p2.
3. **Gelinkt figuur: "Bound", na heropenen weg.** `controle.py:14` kijkt niet naar `library`. Python mag gelinkte data wel wijzigen, Blender bewaart dat niet (uit code). Speelt als objecten los gelinkt zijn; een gelinkte collectie als geheel is niet aan te klikken als mesh.
   - Voorstel: weigeren met "This mesh is linked from another file. Use Object > Relations > Make Local, or bind it in the original file." Een gelinkte rig met een eigen mesh mag wel. Proef p3.
4. **Verkeerde rig.** `__init__.py:14-16` neemt het actieve object, ook als het niet geselecteerd is. Een selectiekader verandert het actieve object niet.
   - Geval: rig 1 was actief, je trekt een kader om figuur 2 met rig 2. Figuur 2 gaat naar rig 1. Het paneel toont wel de naam.
   - Voorstel: `and a.select_get()`; bij twee geselecteerde rigs zonder actieve rig: "Select one armature". Proef p4.
5. **Botten van dieren en slangen vallen weg als "root on the floor".** `hulp.py:29-34`.
   - Nagespeeld: liggende slang met 20 botten, 9 overgeslagen; tentakel rechtop, 2 van 20. Zonder overslaan dragen alle 20 gewicht. De melding zegt "11 of 11 bones used", zonder waarschuwing. In 0.2.4 viel alleen het eerste bot weg.
   - Voorstel: een vloerwortel alleen overslaan als hij op dezelfde plek zit als zijn kind, of als het stuk naar zijn kind veel langer is dan het volgende bot (idee, niet getest). Dit raakt de uitslag, dus opnieuw meten. Proef p5.

## Daarna
6. **Losse botten zonder ouder** (`snel.py:122`): zo'n bot wijst altijd recht omhoog, zijn eigen richting telt niet. Nagespeeld: dij, scheen en voet van boven naar beneden getekend zonder ouder: het bovenbeen hangt aan de scheen, het onderbeen aan de voet. Melding: "3 of 3 bones used". Voorstel: zonder ouder en zonder kind de staart gebruiken.
7. **Classic kan lege gewichten over goede heen schrijven** (`kern.py:281`). Nagespeeld met een lege uitkomst: oude gewichten weg, "670 of 670 vertices without weight". Dat kan als heat overal mislukt (Blender geeft dan alleen een waarschuwing, geen fout). Uit code ook in Local View (numpad /): de hulpmesh is daar niet zichtbaar en Blender slaat hem over. Voorstel: bij een volledig lege uitkomst stoppen en niets schrijven.
8. **Vloer mee geselecteerd** (toets A). Nagespeeld: vlak van 10 m, het figuur blijft goed; vlak van 40 m, 100% van de punten anders, omdat de blokjes met alles meegroeien (`snel.py:311, 324`). De melding wijst naar een voet, niet naar de vloer. Voorstel: weigeren als een mesh veel groter is dan de rig.
9. **Rig past niet op het figuur** (5 m ernaast, 100 keer te groot of te klein). Nagespeeld: er wordt gewoon gebonden, met 1 tot 3 van de 15 botten. Voorstel: vooraf tellen hoeveel botten in het figuur liggen; onder de helft weigeren met "The rig does not line up with the mesh. Check scale and position."
10. **Ogen** (`snel.py:19, 377`): een oogbot werkt alleen op een los stukje kleiner dan 5% van het figuur. Grote chibi-ogen en ooglidbotten (`eyelid`) krijgen niets. "oog" past ook op Boogie of googly. Uit code.
11. **Heel grote mesh** (`snel.py:20`): boven 100 miljoen (punten maal botten) gaat hij naar Classic, die dezelfde tabel nodig heeft en trager is. Geen voortgang te zien: tps-soldaat 43 s, Classic op beul 225 s. Voorstel: wijzer op wachten, en bij te groot stoppen met "reduce the mesh or bind it in parts".

## Snapt de gebruiker de meldingen?
- Goed: gedeelde mesh, slot, Mirror, geen Deform. Alle vier zeggen wat je moet doen.
- **Grijze knop zonder uitleg** in Pose Mode, Edit Mode en zonder rig (`__init__.py:84`). Voorstel met `cls.poll_message_set`: "Switch to Object Mode" en "Select your character and one armature. Click Bind does not make a rig."
- **"Click Bind failed: {e}"** (`__init__.py:98`) toont kale Python. Voorstel: "Nothing was bound. Send us this line: ...". Klopt pas als ook het schrijven teruggedraaid wordt; mislukt het tijdens schrijven, dan is mesh 1 al veranderd zonder eigen stap voor Ctrl+Z.
- "Ctrl+Z puts the old weights back" staat er alleen bij een waarschuwing. Altijd tonen.
- Skelet in pose: gerekend wordt in rusthouding, net als Blender. Is de rig met een pose passend gemaakt, dan kloppen de gewichten niet en springt de mesh. Een regel waard: "Apply the pose as rest pose first".
- Menu Object > Parent gebruikt de laatst gebruikte keuzes, het paneel zijn eigen: het paneel zegt Fast, het menu kan Classic draaien (uit code).

## In orde
Schaal en draaiing niet toegepast, meerdere losse meshes, eigen groepen met andere namen, tweede keer binden (nagespeeld door E11); shape keys, Ctrl+Z, Deform terug, 4.2 en 5.3 (rooktest van E11, 2 figuren). Rare tekens in namen: geen echte fout gevonden.

## De drie verliezen (trol, scifi-soldaat, quaternius-mike)
- **Zelfde soort fout:** een deel dat stil of stijf moet blijven, wordt door een bewegend been of arm meegetrokken. Trol: rok, buik en rechterbeen. Mike: heupblok en schouderkom van een robot. Scifi: het losse hoofd ligt in dat bestand op de vloer tussen de voeten en wordt tussen de benen uitgerekt.
- Scifi is dus een niet in elkaar gezet bestand. Het verlies blijft staan, de regel lag vast.
- **De eigen posecontrole waarschuwt bij precies deze 3 en bij geen van de andere 17.** Klein aantal, maar bruikbaar: laat de melding dan zeggen "Try Automatic Weights on this model too" en tel op de 98 na of het blijft kloppen.
- Alle drie laag in punten (1.698 tot 5.813), maar dat zijn acht andere ook die niet verliezen: geen verklaring.
