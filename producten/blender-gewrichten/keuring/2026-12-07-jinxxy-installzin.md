# Keuring installzin Jinxxy Pro (zip wordt map), ma 7 dec 2026, Lotte
Wat ik keurde: deel 7 van `producten/blender-gewrichten/winkel/plak-jinxxy-pro.md` (commit 861ec7e), issue #1008
Akkoord: ja, met één verplichte woordwijziging (letterlijk hieronder, geen nieuwe keuring nodig)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De oude zin noemt `click_joints_pro-1.2.16.zip`; die naam krijgt een koper op Jinxxy niet. Vervangen is nodig. | feit (deel 7: Jinxxy weigert zip, GEZIEN door hoofdchat) | hoog | |
| 2 | Een zip met alles in één map installeert in Blender: hoofdchat testte 4.2.23 en 5.2.3 (GEZIEN, deel 7). Blender zoekt de manifest ook in één bovenmap, dus dit klopt met hoe Blender werkt. Zelf niet opnieuw gedraaid: ik heb de Jinxxy-zip niet. | feit van een ander | midden | zelf `extension install-file` op de Jinxxy-zip |
| 3 | Jinxxy maakt die zip pas als de koper op "Download All" klikt (de site heeft de knoppen "Download All", "Download All Files", "Download Individually" en de tekst "Zipping", GEZIEN met curl op jinxxy.com). Een koper ziet daarnaast 52 losse bestanden en kan er één los downloaden; dan is er geen zip en klopt "the zip file you downloaded" niet. De zin moet zeggen hoe je aan de zip komt. | feit (knoppen) en vermoeden (dat de koper dezelfde knop ziet als de verkoper) | midden | kopersbibliotheek van Jinxxy bekijken na een eerste verkoop |
| 4 | Bij grote downloads vraagt Jinxxy "one ZIP or separately"; 52 kleine bestanden vallen daar waarschijnlijk niet onder. | GOK | laag | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Belooft niets nieuws, geen AI, geen print- of klikclaim, geen persoonsgegevens. | feit | hoog | harde regels 2 en 5 |

## Deel C: als koper
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Wie Unity-spullen gewend is, klikt op het eerste bestand. Met de knopnaam erin weet hij wat te doen. | knopnaam in de zin | klein |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste? | 8 (met wijziging) | FingerRig op Jinxxy levert ook als map; onze zin zegt met de wijziging precies welke knop en wat je kiest. Zonder wijziging 7. |
| Zou ik kopen? | 8 | installatie is helder |
| Trots? | 8 | eerlijk en getest |

## Moet
Zet in 2b in plaats van de voorgestelde zin letterlijk:
```
Pick the zip file you get with Download All on Jinxxy (do not unzip it).
```
De rest van de installregel ("in Blender 4.2 or newer, go to Edit > Preferences > Get Extensions, ...") blijft.

## Kan
- Na de eerste verkoop op Jinxxy de kopersbibliotheek bekijken of de knop daar ook "Download All" heet; anders de knopnaam aanpassen.
