# Keuring nakeuring leverkit README #950, 05-12-2026, automatische keurder
Wat ik keurde: commit bc69201, alleen het nieuwe bestand `producten/blender-gewrichten/keuring/950/keuring.md`
Akkoord: ja

Ik zie alleen dit keuringsbestand. De README, `maak_kit.py`, `KAART.md` en commit 3769b67 zaten niet in de wijziging, dus wat het bestand daarover zegt kan ik niet controleren. Ik beoordeel dus of het oordeel van Lotte netjes en onderbouwd is, niet of de README zelf goed is.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging raakt de add-on niet, dus de beloften in `ontwerp.md` (gewricht, passing, export) blijven zoals ze waren. | Feit | Hoog | Het diff bevat één nieuw .md-bestand. |
| 2 | De vier moet-punten van Daan #942 (inelkaarzetten, klantentaal, "we'll make the kit again", leverregel) staan als "gedaan" in de tabel. | Vermoeden | Midden | De README in `proeven/932-kit/`, `maak_kit.py` en `KAART.md` bij 3769b67. |
| 3 | De README-uitleg voor kogel en scharnier (opening 0,85 keer de kogel, neusjes, zaagsnede) komt overeen met `architectuur.md`, voor zover ik die tekst kan lezen. | Feit | Midden | Het volledige `architectuur.md` en `scharnier_neus.py`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, sleutels of wachtwoorden in het bestand. | Feit | Hoog | Geen persoonsgegevens |
| 2 | Het bestand is 19 regels. Er is geen code gewijzigd, dus geen tests aangepast en geen `architectuur.md` nodig. | Feit | Hoog | Tests, ±400 regels, architectuur bijgewerkt |
| 3 | Het bestand zegt dat de README nergens beweert dat het klikt of dat wij printten. Daarmee volgt het regel 5. | Vermoeden | Midden | Spelerstekst/klanttekst alleen eerlijk |
| 4 | Bronnen zijn gemerkt: GEZIEN voor het draaien van `klantreden`, DERDEN voor Dummy 13. De claim "GEZIEN" kan ik niet narekenen. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | Het bestand volgt het vaste formulier maar half. Er zijn geen aparte delen A en B, geen kolom feit of vermoeden en maar één cijfer. | Feit | Hoog | Formulier keuren |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in deze wijziging. Ik kan alleen vermoeden dat de klantzinnen uit het bestand prettig lezen. Ze zijn kort en benoemen de reden per gewricht. Een echte lezer kan dat bevestigen.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Zonder namen in `exploded.jpg` moet de koper bestand en kleurvlak zelf koppelen (Kan 2 van Lotte). | Namen in het beeld zetten. | Klein |
| 2 | Een koper met een overgeslagen schouder of nek krijgt geen aanbod. | Een aanbod voor 40 cm, maar pas na een proefrun (Kan 3 van Lotte). | Midden |

## Deel C: is het goed genoeg?
Geen cijfers van mij. Het enige klantzichtbare werk, de README, zit niet in deze wijziging. Ik zie geen vergelijking met een beeld van de concurrent, alleen een tekstvergelijking met Dummy 13. Lotte's 8 is de ondergrens en leunt op die ene tekstvergelijking. Het cijfer blijft dus een vermoeden zolang niemand de README naast Dummy 13 heeft gelegd.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
- Geen.

**Kan**
1. Vul bij een volgende keuring alle drie de cijfers in (top, zelf kopen, Thijs trots) en zet er een beeldvergelijking bij.
2. Zet in `keuring.md` de delen A en B met een kolom feit of vermoeden, zoals het formulier vraagt.
3. Commit 3769b67 zit niet in deze reeks. Noem bij "Wat ik keurde" ook de tak of het pad waar de README te vinden is.
4. Lotte's Kan 1 (Shino rechterheup, de README zegt iets onjuists maar het geval wordt nooit geleverd) is terecht niet blokkerend. Zorg dat de leverregel in `KAART.md` echt voorkomt dat Shino de deur uitgaat.

---
Automatische keurder, model `claude-sonnet-5-5`, 19401 tokens in, 2926 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
