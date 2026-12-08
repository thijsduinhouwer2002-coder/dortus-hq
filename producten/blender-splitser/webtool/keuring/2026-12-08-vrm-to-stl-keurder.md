# Keuring VRM naar STL, 2026-12-08, keurder-agent
Wat ik keurde: tak webtool-vrm-to-stl van dortus, commit 0655af9: tools/vrm-to-stl/ (index.html, app.js, vrm.js, vox.js), de kaart in tools/index.html en de regel in sitemap.xml. Zelf gedraaid: draai.mjs op AvatarSample_D.vrm (VRM 0.x) en v1.vrm (VRM 1.0), trimesh-check.py op de uitkomst, eigen vooraanzicht van de STL's (puntenwolk vanaf voren), en de schermafdrukken in vrm-to-stl/kijken/ met eigen ogen bekeken.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen |
|---|---|---|---|---|
| A1 | VRM 0.x (AvatarSample_D): rest en armen omlaag, 150 en 250 mm, los en dicht: alles klopt. Dicht is waterdicht, 1 lichaam, hoogte 150,2 en 250,2 mm, armen omlaag 47,2 mm breed. Vooraanzicht ziet er netjes uit. | Feit (zelf gedraaid) | hoog | . |
| A2 | VRM 1.0 (v1.vrm) met armen omlaag (de standaard): op schouderhoogte (115 tot 125 mm) blijven repen huid en mouw in T-houding naar buiten steken, tot 30 mm opzij. In het dichte STL zitten die als platte vinnen aan de schouders vast. Te zien in mijn vooraanzicht en ook in de eigen schermafdruk van de bouwer (shot_1366_klaar_vrm1.png). draai.mjs noemt dit toch "GOED", want het kijkt alleen naar maten en waterdicht. | Feit | hoog | . |
| A3 | Oorzaak: in dit bestand hangen J_Roll_L/R_UpperArm en J_Aim_L/R_TopsUpperArm (met VRMC_node_constraint) onder de schouder, naast de bovenarm, niet eronder. vrm.js draait alleen de bovenarm en zijn kinderen, dus hoekpunten die op die roll/aim-botten wegen blijven staan. | Feit (hiërarchie uit het bestand gelezen) | hoog | . |
| A4 | Echte VRoid Studio-exports in VRM 1.0 hebben vermoedelijk dezelfde J_Roll/J_Aim-botten met constraints, dus de belofte "VRM 0.x and 1.0" met armen omlaag gaat dan net zo mis bij gewone gebruikers. | Vermoeden | middel | Een VRM 1.0 uit VRoid Studio zelf exporteren en door draai.mjs halen. |
| A5 | "Make solid" geeft in alle 8 gevallen per bestand een waterdichte vorm op de goede hoogte (binnen 0,4 mm). | Feit | hoog | . |
| A6 | LEESMIJ zegt dat het VRM 1.0-voorbeeld 2 lichamen geeft; mijn trimesh-telling en de pagina zeggen 1 ("Yes, one solid"). Bewijs en uitkomst lopen uiteen. | Feit | hoog | . |
| A7 | Niets geüpload: app.js leest het bestand met arrayBuffer en maakt de STL als blob; CSP staat alleen self, jsdelivr en de teller toe. De hash van de importmap in de CSP klopt (zelf nagerekend). | Feit (code gelezen) | hoog | . |
| A8 | Schermafdrukken lopen achter op de code: shot_1366_klaar.png en shot_390_klaar.png tonen "Takes 5 to 20 seconds" en missen de link naar de Blender-gids; de code zegt "10 to 40 seconds" en heeft die link wel. | Feit | hoog | . |
| A9 | De balk "Dortus / Free tools / Convert a VRM" midden in de 1366-schermafdrukken is de plakkende kop in een schermafdruk van de hele pagina, geen fout op de pagina. | Vermoeden | middel | Echte browser op 1366 scrollen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen |
|---|---|---|---|---|
| B1 | Geen "AI" in tekst, geen persoonsgegevens, geen bewering dat wij printten. | Feit | hoog | . |
| B2 | Link naar Click Joints Pro heeft utm_source=vrmtool (eigen bron, anders dan de gids met dortus-vrm-stl). | Feit | hoog | . |
| B3 | "get an STL you can print" (meta, og, JSON-LD) en "one solid you can print" (kaart): het is waterdicht getest, niet geprint. Grensgeval: het belooft printbaarheid. "an STL for your 3D printer" (zoals de lede al zegt) is veiliger. | Feit | middel | . |
| B4 | "adds ball and hinge joints, so the arms and legs can turn": een bewering dat het beweegt. De Click Joints-pagina zegt zelf "poseable", maar onze regel is geen beweging beloven zonder bewijs. Zachter: "ball and hinge joints made to turn" of de FAQ-zin "Read its page for what it does and does not do" ook hier. | Feit | middel | . |
| B5 | Belofte "VRM 0.x and 1.0 ... arms down" is breder dan wat goed werkt (zie A2): beloof niet meer dan getest is. | Feit | hoog | . |
| B6 | Pagina Engels, gewone woorden, eerlijke uitleg over wat verloren gaat (rasterstap, kruimels). Credits voor Manifold, VRM Consortium en pixiv in de voet. | Feit | hoog | . |

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Heel eenvoudig: bestand erin, één knop, maat en "waterdicht" direct zichtbaar, download met nette naam (avatar-150mm-solid.stl). | . | . |
| C2 | Gezichtskaartjes standaard uit, met uitleg waarom. Goed gekozen. | . | . |
| C3 | Deelnamen als "FaceMouth 00 FACE" zijn technisch; voor een VRoid-gebruiker herkenbaar genoeg. | Eventueel vriendelijke namen (Mouth, Eye white). | klein |
| C4 | Op 390 breed staat alles onder elkaar, geen zijwaarts scrollen, knop en download goed te raken; het voorbeeld scrolt na het maken naar het beeld. | . | . |
| C5 | Wachttijd 10 tot 40 seconden zonder voortgang; bij VRM 1.0 zag ik 25 s in Node. | Een simpele voortgang of tijd lopend tonen. | klein |
| C6 | Een gebruiker met een VRM 1.0 krijgt vinnen aan de schouders zonder waarschuwing, en "Closed: Yes, one solid" voelt dan als goed. | Zie Moet 1. | middel |

## Moet (blokkeert akkoord) / Kan (mag later)
Moet:
1. Armen omlaag bij VRM 1.0 repareren: ook de botten die onder de schouder naast de bovenarm hangen en op de bovenarm volgen (VRMC_node_constraint roll/aim, bijv. J_Roll_*_UpperArm, J_Aim_*_TopsUpperArm) meedraaien, of hun gewicht aan de bovenarm geven. Daarna v1.vrm opnieuw door draai.mjs en zelf vooraanzicht bekijken: geen vinnen op schouderhoogte.
2. draai.mjs een echte controle geven op armen omlaag, zodat dit niet meer als "GOED" doorgaat: bijvoorbeeld geen hoekpunten boven de schouderhoogte buiten de schouderbreedte, of breedte armen omlaag kleiner dan een grens.
3. Nieuwe schermafdrukken van de huidige code (1366 en 390, VRM 0.x en 1.0) en LEESMIJ rechtzetten (2 lichamen klopt niet meer).
4. Als 1 niet lukt in deze run: belofte inperken (VRM 1.0 alleen "as in the file", of een duidelijke melding op de pagina), niet meer beloven dan getest.

Kan:
1. "an STL you can print" en "one solid you can print" vervangen door "an STL for your 3D printer" (B3).
2. "so the arms and legs can turn" verzachten (B4).
3. Een VRM 1.0 uit VRoid Studio zelf testen (A4).
4. Voortgang tijdens dicht maken (C5), vriendelijkere deelnamen (C3).

## Nakeuring
Wat ik keurde: commit 3f60b2a op tak webtool-vrm-to-stl, alleen moet 1 tot 4.
Akkoord: ja

| Moet | Oordeel | Bewijs |
|---|---|---|
| 1 Armen omlaag VRM 1.0 | Klopt. Als de bovenarm onder de schouder hangt, draaien alle kinderen van de schouder mee (ook J_Roll/J_Aim). | Zelf gedraaid (POSE=down H=150): v1.vrm dicht 40,8 x 30,6 x 150,1 mm (was 58,6 breed), waterdicht, 1 lichaam. Mijn vooraanzicht en zijaanzicht: geen vinnen meer op schouderhoogte, schouders en armen netjes. AvatarSample_D onveranderd: 47,2 x 26,8 x 150,2 mm, waterdicht, 1 lichaam. GEZIEN |
| 2 Controle in draai.mjs | Klopt. Meldt "schouder opzij" (D 17,7 mm, VRM 1.0 17,5 mm bij 150 mm) tegen een grens van 15% (22,5 mm); de oude vinnen (tot 30 mm) zouden nu falen. | Log van mijn eigen run. GEZIEN |
| 3 Schermafdrukken en LEESMIJ | Klopt voor de geometrie: shot_1366_klaar_vrm1.png toont de figuur zonder vinnen, 40,8 x 30,6 x 150,1 mm, "Yes, one solid"; nu ook 390 voor VRM 1.0. LEESMIJ noemt de reparatie en de controle. Kleine rest: de afdrukken tonen nog de oude zin "so the arms and legs can turn"; de code heeft al de nieuwe zin. Geen blokkade. | Zelf bekeken. GEZIEN |
| 4 Belofte inperken | Vervalt, want 1 klopt. | . |

Ook gezien: kan 1 en 2 gedaan ("for your 3D printer", "ball and hinge joints between the parts"); geen "you can print" of "can turn" meer in de pagina of de kaart.
Blijft kan: een VRM 1.0 testen die echt uit VRoid Studio komt; voortgang tijdens dicht maken; schermafdrukken een keer verversen zodat de nieuwe tekst erop staat.
