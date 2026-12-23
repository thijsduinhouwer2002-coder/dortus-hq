# Gebruikerstest Flick Maker

Test het gebouwde programma in een echte browser: vorm kiezen, naam typen, Flick, draaien, STL ophalen,
telefoon, rare namen en zonder internet. Meet ook of het printbestand dicht is, of stukken los van elkaar
zitten (minstens 0,25 mm) en of elk uitgeschoven stuk vastklemt.

    npm install && npm test                 # test ../dist
    FLICK_DIST=/pad/naar/map npm test       # test een andere map
    FLICK_DIST=../dist-toys npx vitest run speelgoed.gebruiker.ts   # het speelgoed

De tests zoeken op wat een gebruiker ziet: een naamveld, een knop met "Flick", een knop met "Download" of
"STL" en een keuze met Sword, Staff en Heart. Pas een test niet aan om hem te laten slagen.
`check/` en `model.ts` zijn ongewijzigd overgenomen uit `producten/printgenerator` (tak `claude/project-thread-oj0ic4`).
