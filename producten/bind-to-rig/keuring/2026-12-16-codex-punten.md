# Keuring Click Bind v0.1, Codex-punten, 16 dec 2026 02:31, keurder-click-bind
Wat ik keurde: de werkkopie van `producten/bind-to-rig/` (nog niet gecommit, boven 0f2e625cfa): `click_bind/{__init__,controle,huid,botten,kern,strikt}.py`, `proef/codex.py`, `codex-voor.txt`, `codex-na.txt`, `proef/fouten.py`, `LEESMIJ.md`, `dist/click_bind-0.1.0.zip`. Getoetst tegen `organisatie/codex/click-bind/keuring.md` en de opdracht van de hoofdchat (A1, A2, A3, A4, A5, A7, A6 met A9, B2, kern onder 400 regels, een test per punt).
Akkoord: nee (twee kleine moet-punten, zie onderaan; de rest is in orde)

Zelf gedraaid (GEZIEN, Blender 5.3.0, achtergrond, fabrieksinstellingen):
- `proef/codex.py`: `CB_CODEX 11 van 11 goed`, regel voor regel gelijk aan `codex-na.txt`.
- `proef/fouten.py`: `CB_FOUTEN_OK 5.3.0`, exit 0.
- De zip in `dist/` is byte voor byte gelijk aan `click_bind/` (alle 7 bestanden).
- Eigen extra proeven (script alleen in mijn kladmap, niet in de repo), uitslag hieronder bij de punten.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Opgelost. Het oude `opruimen()` op naam is weg (grep vindt niets in `click_bind/`). `kern.py:172-181` onthoudt vooraf de pointers van alle objecten en meshes en verwijdert bij een fout alleen wat er nieuw bij kwam. Hulpobjecten op het goede pad gaan weg via `_weg` op het object zelf. Test A1 (lege mesh, vreemd `cb_hand_sculpt`, Empty `cb_huid`, losse mesh zonder gebruiker) en A1b (geforceerde fout in `_heat`, objecten 4 naar 4, meshes 3 naar 3) slagen. Eigen extra: een object `cb_huid` met mesh `cb_huid_bron` in een **ander tafereel** blijft na een geslaagde binding staan. | Feit | Hoog | |
| A2 | Opgelost. `controle.py:15-19` telt `me.users` min de fake user, dus ook een niet-geselecteerde kopie telt. Beide Codex-varianten getest (beide gekozen, en alleen het positieve blok gekozen terwijl de kopie niet geselecteerd is): CANCELLED, geen groepen, geen parent. Tegenproef aparte data met schaal Z 1,1: elk blok 100% eigen bot. Eigen extra: mesh met **shape keys** (VRoid heeft die) telt 1 gebruiker en wordt niet geweigerd; mesh met fake user ook niet. | Feit | Hoog | |
| A3 | Opgelost. `huid.py:83-88` slaat alleen het gekozen grootste label over; de binnen-toets `huid.py:96` vergelijkt met `t > c`, dus een even groot stuk telt niet als omhulsel. Beide volgordes in `codex.py`: pos L=1,00, neg R=1,00. Eigen extra: dezelfde twee volgordes **met Keep left and right apart uit** (dus de zijfilter kan de fout niet meer verbergen): ook beide 1,00. Gelijke losse schoenen (lijf plus twee even grote losse schoenblokken, Codex vroeg dit): met en zonder zijfilter volgt elke schoen 100% zijn eigen voetbot. | Feit | Hoog | |
| A4 | Opgelost door weigeren. `controle.py:20-22` weigert alleen bij een vergrendelde groep met de naam van een vervormend bot; `_schrijf` raakt alleen botnamen aan. Test: CANCELLED, slot en gewicht 1 blijven. Eigen extra: een vergrendelde groep `mijn_handwerk` (geen botnaam) blokkeert niet en blijft na binden staan, met slot. | Feit | Hoog | |
| A5 | Opgelost door weigeren, Mirror wordt niet toegepast (`controle.py:23-26`). Test met spiegelobject rig en groepsspiegeling: CANCELLED, Mirror staat er nog, 8 punten, geen groepen. Elke Mirror wordt geweigerd, ook het werkende Left/Right-geval van Codex: streng maar eerlijk, en LEESMIJ regel 65 zegt het. | Feit | Hoog | |
| A7 | Opgelost. `controle.py:9-11` stopt voor iets verandert. Test: CANCELLED, geen parent, geen modifier op beide blokken. | Feit | Hoog | |
| A6 detector | Opgelost. `botten.py:20-26` meet vingerlengte en righoogte in wereldruimte. Handproef letterlijk volgens Codex (ik heb de maten in `codex.py:217-240` nagerekend): oud [1, 0], nieuw [1, 1]. | Feit | Hoog | |
| A6 melding | **Niet helemaal.** Een herkende hand waar minder dan 20 vlakken in de buurt liggen wordt in `kern.py:229-231` stil overgeslagen: hij komt niet in `r["handen"]`, dus ook niet in "coarse used for". Eigen proef (handrig plus een armblok van 6 vlakken): melding `Hands: 0 refined`, niveau INFO, terwijl de hand wel herkend is. Dat is precies de stil overgeslagen hand uit Codex deel C, en de opdracht vraagt per hand verfijnd, grof of niet herkend. Bij een onderverdeelde arm: `Hands: 1 refined`, goed. Er is ook geen test die de tekst van de melding controleert; `codex.py` toetst alleen `handen()`. | Feit | Hoog | Na de fix: dezelfde proef geeft "coarse used for hand" (of iets gelijkwaardigs) en een test in `proef/` die de melding leest. |
| A9 | Claim beperkt: LEESMIJ regel 16 zegt dat besturingsbotten met Deform gewicht kunnen krijgen en dat "0 punten zonder gewicht" niets zegt over kwaliteit. | Feit | Hoog | |
| B2 | Opgelost. Optie heet nu "Keep left and right apart", uitleg "stops one leg pulling the other" (`__init__.py:38`), klopt met `kern.py:282-290`. LEESMIJ regel 12 zegt erbij dat arm tegen lijf niet los blijft. "limbs" komt nergens meer voor. | Feit | Hoog | |
| A8 | Buiten deze opdracht, eerlijk benoemd: LEESMIJ regel 15 zegt dat een fout tijdens het schrijven naar het tweede model niet getest is. Het commentaar `kern.py:260` ("geen model half gebonden") geldt alleen voor de rekenfase. | Feit | Hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | `kern.py` 314 regels (was 422), validatie apart in `controle.py` (27). Alle bestanden in `click_bind/` onder 400. | Feit | Hoog | ±400 regels |
| B2 | Test per punt: `codex-voor.txt` (oude commit 4680d2c) 1 van 11, nieuw 11 van 11. De enige die oud al slaagt is de tegenproef aparte data, dat hoort zo. Geen bestaande test versoepeld: `fouten.py` toetst nog dezelfde dingen en slaagt. | Feit | Hoog | tests niet aanpassen |
| B3 | **LEESMIJ citeert meldingen die niet (meer) bestaan.** Regel 10: "Fine hands failed, coarse used: ..." staat nergens in de code; de echte tekst is "Hands: N refined, coarse used for ..." (regel 14 heeft het wel goed). Regel 55: "Click Bind failed: need an armature with bones and a mesh with vertices"; `fouten.py` geeft nu "Click Bind: nothing changed. select at least one mesh with vertices" en "... the armature has no bones" (zelf gezien). Regel 54 toont de oude meldingsvorm met "\|" zonder de Hands-regel. | Feit | Hoog | eerlijk, beloof niet meer dan getest |
| B4 | LEESMIJ regel 56 noemt ook 4.2.23 LTS voor `codex.py`; ik draaide alleen 5.3.0. | Vermoeden niet getoetst | Midden | GEZIEN alleen wat gezien is |
| B5 | Geen persoonsgegevens gezien in de gekeurde bestanden. | Feit | Hoog | regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De weigermeldingen zijn duidelijk en zeggen wat je moet doen (Make Single User, unlock, apply Mirror). Goed. | | |
| C2 | Een Mirror-model (veel beginners modelleren half) wordt altijd geweigerd, ook als de namen goed zijn. | Later: Mirror op een kopie toepassen en de gewichten terugzetten, of alleen weigeren bij namen die niet spiegelen. | midden |
| C3 | Meerdere weigeringen achter elkaar in één lange regel (A2-melding met twee objecten is al ruim 200 tekens). | Eerste probleem plus "and N more". | klein |

Deel C cijfers: niet van toepassing, dit is een codefix zonder beeld of winkeltekst.

## Moet (blokkeert akkoord)
1. **Stil overgeslagen hand in de melding** (`kern.py:229-231`, `__init__.py:64-71`): een herkende hand zonder genoeg vlakken moet in de melding staan (bijvoorbeeld in `r["handen"]` met terugval of een eigen status), niet als "0 refined" met INFO. Plus een test in `proef/` die de meldingstekst leest en eerst faalt.
2. **LEESMIJ meldingen gelijktrekken met de code**: regel 10 ("Fine hands failed..."), regel 54 (meldingsvorm), regel 55 (oude foutmelding van `fouten.py`).

## Kan (mag later)
- Codex-moet die niet in deze opdracht zat en nog open staat voor uitbrengen: Ctrl+Z met de hand in de interface (LEESMIJ regel 57 zegt eerlijk: niet getest).
- A8: schrijffout bij het tweede model simuleren, of het commentaar `kern.py:260` beperken tot de rekenfase.
- B4: `codex.py` ook in 4.2.23 draaien voor de claim, of de claim weghalen.
- C2 en C3 hierboven.

## Nakeuring, 16 dec 2026, keurder-click-bind
Alleen de twee moet-punten. **Akkoord: ja.**

Zelf gedraaid (GEZIEN, Blender 5.3.0): `proef/codex.py` 13 van 13 goed, gelijk aan `codex-na.txt`. Mijn eigen extra script opnieuw: alle eerdere uitkomsten gelijk, en de proef met 6 vlakken rond de hand geeft nu `Hands: hand coarse` (was `Hands: 0 refined`); onderverdeeld `Hands: hand refined`. De zip in `dist/` is byte voor byte gelijk aan `click_bind/`. `kern.py` 317 regels.

| # | Punt | Uitslag |
|---|---|---|
| 1 | Stil overgeslagen hand | Opgelost. `kern.py:229-233` zet een herkende hand met te weinig model als `coarse` in het rapport; `__init__.py:30-49` (`melding`) meldt elke hand met naam en status en geeft WARNING bij coarse of niet gevonden. Nieuwe proeven A6b (echte operatorrun) en A6c (meldingstekst en waarschuwing, 3 gevallen) falen op de oude code (andere tekst, `melding` bestaat niet) en slagen nu. |
| 2 | LEESMIJ meldingen | Opgelost. Regel 10, 54 en 55 geven de meldingen nu zoals de code ze maakt; de oude teksten "Fine hands failed" en "need an armature" komen niet meer voor. |

Kan (blijft): Ctrl+Z met de hand testen voor uitbrengen (moet van Codex), A8, en "Hands: not found" geeft nu ook een waarschuwing op rigs zonder vingers (bijvoorbeeld KayKit), wat eerlijk is maar bij elk zulk model geel kleurt.
