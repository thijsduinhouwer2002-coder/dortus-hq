# Keuring plakkaart Click Joints Pro 1.2.10, 28-11-2026 22:50 NL, automatische keurder
Wat ik keurde: commit 22ceeb33c, bestand `producten/blender-gewrichten/winkel/plak-1.2.10.md` (alleen tekst, geen zip en geen code gezien)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De kaart dekt #410, #411 en #412 en heeft per winkel (Gumroad, Superhive) een blok voor versie, wat is nieuw en bestandsnaam. De volgorde stopt bij de eerste fout. | Feit (uit de tekst) | hoog | n.v.t. |
| 2 | Zip, run 46190992288, sha256 en "alle drie groen" worden als GEZIEN opgegeven. Ik kan niets ophalen. | Vermoeden | midden | De API-uitslag van de run en `sha256sum` op het artefact. |
| 3 | De vier winkelregels volgen de toetsen die de kaart noemt (kogel na Shift-klik, as op laagpoly, leesbare maat, tenen). Dat is consistent op papier. | Vermoeden | midden | De logs van die e2e-toetsen, of een kijkje op de tak. |
| 4 | De Daan-keuring (#438) gold commit 560eb9b. De zip komt van de samenvoeging cd8d22d met gratis 0.1.3. De kaart zegt "geen eigen code erbij". | Vermoeden | midden | `git diff` tussen 560eb9b en cd8d22d en de gekeurde 0.1.3-tak, alleen samenvoegregels. |
| 5 | De datum "1 Dec 2026" staat in 2a en 3a. De kaart staat plakken op 30 nov toe. Alleen 2a zegt dan "30 Nov" te gebruiken. | Feit | hoog | n.v.t. (zie Kan 1) |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De verkoopeffecten staan als GOK, de zip-gegevens als GEZIEN en de afhaalbeweringen met bron. | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 2 | Geen "print tested", geen AI-claims, saleregels en prijzen blijven onaangeroerd. De controle met `grep -ci "print tested"` staat erbij. | Feit | hoog | Geen valse beloftes in de winkel |
| 3 | Geen persoonsgegevens, sleutels of wachtwoorden in het bestand. Alleen openbare winkelpagina's en de repo-URL. | Feit | hoog | Geen persoonsgegevens |
| 4 | Het bestand is 97 regels, ruim onder 400. | Feit | hoog | Bestanden onder ±400 regels |
| 5 | `architectuur.md` noemt `kogel_huid.py` en `leesbare_maat.py` in het zichtbare stuk niet. Dat deel is afgekapt, dus ik kan het niet beoordelen. De code staat op de tak, niet in deze wijziging. | Vermoeden | laag | architectuur.md bijgewerkt |
| 6 | Of tests zijn aangepast om te slagen kan ik niet zien. De kaart zegt dat de tenen-toets echt draait ("niet overgeslagen"). | Vermoeden | laag | Tests niet aangepast om te slagen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De winkelregels zijn vanuit de koper geschreven en noemen de oude foutmelding letterlijk ("Too thin here for a ball joint"). Dat herkent een koper die erop vastliep. | Niets nodig. Eventueel één zin dat de eerste klik nu direct werkt, voor wie net begint. | klein |
| 2 | "Shift + S, Cursor to Selected on a loop" is jargon voor beginners. | Eén korte uitleg erbij of weglaten uit de winkeltekst. | klein |
| 3 | Het blok "What's new" is vier regels lang plus één over 1.2.9. Dat is prima leesbaar. | n.v.t. | n.v.t. |

## Deel C: is het goed genoeg?
Er is geen beeld, video of spel in deze wijziging, dus de blinde test geldt niet. De winkeltekst is een klantzichtbare update, maar ik heb geen concurrentvoorbeeld om naast te leggen. Cijfers geef ik daarom niet. Daan of Iris geeft ze bij het plakken.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Geen vergelijking beschikbaar, alleen tekst. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Een changelog verkoopt op zichzelf niet. |
| Zou Thijs er trots op zijn? | niet te geven | Smaakoordeel, laat ik aan Thijs. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:**
- Geen.

**Kan:**
1. Zet in 3a, 3b en de Gumroad-versieregel er één duidelijke zin bij wat de datum is als er op 30 nov wordt geplakt (nu staat dat alleen bij 2a).
2. Controleer bij het plakken met `git diff` dat cd8d22d alleen een samenvoeging is zonder eigen code, en dat `architectuur.md` `kogel_huid.py` en `leesbare_maat.py` noemt.
3. Maak de verwijzing "de nieuwe bovenkant van #418" in 3b begrijpelijker voor wie de andere kaart niet kent.
4. Overweeg "Cursor to Selected on a loop" in de winkeltekst te vervangen door gewone woorden.

---
Automatische keurder, model `claude-sonnet-5-5`, 21712 tokens in, 5135 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
