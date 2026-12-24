# Nakeuring D97: gratis Click Joints 0.1.16, 24 dec 2026
**Akkoord: JA, cijfer 8, om nu in Blender te draaien. Nog niet om uit te brengen:** Blender is op deze zip nog nooit gestart.
Gekeurd: zip 5e5f0d31...165c49. Zelf gedaan: verschil met 0.1.15-c en met de vorige zip gelezen, 118 toetsen gedraaid (goed), 19 fouten ingebouwd, 12 eigen gevallen op de nagemaakte Blender, `proef_e30.py droog` (16 starts klaar). GEZIEN = in code of nabootsing.

## 1. Punten van D93
| Punt | Uitslag |
|---|---|
| Eigen romp heet "Cube" | **Opgelost** voor geschaald, verschoven, bewerkt, met modifier, ingeladen als "Cube", en blokrobots met Cube.001 (GEZIEN). **Rest:** wie de kubus van 2 m onveranderd als romp houdt met een Sphere of Cylinder erdoorheen, krijgt op de romp nog "The start cube is in the way", en Join laat de romp weg. Ook met een vloer (Plane) erdoorheen of als de kubus op een skelet zit. 0.1.15-c sneed die wel. Zeldzaam (GOK), en het paneel zegt "Left out: Cube (start cube)" |
| Startkubus erbij, alles gekozen | **Opgelost** als het model door de kubus loopt, ook bij een figuur van 200 hoog. Niet als het model ver van de oorsprong staat of zelf "Cube.001" heet: dan zegt de knop "Join 2 parts" en gaat de kubus mee. E44 noemt alleen het tweede geval |
| Zelf gedicht model | **Opgelost.** De bewering is weg zodra het net verandert; Place joint en Check mesh zetten het merk goed. Dicht gemaakt met een losse modifier: pas na een klik, en Check mesh staat ernaast |
| Teksten, manifest onleesbaar | **Opgelost**, letterlijk overgenomen; onleesbaar = hulp uit |

## 2. Toetsen
De omgezette toetsen kloppen: het merk eist nu het juiste gedrag, "naast Join staat Check mesh" is de gevraagde wijziging, en Edit Mode meet nu echt in plaats van het antwoord zelf op te geven. Niets versoepeld.
Alle vijf fouten van D93 betrapt. Van mijn 14 nieuwe glippen er **drie** door: (a) kubus telt al als het model alleen in de breedte overlapt, (b) `net()` telt alleen vlakken en niet punten en randen, (c) een verborgen model telt mee voor de startkubus. De code zelf is op die drie punten goed; drie toetsen erbij is genoeg.

## 3. Nieuwe fouten in gewricht.py en paneel.py
Geen fout die uitgeven tegenhoudt, wel de rest bij punt 1. Met de schakelaar uit is `gewricht.py` gelijk aan 0.1.15-c (toets op de codeboom). Klein: in Edit Mode met de cursor op een ander deel zegt hij "not on your model", terwijl hij op het model ligt; bij omgekeerde vlakken staat er "open or bad edges (0)", zo'n 0 stond er al in 0.1.15-c.

## 4. Schoon voor extensions.blender.org?
Ja: geen Pro, prijs, winkel of code die zelf het netwerk op gaat. Links alleen na een klik (beoordelen, probleem melden), gelijk aan 0.1.15-c. Wel leest iedereen in de uitleg van `meld.py` over "Click Cuts Lite", de afwijzing, downloadcijfers, "masterplan" en een GOK over keuren door Blender. Schoon de uitleg op regel 58 tot 65 en 71 tot 73 op (regel 66 is code, die blijft); dat verandert niets aan de werking.

## 5. Aangeraden voor Blender draait (een nieuwe zip daarna betekent opnieuw draaien)
1. `startkubus`: nooit bij een kubus met een ouder of kinderen. 2. Onder "Left out: Cube (start cube)" een regel: "Part of your model? Rename it." 3. De uitleg in `meld.py` opschonen. 4. De drie toetsen. Daarna is het verschil nakijken genoeg.

## 6. Wat Blender nog moet bewijzen (5.3 en 4.2)
`proef_beeld.py`: figuur in beeld na een echte klik, knie raak, twee delen, reden blijft staan (bekijk de drie beelden zelf). `proef_e30.py`: minstens zoveel gewrichten als 0.1.15-c, Join met de startkubus erbij (hoogte gelijk, kubus buiten, geen foute randen), klik na Make watertight zonder de cursor te verzetten, map openen. Niet in de proeven: skelet gekozen en dan klikken, Ctrl + Z na Join, en een eigen "Cube" als romp. Voeg die toe of doe ze met een los script.
