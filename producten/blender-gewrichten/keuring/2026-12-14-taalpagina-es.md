# Keuring: Click Joints-pagina Español (dortus-site/click-joints/es/index.html)

Keurder: aparte keurder (leest Spaans, Spanje en Latijns-Amerika), 14 dec 2026. Bekeken: broncode, schermafbeelding headless Edge 1280 breed (lokale server 127.0.0.1:8765), vergeleken met de Engelse pagina, docs (135 graden) en de/fr-pagina's.

**Akkoord: ja**, na de 2 Moet-punten hieronder (kleine tekstwijzigingen, geen nakeuring nodig).

## Deel A: taal en toon

| Punt | Oordeel |
|---|---|
| Natuurlijk, lokaal | Grotendeels ja, tú-vorm, gewone woorden. "No hace falta saber Blender", "¿Vas a vender lo que hagas?", "sin descomprimir" klinken goed. Kop "como figura que puedes tener en la mano y posar" is wat vertaald (Kan). |
| Spanje vs Latijns-Amerika | Eén FAQ-vraag in vosotros: "¿Habéis impreso estas figuras?". Klinkt Spaans-Spaans; Latijns-Amerika (het grootste deel van de markt) zegt "ustedes". Neutraal maken (Moet 2). "Pulsa N" mag (LatAm eerder "presiona"). |
| Zoekwoorden | "figura articulada", "imprimir en 3D", "Blender" in title, description en kop. "muñeco articulado" ontbreekt (Kan). |
| Grammatica, spelling | Geen fouten. "Saltó las dos caderas" beter "Se saltó las dos caderas" (Kan). "Rótulas y pernos": perno = bout; pin joint is eerder "pasador" of "eje" (Kan). |
| Prijsnotatie US$19 / US$49 | Goed en gangbaar in heel Spaanstalig gebied. "(dólares)" na US$19 is dubbel (Kan). |
| Beeld | Hero, echte video (demo-pro.mp4, 0:30, speelt), 3 stappen met beeld, 2 resultaten, 3 plannen, FAQ, slotblok, taalvoet: alles staat, niets overlapt. Mobiel 390 knipt rechts af, maar de al live Duitse pagina doet in headless Edge precies hetzelfde: artefact van de minimale vensterbreedte, geen paginafout. |

## Deel B: eerlijkheid

| Punt | Oordeel |
|---|---|
| Wij printten / "klikt" | Nergens. "Son renders en Blender, no impresiones" twee keer. "un clic" is alleen de muisklik. |
| Cijfers | 9 de 9 en 7 de 9 gelijk aan bron; 30 cm, 14 días, 5 personas, Blender 4.2, 1.2.25, Pro 1.x gelijk. 135 grados in de aria-label staat in de docs en op de/fr. |
| Functies buiten de bron | Stap 2: "rótulas en hombros, cuello y caderas"; bron zegt "joints at the shoulders, neck and hips" en de resultaatkaart op dezelfde pagina zegt "Bisagras en ... caderas". Tegenstrijdig (Moet 1). FAQ "primero hace falta un esqueleto (por ejemplo con Mixamo)" staat niet op de Engelse landingspagina (Kan). |
| Eigen munt | Geen claim; FAQ en prijsnoot zeggen dólares estadounidenses, IVA waar nodig. Goed. |
| Gedachtestreepjes | Geen (en dash en em dash geteld: 0). |
| Persoonsgegevens | Alleen thijs@dortus.com. |
| utm | Alle Gumroad-links utm_source=dortus-es (hero, compare, onder, studio), zip en Extensions ook. Option-id's gelijk aan de Engelse pagina. Fit test strip zonder utm (Kan). |
| hreflang | ES noemt en, de, es, fr, id, pt-BR, x-default, gelijk aan de/fr. De Engelse pagina zelf heeft geen hreflang-alternates (al gemeld bij keuring id; buiten deze pagina). |

## Deel C: zou een Spaanstalige maker kopen?

| Lezer | Cijfer | Waarom |
|---|---|---|
| VRoid/VTuber-maker | 8 | Droom meteen in eigen taal, echte video met VRoid-avatar, US$19 eenmalig en geld terug. Twijfel: dollars, Gumroad, add-on in het Engels (eerlijk gemeld). |
| 3D-printmaker (figuren/BJD) | 8 | Tira de prueba, mm, STL per pieza, Studio om te verkopen "también por encargo". Mist "muñeco articulado" en BJD als woord. |

## Moet

1. Stap 2, tegenstrijdig met bron en resultaatkaart.
   Oud: `bisagras con tope en codos y rodillas, rótulas en hombros, cuello y caderas.`
   Nieuw: `bisagras con tope en codos y rodillas, articulaciones en hombros, cuello y caderas.`
2. FAQ in vosotros, vreemd voor Latijns-Amerika.
   Oud: `¿Habéis impreso estas figuras?`
   Nieuw: `¿Las figuras de esta página están impresas?`

## Kan

- Kop. Oud: `Tu propio personaje, como figura que puedes <em>tener en la mano y posar.</em>` Nieuw: `Tu personaje, convertido en una figura que puedes <em>tener en la mano y posar.</em>`
- Description: voeg "muñeco articulado" toe, bijvoorbeeld `... en una figura o muñeco articulado para imprimir en 3D ...`.
- Oud: `Rótulas y pernos, de una en una` Nieuw: `Rótulas y pasadores, de uno en uno`
- Oud: `Saltó las dos caderas.` Nieuw: `Se saltó las dos caderas.`
- Oud: `Pago único de US$19 (dólares).` Nieuw: `Pago único de US$19.`
- Knop `Fit test strip (STL)` mag Spaans: `Tira de prueba (STL)`.
- FAQ Meshy/Tripo. Oud: `primero hace falta un esqueleto (por ejemplo con Mixamo).` Nieuw: `primero hace falta ponerle un esqueleto (rig).`
- og:locale es_ES; voor LatAm mag `es_LA` als og:locale:alternate erbij.
