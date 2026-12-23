# Keuring M48: Bone Heat in het Spaans en Braziliaans Portugees, wo 23 dec 2026 (aparte keurder)

**Akkoord: ja. GOEDGEKEURD met verbeteringen**, al verwerkt in `keuring-m48.patch`. Gebruik die in plaats van de patch van M48.

**Toepassen:** M40 staat al in de site (HEAD aedc6ec, 23 dec). De patch past daar rechtstreeks op, en ook op 29c395e plus `keuring-m40.patch`. LF, 10 bestanden. Daarna met curl de zes gidsen, `/click-joints/es/`, `/click-joints/pt/` en de sitemap nakijken.

## Verbeteringen (oud wordt nieuw)
| Taal | Oud | Nieuw | Waarom |
|---|---|---|---|
| ES | anterior a vincular la malla | anterior a emparentar la malla | "vincular" is in Blender Link, niet Parent |
| ES | caras muy pequeñas y densas | Si tu malla es muy densa y tiene caras muy pequeñas | een vlak is niet dicht, een mesh wel |
| ES | Con Click Bind las recibieron los 25 152 y los brazos siguieron a los huesos | Con Click Bind, los 25 152 vértices recibieron influencias y el brazo siguió al hueso | liep stroef; Engelse gids en beeld tonen één arm |
| ES | uno que le encaje. Al doblar mucho la rodilla, en una prueba se rompió el zapato | uno que se ajuste bien a él. En una prueba, al doblar mucho la rodilla, la malla del zapato se desgarró | las als een echte kapotte schoen |
| PT | ao ponto anterior ao vínculo da malha com a armação | até antes de a malha ser parentada à armação | zelfde verwarring met Link |
| PT | ele sumiu só com a separação das partes | bastou separar as partes para o erro sumir | natuurlijker |
| PT | emendas abertas | costuras abertas | zo heet een seam in Blender |
| PT | faces muito pequenas e densas | é muito densa e tem faces muito pequenas | zie ES |
| PT | passa tudo para o original | os transfere para o original | alleen de gewichten gaan over |
| PT | os braços acompanharam os ossos | o braço acompanhou o osso | zie ES |
| PT | o sapato rasgou em um teste | Em um teste, com o joelho muito dobrado, a malha do sapato rasgou | zie ES |
Ook: maten zoals 1.7 m breken niet meer af over twee regels.

## Nagekeken
- **Menunamen en melding:** zelf opgezocht in de taalbestanden van Blender 4.2.23 en 5.3.0. Kloppen. In het Spaans heten "Capas de origen" en "Capas de destino" in 4.2 iets anders; het Engels staat erbij. "By Distance", "Voxel" en "Voxel Size" zijn in het Portugees echt niet vertaald.
- **Engelse live gids:** geen tegenspraak. Stappen, 5.3.0 en 4.2.23, 0.01 m, 10 keer groter, 25.152 punten, 2 van 3 VRoids en de schoen zijn gelijk.
- **Prijs en terugbetaling:** $14.99 en 30 dagen, GEZIEN op Gumroad 23 dec. Belastingregel gelijk aan de Engelse gids.
- **Techniek:** hreflang gelijk op alle zes versies (plus x-default), canonical, taalcode, sitemap (elk één keer), JSON-LD, HTML, interne links en ankers goed. Meetlinks goed.
- **Beeld:** gidsen ES, PT en KO en beide Click Joints-pagina's op 375 en 1280 breed: niets steekt uit, geen kapotte beelden. De ES- en PT-gids zijn na de laatste wijziging opnieuw gemeten.
- **Regels:** geen zin over hoe wij iets maken, geen printbewering, geen macOS of 3MF.

## Arm en knie (M55)
Uitslag van M55 was er nog niet. **Deze pagina's hoeven er niet op te wachten:** ze zeggen alleen dat de arm volgde, niet dat de knie volgde. Zegt M55 dat het bovenbeen bij een diepe kniebuiging platklapt, zet dat dan in alle talen tegelijk. Vervang dan:
- ES `la malla del zapato se desgarró.` door `el muslo se aplastó y la malla del zapato se desgarró.`
- PT `a malha do sapato rasgou.` door `a coxa ficou achatada e a malha do sapato rasgou.`

## Cijfers (geen concurrent ernaast gelegd)
Uiterlijk 8 (zelfde vorm als de live gidsen), nut voor de zoeker 8, trots 8.

## Kan later / niet gedaan
- Het beeld op beide pagina's heeft Engelse woorden; het bijschrift legt het beeld maar deels uit.
- Niet gelezen door iemand met Spaans of Portugees als moedertaal. Menu's niet in Blender zelf geopend. Chinese pagina niet opnieuw bekeken, alleen de links getest.
