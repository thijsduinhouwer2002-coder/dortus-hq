# X42 · Wat ontbreekt om dit waar te maken · vr 25 dec 2026
**Grootste risico: Pro is nog nooit gedraaid op een AI-figuur met het skelet van de AI-tool zelf.** Alles wat we hebben is van november: 8 Meshy-figuren van 15 cm, een skelet dat wij erin zetten, Pro 1.1 tot 1.2.3. Uitslag van 9: 3, 3, 2, 2, 1, 0, 0, 0 (GEZIEN, `ontwerp-1.1.md` run 14 en `proeven/ai-figuren-2026-11-23/`). Heupen: geen enkele.
**Advies: stuur het pakket pas na test 1 en 2.** Ik heb geen Blender gedraaid.

| # | Gat | Wat we weten | Kleinste test op de HP |
|---|---|---|---|
| 1 | AI-figuur met eigen skelet | Twee zulke figuren staan al op de HP, uit de Click Bind-proef. Pro 1.2.30 herkent in beide skeletten alle 9 botnamen (GEZIEN, naamlezer uit de zip gedraaid). Onze voorspeller geeft de Meshy-figuur 6 van 9 op 30 cm en 5 op 25 cm: linkerhand vast aan de heup, rechterschouder te dicht op de romp. Hij is alleen op VRoid getoetst, dus GOK. Tripo-bestand is ingepakt: niet voorspeld | Opdracht A en B hieronder |
| 2 | De zekere route is nooit letterlijk tot het eind gevolgd | De proef van 24 dec staat na stap 4 op BEZIG. De stappen erna gaven 9 van 9 in een andere meting (`vroid-17cm-2212.md`) | Opdracht C |
| 3 | Past en houdt het? | Wij printten niets. Na de print van een klant is de kom op 15 dec verruimd; een print van de nieuwe vorm kennen we niet | Kan niet op de HP. Vraag de maker eerst de teststaafjes en één knie te printen |
| 4 | Het poseren valt tegen | Op ons voorbeeld: schouders en hoofd ongeveer 20 graden, benen alleen naar voren tot ongeveer 55. Armen hangen niet recht omlaag | In de `demo.blend` van A drie poses zetten (stap, knielen, armen omhoog), kijken wat botst |
| 5 | Benen die elkaar raken | Bij 3 van de 8 Meshy-figuren waren er geen losse benen. Benen 10 graden spreiden: van 3 naar 7 bij één VRoid-figuur (GEZIEN, `e51-benen-2412`), nooit op een AI-figuur | Figuur uit A met beide dijen 10 graden naar buiten opnieuw draaien |
| 6 | Onze prompt en de keuze Mixamo | Nooit gebruikt. A-houding is bij Meshy een knop voor betalende gebruikers (DERDEN, [hulp](https://help.meshy.ai/en/articles/10255659-how-to-generate-3d-models-with-a-pose-t-pose-or-custom-poses)). Tripo weigert curl (403) | Eén figuur laten maken en door A halen; kost een account, misschien geld: ja van Thijs |
| 7 | Skelet "3ds Max Biped" | Onze gidsen zeggen dat Pro het leest. Pro kent `Bip01 L Thigh`, maar niet `Bip001 L Thigh` (GEZIEN, naamlezer). Welke naam Meshy schrijft is onbekend | Voorvoegsel `bip001 ` toevoegen in `kern/botten.py`, met toets. Het pakket noemt Biped niet |
| 8 | Lang wachten | Voorbeeld 264 s; een zwaar model 12 minuten of meer. Maker denkt dat Blender vastzit | Tijd uit A noteren en in het pakket zetten |
| 9 | Anderen maken ook gewrichten | Hi3D, 3D AI Studio en Meshy staan in het register (DERDEN) | Geen test; vraag 4 in `vragen.md` |

## Opdrachten (één tegelijk, wacht op de film en op X38 en X40)
```
A  python -B -X utf8 commercie/pro-demo/maak.py "C:/Users/thijs/Projects/dortus-uitgaven/click-bind-modellen/mix/Meshy_Survivor.glb" --naam proef-meshy
B  zelfde, met Tripo_Ranger.glb en --naam proef-tripo
C  python -B -X utf8 organisatie/codex/team/rollen-2112/v20-eerste-proef/proef.py --alleen 5.3 --route lang --opnieuw
```
- Duur: C ongeveer 5 minuten rekenen; A en B onbekend, eerdere figuren 135 tot 494 s. `maak.py` las nog nooit een losse .glb, en het Meshy-bestand bevat 5 animaties: kijk of het figuur rechtop staat.
- Beelden van A en B blijven op de HP: Meshy-figuur zonder licentie, Tripo-figuur alleen om te testen.
- **Uitslag gebruiken (grens is mijn voorstel):** 6 of meer met beide knieën: getal in het pakket. 3 tot 5: maker stuurt eerst het bestand. 2 of minder: film alleen met het voorbeeldfiguur aanraden.

## Ook gevonden
- **Fout op dortus.com:** de gids over Meshy en Tripo zegt dat we nog nooit een model uit die tools door Pro haalden. Dat klopt niet, zie november. Voorstel: "We have not yet tested a character with Meshy's or Tripo's own skeleton. In November, eight Meshy characters with a skeleton we added got 3 of 9 joints at most, at 15 cm and with an older version."
- **Voor Thijs:** mag een film met reclame-inkomsten met Pro Personal? Staat nergens.
