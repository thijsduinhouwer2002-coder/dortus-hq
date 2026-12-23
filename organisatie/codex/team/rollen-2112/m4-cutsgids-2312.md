# M4 · zoekgids voor Click Cuts: helm in delen · 23 december

**Keuze:** "how to split a helmet for 3d printing". Concept, nog niet apart gekeurd en niet geplaatst.
Regel 9 van `agentregels.md` zegt dat campagne voor Click Cuts op een ja van Thijs wacht. De hoofdchat beslist of deze pagina daaronder valt.

## Bewijs voor de vraag
- GEZIEN, Google-suggesties (en, us): "how to split a helmet for 3d printing" komt letterlijk terug. Ook "can you print helmets on bambu a1 mini", "what size 3d printer do i need for helmets", "how to glue 3d printed helmet together". Zoekaantallen zijn onbekend.
- GEZIEN, vraag op het [Bambu-forum](https://forum.bambulab.com/t/entering-measurements-for-your-head-to-fit-a-helmet/8170): "I'm having trouble figuring out how to cut the helmet into smaller pieces to be able to fit on the print bed."
- GEZIEN, zoekresultaten: algemene gidsen (onder meer Sovol) en losse helmen "split to fit smaller printer" op Printables. Dus er is concurrentie.
- Afgevallen: "how to 3d print a sword" gaat vooral over modelleren en verven. "3d print life size statue" is breder en lijkt op onze gids over te grote modellen.
- Niet gekeken: 405th, I Like To Make Stuff en Cleave op Superhive weigeren gewone curl.

## Wat wij al hadden
Vier Engelse gidsen onder `/click-cuts/gids/`. De helm was daar alleen een punt in de cosplaygids. Aantal delen per printer en het uitlijnen van een dunne schaal ontbraken.

## Eigen proef, GEZIEN
Onze gratis knipper (`tools/split/knip.js`, ongewijzigd) in Node, met een gladde helmschaal van 236 x 298 x 236 mm:
A1 mini 8 delen, Ender 3 4 delen, A1 2 delen. Bij wanden van 2, 3 en 5 mm steeds nul pennen, want de sneden zijn te dun.
Click Cuts maakte van dezelfde maat 2 delen met 2 pennen in blokjes aan de binnenkant (`click-cuts-controle-2212.md`). Dat verschil is het verkoopargument op de pagina.
Vanwege de bekende 3MF-fout raadt de pagina alleen STL aan.

## Plaatsen
- Adres: `https://dortus.com/click-cuts/gids/split-helmet-3d-print/`
- `m4-cutsgids-2312/m4-cutsgids.patch` past op site-main 996fe7e (`git apply`). Losse pagina: `m4-cutsgids-2312/index.html`.
- Interne links staan in de patch: cosplaygids, gids over te grote modellen, FAQ op `/click-cuts/`, slicergids. Ook een regel in `llms.txt`.
- Sitemap, in de patch: `<url><loc>https://dortus.com/click-cuts/gids/split-helmet-3d-print/</loc><lastmod>2026-12-23</lastmod></url>`
- Meten: `utm_source=gids-helmet&utm_medium=zoek&utm_campaign=helmet`, Umami-pagina `gids-helmet`.

## Getest op lokale kopie
Alle interne links en beelden 200, Gumroad 200, HTML-tags sluiten, JSON-LD en sitemap geldig, bekeken op 1280 en 390 pixels breed.

## Nog open voor de keurder
- De handmatige stappen in Blender (stap 4 en 5: Bisect, blokje, gat van 3,2 mm) zijn niet in Blender nagelopen, want dat mag deze rol niet. Graag een keer doen voor plaatsing.
- De beelden tonen het paard, er staat geen helmbeeld op de site. Een helmbeeld in winkelstijl zou de pagina sterker maken.
