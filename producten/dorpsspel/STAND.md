# Waar de bouw is (26 december, 10:10)

Dag 19 ligt stil: eerst komt de gratis proef van dag 1 en 2 (keuze in de projectchat, 26 december). Dag 20 is niet begonnen.

**Dag 19 zit in de code, maar is niet af en niet gekeurd.** Bestanden: `src/59-w19-dag.js`, `src/39-werkdagen9s-en.js`, en aanpassingen in `57-dag-18.js`, `59-vlieger.js`, `59-dokter.js` (kamer overdag), `46-w1-zoek.js` ("That's odd" met plaatjes).

- Bekeken en goed: wakker worden bij de deur, het vel, de plaatjes, het sleuteltje en de laden, Kate en Piffle op het pad.
- Nog nooit gespeeld: praten met Mina en vliegeren, Wim die wakker wordt, de palen en het touw van Rita, Ted, Fenna in de roeiboot, het raam 's avonds, slapen, en de hele dag zonder nacht 9.
- Nog te maken: `test/vrij19.js`, de stappen van dag 19 in `test/taal.js`.
- Nog aan de schrijver melden: de sokkenregel is in tweeën geknipt.

Dag 14 tot en met 18 liggen bij de keurder. Reparaties daaruit komen na de proef.

## v55 (31 december): demo van 4 dagen afgemaakt
- Ketting: op dag 2 tot 4 pas open als iemand die je hielp een woord voor je doet; vanaf dag 5 vanzelf.
- Dag 1: Gloop zegt de vraag van de dag, uitleg van R, Kates optie over het hok werkt ook zonder briefje, bankje vraagt "Not yet / Yes" als je nog iets beloofde.
- Dag 2: na de deur van de herberg wijst Gloop naar Mina. Dag 3: na een onbekend stuk ligt het volgende stuk voor. Dag 4: het goede antwoord bij Bun werd ingehaald door een nieuw gesprek, hersteld; hint blijft bij een persoon; geen bankje of oude deken als hint tijdens een klus; luik: "The hand is still waiting for a bag."
- AI-testspelers (geen mensen), ronde 1: duidelijkheid 4/7/7/5. Ronde 2, na reparatie: 6/7/6/6, plezier 7/9/8/9. De laatste reparaties (hint bij klus, luik, oude dekenhint) zijn alleen met scripts getest.
- Nog zwak: veel lopen op dag 1 en 2, en dag 1 heeft klusjes die los van het raadsel voelen.
- Controles alleen gedraaid: dagboek, dag23, dag4 (ook demo), weten, open5, avondloop 1 tot 4, ronde17, ronde18.

## v54 (31 december): dag 1 en 4 duidelijker voor de demo
- Dag 4: Gloop zegt hardop wat de vraag van de dag is zodra Bun zijn broodjes heeft, en elke hint noemt die vraag. Bun bedankt voor zijn broodjes. Q-uitleg verdwijnt als de buik leeg is.
- Dag 1: vier zinnen die nergens op sloegen, en de hint "had je moeten opschrijven" noemt nu waar het over ging.
- Gloop schijnt sterker door daken en bomen heen (`src/40-spel.js`, na het tekenen van de wezens).
- `test/dagboek.js` (slapen): de haven is op dag 2 pas open als je bij de ketting staat, bewust anders.
- AI-speler: dag 4 (leuk 6, duidelijk 4, sfeer 9) tot in de nacht, dag 1 (6, 4, 8) tot de pompoenen. Allebei voor deze reparaties en niet uitgespeeld. Daarna niet opnieuw door een AI-speler gespeeld.

## v53 (31 december): dag 1 tot 5 na het spelen van Thijs, en een demo van 4 dagen
- De opmerkingen over dag 2 en 3 (kaars, keuzes in twee rijen, kaart van de velden, Ted en de deken, Q uitleg een keer, hints), Gloop weer zichtbaar achter dingen, grot in te lopen (`86-grot-in.js`, `87-zichtbaar.js`).
- Bakkersluik in dorpsstijl (`88-luikstijl.js`). Ketting bij de haven: hangt tot je erbij staat, dan haalt Hank hem weg; is Hank er niet, dan gaat hij vanzelf open.
- Hintzinnen van bewoners herschreven (dag 1 tot 4, Hank op dag 5). De knop "That's not true!" staat er alleen nog in een gesprek waarin iemand iets beweert dat in het dagboek past.
- Zeil in het pakhuis (dag 5) schuift echt opzij, drie kisten zichtbaar.
- Demo: `python3 build.py uit.html proef hoed vrijer open dag2 dag3 dag4 tot4`. Stopt na dag 4 met drie vragen; antwoorden blijven in de browser van de speler. De code van de latere dagen zit nog wel in het bestand.
- Proeven aangepast omdat het gedrag bewust anders is: `test/open5.js` en `test/dag4.js` lopen eerst tot de ketting, en `test/dag4.js` kent het einde van de demo.
- AI-speler: dag 2 (leuk 6, duidelijk 6), dag 3 (6, 5), dag 4 (6, 5, niet uitgespeeld). Open: Gloop deels achter daken, Bun bedankt niet voor zijn broodjes, menu's met ongelijke knoppen, hintballon blijft lang staan.

## v52 (30 december): dag 23, 28 en 29 duidelijker

- Bakkerij: vanaf dag 7 lag het slapende hoofd van Bun (oude nacht 2) op de tafel. Weg (`40-spel.js`, regel 440).
- Dag 23: het kloppen is in beeld (het beeld zoomt uit tot het raam), Gloop zegt bij stil licht of een geul rustig wordt, bord bij het slotbeeld, hint na de rondvraag. AI-speler ervoor 7/6/9/8. Reparaties alleen met scripts getest.
- Dag 28: letters tellen mee (x van 11), eerste E bij het spandoek kiest niet meer per ongeluk, balkje bij Otis, beeld schuift omhoog bij gesprekken. AI-speler ervoor 7/5/9/7, erna 7/7/9/8.
- Dag 29: bord en hint per stap van de nacht. AI-speler ervoor 7/6/8/8, haalde het slot net niet binnen 160 opdrachten. Reparaties alleen met scripts getest.
- Poppetjes in close-up hebben hun pet op (`D.metpet` in 59-w24-dragen.js).
- Kaart: iemand telt pas bij een plek als hij er echt dichtbij staat; Mina doet vanaf dag 20 mee.
- Testwijziging: open28 verwacht nu dat de eerste E bij het spandoek nog niets ophangt.
- `test/plattegrond.js`: de 3 fouten komen doordat de test bij een oudere uitvoering hoort. In het spel nagekeken op dag 26 en 31: kaart vanuit het boekje en 's avonds werkt.
- Open: middag van dag 23 en 25 is mager, Gloop verdwijnt soms achter huizen, schrijver heeft de nieuwe zinnen niet gelezen.

## v51 (30 december): dag 25, 26, 30 en 31 nagespeeld, en een kaart die klopt

- Kaart: vanaf dag 4 staat iedereen waar hij die dag buiten is (`vandaag()` in `68-plattegrond.js`, via `mod.dagplek` uit 59-w14-0basis.js), bordje "River path" erbij, bordjes over elkaar schuiven opzij.
- Dag 25: E is vasthouden in plaats van aan en uit, stippellijn waar je rug hoort, het knopje zegt wat nu slim is, teller bij Mina, kortere stiltes in nacht 12. AI-speler ervoor 6/5/8/7, erna 7/7/9/8 (plezier, duidelijkheid, sfeer, volgende dag). Daarna alleen nog de stippellijn altijd zichtbaar gemaakt.
- Dag 26: rondvragen geeft een spoor, hints per persoon, Sal reageert op de kaars. AI-speler 5/4/8/6, erna 6/6/9/6.
- Dag 30: AI-speler 7/6/8/8 (was 6/5/7/6). Dag 31: 6/6/8, slot 7 (was 6/5/8/6). De reparaties daarna zijn alleen met scripts getest.
- Dag 22: touw heel, Dag 24: stoel naast de tafel.
- Bekend: `test/plattegrond.js` heeft 3 fouten die er bij v50 ook al waren (boekje naar kaart, avond, hol).
- Open: middag van dag 25 is mager, dag 23, 28 en 29 hebben nog duidelijkheid 5.

## v50 (30 december): dag 22, 30 en 31 duidelijker

- Dag 22: Fenna, Joe, Kate en Vera staan nu langs de rivier (was haven en overal). Gele vlag bij elke roepplek, teller op het bord, teller bij het duwen, bank aan de rivier begint de avond ook daar, uitleg op het bord bij de lantaarn, na de lantaarn sta je dicht bij het dorp. AI-speler: plezier 7 (was 5), duidelijkheid 6 (was 3), sfeer 9, volgende dag 7 (was 6). Die speler haalde het slotscherm net niet binnen 170 opdrachten, wel het hele verhaal. Daarna nog aangepast (hint naar het zuiden, Vera uit het riet, plek na de lantaarn): alleen met scripts getest.
- Dag 30: kloppen gaat voor bij de deur, water lekt pas bij hardlopen en het bord toont hoeveel er over is, hintballon boven Gloop. Alleen met scripts getest.
- Dag 31: terugblik voor de laatste vraag, blik naar de rand van het licht, lege stoel telt ook, einde a duidelijker, onderschrift bij de steentjes. Alleen met scripts getest.
- Gedeeld: 59-w14-0basis.js waar() gebruikt niet meer de oude plek van iemand in een ander gebied. Avonden 14 tot 30 nagelopen: goed.
- Open: touw op dag 22 is in losse stukken getekend, Gloop verdwijnt achter rots, was en huizen, dag 30 en 31 nog eens door een AI-speler.

## v49 (30 december): dag 1 tot en met 31, het eerste deel is rond
Nieuw: `src/59-w31-0feest.js` (D.feest: het feest van opzij, moet voor 59-w31-dag.js laden), `src/59-w31-dag.js` (D.vrij31, naam 'eenendertig'), zinnen in `src/39-werkdagen9ze-en.js`, hints in `proef/open/39-(38 z's)-dag31-en.js` en `99v-dag-31.js`.
Build "D v49": zelfde opdracht als v48 met dag31 erbij. Test: `test/open31.js` (dag, buik, a, b, c). v48 blijft staan.
Wie helpt telt mee: `S.vrij.hielp` (bij elk hartje), `d28_hielp`, `d27_lied` en elke `zag.<id>werkklaar`. De steentjes van elke avond komen uit `D.speur.nu().stenen`. Halverwege herladen gaat verder via `S.vrij.eenendertig.feest.deel`.
Blijft voor later: `S.keus.d31_einde` (a, b, c), `d31_wie`, `d31_stemmen`, `d31_blijft` (1 of 0), `d31_lach`.
Weggelaten uit het plan: wie je van de zeven nooit hielp staat die middag niet te sjouwen. Bij de steentjes staat het nummer van de dag, de eerste speler snapte het zonder nummer niet.
AI-speler op dag 31 tot het slot: plezier 5, duidelijkheid 5, sfeer 8, slot 6. Hij sloeg door doordrukken op E het neerleggen over. Daarna: eerst lopen en navragen, duidelijker afloop, minder wachten, betere tekeningen van het pak en de hoed. Dat is alleen met scripts nagespeeld. Geluid niet gehoord.
Nog open: PAPIER punt 3 (dag 18, zelf het prentje kiezen bij Fenna), de schrijver heeft de toegevoegde zinnen van dag 6 tot en met 31 nog niet nagelezen, en niemand speelde alle dagen achter elkaar: de speelduur is dus niet gemeten.

## v48 (30 december): dag 1 tot en met 30, met de avond in het bos
Nieuw: `src/59-w29-bos.js` (D.bos: schermen 'brug' en 'bos', en D.wie30: het vak wie, waarmee, waarom), `src/59-w30-dag.js` (D.vrij30, naam 'dertig'), zinnen in `src/39-werkdagen9zd-en.js`, hints en vragen in `proef/open/39-(37 z's)-dag30-en.js` en `99u-dag-30.js`.
Build "D v48": zelfde opdracht als v47 met dag30 erbij. Test: `test/open30.js` (over, dag, avond, rest). v47 blijft staan.
Zonder nacht 15 is er geen stempel: dag 30 begint dan in fase 'geen' en komt terug tot je die nacht deed. Niet het bos in geweest: morgen is het weer dag 30, met wat al klaar was (`D.over30`). `mod.slaap` mag nu per dag vervangen worden (59-w14-0basis.js).
Voor dag 31: `S.keus.d30_wie` (JSON: wie, waarmee, waarom), `d30_klont` (spijt, grap, niets), `S.vrij.dertig.zag.pan`, `n15_hoed`, `n15_teun`, `d28_doek` (nog te veranderen bij de lampen). PAPIER punt 1 is klaar (het vak). Punt 2 is klaar: Dot op dag 6 en Riek op dag 8.
AI-speler op dag 30 tot het slot: plezier 6, duidelijkheid 5, sfeer 7, volgende dag 6. Daarna: kortere wegen, bos en brug mooier getekend, dagboek open bij het vak, duidelijkere borden. Dat is alleen met scripts nagespeeld. Geluid niet gehoord.
Let op: roep `nu()` van een dag nooit aan buiten die dag. De tekst te_vroeg deed dat bij het laden en maakte S.vrij.dertig al op het titelscherm.

## v47 (30 december): dag 1 tot en met 29, met nacht 15
Nieuw: `src/59-w28-laden.js` (D.laden: schermen 'stamp', 'wip', 'tafel', 'nacht'), `src/59-w29-dag.js` (D.vrij29, naam 'negenentwintig'), zinnen in `src/39-werkdagen9zc-en.js`, hints en vragen in `proef/open/39-(36 z's)-dag29-en.js` en `99t-dag-29.js`. `D.handschrift` komt uit 59-dictee.js.
Build "D v47": zelfde opdracht als v46 met dag29 erbij. Test: `test/open29.js` (over, dag, nacht, stil, rest). v46 blijft staan.
Voor dag 30: `S.keus.n15_teun` (blijf, waarom, stil), `n15_brief` (open, dicht, terug), `n15_hoed` (aambeeld, put); de nacht mag wachten via D.NACHTLIJST. PAPIER punt 1 zit in VRIJE-DAG-30.md deel 3b. Het spandoek is op dag 29 niet te verhangen, dat moet op dag 30 wel weer kunnen. De zin van Dot over het feest dat opschuift (`vrij29.schuift`) is nog niet gebruikt.
AI-speler op dag 29 tot het slot: plezier 7, duidelijkheid 5, sfeer 9, volgende dag 7. Daarna gerepareerd (raam van de smidse, brieven blijven langer staan, tellers op het bord), dat is alleen met scripts nagespeeld. Geluid niet gehoord.

## v46 (30 december): dag 1 tot en met 28

Dag 28 in `src/59-w28-dag.js`, de twee schermen (letters leggen, jij bent de lijn) in `src/59-w27-doek.js` (`D.doek`), zinnen in `src/39-werkdagen9zb-en.js`, vragen en hints in `proef/open/99s-dag-28.js`. PAPIER punt 8 is klaar: een vak voor GOOD met twee takken.
Build "D v46": zelfde opdracht als v45 met dag28 erbij. Test: `test/open28.js` (over, dag, rest). v45 blijft staan.
Het spandoek hangt tussen de twee lampen bij het raadhuis (in het plan: raadhuis tot herberg, dat is in het dorp te ver uit elkaar om te lezen).
Een AI-speler speelde dag 28 tot en met de slotkaart: plezier 7, duidelijkheid 5, sfeer 9, zin in morgen 8. Daarna gerepareerd: bekeken letters verdwijnen, het bord toont welke je al hebt, letters die achter een boom lagen zijn verplaatst, bij Otis houd je gewoon E vast en dat staat erbij, het bord zegt hoe je iemand vindt om te helpen. Alleen met scripts nagespeeld. Geluid niet gehoord. De toegevoegde zinnen (onderaan 9zb en in dag28-en) zijn nog niet nagelezen door de schrijver.
Voor dag 29 en 30: `S.keus.d28_doek` ('luck', 'bye', 'niets', moet nog te verhangen zijn tot de avond van dag 30), `d28_hielp` (namen met komma's), `d28_vera` ('grot', 'leeg', alleen als er op dag 7 geen regel kwam). Wat er op het plein staat (tafel, stoelen, potten, kist, boek) staat in `S.vrij.achtentwintig`; wat de speler oversloeg, zetten ze zelf neer.

## v45 (30 december): dag 1 tot en met 27

Dag 27 in `src/59-w27-dag.js`, de vier schermen (stembus, boon, lied, steentje) in `src/59-w26-stembus.js` (`D.stembus`), zinnen in `src/39-werkdagen9za-en.js`, vragen en hints in `proef/open/99r-dag-27.js`.
Build "D v45": zelfde opdracht als v44 met dag27 erbij. Test: `test/open27.js` (over, dag, keus, lui). v44 blijft staan.
Een AI-speler speelde dag 27 tot en met de slotkaart: plezier 7, duidelijkheid 6, sfeer 9, zin in morgen 8. Hij bleef lang hangen bij de kar. Daarna gerepareerd: gewoon tegen de achterkant aan lopen duwt, Cora trekt voorop (en verbergt Gloop niet meer), bordje en hint noemen kant en richting, de rij loopt sneller, bonen lijken op bonen, bij het hol gaat de deur voor op de hond. Alleen met scripts nagespeeld. Geluid niet gehoord. De toegevoegde zinnen (onderaan 9za en in dag27-en) zijn nog niet nagelezen door de schrijver.
Voor dag 28: `S.keus.d27_prijs` ('eerlijk', 'niets', 'mina'), `S.keus.d27_lied` ('hoog', 'laag', 'in'), `D.LOS.vrij27_EN.bordniets` (bord op de ochtend van dag 28 bij 'niets'), `D.GESPREK.vrij27.d28riek` en `.d28ivo` als `S.vrij.zevenentwintig.zag.riek` / `.ivo`. De soepzin van Sal op avonden na dag 27 staat nog alleen in dag 27.

## v44 (30 december): dag 1 tot en met 26

Dag 26 in `src/59-w26-dag.js`, de ochtend op de brug in `src/59-w24-dragen.js` ('ochtend', de speler drukt niets in: PAPIER punt 6 is klaar), zinnen in `src/39-werkdagen9z-en.js`, vragen en hints in `proef/open/99q-dag-26.js`.
Build "D v44": zelfde opdracht als v43 met dag26 erbij. Test: `test/open26.js` (over, dag, keus, lui). v43 blijft staan. Nacht 12 eindigt nu met "doze off" in plaats van "get up", want je ligt er de volgende ochtend nog.
Een AI-speler speelde dag 26 tot en met de slotkaart: plezier 6, duidelijkheid 5, sfeer 9, zin in morgen 7. Daarna gerepareerd: bij Kate kun je eerst rondvragen, een extra aanwijzing die past bij de stappen van gisteren, "that pan", de vraag blijft in het boekje, Sal gaat overdag terug naar de herberg en zit zichtbaar aan tafel. Alleen met scripts nagespeeld. Geluid niet gehoord. De toegevoegde zinnen (onderaan 9z en in dag26-en) zijn nog niet nagelezen door de schrijver.
Geen vanzelf openend "That's odd": de vergelijking van de twee kaarsen zit op het stompje bij de brug, alleen als je er zelf naar kijkt.
Voor dag 27: `S.keus.d26_wie` ('prul', 'hoogwater', 'niets') en `D.GESPREK.vrij26.prul.gezegd` / `.hoogwater` zijn voor de ochtend van dag 27 op het plein en staan er nog niet in. `S.keus.d26_zout` met `D.GESPREK.vrij26.soepna`: Sal, elke avond een keer. Nacht 12 overgeslagen: elke ochtend "Bigger nail."

## v43 (30 december): dag 1 tot en met 25, met nacht 12

Dag 25 in `src/59-w25-dag.js`, het dragen (dag en nacht) in `src/59-w24-dragen.js` (`D.dragen`), zinnen in `src/39-werkdagen9y-en.js`, vragen en hints in `proef/open/99p-dag-25.js`.
Build "D v43": zelfde opdracht als v42 met dag25 erbij. Test: `test/open25.js` (over, dag, mis, lui). v42 blijft staan.
Een AI-speler speelde dag 25 tot en met de slotkaart: plezier 6, duidelijkheid 5, sfeer 9, zin in morgen 8. Daarna gerepareerd: knop en bordje noemen nu dezelfde toets (Shift, Space), een rechte rug loopt sneller, twee stiltes in de nacht korter, label niet meer over het gezicht, geen uitroepteken in beeld tijdens het dragen. Die reparaties zijn alleen met scripts nagespeeld. Geluid niet gehoord.
Goed om te weten: na nacht 12 slaapt Gloop meteen, zonder de vraag "wie verdenk je". Laden midden in de nacht begint weer bij hetzelfde stuk van de nacht. De toegevoegde zinnen (onderaan 9y en in dag25-en) zijn nog niet nagelezen door de schrijver.
Voor dag 26: `S.keus.n12_prul` ('gedragen', 'gevallen', 'gesproken'), `n12_kaars` ('uit'), `S.vrij.vijfentwintig.nacht`, en `V.spijker` als nacht 12 is overgeslagen.

## v42 (30 december): dag 1 tot en met 24

Build "D v42": zelfde opdracht als v41 met dag24 erbij. Test: `test/open24.js` (dag, fout, lui, open, over). v41 blijft staan.
- Nieuw: `src/59-w24-dag.js`, `src/59-w23-kaarsen.js` (`D.dompelen`; `D.kaarsen` was al van dag 1), `src/39-werkdagen9x-en.js`, `proef/open/99o-dag-24.js`, `proef/open/39-(31 z's)-dag24-en.js`.
- Voor dag 25: `S.vrij.vierentwintig.kaars` moet 1 zijn voor nacht 12 opengaat (staat in D.NACHTLIJST). Heeft iemand Sal pas 's avonds gesproken, dan moet `D.vrij24.kijk()` bij de brug op dag 25 nog kunnen. Plank vier ligt er (dingen `v24plank`).
- AI-speler: hele dag tot en met slapen. Plezier 7, duidelijk 6, sfeer 9, volgende dag 8. Daarna: teller voor de lagen, uitleg bij plakken, tekst bij het lege briefje, briefje na het nadenken, Bun krijgt zijn muts terug. Die laatste punten zijn alleen met scripts nagespeeld.
- Niet gedaan: geluid gehoord, toegevoegde zinnen door de schrijver laten nalezen, alle dagen achter elkaar.

## v41 (30 december): dag 1 tot en met 23, met nacht 11

Build "D v41": zelfde opdracht als v40 met dag23 erbij. Test: `test/open23.js` (dag, lui, geulen, over). v40 blijft staan.

- De dag en de avond: `src/59-w23-dag.js`. Het water en de overkant: `src/59-n11-water.js`. De lantaarn (`src/59-lichtpad.js`) kan nu op elke paal staan (`lamp`, `kijk`).
- Het klusje van Ted en Hank uit het plan is bewust weggelaten (PAPIER-DAG12-31.md: deze dag mag rustig).
- Een AI-speler speelde hem uit tot en met slapen: sfeer 9, plezier 7, duidelijkheid 5, volgende dag 7. Daarna aangepast: toetsen op het bord bij de lantaarn, de golven van de hond vallen stil als je kijkt, een korte tik kiest ook bij de schaduwen, en een schuurtje aan de overkant (het leek op een galg). Daarna alleen met scripts nagespeeld. Geluid is niet beluisterd.
- Los eindje: `D.inzoom` werkt alleen binnen het beeld rond Gloop, dus bij een vast beeld gaat hij onzichtbaar mee.
- De toegevoegde zinnen (onderaan `39-werkdagen9w-en.js` en in `39-z...-dag23-en.js`) zijn nog niet door de schrijver gelezen.

## v40 (30 december): dag 1 tot en met 22

Build "D v40": zelfde opdracht als v39 met dag22 erbij. Test: `test/open22.js` (dag, lui, dorp). v39 blijft staan.
- Nieuw: `src/59-w22-dag.js`, `src/59-lichtpad.js` (boot, baan door het kroos, Gloop als glas; ook voor nacht 11), `src/39-werkdagen9v-en.js`, `proef/open/99m-dag-22.js` met zijn zinnen. De toegevoegde zinnen heeft de schrijver nog niet nagelezen.
- Het gebied langs de rivier (`jaagpad`) gaat op dag 22 open en blijft open. `D.rivier.boot` moet gemaakt zijn voor het tekenen begint (`maakboten`), anders staat Fenna te laag.
- Hersteld: wie 's avonds van de rivier naar huis liep werd teruggezet (`25-reizen.js`, `net`). In de haven werd je 's avonds naar huis gestuurd als je net binnen was en naar links stapte (`99z-avondloop.js`, `diep`), dat zat er al sinds minstens v32 in.
- Gedraaid: open22, open21 dag en zonder, open20 dag, open19 dag, open5, avondloop, dag23 (start, thijs), dagboek (verhaal). Niet alle proeven samen. AI-speler: duidelijkheid 4, plezier 6, sfeer 9, zin in morgen 7. Die liep vast op de weg naar huis; daarna hersteld en alleen met scripts nagespeeld. Geluid niet gehoord.

## 30 december: versie 39, met dag 21
Build "D v39": `python3 build.py uit.html proef hoed vrijer open dag2 ... dag21`. Test: `test/open21.js` (dag, houd, zonder, dorp). v38 blijft staan.
De dag: `src/59-w21-dag.js`, `src/39-werkdagen9u-en.js`, `proef/open/99l-dag-21.js`, vragen en hints in `proef/open/39-(28 z's)-dag21-en.js` (nog niet door de schrijver nagelezen).
Basis: 's avonds wordt eerst de open nacht van gisteren aangeboden, dan pas oudere. Tests: zet `D.TOT` opnieuw na herladen, anders loopt het spel door naar de volgende dag.
Een AI-speler speelde heel dag 21 (niet: blaadjes houden, akkers, haven). Daarna gemaakt en alleen door scripts nagelopen: plek van Bun bij de school, twee hints, een zin van Bun. Bewust niet de hele reeks van 21 suites gedraaid. Geluid niet gehoord.
Open: na het gesprek met Ada staat ze meteen klaar met de gewone vragen; van een bankje op de heuvel sta je 's avonds zonder uitleg bij de herberg.

## 30 december: versie 38, met dag 20 en nacht 10
Build "D v38": `python3 build.py uit.html proef hoed vrijer open dag2 ... dag20`. Test: `test/open20.js` (dag, dicht, zonder, dorp). v37 blijft staan om op terug te vallen.
- Vorm: `src/59-w20-dag.js` (de dag), `58-nacht-10.js` en `59-dictee.js` (de nacht, nu ook Engels), `proef/open/99k-dag-20.js`, zinnen in `39-werkdagen9t-en.js` (van de schrijver) en `39-(27 z's)-dag20-en.js` (nieuw, nog niet nagelezen). Dag 21 krijgt 28 z's.
- De nacht stond nog op plekken van de oude, kleine kaart. Rechtgezet, net als twee affiches die achter een dak en in de bomen stonden.
- Kamers staan op een breed scherm dichterbij (480 breed): wat aan de rand hangt valt buiten beeld. `D.inzoom` in `58-nacht-10.js` lost dat hier op. Kijk bij elke nieuwe kamer ook op 1280 bij 720.
- Een AI-speler speelde tot halverwege de nacht (duidelijk 7, leuk 8, nieuwsgierig 8) en stopte op zijn limiet. Daarna gemaakt: de hoed in beeld en voor het raam, duidelijkere krijtstrepen, twee zinnen. Het einde van de nacht is alleen met scripts gespeeld.
- Getest met scripts: open20 (vier proeven), open19, 18, 16, 14 en 12 dag, avondloop 18, 19 en 20, twee van de 21 proeven van dag 1 tot en met 3. De volle 21 niet opnieuw. Geluid niet gehoord.
- Open: `test/nacht10.js` gebruikt nog de oude plekken. Dat alle drie de affiches dicht het dictee tegenhoudt, staat alleen in de hint.

## 30 december: versie 37, met dag 19
Build "D v37": `python3 build.py uit.html proef hoed vrijer open dag2 ... dag19`. Test: `test/open19.js` (dag, fout, zonder, dorp). v36 blijft staan om op terug te vallen. De regels bovenaan dit bestand over dag 19 van 26 december zijn hiermee oud.
- Vorm: `proef/open/99j-dag-19.js`, zinnen in `39-zzzzzzzzzzzzzzzzzzzzzzzzzz-dag19-en.js` (26 z's, dag 20 krijgt er 27). Een rustdag zonder raadsel. `D.TOT` in een test zorgt dat een dag niet doorloopt naar de volgende.
- De nacht van dag 18 met alle goede antwoorden is nagespeeld met een script (`test/dokter-goed.js`): klopt.
- Gemaakt: mensen verdwijnen niet meer voor je neus na hun gesprek (`houd` in `59-w19-dag.js`), de harde rand na het vliegeren, "Morning" in de middag, de knop bij het raam pas dichtbij.
- Een AI-speler speelde de hele dag uit (duidelijk 6, leuk 7, nieuwsgierig 6), maar niet het klusje bij Rita, Ted en Fenna. Daarna gemaakt: sluitknop bij het kaartje, "Hold S" bij de vlieger, hints naar Kate. Na de reparaties niet opnieuw door een AI-speler gespeeld.
- Getest met scripts: open19 (vier proeven), open18 (dag, lui), open17, open14 en open10 dag, avondloop 18 en 19, en vier van de 21 proeven van dag 1 tot en met 3. De volle 21 zijn niet opnieuw gedraaid. Geluid niet gehoord.
- Open: de speler vond de middag wat doelloos en de wandeling lang. Nieuwe zinnen niet nagelezen door de schrijver.

## 30 december: versie 36, met dag 18
- Dag 18 zit erin. Bestand: `blame-the-slime-dag-1-tot-18-v36.html`.
- Anders dan het plan: de schoorsteen is eruit (de dag was te vol). Na de nacht zoekt de speler zelf wat erbij hoort, met gewone antwoorden in plaats van een kaart die vanzelf opent (die wilde Thijs niet). Het bankje brengt je 's avonds meteen naar de heuvel.
- Een AI-speler speelde de dag en het begin van de nacht, tot de eerste patient (duidelijk 6, leuk 7, nieuwsgierig 7). Daarna gerepareerd: een Nederlands knopje, de hint in de lege kamer, uitleg na de hoed. De rest van de nacht is alleen met een script doorlopen dat niets onderzoekt: de goede uitkomst per patient is in deze versie niet nagespeeld.
- Getest met scripts: open18 (drie proeven), de 21 proeven van alle dagen, open17 dag en zonder, open16 dag, avondloop 17 en 18. Geluid niet gehoord.
- Nog te doen: de schrijver heeft de nieuwe zinnen van dag 6 tot en met 18 niet nagelezen.

## 30 december: versie 35, met dag 17
- Dag 17 zit erin. Bestand: `blame-the-slime-dag-1-tot-17-v35.html`.
- Een AI-speler speelde alleen de dag, niet de avond (duidelijk 4, leuk 6, nieuwsgierig 6). Daarna gerepareerd: de regel van de trap staat in beeld met de kleur erbij, het bankje bij de herberg werkt (alle dagen vanaf 16, avond begint daar), hints wisselen niet meer tussen twee mensen, het vraagteken boven Ivo staat uitgelegd. Na de reparaties is er niet opnieuw door een AI-speler gespeeld.
- Getest met scripts: open17 (vijf proeven), de 21 proeven van alle dagen (kipvraag liep samen vast en was los goed), open15 en open16 dag, avondloop 16 en 17. Geluid niet gehoord.

## 30 december: versie 34, met dag 16
Build "D v34": `python3 build.py uit.html proef hoed vrijer open dag2 ... dag16`. Test: `test/open16.js` (dag, leeg, lui). v33 blijft staan om op terug te vallen.
Vorm: `proef/open/99g-dag-16.js`, zinnen in `39-zzzzzzzzzzzzzzzzzzzzzzz-dag16-en.js` (23 z's, dag 17 krijgt er 24).
Fout gevonden en gemaakt: toets N (geef een naam) zette in de zoekploeg het geluid uit (`68-plattegrond.js`). Verstoppen kon niet als je er al helemaal achter stond.
Na de AI-speler gemaakt: regels van de nacht staan er voor je ze nodig hebt, met lege handen mag je alsnog spullen halen, drie keer mis bij het meeademen is niet meer helemaal opnieuw kruipen, stippellijn bij elke sprong.
Gespeeld door een AI-speler: de dag tot de tweede lantaarn (daarna overgeslagen) en de hele nacht, voor de reparaties. Daarna alleen scripts en beeld. Geluid niet gehoord.
Open: in dag 17 moet nog een kaartje in het boekje over het briefje dat Kate dichtvouwde (`D.RAAR.laatste`, in versie D niet te zien). Meeademen na drie keer mis heeft geen eigen test. Nieuwe zinnen niet nagelezen door de schrijver. Er staat "Morning" terwijl het nog donker is na de nacht.

## 30 december: versie 33, met dag 15
Build "D v33": `python3 build.py uit.html proef hoed vrijer open dag2 ... dag15`. Test: `test/open15.js` (dag, beker, sliep). v32 blijft staan om op terug te vallen.
Na de AI-speler gemaakt: Gloop hangt lager en dus in beeld, eigen boot op de kaart in de mist, knop Hint (H) op het water, de vraag blijft staan bij de antwoorden, geluiden vallen niet meer onder de kaart, uitleg bij de drie oogjes.
Fout gevonden en gemaakt: dag 15 gebruikte dezelfde klusnaam (`pont`) als dag 14, waardoor de vraag over de geit weg was. Nu `vaar`. Les: namen in `Y.knop` en `V.KLUS` gelden voor alle dagen samen.
Gespeeld door een AI-speler: de nacht en de ochtend, voor de reparaties. De middag, de avond en het slapen alleen door scripts. Geluid niet gehoord.
Open: roeien in de mist vroeg de AI-speler ongeveer 100 beurten (door een mens nog niet geprobeerd), het bankje bij de herberg doet niets, nieuwe zinnen niet nagelezen door de schrijver.

## 30 december: versie 32, met dag 14
Build "D v32": `python3 build.py uit.html proef hoed vrijer open dag2 ... dag14`. Test: `test/open14.js` (proeven dag en lui). v31 blijft staan om op terug te vallen.
De haak voor versie D zit vanaf nu in `src/59-w14-0basis.js`, voor alle dagen vanaf 14 tegelijk. Per dag blijft over: `99?-dag-N.js`, een zinnenbestand en een test.
Na de AI-speler gemaakt: rand om het gat die groen wordt als de plank recht hangt, uitleg bij roeien en lostrekken op het bord, Hint en Pause in de boot, klusjes pas in de hint na de hoofdzaak, bankje zegt wat je nog kunt doen, avond begint bij het bankje dat je koos.
Gespeeld door een AI-speler: de hele dag tot en met slapen, voor die reparaties. De reparaties zijn alleen door scripts en op beeld nagekeken. Geluid niet gehoord.
Open: roeien vroeg de AI-speler 65 beurten (door een mens nog niet geprobeerd), mist als streepjes over het beeld, geen "hier ben jij" gezien op de kaart, de nieuwe zinnen heeft de schrijver nog niet gelezen.

## Versie 31 (30 december, dag 13)
- Dag 13 in de vorm van dag 2 tot en met 12: `proef/open/99d-dag-13.js`, zinnen in `39-zzzzzzzzzzzzzzzzzzzz-dag13-en.js` (20 z's), haken in `src/59-w13-dag.js`. De vraag van de dag: wat vergeet iedereen altijd? Bouwen: zoals versie 30, met `dag13` erachter.
- In de ochtend staan de mouw (`d13mouw`) en `D.VERDACHT12` in het boekje, zonder melding, alleen als nacht 6 gespeeld is.
- Bewust anders dan het ontwerp: het slijm van dag 1 krijgt geen plaatje in het boekje. In dag 1 tot en met 3 komen geen extra vroege sporen.
- Een AI-speler speelde tot en met de molen (150 opdrachten), niet de middag, de avond en het slapen. Daarna aangepast: bij het tellen staat er wie Kates moeder is, de uitslag bij de deur blijft staan, de eerste hint zegt welk huis. Dat is alleen met vaste tests nagespeeld.
- Avondloop dag 13: hooguit 11,9 seconden (bankje naar het hek), net binnen de grens.
- Getest: open13 (dag, sliep, zweeg, zonder), open12 dag en lui, open8, open10 en open11 dag, open10 inhaal, avondloop 12 en 13, het vaste rondje van 21 (kipvraag los). open12 mag nu doorlopen naar dag 13, dat is de bedoeling.
- Open: nieuwe zinnen niet nagelezen door de schrijver, geluid niet beluisterd, het sturen van de zakken is door een mens nog niet geprobeerd.

## Versie 30 (29 december, dag 12 en kortere avonden)
- **Regel voor elke avond, ook de dagen die nog komen:** hooguit 12 seconden achter elkaar leeg lopen. Staat in `proef/open/99z-avondloop.js` (hooibaal op de akkers om op te wachten, over de rand meteen vlak bij je doel, meteen in het goede gebied als je dat op het bankje koos). Nieuwe dag: zet `vNvrij` in `DAG`, een rij in `RIT` van `test/avondloop.js`, en draai die test. Gemeten: was tot 41 seconden, nu hooguit 11,4.
- Dag 10: drie rondes Crows in plaats van vier, Kate halen gaat via een keuze, duidelijkere hoedzin, pijl van de stoel klopt.
- Dag 12 in de vorm van dag 2 tot en met 11: `proef/open/99c-dag-12.js`, zinnen in `39-zzzzzzzzzzzzzzzzzzz-dag12-en.js`, haken in `src/59-w12-dag.js`. De vraag van de dag: wat droomt iedereen? Bouwen: zoals versie 29, met `dag12` erachter.
- Na een AI-speler die dag 12 helemaal uitspeelde (137 opdrachten): H werkt nu ook in het dekenscherm en na drie keer frisse lucht komt er vanzelf hulp, Gloop zegt waarom hij buiten staat als hij op Rita drupte, na de droom sta je meteen bij je hol, de bloemen vragen drie keer E in plaats van zes. Dat is daarna alleen met vaste tests nagespeeld.
- Na de laatste lap blijft het stil: geen boekje, geen zin. De tekening en de vraag boven de verdachten (`D.VERDACHT12`, `D.BOEK.n6_EN`) horen bij de ochtend van dag 13 en staan er nog NIET in.
- Getest: open12 (dag, lui, drup, stilkaat), open5 tot en met open11 dag, inhalen op 8, 10 en 11, avondloop, het vaste rondje van 21 (kipvraag los).
- Open: de nieuwe zinnen zijn niet nagelezen door de schrijver, geluid niet beluisterd, `d12zak` (derde zak bij de molen) niet gebruikt omdat hij niet getekend is.

## Versie 29 (29 december, dag 11)
- Dag 11 in de vorm van dag 2 tot en met 10: `proef/open/99b-dag-11.js`, zinnen in `39-zzzzzzzzzzzzzzzzzz-dag11-en.js`, haken in `src/59-w11-dag.js`. Nieuw: rondvragen over de eerste rij en over het vat, en kolen vangen bij Ivo. Het bouwen: zoals versie 28, met `dag11` erachter.
- Een lege zin gerepareerd: wie bij een klus van dag 6 tot en met 10 eerst "Maybe later" koos en terugkwam, zag geen vraag. Staat in `D.OPEN_EN.nogeens`; zet daar bij elke nieuwe klus een zin bij.
- Een AI-speler speelde de dag tot en met het kaarten, niet tot het slotscherm. Daarna aangepast: Bun loopt niet meer voor Gloop langs, geen muts tot Kate erover begint, een zin zodra het avond is. Dat laatste is alleen met vaste tests nagespeeld. Geluid niet beluisterd.
- Getest: open11 (dag, lui, inhaal), open10 dag en inhaal, open6 tot en met open9 dag, het vaste rondje van 21. In open10 mag het nu ook doorlopen naar dag 11, dat is de bedoeling.
- Open: 's avonds is het ver lopen van de akkers naar het bankje. De nieuwe zinnen zijn niet nagelezen door de schrijver. Volgende dag: `99c-dag-12.js`, zinnenbestand met nog een z.

## Versie 28 (29 december, dag 10)
- Dag 10 in de vorm van dag 2 tot en met 9: `proef/open/99a-dag-10.js` (let op: na `99-` sorteert `99a-`), zinnen in `39-zzzzzzzzzzzzzzzzz-dag10-en.js`, haken in `src/59-w10-dag.js`. Hints in de nacht lopen via `R.nacht` (stap `v10nacht`).
- Na twee AI-spelers aangepast: toetsen bij de weegschaal bovenin en "hold", sneller over het plafond, het hok zegt meteen wat je nodig hebt, stoel in de herberg makkelijker te raken, Escape uit weegschaal, trekzak en Crows. Twee zinnen van nacht 1 (fout1, fout2) stonden nog in het Nederlands, nu Engels.
- Getest: open10 (dag, mensen, mis, twee, stil, jij, inhaal), open6 tot en met open9 dag, open9 inhaal, het vaste rondje van 21 (kipvraag los). AI-spelers speelden de dag en de nacht apart, niet op de laatste versie. Geluid niet beluisterd.
- Open: het kaartspel heeft vier rondes en voelt voor een AI-speler wat lang (wachten op de anderen), de nieuwe zinnen zijn niet nagelezen door de schrijver, bij Kates huis staat ook een kippenren die je met het grote hok kunt verwarren.

## Versie 27: dag 9 erbij (29 december)

- Dag 9 is omgebouwd naar de vorm van dag 2 tot en met 8 (`proef/open/99-dag-9.js`, zinnen in `39-zzzzzzzzzzzzzzzz-dag9-en.js`). De dag zelf blijft in `src/59-v9-*.js`, `59-smeden.js` en `48-dag-8.js`.
- Een AI-speler speelde de dag helemaal uit. Daarna aangepast: bij Ted kun je de beugel nu ook via het gesprek ophangen, en midden in het verhaal komen er geen klusjes meer tussen de hints. Dat is alleen met vaste tests nagespeeld. Zijn oordeel over het ritme bij het aambeeld telt niet zwaar: het spel stond voor hem tussen elke toets stil. Een mens moet dat stuk nog proberen.
- Een gemiste nacht van dag 8 kan op dag 9 nog, met de hints van die nacht.
- Bouwen: zoals versie 26, met `dag9` erachter. Test: `node test/open9.js uit.html [dag mensen jij stil inhaal]`. Volgende dagen: het bestand moet na `99-dag-9.js` sorteren, dus bijvoorbeeld `99a-dag-10.js`.
- De nieuwe zinnen zijn nog niet door de schrijver nagelezen.

## Versie 26: dag 8 erbij (29 december)

- Dag 8 is omgebouwd naar de vorm van dag 2 tot en met 7 (`proef/open/98-dag-8.js`, zinnen in `39-zzzzzzzzzzzzzzz-dag8-en.js`). De dag zelf blijft in `src/59-v8-dag.js`, `56-*.js` en `57-wiek.js`.
- Twee AI-spelers: de eerste liep vast bij de meelzak van Rita, de tweede speelde de avond en de nacht uit (begonnen in de middag). Daarna aangepast: de meelzak is leesbaar en vergevingsgezinder en je kunt eruit met Q, bijschriften op het zesluik lopen niet meer over elkaar, een cijfertoets vult de regel onder de muis. Die aanpassingen zijn alleen met vaste tests nagespeeld.
- Ivo bleef voor de zakken staan als je eerder met hem praatte. Opgelost.
- Bouwen: `python3 build.py uit.html proef hoed vrijer open dag2 dag3 dag4 dag5 dag6 dag7 dag8`. Test: `node test/open8.js uit.html [dag mensen stil inhaal]`.
- De nieuwe zinnen zijn nog niet door de schrijver nagelezen.

## Versie 25: dag 7 erbij (29 december)

- Dag 7 is omgebouwd naar de vorm van dag 2 tot en met 6 (`proef/open/97-dag-7.js`, zinnen in `39-zzzzzzzzzzzzzz-dag7-en.js`). De dag zelf blijft in `src/58-v7-*.js` en `57-*.js`.
- Vanaf dag 7 meldt een dag zichzelf aan met `D.vraag23.meld(dag, {...})`. In `80-dag-2-en-3.js` hoeft voor dag 8 en verder dus niets meer bij.
- Na een AI-speler aangepast: de verstopplek klopt nu met de tekst, Gloop wijst zelf op een goede plek, geen krijt meer achter puin, geen klusjeshints midden in het spoor, en de kaarsenpuzzel zegt nu wat je nodig hebt om hem te beredeneren. Die aanpassingen zijn alleen met vaste tests nagespeeld, niet opnieuw door een AI-speler.
- Bouwen: `python3 build.py uit.html proef hoed vrijer open dag2 dag3 dag4 dag5 dag6 dag7`. Test: `node test/open7.js uit.html [dag mensen verstop bed stil inhaal]`. `open6.js` accepteert nu dat het spel na dag 6 doorloopt naar dag 7.
- De nieuwe zinnen zijn nog niet door de schrijver nagelezen.

## Versie 24: een reden bij je verdenking, en dag 6 erbij (29 december)

- Dag 4 en 5: na "Who do I suspect tonight?" kies je welk briefje van vandaag erbij hoort (`proef/open/95-reden.js`). "I don't know yet" mag altijd, en het spel zegt nooit of de keuze klopt. De avond erna staat je reden van gisteren erbij.
- Dag 5: het boek van de bakker kun je niet meer ongemerkt missen. Het achtervolgen wordt milder na een keer betrapt.
- Dag 6 is omgebouwd naar de vorm van dag 2 tot en met 5 (`proef/open/96-dag-6.js`, zinnen in `39-zzzzzzzzzzzzz-dag6-en.js`): een vraag per gesprek, hints die passen bij wat je nu kunt doen, briefjes die vanzelf in het boekje komen. Wie overdag niets nakijkt, komt 's nachts niet verder en mag terug naar de middag.
- Bouwen: `python3 build.py uit.html proef hoed vrijer open dag2 dag3 dag4 dag5 dag6`. Test: `node test/open6.js uit.html [dag mensen stil bed nogl]`.
- Terugdraaien van de reden: `95-reden.js` en `39-zzzzzzzzzzzz-reden-en.js` weghalen. Zonder `dag6` in de bouwregel stopt het spel na dag 5.
- Twee AI-spelers. De eerste gaf het achtervolgen op dag 5 op (daarna milder gemaakt, niet opnieuw door een AI gespeeld). De tweede kwam op dag 6 tot de wandeling 's nachts (daarna 30 procent sneller gemaakt). Het eind van dag 6 is alleen met `test/open6.js` gespeeld.
- De nieuwe zinnen van dag 6 zijn nog niet door de schrijver nagelezen.

## Versie 23: de handen bij het luik duidelijker (29 december)
Bestand: blame-the-slime-dag-1-tot-5-v23.html (zelfde build). Een echte speler snapte sommige handen niet helemaal; welke weten we niet. In `src/50-luik.js` en `39-werkdagen9c-en.js`, alleen het vrije dorp:
- Wat het lampje laat zien staat nu ook in woorden onder de hand (`ziet`), en de geur blijft daarnaast staan. Op het bord staat wat er in de zak zit (`inhoud`).
- Twee geuren veranderd: Ted rook net als Sal naar zeep, nu naar koffie. Kate ruikt naar kippen, want het meel zie je al.
- Bun praat al in zijn slaap vanaf de tweede poging. Eerst was dat pas vanaf de derde.
- Bekeken op beeld per hand, en getest met `dag4.js avond`, `ronde20.js` en `open5.js dag`. Geen AI-speler, en geen mens speelde deze versie.

## Versie 22: wat je overdag hoort heb je 's avonds nodig (29 december)
Bestand: blame-the-slime-dag-1-tot-5-v22.html (zelfde build als v21). Aanleiding: een echte speler merkte dat je dag 5 oplost zonder met iemand te praten, en dat de hint bleef zeggen dat je iemand iets vergat te vragen. Dag 4 had hetzelfde.
- Dag 5: zonder Hank te vertellen wat je telde ga je 's nachts zijn pakhuis niet in. Halverwege het volgen gaat de lamp uit, en dan heb je een reden nodig om te weten wie het is (`V.wieisdat5` in `94-dag-5.js`). Dag 4: zonder tijd en twee papieren zakken sluipt Gloop niet bij Bun naar binnen (`92-dag-4.js`).
- Niemand loopt vast: bij te weinig aanwijzingen kun je terug naar de middag (`V.terug`), met alles wat je al weet.
- Hints: is het raadsel rond, dan eerst het bankje, en niemand meer om iets te vragen. Op dag 4 en 5 staan er geen losse mensen meer tussen.
- Een AI-speler die zo min mogelijk praatte kwam er niet meer omheen, maar gaf het volgen op en zag het einde dus niet. Daarna wijst de pijl na een hint naar het lampje, en zegt Gloop elke keer waarom hij opnieuw moet. Dat laatste is alleen met scripts getest.

## Versie 21: dag 5 erbij (29 december)
Bestand: blame-the-slime-dag-1-tot-5-v21.html (build: proef hoed vrijer open dag2 dag3 dag4 dag5). Verder dan dag 5 wordt nog niet gebouwd.
- Dag 5 heeft dezelfde vorm als dag 2 tot en met 4 (`94-dag-5.js`, `39-zzzzzzzzzzz-dag5-en.js`). Proeven: `test/open5.js`. Dag 4 gaat nu door naar de ochtend van dag 5, daarom is `test/dag4.js` bijgewerkt.
- Twee AI-spelers speelden dag 5 blind: een de ochtend en de middag, een de avond tot het slotscherm (die begon vanaf een klaargezette avond). Daarna hersteld: Cora zat voor de deur van het pakhuis, Joe was niet aan te spreken, Bun zei twee keer hetzelfde, de val kan nu ook nog in de avond, en de hint tijdens het volgen klopt en wijst naar het lampje.
- Niet gedaan: niemand hoorde het geluid, en geen mens speelde dag 4 of 5.
- Nog open, klein: de plek van de val maakt weinig uit, en Bun heeft meel ook als je zijn klus op dag 4 oversloeg.

## Versie 5 van dag 1 tot en met 3 (27 december, 12:00)
Bestand: blame-the-slime-dag-1-tot-3-v17.html (build: proef hoed vrijer open dag2 dag3); v16 is de goedgekeurde versie om op terug te vallen. v17 (`test/ronde17.js`): de keuzes van dag 1 zijn voor een gewone speler te vinden (Kate noemt Tilda zelf, `E.naroep` geeft Tilda en Mina op dag 2 een uitroepteken), Mina op de kaart bij de vijver. v16, alleen fouten uit het naspelen van v15 (`test/ronde16.js`): de avond van dag 3 als je de herberg nog inhaalt, Ted, Kate en de eieren, de grote vraag van de dag schuift door in plaats van te vervallen. v15: keuzes komen terug via een ander en elke avond een gesprekje door het plafond (`91-terug.js`, `test/terug.js`). v14: dagen aan elkaar (`89-oorzaak.js`, `test/oorzaak.js`). v13: fouten uit de verhaalcheck (`test/kippentel.js`), doorgang links op het plein (`test/plein.js`; in de film staat de rode kraam op zijn oude plek) en Mina's lampion lijkt niet meer op een pompoen. Nieuw in v12: op dag 1 begint niemand uit zichzelf over de kip, alleen als je naar het feest vraagt; die vraag blijft bij Mina (of Bun) staan (`test/kipvraag.js`). v11: camera op dag 1 naar het echte plein (`test/begin.js`), New game en geluid in het pauzemenu (`test/pauze.js`), tekst bij de put en bij de windhaan. v10: E bij de rommel op het plein op dag 1 doet iets (`test/puin.js`). v9, alleen fouten: bij Ted tellen de briefjes van de deken zodra je de kat of de zak kent, gefaalde briefjes vallen weg en Gloop zegt welk stuk nog openstaat (proef `wuif` in `test/dag23.js`); hints noemen geen onbekende namen. v8: doorsturen (`88-doorsturen.js`). v7: verdachten (`87-verdacht.js`). v6: kratten, `test/weten.js`, knop om neer te leggen.
- Het hardnekkige uitroepteken was de gevraagde hint: wees die naar een persoon, dan tekende 40-spel.js een uitroepteken. Nu altijd een pijl, en die gaat uit zodra je bij die persoon was.
- Te zwak bewijs krijgt een uitweg, Gloop zegt dat hij iets sterkers nodig heeft, en je kiest meteen een ander briefje.
- Q streept in een gesprek niets meer door. Doorstrepen gaat in het boekje.
- Hints: raadsel rond, dan eerst het bankje. Kippen en pompoenen: eerst de volgende, het hok pas als alles binnen is.
- Gespeeld door AI-spelers: New game tot eind dag 3 in een keer, met de raadsels van dag 2 en 3 overgeslagen. Dag 1 opgelost in een tweede keer. Dag 2 en 3 opgelost vanuit een nagemaakt vastgelopen spel. Daarna zijn nog kleine dingen gewijzigd (hints bij kippen, Q, "not my cat"), waarvan alleen dag 2 opnieuw is gespeeld.
- Nog open: bij een aangenomen klus wisselt de hint tussen klus en raadsel, en dat leidt af.

## Dag 19, gezien door de keurder (26 dec)
- Na het vliegeren loopt onderin een harde rand door het gras, met een donkere strook eronder.
- Wim en Ada praten over de middag, maar rechtsboven staat nog "Morning".
- "climb up" verschijnt al bij de tafel op het pad, een stuk van het raam af.
- Een versie voor Thijs of de keurder die op dag 18 stopt: `python3 build.py uit.html dag2 ... dag18 tot18`.

## 26 dec, eerste echte speler (zus van Thijs, demo B)
41:42 min in totaal, dag 1 uit op 25:25, eerste aanwijzing 13:10, eerste vermomming 37:36. Niet vastgelopen, leukst: vermommen. Kritiek: voelt als een checklist. Thijs koos: eerst dag 1 vrijer.
Hersteld: gesprek over de deken en over de kippen (`45-ontknoping.js`, nagespeeld met `test/deken.js`), en de bladzijde "That's odd" (`46-w1-zoek.js`): open en beantwoord apart, met antwoord. Een nieuw raadsel in D.RAAR krijgt `dicht: 'vraag.opgelost'` zodra het antwoord bestaat.
`test/ontknoping.js` start in het Nederlands en dat loopt al langer vast op latere dagen zonder Nederlandse tekst. `test/deken.js` neemt het over.

## Vrijere dag 1 (versie C van de proef)
Tweede ronde (na x97-eerste-kwartier.md): Sal staat bij het begin naast Piffle, Piffle groet de pet op de kruk, Kate en Tilda wachten niet meer op de vergadering (de kring past zich aan aan wat je al deed), Piffle luidt pas zelf na 765 s, 'Show me where to go' staat altijd in het boekje, de kaars staat onder 'For another day' en is niet te kiezen, een uitroepteken alleen bij wie iets weet voor de vraag op het bord. Test ook volgorde 7 en 8.
`python3 build.py uit.html proef hoed vrijer`. Alles staat in `proef/vrijer/`: 39-z-vrijer-en.js (tekst), 65-vrijer.js (sporen, bel, bord, hints, zon, boekje), 66-pet.js (de pet van Otis, vervangt die van versie B). In src/ staat alleen `D.vrijer?.` waar de vrije dag iets anders moet doen. Test: `test/vrijer.js`, volgordes 1 t/m 6 en r1, r2, ... voor een gehusselde dag met opnieuw openen ertussen.
Anders dan de bouwlijst: Piffle zakt niet meer door het podium, want hij staat bij de bel. De klussen op het plein kunnen ook voor de kring, die van Tilda en de losse kippen erna.

## Kaart van het dorp (26 december, avond)
Alleen in versie C: `proef/vrijer/68-plattegrond.js`, test `test/plattegrond.js`. M is de kaart, N het geluid. Eruit halen is dat ene bestand weghalen.
Bouwen: oude dag 1 is `python3 build.py uit.html proef hoed`, vrije dag 1 is `python3 build.py uit.html proef hoed vrijer`. Beide komen uit dezelfde code. De vrije dag 1 zonder kaart is commit 0584a757.
Pijlen in versie C (`proef/vrijer/69-geduld.js`, test `test/geduld.js`): op dag 1 komt er nooit vanzelf een pijl, ook niet na een tijdje. Alleen als je er in het boekje om vraagt (ook 's avonds en in de smidse) of daar het bankje kiest. Hulp in de wereld zelf: de bel gaat nog eens als je wegblijft, en 's avonds brandt er een lantaarn bij het hol. Voor het boekje er is (grot, weg naar het plein) zijn er alleen het bord en de kaart. Dag 2 en later hebben hun eigen pijlen nog. De testrobot vraagt zelf steeds om de weg (`test/hulp.js`). Het boekje gaat nooit vanzelf open (`test/boekdicht.js`). Nieuw boekje, bord en gebieden: wacht op het speurwerk uit de verhaalthread.

## Dag 1 helemaal vrij, met dagboek (versie D van de proef, 26 december)

`python3 build.py uit.html proef hoed vrijer open`. Alles staat in `proef/open/`: 70-dagboek.js (Q schrijft op, zelf typen, bladzijdes), 72-betrappen.js ("That's not true!", zelf zeggen wie de kippen losliet, Mina), 74-bord.js (leeg bord, de weg vragen, pauze met "I'm stuck"), 76-kaars.js (het raadsel van de kaars, het bankje, het licht bij de grot), 00-typen.js (typen drukt geen speltoetsen in), 39-zz* (tekst van de schrijver).
Test: `node test/dagboek.js uit.html [verhaal niets mina minaweg slapen mis klus paren typen]`. Dag 2 leest `S.vrij.licht`.
78-haven.js: ketting en Hank, open zodra iemand voor je instaat (proef `haven`); `D.havendicht` wordt gelezen door src/66-rand-open.js.
Nog niet: de briefjes zijn vanaf dag 2 niet meer te zien (dag 2 heeft nog het oude boekje).
90-leerslijm.js: de stijl "leer en slijm" (keuze Thijs 26 dec) voor alle vakken in versie D. Elk vak krijgt een plaatje op eigen maat als border-image, er komt niets bij in het vak. Nieuw vak: class `perk` (papier in leer) of `hout` (leer), of een regel in `WIE`. Het losse 67-kaders.js van de tekenaar is niet gebruikt: dat maakt de namen op de kaart onleesbaar. De stijl zit nog niet in versie C of het volle spel.

## 26 dec, 23:10: speelronde van de zus op dag 1 (versie D) verwerkt
Bouwen: `python3 build.py uit.html proef hoed vrijer open`. Testen: `node test/dagboek.js uit.html [proef]`, nieuw is `ronde2`.
- Kapotte Rita: elk tweede beeld van dezelfde persoon (portret, gezicht in het dagboek) nam het hoofddeksel over. Elk beeld heeft nu een eigen hoed. De arm van buren telde nooit af.
- `74-bord.js`: kennismaken (`v().ken`), genoeg en weer open (`zat`, `ontwikkeling`), hints op volgorde (`raden`), uitroeptekens (`tekens`), doorverwijzen (`stuur`).
- Zinnen van de schrijver: `39-zz2-ronde-2-en.js`. De gedachten bij de hintknop (`raad` in `39-zzz-open-en.js`) zijn nagelezen door de schrijver.
- Nog niet door een mens gespeeld.

## 27 dec, 00:20: dag 1 tot en met 3 vrij met het dagboek (versie D)
Bouwen: `python3 build.py uit.html proef hoed vrijer open dag2 dag3`. Een vraag per gesprek (keuze Thijs 26 dec): `71-vraag.js`, zinnen in `39-zzzz-een-vraag-en.js`, dag 2 en 3 in `80-dag-2-en-3.js`. De beginschermknoppen Day 2 en Day 3 zetten een logische voorgeschiedenis klaar.
Getest met `test/dag23.js` en `test/dagboek.js` (script kiest steeds de slechtste vraag, van dag 1 tot en met 3, met herladen). Een AI-speler speelde alleen dag 2, niet tot het eind: hij vond Ted niet. Daarna gemaakt: hints die meelopen, een pijl die blijft staan tot in de akkers, uitleg over R in het dagboek, de vraag boven een kort briefje, het antwoord achter de vraag van de dag. Dag 3 is nog door niemand gespeeld behalve het script.
Spelgevoel (`82-gevoel.js`): Gloop trekt zacht op en glijdt een paar beeldpunten uit, de knoppen onderin worden doorzichtig als er iemand onder staat. Stapgeluid per ondergrond, knopgeluid en zachte overgangen waren er al. De haven had al genoeg te doen (krabben ophalen met slijm, de weegbak): nagekeken op dag 2, niets bijgemaakt.

**27 dec, 09:55, v3.** Thijs liep vast bij Ted: voor de laatste stap was zijn eerste zin als briefje nodig en dat stond nergens. Nu volgt de bekentenis vanzelf zodra kar en touw kloppen, ook in een ouder spel. Hint wijst nooit naar Ted als er niets te laten zien is. Water uitspugen kan overal (`83-water.js`). Dagboek: dagen en gezichten als filter. AI-spelers speelden dag 2 en 3 uit in de versie van 09:11. De huizen op de akkers (molen, melkerij, Mina) hebben op dag 1 tot 3 niets om te doen.

**27 dec, 10:05, v4.** Deeg en oven in de bakkerij (`85-deeg.js`) en de fijne deken (`86-deken.js`), allebei uit de tekenthread. Esc stapt uit het bakken.

**27 dec, 09:12.** AI-speler op dag 2 (niet uitgespeeld, tot het betrappen van Ted) en op de eerste tien minuten van dag 1. Opgelost: Ted betrapt elk briefje, de goede put op het bord, hints, deken, kolen. Uitroeptekens gaan weg zodra je diegene sprak (bleef op dag 2 staan bij Bun en Kate). Esc (`73-esc.js`): keuze terug, opstaan, boek en kaart dicht. Nog open: Esc midden in een klus, dag 2 en 3 echt uitspelen, begin dag 1 (stil stuk van 30 tellen in de film, Kate telt kolen en pompoenen door elkaar).

## 28 december, 23:00: versie 18, na het spelen door de zus van Thijs
Build "D v18": `python3 build.py uit.html proef hoed vrijer open dag2 dag3`. Test: `test/ronde18.js`. v17 blijft staan om op terug te vallen.
Haar vier punten: kaarttip gaat weg na 14 tellen; "I said I'd help" in het dagboek met beloofde klussen (`E.beloofd`), en die klussen ook in de hint; hoofddoek met uitroepteken bij de haak en uitleg bij het opzetten, en een kort vakje na de pet op dag 1; naam boven elk stuk van de haan.
Reparaties 1 tot en met 6 van de lijst "Na Britt" zijn gedaan. Niet gedaan: 7 (Bun: na "Never mind" hetzelfde lijstje, is misschien geen fout) en 8 (vergadering en Kate op dag 3 praten lang, werk voor de schrijver).
Gespeeld door een AI-speler: heel dag 2 en het allereerste begin van dag 3. Dag 1 en de rest van dag 3 alleen door scripts. Wat de AI-speler vond (belofte weg na de nacht, bankje slecht te vinden, Bun 's nachts op de kaart bij de bakkerij, stemmen in het hol) is daarna gemaakt en alleen door scripts nagelopen.
De zinnen in `39-zzzzzzzzz-ronde18-en.js` zijn voorlopig: nog niet door de schrijver nagelezen.

## 29 december, 01:15: versie 19, met dag 4
Build "D v19": `python3 build.py uit.html proef hoed vrijer open dag2 dag3 dag4`. Test: `test/dag4.js` (naast de 21 van dag 1 tot en met 3). v18 blijft staan om op terug te vallen.
Dag 4 werkt net als dag 2 en 3: `proef/open/92-dag-4.js`, zinnen in `39-zzzzzzzzzz-dag4-en.js`, nagelezen door de schrijver. De dag zelf staat nog in `src/50-v4-dag.js` en `50-luik.js`.
Ook hersteld: de bel op dag 1 heeft een eigen klok (`M.straks` onthoudt er maar een), en Kate weet pas een dag later wat je Tilda vroeg.
Gespeeld door AI-spelers: de ochtend en middag van dag 4 tot na het antwoord en het deeg (niet tot de avond), en in een tweede beurt de avond tot het eindscherm. Daarna gemaakt en alleen door scripts en op beeld nagekeken: Ted bekijken, de hond bij het deeg, uitleg en antwoorden bij het luik.
Nog niet door een mens gespeeld. Bij het luik werkt de hintknop niet. `test/dag4.js` past niet in `par.sh`: los draaien.
Dag 5 en verder: nog niet in deze vorm.

**29 december, 02:00, v20.** Vijf punten uit de verhaalcontrole van v19 hersteld: Hanks vraag weg zodra je zijn klus hebt, Ivo pas een dag na je keuze (`vier.vaan0`), Kate noemt geen verkeerde nacht meer, Bun ontkent niet na het toegeven, Mina "the other night" vanaf dag 3. `controle.sh` neemt dag 4 mee: 48 van 48 vaste tests goed.
Ook in v20, na drie AI-spelers van Codex op v19: ruiken kan bij de laatste hand bij het luik, de zin waar de slotvraag om draait blijft staan, klikken op de uitleg onderin werkt als de toets (`93-klik.js`), en bij het bed zegt Gloop een keer dat er nog licht brandt als je de nacht in de bakkerij oversloeg. Test: `test/ronde20.js`.
Getest: de 21 suites, `dag4.js`, `ronde20.js` en de vaste verhaaltests. De herinnering bij het bed kwam na de 21 suites erbij en is alleen met `ronde20.js` en `dag4.js` nagelopen. Nog open: Ted loopt op dag 2 soms weg terwijl je op hem af loopt; Mina's mouw is niet te zien voor je ernaar vraagt.
