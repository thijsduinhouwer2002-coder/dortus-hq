// Truus. Smid zonder werk, kort en zeker, en ze zegt het aardige pas als ze al half weg is.
// Haar rechterhand trilt. Vóór dag 8 staat dat alleen bij 'waar' en in het commentaar, nooit in een zin.
D.PRAATERBIJ.truus = ['Dat is geen bloembed. Dat is de kortste weg.', 'Drie deuren in dit dorp klemmen. Niemand vraagt iets.', 'Mina vroeg of ijzer pijn voelt. Goede vraag.', 'Niet tegen die deur leunen. Je blijft weer plakken.'];
D.PRAATERBIJWARM.truus = ['Mijn vader floot bij het werk. Altijd hetzelfde. Altijd vals.', 'Prul staat zo rechtop dat hij er krom van wordt.', 'Bol vraagt elke dag hoe het gaat. Goed, zeg ik dan. Elke dag.', 'Kom je langs, klop dan. Of niet. Ik hoor je toch wel.'];
D.PRAATNA.truus = {
  n3: ['Er was geen vergadering. Zegt Prul. Harde stoelen, wel.', 'Krijt op het raadhuis. Scheef cijfer.'],
  n5: ['Teun fluit weer onder het malen. Zacht. Dat werd tijd.', 'Dak van het kippenhok zit weer recht. Goed geplakt.'],
  n7: ['Haven is open. Nu ruikt alles naar vis.', 'De steiger ligt recht. Joop zei niets. Dan is het goed.'],
  n9: ['Kachelpijp van Teun was krom. Nu niet meer. Hij betaalde ook nog.', 'Die trap naar de heuvel. Geen steen gelijk. Maar hij houdt.'] };   // n9: voor het eerst weer betaald werk
D.BAND.truus = {
  // Ze doet alles met links. Wie dag 8 kent, ziet waarom ze hier hulp nodig heeft.
  2: { vanaf: 5, waar: 'voor de smederij, Truus houdt met haar linkerhand een plank tegen de muur, rechterhand in haar schortzak', g: [
    ['truus', 'Hier. Die kant vasthouden. Niet inslikken.'],
    ['gloop', 'Dat was ik niet van plan.'],
    ['truus', 'Dat zei je ook over mijn deurknop.'],
    ['gloop', 'Waar is die plank voor?'],
    ['truus', 'Voor spijkers. Er liggen er te veel.', [['Hangt hij recht?', 1, 'Nee. Jouw kant omhoog. Hoger. Ja.'], ['Ik kan er een paar kopen.', 1, 'Jij hebt geen geld. En geen hamer. Wel netjes van je.'], ['Die raken vast nog wel op.', 1, 'Niet als jij alles blijft plakken. Vasthouden.']]],
    ['truus', 'Hij hangt. Laat maar los.'],
    ['gloop', 'Dat gaat niet zo snel. Ik plak nog.'],
    ['truus', 'Dan wacht ik.']] },
  3: { vanaf: 9, waar: 'voor de smederij, een omgevallen blik met spijkers op de grond', g: [
    ['truus', 'Blijf staan. Overal spijkers.'],
    ['gloop', 'Ik kan eroverheen rollen. Dan blijven ze aan me zitten.'],
    ['truus', 'Prikt dat niet?'],
    ['gloop', 'Het kriebelt.'],
    ['truus', 'Doe maar. Die hand doet vandaag niet mee.', [['Deed hij gisteren wel mee?', 1, 'Tot het middageten. Toen viel mijn soep.'], ['Moeten ze op maat?', 1, 'Kort links, lang rechts. Eindelijk iemand die het vraagt.'], ['(Niets zeggen en rollen.)', 1, 'Daar ook nog. Onder de ton. Dank je.']]],
    ['gloop', 'Ik heb er zevenentwintig.'],
    ['truus', 'Het zijn er achtentwintig. Er zit er nog een in je rug.'],
    ['truus', 'Laat zitten. Die mag je houden.']] },
  // Voor wie het einde van nacht 8 kent: aan deze lage spijker hangt later haar doek, op de hoogte van Gloop. Ze weet het al sinds de vier glazen melk.
  4: { vanaf: 10, waar: 'achter de smederij, Truus met een hamer in haar linkerhand bij een kale muur', g: [
    ['truus', 'Heb je even?'],
    ['gloop', 'Ja. Is er iets stuk?'],
    ['truus', 'Nee. Hou die spijker vast. Ik sla met links.'],
    ['gloop', 'Kun je dat?'],
    ['truus', 'Slecht. Daarom vraag ik jou. Jij hebt geen duimen.', [['Sla maar.', 1, 'Ogen open, Gloop. Eén van ons moet kijken.'], ['Zal ik tot drie tellen?', 1, 'Mag. Ik sla op twee.'], ['En als je misslaat?', 1, 'Dan veer je. Ik heb erover nagedacht.']]],
    ['gloop', 'Hij zit wel laag.'],
    ['truus', 'Hij zit goed.'],
    ['gloop', 'Wat komt eraan te hangen?'],
    ['truus', 'Zie je dan wel.']] },
  // Inslikken mag nu wel, in stap 2 niet.
  5: { vanaf: 16, waar: 'op de stoep van de smederij, Truus zit, met een oude hamer op schoot', g: [
    ['truus', 'Ga zitten. Of wat jij dan doet.'],
    ['gloop', 'Ik zit al.'],
    ['truus', 'Hier. De hamer van mijn vader. Inslikken mag.'],
    ['gloop', 'Moet hij ergens heen?'],
    ['truus', 'Naar jou. Ik pak hem elke ochtend toch weer op. Hij is te zwaar.', [['Ik leg hem in mijn hol.', 1, 'Droog leggen. En niet waar die hond erbij kan.'], ['Wanneer wil je hem terug?', 1, 'Zeg ik wel. Zeg ik niets, dan hou je hem.'], ['Waar sla jij dan mee?', 1, 'Met een kleine. Lelijk ding. Slaat prima.']]],
    ['gloop', 'Hij is zwaar.'],
    ['truus', 'Dat zei ik ook. Toen was ik zes.'],
    ['gloop', 'Zal ik nog even blijven?'],
    ['truus', 'Je zit er toch al.']] } };
D.ONDERLING.truus = [
  { met: 'mina', vanaf: 5, g: [['mina', 'Mag ik een spijker?'], ['truus', 'Waarvoor.'], ['mina', 'Dat zeg ik niet.'], ['truus', 'Goed. Hier heb je er twee.']] },
  { met: 'bol', vanaf: 5, g: [['bol', 'Ik heb je vier munten, Truus. Het zijn er alleen drie.'], ['truus', 'Vier.'], ['bol', 'En als ik er een krentenbol bij doe?'], ['truus', 'Twee. Dan staan we quitte.']] },
  { met: 'prul', vanaf: 6, g: [['prul', 'Wij zien het hek van het raadhuis graag wat deftiger. Met punten, dachten wij.'], ['truus', 'Daar blijf je aan hangen.'], ['prul', 'Wie?'], ['truus', 'Jij.']] } ];
