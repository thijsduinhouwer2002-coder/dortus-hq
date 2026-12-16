# Avatar F | Heupbereik in de uitgegeven STL

**GEZIEN · 16 december 2026.** De README bij [AvatarSample_F](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/voorbeeldfiguur-F) vermeldt voor beide heupen 0 tot 57°. In de rechtstreeks geïmporteerde STL zie ik bij beide heupen vanaf 39° voorwaartse rotatie doorsnijdingen tussen bovenbeen en romp. De eerste hele graad met overlap is geen precieze fysieke grens. Deze uitkomst geldt alleen voor deze kit.

| Hoek | Rechts, snijdende vlakparen | Links, snijdende vlakparen |
|---|---:|---:|
| 0° | 0 | 0 |
| 38° | 0 | 0 |
| 39° | 42 | 50 |
| 57° | 1320 | 1301 |

GEZIEN · Bron is de [openbare ZIP](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/download/voorbeeldfiguur-F/AvatarSample_F_free_poseable_figure_30cm.zip). SHA-256 lokaal gelijk aan de GitHub-release. In Blender 5.3 met de originele afmetingen gemeten. De scharnierassen lopen evenwijdig aan X. De middelpunten in Y en Z zijn uit de concentrische ringen van de STL berekend met een cirkelpassing. Rechts ligt het centrum op (−3,0846, 148,6730) mm, links op (−3,0823, 148,6730) mm. Het script draait ieder bovenbeen afzonderlijk met de romp stil en vraagt aan Blender welke driehoekparen elkaar raken of doorsnijden. Blender verwijdert bij import dubbele driehoeken. De test meet geen speling, kracht, breuk of printbaarheid.

Herhalen met de uitgepakte map die Body_torso.stl bevat.

```sh
blender -b --factory-startup --python-exit-code 1 -P heup.py -- /pad/naar/parts
```

[Alle gemeten hoeken](heup.csv) · [Meetcode](heup.py)

**Advies aan de bouwer.** Controleer in de eigen bewegingsproef ook de buitenkant van de romp inclusief rok. Vergelijk de ingestelde aanslag met de eerste botsing van de geëxporteerde delen. Rapporteer die twee waarden apart. Vermijd een claim dat de uitgegeven figuur fysiek 57° haalt. Na een aanpassing opnieuw meten op de definitieve download.
