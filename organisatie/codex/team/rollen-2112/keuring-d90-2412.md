# Keuring Click Bind 0.2.5 (code), do 24 dec, D90
Wat ik keurde: `concept-025/click_bind`, `f1-bind-025.patch`, proeven, CHANGELOG. **Akkoord: NEE, cijfer 7.** Veiliger dan 0.2.4, maar 1a, 3a, 3b en 3c eerst herstellen. Alle vier klein.
Niet in Blender gedraaid. NEP = GEZIEN met de echte code in de nagedane Blender, 0.2.4 en 0.2.5 naast elkaar. CODE = gelezen.

## 1. Kan eigen werk nog weg? Ja, in vier gevallen
De kopie zelf is goed: fake user staat aan (blijft dus in het bestand), hij wordt gemaakt voor er iets geschreven wordt, en shape keys gaan mee. Hij hangt aan geen object, dus niet in render, FBX of glTF (CODE). Alleen de vingerafdruk `click_bind_weights` gaat mee als de klant bij export Custom Properties aanzet: onschuldig.
- **a. Moet: teruggaan kost het nieuwe werk (NEP en CODE).** Binden, een uur bijschilderen, volgens onze melding de oude mesh kiezen in de Data-tab, opslaan, sluiten. De gebonden mesh heeft dan geen gebruiker en geen fake user, en is weg. Teruggaan wisselt ook de hele mesh: UV's en vormen van na het binden gaan mee terug. Voorstel: knop "Restore old weights" die alleen de groepen terugzet. Tot die er is in de melding: "To go back, pick that mesh in the Data tab. Click the shield on the current mesh first to keep it".
- **b. Moet, samen met 3c: ouder weg zonder melding (NEP, ook in 0.2.4).** Zwaard als los object met een bot als ouder, alles selecteren, binden: de ouder is nu de rig, het zwaard krijgt huidgewichten. Geen oude gewichten, dus geen kopie en geen melding. Na opslaan en sluiten weg. Een Empty als ouder: zelfde.
- **c. Kan: fout tijdens het schrijven (NEP).** Gewichten en ouder zijn al veranderd, de melding is alleen "Click Bind failed", en er komt geen eigen stap voor Ctrl+Z (CODE). De kopie is er wel. Voorstel: naam van de kopie in die foutmelding, en na begonnen schrijven `{"FINISHED"}` teruggeven zodat Ctrl+Z werkt.
- **d. Kan: elke ronde schilderen en opnieuw binden geeft een kopie erbij,** met shape keys. Het bestand groeit en nergens staat hoe je ze weggooit. Een regel in de hulppagina is genoeg.
- In orde: opnieuw binden zonder schilderen (NEP), eigen groepen (NEP), Ctrl+Z na een gewone keer (CODE, g1 toetst het). Wel blijft na Ctrl+Z in het paneel staan dat de kopie bestaat, terwijl hij dan weg is.

## 2. Oude gewichten van stuurbotten af: ja, juiste keuze
Laten staan trekt de voet naar de vloer, en de melding en de kopie vangen het op. 0.2.4 gooide de hele groep stil weg. Een gat: een los deel dat voor 100% op een stuurbot hangt (wiel, schild) gaat er ook af (NEP). Voorstel: dezelfde regel als bij de socket, per heel los deel (zie 3a).

## 3. Nieuwe fouten en geweigerde figuren
- **a. Moet: huid blijft aan een socket hangen (NEP, nieuw).** `VAST = 0.99` kijkt per punt. Twee huidpunten met 100% op `weapon_socket` blijven daar en het paneel zegt "Props left on their socket", zonder prop. 0.2.4 maakte ze goed. Kan gebeuren als de klant eerst Ctrl+P deed, juist onze klant; hoe vaak weet ik niet. Voorstel: alleen laten staan als een heel los stuk (`stukken` in `huid.py`) op de socket hangt.
- **b. Moet: rig vervangen werkte in 0.2.4 en gaat nu mis (NEP).**
  - Zelfde botnamen (figuur stond op `Armature`, klant kiest `Armature.001`): 0.2.4 zette het netjes over, 0.2.5 weigert. Bij 20 kledingstukken moet de klant 20 modifiers met de hand weghalen.
  - Andere botnamen: 0.2.5 bindt, maar laat de oude rig er stil naast staan. Beweegt die, dan beweegt het figuur dubbel. 0.2.4 nam de modifier over.
  - Voorstel: heeft de andere rig minstens 90% van de gebruikte botnamen, neem de modifier over en meld "Moved from rig 'A' to 'B'". Blijft er een andere rig aan hangen, meld dan "Still follows rig 'A' too. Remove that Armature modifier if you replaced it".
  - f3 en de proef zonder Blender eisen nu weigeren. Die gaan mee omdat de regel verandert: besluit hoofdchat.
- **c. Moet: verkeerd advies bij een gezichtsrig.** Deelt die alleen `Head`, dan weigert hij terecht (0.2.4 maakte het gezicht stuk), maar "Remove that Armature modifier" sloopt het gezicht. Voorstel bij deels gelijke namen: "Turn off Deform on 'Head' in 'Face rig', or rename that bone".
- Goed: gelinkt weigeren, niet geselecteerde rig weigeren.

## 4. Bewijzen de proeven het?
Meestal wel: ze moeten op 0.2.4 falen. Ik maakte de code op 12 manieren stuk en draaide de proef zonder Blender: 4 gevangen, 8 niet (drie daarvan, ouder, slot en fake user in de controle, zijn oude code). De Blender-proeven heb ik hierop alleen gelezen.
- **Zwakste: de socketgrens.** Met `VAST = 0.5` blijft alles GOED, en f2 vangt het ook niet: daar hangt alleen het zwaard aan de socket. Voorstel: huidpunten met 60% en met 100% socket erbij.
- Geen proef slaat op, sluit en opent met een kopie; f1 kijkt alleen of fake user aan staat. Voorstel: f1 uitbreiden met opslaan en heropenen, zoals f5 al doet.
- Bij een fout tijdens binden de kopie toch weggooien: niet gevangen. Kopie die later veranderd is: ook niet.
- `gelijk.py` wist eerst alle gewichten. "Eerst Ctrl+P, dan Click Bind" op een echt figuur is dus nergens getoetst. p1 tot en met p4 keuren een knop die altijd weigert ook goed; f1 en f2 vangen dat.

## 5. Teksten: gewoon en kort, drie niet helemaal waar
- "A prop that hangs fully on a socket bone stays": niet met een bot als ouder. Wordt: "A prop weighted fully to a socket bone, such as a sword, stays on that socket".
- "keeps that rig": waar, maar de ouder verandert wel. "To go back": zie 1a. "Same weights as in 0.2.4" pas laten staan na ALLES GOED.
- Winkelzin "Save a separate copy first" laten staan tot 1a en 1b klaar zijn, anders dan F1 voorstelt.
