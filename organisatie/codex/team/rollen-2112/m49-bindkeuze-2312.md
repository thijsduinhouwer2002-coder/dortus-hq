# M49 · Click Bind: schoen, tweede proef en eerlijke waarde · wo 23 dec 2026
**Uitslag: M22 is terecht NEE, maar de oorzaak van de schoen klopt en er is een kansrijke tweede proef.** Het script staat klaar, is NIET in Blender gedraaid en raakt geen productbestand. Lukt die proef niet, dan stoppen met bouwen aan de schoen.

## 1. Waarom werd het slechter? (GEZIEN in `schoen-53/*.json` en de beelden van D, E en F)
| | grootste schoenrek nu | M22 | grootste rek bovenbeen nu | M22 | randen beter / slechter |
|---|---|---|---|---|---|
| D | 706% | **714%** | 235% | 76% | 11.110 / 1.132 |
| E | 990% | 0% | 263% | 78% | 18.062 / 1.025 |
| F | 1.107% | 0% | 274% | 71% | 18.844 / 674 |

De knie zelf werd dus veel beter, niet slechter. Slechter werden drie andere plekken. Die vond ik door de poses met de gewichten van de maker na te rekenen:
- **Rok (E, F):** de ergste rand ligt in elke pose behalve de hurk op de rok (191 naar 500% bij E). `Position` is geen klein vloerbot: hij begint op de vloer en zijn kind, de heup, ligt op 0,78 tot 0,98 m. Waarschijnlijk hield hij als stilstaande paal tussen de benen de rok op zijn plek. Zonder die paal trekken de twee dijen de rok uit elkaar.
- **Schoen van D:** andere oorzaak. Een paar zoolpunten hangen aan de andere voet (GEZIEN 17 dec: 16 van 480). Op het beeld blijft er een punt uit de zool steken.
- **Kruis en bovenbeen in de hurk:** huid op 41 tot 54% hoogte, 61 tot 94% rek (nu 1 tot 11%).

**"Alleen onder de enkel" raad ik af:** de knie blijft dan plat, en een overgang op hoogte gaf op 17 dec 21 tot 28 punten extra rek in de dij.

## 2. De tweede proef ([map](m49-bindkeuze-2312/))
Twee keer binden en per los stuk kiezen. De rok en alles boven het kruis houden de gewichten van nu, met het vloerdeel op de heup. Benen en schoenen krijgen die van M22. Onder de knie vervalt gewicht van het andere been. Er loopt geen rand van de ene naar de andere keuze (GEZIEN op D, E, F en G). Zonder vloergewicht aan de voet verandert er niets.
```bash
cd /c/Users/thijs/Projects/dortus-hq/organisatie/codex/team/rollen-2112/m49-bindkeuze-2312
bash draai.sh 5.3.0      # D, E, F, G, Knight, Xbot, Michelle, Fox; ongeveer 15 minuten (GOK)
bash draai.sh 4.2.23     # alleen na JA
```
**JA alleen als alles klopt** (exitcode 0; 1 = NEE, 2 = niet compleet). D, E, F, G: schoen, naad en enkel hooguit 10% rek of het maximum van de maker; rok op zijn plek van nu; geen nieuwe scheur boven 100% in huid of been; hooguit 1 rand slechter per 10 beter; hooguit 5 punten meer been door de rok; niets blijft op de vloer als de heup omhoog gaat. Knight, Xbot, Michelle, Fox: geen verandering. Daarna zelf de beelden bekijken.
- **Eerlijk:** de grens voor kleine rek in de huid en één piekmaat zijn ruimer dan bij M22, gekozen nadat ik die uitslag zag. Rok, schoen en scheuren zijn niet versoepeld.
- **Grootste risico's:** het been steekt door de rok, en de hurk. De bindtijd verdubbelt ongeveer. Alleen VRoid; E, F en G dragen dezelfde kleding.
- **Getest zonder Blender:** 27 controles goed met de Python van 5.3 en 4.2. Het hoofdscript zelf is alleen op schrijffouten nagekeken.

## 3. Is Click Bind meer dan de gratis route in een knop?
**Op VRoid is dat niet bewezen.** De gratis voxelroute gaf op D alle punten gewicht. De wijsvinger boog 40 tot 45 mm mee en de vinger ernaast 1 tot 3 mm (GEZIEN). "Alle 25.152 punten" en "vingers los" onderscheiden ons dus niet meer. Wat wij extra hebben: één klik, losse harde delen (KayKit: afwijking van 25 tot 33% naar 1 tot 4%, tegen onze eigen v0.1), hulpbotten overslaan en een posecontrole. Tegen de gratis route is dat niet gemeten.

**$14.99 is redelijk als prijs voor gemak**, met 30 dagen geld terug. Het is niet te verdedigen als "beter dan gratis". Niet verlagen: M15 vond geen teken dat de prijs de rem is. Verwacht weinig verkoop zolang het verschil niet te zien is.

**Wat een koper overtuigt:** (1) een loopje van dezelfde VRoid, gratis route naast Click Bind, met hele schoen en knie; (2) de uitslag van M27 op 20 figuren, ook waar gratis wint; (3) het aantal handelingen en minuten naast elkaar; (4) eerste beoordelingen.

## Nu doen (hoofdchat)
1. **Tekst eerst.** Site en Gumroad zeggen dat bij drie VRoids "the raised arm and bent knee followed the rig". Op de beelden van D, E en F klapt het bovenbeen in 0.2.3 plat bij een diepe kniebuiging. Voorstel, nog keuren: "In a deep knee bend the thigh collapsed and the shoe tore."
2. `draai.sh` draaien, daarna M27. JA: inbouwen als 0.2.5 en `breedte.sh` op alle figuren. NEE: schoen met rust laten.
3. Wint M27 niet op 12 van de 20, dan geen bouwtijd meer in Click Bind (regel van M15).
