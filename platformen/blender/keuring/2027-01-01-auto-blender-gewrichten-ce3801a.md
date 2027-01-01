# Keuring blender-gewrichten Pro 1.2.38 (nek en sleutelbeen), 01-01-2027, automatische keurder
Wat ik keurde: commits df1e5d8..ce3801a (ce3801ab3), bestanden `click_joints/betaald/rig.py` en `e2e/toetsen_rig_omhoog.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
(De opdracht is het ontwerp plus de commitbelofte: de nek volgt het hoofd ook als de sleutelbeenderen aan de nek hangen.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `_lid_kinderen` laat bij een bot die als NECK herkend wordt de kinderen weg waar een SHOULDER onder hangt. `naar_kind`, `_kind_afstand` en `bot_punten` gebruiken dit nu. De nek wijst dan naar het hoofd en niet naar een sleutelbeen. | Feit (uit de diff) | Hoog | Een groene e2e-run van `toetsen_rig_omhoog.py` in 4.2, 5.2 en 5.3. |
| 2 | De fix werkt alleen als `herken()` een sleutelbeen of bovenarm als "SHOULDER" herkent. De test gebruikt de namen `clavicle.k` en `upper_arm.k`, maar `herken` zit niet in de diff. | Vermoeden | Midden | De groene testrun, of de tabel in `herken`. |
| 3 | Voor andere botten geeft `_lid_kinderen` alle kinderen terug. In `bot_punten` is `k + k.children_recursive` dan gelijk aan het oude `children_recursive`, dus er verandert niets voor knie, heup of schouder. | Feit | Hoog | Bestaande rig-toetsen (knieën, enkels, lange botten) blijven groen. |
| 4 | Een nek met één kind of met alleen armkinderen valt terug op alle kinderen (`zonder_arm or kinderen`). Dat is veilig, maar dan blijft de oude fout bestaan. | Feit | Hoog | Een skelet waarvan het hoofd zelf een SHOULDER-afstammeling heeft. Dat is onwaarschijnlijk. |
| 5 | Of de neksnede in het echte Rocketbox-model nu recht loopt, staat niet in de tekst. Alleen de synthetische proef dekt het. | Vermoeden | Laag | Een schermafbeelding van het echte model met de nieuwe snede, door Daan of Iris bekeken. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De test is nieuw. Bestaande toetsen zijn niet aangepast om te slagen: `figuur()` kreeg alleen een parameter `biped=False` met dezelfde standaard. | Feit | Hoog | Tests niet aanpassen om te slagen |
| 2 | `rig.py` is veel groter dan 400 regels (de wijzigingen staan rond regel 1283) en groeit nu met 13 regels. Dit probleem bestond al voor deze wijziging. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` en de Pro-changelog staan niet in de wijziging, en een versieverhoging in het manifest ook niet. Bij een "testversie" is dat te verdedigen, maar bij uitbrengen moet het nog. | Vermoeden | Midden | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels of wachtwoorden in de diff. Er is geen beeld, geluid of spelerstekst. Het getal "gezien op Microsoft Rocketbox" staat in een commentaar zonder bron of label. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | In de test staat `hals` in `figuur()` ongedefinieerd als `nek=False` en `biped=True` samen gebruikt worden. Nu gebeurt dat niet, want de aanroep gebruikt `nek=True`. | Vermoeden | Midden | Onderhoudbaarheid van tests |
| 6 | Op Blender onder 4.5 slaagt de test ook als het hoofd niet los komt (`check(bpy.app.version < (4,5,0))`). De controle op het laagste punt van het hoofd wordt daar dus overgeslagen. Alleen de eerste controle (richting van de nek) bewijst de fix daar. | Feit | Hoog | Tests moeten echt iets bewijzen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een neksnede die schuin door de borst loopt is voor een koper meteen zichtbaar fout. Dit herstelt dat vermoedelijk voor 3ds Max-skeletten. | Na de fix een schermafbeelding van Rocketbox bij de test voegen, zodat Daan of Iris het kunnen zien. | Klein |
| 2 | Andere skeletten (Mixamo, Rigify, Unity) staan niet in de proef. Bij hen kan de nek nu anders gaan uitpakken als daar ook een arm aan de nek hangt. | Eén extra testfiguur met schouderbotten direct aan een ander bot. | Midden |

## Deel C: is het goed genoeg?
Geen klantbeeld, geen blinde test nodig. Ik kan niets zien of spelen, dus ik geef geen cijfers. Het oordeel op beeld en speelplezier blijft bij Daan en Iris: ze moeten het uitgesneden Rocketbox-model naast een goed voorbeeld van een concurrent leggen. Dit is een testversie, dus er is geen uitbrengbesluit.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Bij uitbrengen: `architectuur.md`, de Pro-changelog en de versie in het manifest bijwerken.
- Een run-uitslag (groen in 4.2, 5.2 en 5.3) erbij zetten. Die zag ik niet, dus de zekerheid over punt A1 en A2 is voorlopig hoog op de code, midden op het werkelijke gedrag.
- De test onder 4.5 strenger maken, zodat hij niet slaagt als het hoofd ontbreekt.
- `hals` in `figuur()` ook laten bestaan bij `biped=True` zonder `nek`, of dat met een assert afdwingen.
- Een schermafbeelding van het echte Rocketbox-model met de nieuwe neksnede.
- `rig.py` op termijn opsplitsen (ver boven de 400 regels).

---
Automatische keurder, model `claude-sonnet-5-5`, 21593 tokens in, 4180 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
