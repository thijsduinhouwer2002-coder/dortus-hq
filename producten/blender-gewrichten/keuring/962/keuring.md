# Keuring plakkaart Click Joints Pro 1.2.16, za 5 dec 2026, Lotte
Wat ik keurde: `producten/blender-gewrichten/winkel/plak-1.2.16.md` en `winkel/pro-volgende.md` onder 1.2.16 (main a550660), zip uit 8facd57
Akkoord: **nee** (één zin belooft iets wat de add-on niet doet; klein te herstellen)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | "marked "glue this joint" in the list **and in README.txt**" (2b en pro-volgende.md) klopt niet voor een koper. README.txt schrijft alleen ons eigen kitscript `levering/maak_kit.py` (regel 296). In de add-on zelf (`click_joints/`, 8facd57) staat nergens "README" of ".txt"; de zip (52 bestanden) heeft geen README. Een koper die Figure from rig draait, krijgt dus geen README.txt. | feit (git grep op 8facd57, unzip -l van de eigen bouw) | hoog | een plek in `click_joints/` die README.txt schrijft |
| 2 | "in the list": de lijmtekst komt in `overgeslagen` en dus in de melding "Skipped: ..." (rig.py 1347 en 1383) en in `cj_rig_overgeslagen`. Het paneel toont dat niet als lijst; de koper ziet het in de waarschuwing onderaan. "list" is vaag. | feit | midden | paneel.py dat cj_rig_overgeslagen toont |
| 3 | Elk been een eigen deel op vier VRoid-avatars, 300 mm, Blender 5.2.3: GEZIEN in `proeven/953-kit/` (D, E, F, Shino: dijen_samen leeg, gelijmd leeg) en met eigen ogen in exploded.jpg van Shino en F (stap2): twee losse dijen. | feit | hoog | |
| 4 | "one avatar went from 6 to 8 joints": F stap1 6, stap2 8 (beide schouders kogel). GEZIEN. | feit | hoog | |
| 5 | Kleinere schouderkogel, tot 3 mm: code 8facd57 rig.py (lus over kleinere maten), code door Daan gekeurd (#959). | feit | hoog | |
| 6 | Zip: zelf gebouwd met pro-zip-vast.sh uit 8facd57: **GELIJK aan de geteste zip**, manifest Click Joints Pro 1.2.16. | feit | hoog | |
| 7 | Live pagina's (curl 22:30 NL): elke te vervangen zin staat er (Gumroad versieregel, "1.2.15 is a free update", zipnaam, "What's new in 1.2.15"; itch "Version 1.2.15. GPL"; BOOTH versieregel en 更新情報). BOOTH: '1.2.15 以降' en de testalinea van 1.2.15 laten staan klopt (1.2.16 valt onder 以降; de test is die van 1.2.15). Geen nieuwe Japanse tekst om te beoordelen. | feit | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "print tested", "we printed", "clicks" of AI. Cijfers met GEZIEN en bron. Geen persoonsgegevens. | feit | hoog | harde regel 2 en 5 |
| 2 | "If no hip joint fits": eerlijk, want de naad was in de vier kits niet nodig en alleen los op Shino getest. Goed verwoord. | feit | hoog | beloof niet meer dan getest |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Op niveau van de beste? | 7 | Concreet en controleerbaar, beter dan de changelog van [Cleave](https://superhivemarket.com/products/cleave) die alleen functies noemt; maar een zin belooft een bestand dat de koper niet krijgt. |
| Zou ik kopen op basis hiervan? | 8 | Voor een VRoid-koper is "elk been een eigen deel" precies de zorg die weg moet. |
| Zou Thijs er trots op zijn? | 7 | Niet met een belofte die bij de eerste koper met een gelijmde heup niet klopt. |

## Moet (blokkeert akkoord)
1. Haal "and in README.txt" weg uit 2b en uit `pro-volgende.md` (1.2.16). Voorstel: `...that leg gets a flat seam instead, marked "glue this joint" in the Skipped message.`
2. Maak "in the list" concreet zoals hierboven ("in the Skipped message"). 3a en 3b noemen README niet en mogen blijven.

## Kan
- "What's new in 1.2.14" weghalen op Gumroad: de pagina is lang, en 1.2.15 en 1.2.16 vertellen het avatarverhaal al.
