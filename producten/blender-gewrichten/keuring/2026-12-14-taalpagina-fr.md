# Keuring: Franse landingspagina Click Joints (dortus-site/click-joints/fr/index.html)

Keurder: aparte keurder (Frans moedertaalniveau), 14 dec 2026. Bekeken: broncode, schermafbeelding headless Edge 1280 breed via http://127.0.0.1:8765/click-joints/fr/, vergeleken met de Engelse pagina.

**Akkoord: nee** (twee kleine Moet-punten; na die twee is het ja, geen nakeuring van de hele pagina nodig)

## Deel A: taal en vindbaarheid
| Punt | Oordeel |
|---|---|
| Vouvoiement, toon | Goed, overal "vous", klinkt niet vertaald. Droom eerst in de lead ("sur votre bureau ?") werkt. |
| Zoekwoorden | "figurine articulée", "imprimer en 3D", "rotules", "Blender" staan in titel, h1-lead en meta. "figurine personnalisée" ontbreekt (Kan). |
| Typografie | Zichtbare tekst: overal espace insécable vóór : ; ? ! (28 stuks). Alleen in title, meta description, og en JSON-LD gewone spaties (Kan). |
| Prijsnotatie | "19 $", "49 $", "0 $" correct Frans. |
| Fout | "capture d'écran" betekent een stilstaand screenshot; voor een video is het "enregistrement d'écran" (Moet 2). |
| Cijfer A | 8 |

## Deel B: eerlijkheid
| Punt | Oordeel |
|---|---|
| Wij printten / s'emboîter | Nergens. FAQ "Avez-vous imprimé ces figurines ?" zegt eerlijk: rendus, pas des photos d'impressions. "en un clic" gaat over de muisklik, zoals de bron. |
| Cijfers | 9 sur 9 en 7 sur 9 gelijk aan bron; 135 graden, 30 cm, 14 dagen, 5 personen, 1.2.25 gelijk. |
| Functies | Stap 2 zegt "rotules ... aux hanches", maar de resultaatkaart (en de bron) zegt charnières aux hanches. Tegenspraak op dezelfde pagina (Moet 1). Verder niets wat de Engelse pagina niet noemt. |
| Munt | Geen claim over betalen in eigen munt; FAQ zegt dollars US plus TVA waar van toepassing. Goed. |
| Gedachtestreepjes | 0. |
| Persoonsgegevens | Alleen thijs@dortus.com. |
| Links | Gumroad Pro, Studio, zip en Extensions met utm_source=dortus-fr. hreflang en, de, es, fr, id, pt-BR, x-default; alle mappen bestaan. Demo-video en beelden laden. |
| Cijfer B | 7 (door Moet 1) |

## Deel C: zou een Franstalige maker kopen?
| Punt | Oordeel |
|---|---|
| Eerste scherm | Sterke kop, echte video met VRoid-avatar, prijs en garantie direct zichtbaar. |
| Twijfel | Eerlijk dat de add-on Engels is en dat beelden renders zijn: wekt vertrouwen. |
| Cijfer C | 8 |

## Moet
1. Stap 2, oud: `rotules aux épaules, au cou et aux hanches.` Nieuw: `articulations aux épaules, au cou et aux hanches.`
2. Figcaption, oud: `Vraie capture d'écran dans Blender :` Nieuw: `Vrai enregistrement d'écran dans Blender :`. Aria-label video, oud: `Capture d'écran vidéo dans Blender` Nieuw: `Enregistrement d'écran dans Blender`.

## Kan
- Hero-noot: "satisfait ou remboursé 14 jours" naar "satisfait ou remboursé pendant 14 jours".
- "Bande de test de jeu" naar "Barrette de test d'ajustement" ("jeu" is vaktaal, leest als "spel").
- Gratuit: "Angle de pliage" naar "Amplitude de pliage" (bron: bend range).
- Studio: "jusqu'à 5 personnes" naar "de 5 personnes maximum"; "aussi sur commande" naar "y compris sur commande".
- FAQ: "Dans quelle monnaie je paie ?" naar "En quelle devise est le prix ?" (past bij vouvoiement).
- Stap 1: "Mettez-le à environ 30 cm" naar "Mettez-le à l'échelle, environ 30 cm de haut".
- Meta description: "figurine personnalisée" opnemen; espace insécable in title/meta/JSON-LD.
- Mailto-onderwerp "My print" naar "Ma figurine imprimée".
