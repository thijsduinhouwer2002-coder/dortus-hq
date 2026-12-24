# Keuring D82 (van gratis naar Pro op dortus.com) · D88 · do 24 dec 2026, 06:20 NL
**D82 zoals hij lag: NEE, 7. Met `d88-site.patch`: JA, 8.** Basis 31fbda0 (live sinds vanochtend, na de35f84), 23 pagina's. Niets geplaatst, niets gerenderd, niet in een browser gezien. De nieuwe zinnen schreef ik zelf: lees ze bij het plaatsen een keer als koper (deel 2).
**Plaatsen:** in een verse kopie van de site `git apply --check <pad>/d88-site.patch`, dan `git apply`. Of `python <pad>/d88-wissel.py A`: zelfde uitkomst. D82 zelf niet meer plaatsen.
## 1. Past hij, en blijft alles heel? Ja (GEZIEN, op eigen kopie)
| Controle | Uitslag |
|---|---|
| Past hij | D82 op de35f84: ja. D88 op de35f84 en 31fbda0: ja; regeleindes gelijk |
| Links, ankers, opbouw (`d57-controle.py links`) | 174 pagina's, 5564 links, geen fout. **D82 gaf er drie:** het rijtje 8, 6, 3, 3, 2 verdween van /avatar/, vroid-figure en /click-joints/. Teruggezet |
| Kerst | alle 23 pagina's hebben het script, dus de nieuwe knoppen tonen tot 27 dec ook $13.30 (uit de code gelezen). M61 erbovenop: SCHOON. `d68-m61.sh` zelf niet gedraaid, alleen het script erin |
| Andere patches na D88 | op de35f84 passen D57-partner (ja en nee) en D74 (twee). `d57-gidsen.patch` past niet, ook niet op de kale site: los punt |
| Demo eruit, na een ja van Thijs | `python <pad>/d88-wissel.py B` bovenop A werkt (op de35f84), links goed. `d82-demo-weg.patch` en `d82-wissel.py B` niet meer los gebruiken |

## 2. Wat ik veranderde
| Was in D82 | Is nu | Waarom |
|---|---|---|
| "Look between the legs." (7 pagina's) en "Look at the legs first." (13 gidsen) | "Check the outfit first." | leest raar bij een animemeisje; staat zo al op /try/ |
| "usually costs you the knees and hips" (4 pagina's) | "With a long coat, or trousers whose legs touch, Pro usually skips the knees and hips." | "costs you" schrikt af naast een koopknop; zelfde zin als /try/ |
| gidsen: "With a clear gap ... there is room for knee and hip joints" | "A clear gap between the legs works best." | te veel beloofd: ons Mixamo-figuur verloor zijn heupen om een andere reden (te dicht bij een ander gewricht) |
| "... your money back on Gumroad." en meteen erna "Send it to us." | "Or send us your character." | het leek alsof je je geld moest opsturen |
| Mixamo-gids: alleen VRoid-uitleg | erbij: "On our own test figure with a Mixamo rig it placed 7 of 9 joints, without the hips." | eigen cijfer van die groep |
| MMD en twee VRChat-gidsen | erbij: "We haven't tried an MMD model yet." / "an avatar from BOOTH yet." | hoort bij een betaalknop te staan |
| /avatar/ en vroid-figure: "placed fewer. In a dress ..." | "placed 8, 6, 3, 3, 2 and 0 of the 9 joints. The 8 and 6 wore a dress and a short skirt and got both knees and both hips. The other four wore trousers or a long coat." | rijtje terug, kleding erbij; op /click-joints/ een korte versie |

## 3. Eerlijk, en helpt het de twijfelaar?
Ja. Cijfers en kleding kloppen met D70 en de docs. "Usually" blijft nodig: dat rakende benen de reden zijn is sterk, niet bewezen (E19). De tip dat je kleding in VRoid Studio kunt wisselen maakt van een nee een oplossing. **Geld terug:** op Gumroad Pro staat (curl, vandaag) "14-day money back guarantee" en bij "What if it doesn't work for me?": "You have 14 days to get your money back." Onze zin zegt hetzelfde en noemt overal Gumroad.

## 4. Pro als hoofdknop, per gids
| Gids | | Reden |
|---|---|---|
| VRoid, VTuber, VRChat print, VRChat figure | ja | eindigt bij een poseerbaar figuur, dat doet Pro |
| MMD | ja, net | nooit op MMD getest; alleen met de zin erbij |
| Meshy/Tripo, articulated, poseable, Mixamo, hinge | ja | de stappen gebruiken Pro, of noemen het als snelle weg |
| **VRM to STL** | **nee** | wil een bestand omzetten; gewrichten zijn een zijpad |
| **Ball joint** | **nee** | alle stappen zijn met de gratis versie |
| **Print in place** | **nee** | handwerk in Blender; Pro maakt zulke gewrichten niet eens |

**Opgelost in de patch:** bij de drie nee's is de gratis add-on de hoofdknop en Pro de tweede, met eigen tekst erboven.
## 5. Knoppen op 390 px (css gelezen en tekst gemeten met ons eigen lettertype, niet gezien)
Er is 355 px. Gidsen: drie knoppen onder elkaar, 216, 212 en 327 breed, ongeveer 43 hoog, links uitgelijnd. Kit: twee onder elkaar, 275 en 283. /avatar/: "Try one joint with the free version" is een kleine tekstlink van 13 px, past naast "How it works". Op 360 px breekt de demoknop in twee regels. Niets valt buiten beeld.
**Hierna (niet in deze patch):** sinds vanochtend staat `/click-joints/joint-check/` live: je sleept je VRoid erin en ziet welke gewrichten waarschijnlijk lukken. Dat is het beste antwoord op "Will it work on yours?". Zet die link bij de kledingzin op /avatar/, vroid-figure, /click-joints/ en de VRoid-gids. Ook: bronnen `dortus-avatar` en `dortus-kit-knop` in `meters/bronnen.py`.
