# Nakeuring Click Joints Pro 1.2.31 (kandidaat n10), 25 december 2026, aparte keurder
Wat ik keurde: `/tmp/cj/pro-n10.zip` (sha256 begint met 9afd2a06), broncode commit 5e96974ea, naast de verkochte 1.2.30 en de vorige kandidaat n7. Alleen de punten M1, M2 en C1, en of de reparaties zelf iets stukmaken. Alles is gemeten op de computer. Er is niets geprint.

Akkoord: ja

Alle drie de moet-punten zijn opgelost. Geen nieuwe moet-punten.

## Per punt

| Punt | Opgelost | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| M1 Soldier, kruin van het hoofd | ja | feit | hoog op 5.3.1 |
| M2 Place joint op lange gladde staven | ja | feit | hoog |
| C1 uitleg bij vaste benen | ja | feit | hoog |

### M1
- **Soldier, 5.3.1.** STL's van de bouwer zelf nagemeten. In n7 was 17,9 cm3 weg op z 255 tot 300 mm; nu is er bij het hoofd niets weg. De doorsnede toont een heel hoofd (`/tmp/keurN/sold.png`). Wat nog weg is, zit in de buigruimte van de linkerelleboog en de knieen. De knieen zijn gelijk aan 1.2.30.
- **Aantal bij Soldier.** 3 gewrichten: linkerelleboog en twee knieen, met dezelfde hoeken als 1.2.30. n7 had er 4, maar met een kapot hoofd.
- **Gewone figuren verliezen niets, 5.3.1.** Acht figuren zelf gedraaid: Xbot 7, VRoid fem 9, readyplayer.me 5, Orion 7, Mixamo 7, Samba 6, Michelle 7, Victoria 8. Precies de aantallen uit keuring-A. Bij de zeven naast Victoria zijn ook de hoeken gelijk aan n7. Alle STL's zijn dicht, zonder overlap in rust.
- **Andere houdingen, 5.3.1.** Xbot zittend 7 om 7, in stap 6 tegen 5, armen gebogen 5 om 5 (n10 tegen 1.2.30). De nieuwe controle weigerde daar niets.
- **RobotExpressive, 5.3.1.** 4 gewrichten, met 1.2.30 geen. De ellebogen beloven 135 graden en botsen vanaf driekwart (12 cm3 op een heel dik model), zie kan-punt 4.
- **Blender 4.2.23.** readyplayer.me 5 om 5, VRoid fem 0 om 0, Soldier 0 om 0 (uitvoer bouwer), Xbot 2 tegen 3. Bij Xbot is de weigering terecht: 1.2.30 en n7 schaven daar 7,8 cm3 van de buik en 3,3 cm3 van de borst, en ook iets van gezicht en hielen (`/tmp/keurN/x42.png`). n10 laat het lijf heel, maar plaatst de twee ellebogen niet.

### M2
- **Willekeurige vormen.** Staaf, kegel, afgeronde staaf, ovaal en ribbel, 140 tot 800 mm lang, 16 tot 200 zijden, vaak scheef, met kogel, schouder en scharnier. 5.3.1: 120 proeven, 4.2.23: 100 proeven. Geen enkele weigering "Part of the model would disappear". De uitslag is per proef gelijk aan 1.2.30, ook het volume van de delen. (Bij een deel van de ovalen stond mijn cursor waarschijnlijk buiten het model; die tellen niet als bewijs.)
- **Vast rooster, 5.3.1.** 360 staven en kegels van 280 tot 900 mm met 28, 64 en 100 zijden: 291 geplaatst, 69 geweigerd als "Too thin", nul valse weigeringen. Op het deel dat ik ook met 1.2.30 draaide (120) is het gelijk: 98 en 22. Op 4.2.23 haalde dit rooster de tijd niet; tot daar ook geen valse weigering.
- **Laat de ruimere grens iets door?** Ik haalde zelf stukken uit deel A en liet `los_stuk.kwijt` oordelen. Bij 150 en 300 mm ziet hij nog steeds: een eind van 0,3 mm eraf, een rondom afgeschaafde laag vanaf 0,3 mm, en een hap van 0,6 mm diep en 8 mm breed. Nieuw doorgelaten: een laag van 0,15 mm rondom en een hap van 0,3 mm diep tot 15 mm breed. Bij 700 mm lengte is hij grover: een laag tot 0,45 mm en een hap van 8 mm breed komen erdoor. Echt verdwenen delen (een uiteinde, een groot brok) ziet hij in alle maten.

### C1
Echt venster, 1600 px breed, echte muis, cryptovoxels.glb op 30 cm, 5.3.1.
- **Knop Knee:** foutvenster op een regel, helemaal leesbaar: "The legs are joined near the feet, so this joint would hold both. Steps to open them: top of the Click Joints panel" (`s6.jpg`).
- **Paneel:** bovenaan een vak "The legs are joined" met vier stappen, geen afgekapte regel (`s8.jpg`). Ook de langere tekst voor broek en rok past (`b1c.png`; die zette ik zelf aan).
- **Figure from rig:** de statusbalk begint met "4 joints (legs are joined: steps at the top of the panel)" (`stc.jpg`). De uitleg staat nu een keer in de melding, daarna "the legs are joined here too".
- **Het advies werkt:** dijen 12 graden naar buiten, voeten terug, Make watertight, Figure from rig: 8 gewrichten in plaats van 4, en het vak is weg. Ctrl+Z haalt het vak ook weg.

### Maken de reparaties iets stuk?
- `toetsen_benen_vast`, `toetsen_lange_staaf`, `toetsen_beeldje_schaal` en `toetsen_rig` zelf gedraaid op 5.3.1: 0 fout.
- `los_stuk.nieuwe_brokken` (oude K1): proef 48 en 26 leverden in n7 een los brok, nu niet meer.
- Orion: twee losse brokjes van 31 en 32 mm3 in het hoofd die in n7 zaten, zijn weg.

## Moet
Geen.

## Kan (mag later)
1. **De stappen verdwijnen zodra je ze volgt.** Feit, hoog. Bij stap 2 kies je de rig, en dan is het vak weg en staat er "Not a mesh: click your model" (`posec.png`). Stap 3 en 4 moet je dan onthouden. `benen_vast.teken` kijkt alleen naar het gekozen mesh. Laat het vak ook zien als de rig van zo'n model gekozen is, en op het originele model. Dit is de nuttigste verbetering; geen moet, want het zijn vier korte stappen en 1.2.30 had geen uitleg.
2. **`rig.ver_weg` meet niet of het verlies ver weg is.** Feit, hoog. De maatcontrole kijkt naar de hele buitenmaat, ook vlak bij het gewricht. Een los been met een bobbel op de knie krijgt daardoor geen knie: 3 van 6 kunstmatige proeven die 1.2.30 wel plaatste (`losrig.py` 6, 8, 18), met het verdwenen punt 19 tot 24 mm van de snede. De bobbel gaat daar echt af, dus de weigering is te verdedigen. Op geen enkele figuur zag ik dit. Sla punten binnen `verlies.straal` over, of maak de reden duidelijker.
3. De grens in `los_stuk.kwijt` groeit met de lengte van het model. Een bovengrens van bijvoorbeeld 0,3 mm houdt hem scherp op grote modellen, als de lange staven dan nog slagen.
4. Twee beloofde buigingen kloppen niet helemaal. RobotExpressive: beide ellebogen botsen vanaf driekwart van 135 graden; niet vergeleken met n7. Xbot in stap: de rechterelleboog belooft 133 graden en botst aan het eind (2141 mm3). In n7 precies hetzelfde, dus niet van deze reparatie. 1.2.30 sloeg die elleboog over.
5. Op 4.2 duurt Figure from rig langer: Xbot 915 tegen 454 seconden. Gemeten terwijl er meer draaide, dus grof.
6. De rest van de oude lijst (C2 tot C5, K3, K4) heb ik niet opnieuw beoordeeld.

## Deel C: is het goed genoeg?
Geen nieuwe winkelbeelden, dus geen blinde test. Vergeleken met Cleave via het contactblad in de repo (`commercie/plaatsrij/hoofdbeeld-pro/contactblad-cleave.jpg`); het paneel van Cleave heb ik niet gezien. Winkel: https://superhivemarket.com

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Rustig paneel, de waarschuwing is leesbaar en staat op de goede plek. Geen 9: de stappen verdwijnen als je begint. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Hele figuren, dichte bestanden, 5 tot 9 gewrichten op acht figuren in 5.3.1. Soldier en 4.2 blijven mager. |
| Zou Thijs er trots op zijn? | 8 | Weigert liever dan dat hij iets stuk snijdt, en zegt nu hoe je het oplost. Dat advies werkt ook echt. |

## Niet gecontroleerd
- Soldier zelf opnieuw draaien; ik mat de STL's van de bouwer.
- Orion op 4.2.23 (afgebroken wegens tijd) en 4.5.9.
- Het venster op 4.2.23, Windows en macOS.
- De melding voor broek of rok op een echt model met een rok; alleen de tekst in het paneel.
- De hele testronde op GitHub. Doe die nog voor het uitbrengen.
- Printen, passing en sterkte.
