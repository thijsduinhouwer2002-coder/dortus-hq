# Controle van de eindbestanden van Click Joints Pro

GEZIEN op 17 december. De bestaande gratis voorbeeldkits D, E en G, gemaakt met Pro, zijn de uitgangsmeting. De nieuwe E en G zijn hier nog niet getoetst. Voor kop en romp komen de aantallen driehoeken, open randen en raakranden overeen met de [eerdere meting](../team/kraag-meting/kit-stl-meting.json). G heeft in deze set geen afzonderlijk hoofd.

GEZIEN in de onderstaande uitvoer. Van 28 delen hebben 12 ten minste één rand die door meer dan twee driehoeken wordt gebruikt. Dat zijn 69 raakranden bij nul open randen. Bij alleen de koppen en rompen controleren zouden we ook fouten in armen en benen missen.

**Proef in geheugen.** Eén exemplaar van elk dubbel vlak bewaren geeft 130 open randen en 67 raakranden. Alleen de 66 paren met exact dezelfde hoekpunten en tegengestelde winding volledig weglaten geeft nul open randen en nog drie raakranden. Eén in de kop van D, één in de romp van D en één in de romp van G. De invoer bleef intact. Een randtelling bewijst geen gesloten volume zonder interne vlakken, geen goede passing en geen printresultaat. Geen automatische reparatie vrijgeven.

**Besluit.** Controleer alle delen van nieuwe kits vóór vrijgave. Onderzoek bij een afwijking de eerste stap waar deze verschijnt, vóór de snede, na de snede of pas bij de STL-export. Houd die diagnose apart van de [wanddiktemeting](../team/kraag-meting/oordeel.md). Een dikkere schil kan het haar verbeteren terwijl een dubbele driehoek bij de snede blijft bestaan.

**Herhalen.** Met Python en NumPy vanaf deze map, gebruik per kit een losse uitgepakte map. De test vergelijkt exacte coördinaten per bestand, zonder afronding. Open betekent één aangrenzende driehoek, raak meer dan twee. De kolommen met na bewaren één kopie. Zonder paar vertrekt opnieuw van de oorspronkelijke vlakken met drie verschillende punten. De laatste kolom is het begin van de SHA256 van de bron.

```text
python3 stlcontrole.py D E G
kit bestand driehoeken open raak herhaald_punt dubbel open_na raak_na tegengesteld open_zonder_paar raak_zonder_paar sha_prefix
D Body_head.stl 177706 0 11 0 10 20 11 10 0 1 9e968ad08863
D Body_left_forearm.stl 21680 0 0 0 0 0 0 0 0 0 e71d4e56606c
D Body_left_shin.stl 51714 0 0 0 0 0 0 0 0 0 887baae31ccc
D Body_left_thigh.stl 30260 0 0 0 0 0 0 0 0 0 883a54fa3250
D Body_left_upper_arm.stl 21746 0 1 0 1 2 1 1 0 0 e02ef8d94716
D Body_right_forearm.stl 21640 0 0 0 0 0 0 0 0 0 df9cc543509b
D Body_right_shin.stl 51664 0 0 0 0 0 0 0 0 0 3d283f665ea2
D Body_right_thigh.stl 27502 0 1 0 1 2 1 1 0 0 cb3766dac946
D Body_right_upper_arm.stl 28544 0 2 0 2 4 2 2 0 0 d6a38a8b09a3
D Body_torso.stl 344204 0 12 0 11 22 12 11 0 1 08ce6ce2d426
E Body_head.stl 238170 0 1 0 1 2 1 1 0 0 0a210c9273ce
E Body_left_forearm.stl 34338 0 0 0 0 0 0 0 0 0 5c4ff38c8236
E Body_left_shin.stl 47710 0 0 0 0 0 0 0 0 0 72d7801bcaf8
E Body_left_thigh.stl 31836 0 0 0 0 0 0 0 0 0 fc55b0ace092
E Body_left_upper_arm.stl 28500 0 1 0 1 2 1 1 0 0 db23cd5b18cd
E Body_right_forearm.stl 29172 0 0 0 0 0 0 0 0 0 8e2eaf9929a0
E Body_right_shin.stl 47742 0 0 0 0 0 0 0 0 0 d0dc8ad4e0f6
E Body_right_thigh.stl 31840 0 1 0 1 2 1 1 0 0 d84aa724a0df
E Body_torso.stl 619382 0 6 0 6 12 6 6 0 0 f438d699298f
G Body_left_forearm.stl 41248 0 0 0 0 0 0 0 0 0 83bc1e9c7171
G Body_left_shin.stl 49292 0 0 0 0 0 0 0 0 0 01d581d3d9d1
G Body_left_thigh.stl 36052 0 0 0 0 0 0 0 0 0 61bed4237ddb
G Body_left_upper_arm.stl 28862 0 6 0 6 12 6 6 0 0 e6e6f3c18200
G Body_right_forearm.stl 39196 0 0 0 0 0 0 0 0 0 5ecaefcf1c0c
G Body_right_shin.stl 49340 0 0 0 0 0 0 0 0 0 c3b7369590ff
G Body_right_thigh.stl 35932 0 1 0 1 2 1 1 0 0 1048c7d8161d
G Body_right_upper_arm.stl 26442 0 0 0 0 0 0 0 0 0 cfa3a5d554e3
G Body_torso.stl 799804 0 26 0 25 48 24 25 0 1 8ceee9056be4
```

## Waar de resterende raakranden liggen

GEZIEN op 17 december 2026 in de bovenstaande oorspronkelijke bestanden. Herhaal met `python3 stlcontrole.py --details D E G`. De meetproef negeert alleen volledige paren met tegengestelde winding en vlakken met herhaalde punten. De bestanden zijn ongemoeid gelaten. Coördinaten en lengtes in STL-eenheden, bij deze kits bedoeld als millimeters. Hoogte betekent de loodrechte afstand van de derde hoek tot de lijn door de rand.

| Bestand | Middelpunt (x, y, z) | Randlengte | Kleinste hoogte |
|---|---|---:|---:|
| D hoofd | 4.858169, 10.723463, 242.961601 | 0.07268906 | 0.03073123 |
| D romp | 17.252828, 20.506514, 140.135422 | 0.24413138 | 0.00721280 |
| G romp | 1.671544, 5.251225, 161.218391 | 0.00032693 | 0.00000137 |

GEZIEN. Op elke rand komen vier verschillende driehoeken samen, twee per richting. De richtingen heffen elkaar op bij een simpele richtingscontrole. Ook nul open randen laat dit door. De twee gevallen op D verschillen sterk in hoogte. Controleer vóór anatomische duiding de transformatie van elk los onderdeel. Bij G is de rand uitzonderlijk kort. Een grens van 0,001 op randlengte zou alleen G aanwijzen. Coördinaten gelden alleen in de oorspronkelijke exportstand.

GEZIEN. Een losse gesloten tetraëder gaf geen melding. Twee gesloten tetraëders met één gedeelde rand gaven precies één melding bij nul open randen, ook met omgekeerde volgorde en winding. Referentie voor het onderscheid tussen een open rand en een rand met meerdere vlakken is de [Blender-handleiding over Select Non-Manifold](https://docs.blender.org/manual/en/latest/modeling/meshes/selecting/all_by_trait.html).

Besluit voor de keuring van de bestaande proef op fix/raakranden. Vergelijk per onderdeel de oorspronkelijke uitvoer met de uitvoer van de kandidaat. Toon voor deze plekken de eerste tussenstap met vier vlakken aan dezelfde rand. Vergelijk in hetzelfde coördinatenstelsel. Bewaar het onderscheid tussen het ontstaan van de fout en het moment dat een export punten laat samenvallen. Alleen uit de eindbestanden volgt geen oorzaak. Geen globale samenvoeging van nabije punten op basis van deze meting.
