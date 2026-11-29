# Keuring blender-gewrichten plakkaart Pro 1.2.11, 29-11-2026, automatische keurder
Wat ik keurde: commit 6e8c2e491 (bereik b9ef06c..6e8c2e4): KAART.md, winkel/plak-1.2.10.md, winkel/plak-1.2.11.md, winkel/pro-zip-vast.sh
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De opdracht (#455) was: 1.2.10 en 1.2.11 in één plakkaart, zonder deadline, met de zip vast als commit plus inhoud-hash. Dat staat er: nieuwe kaart, oude kaart gemarkeerd als vervangen, script met `inhoud` en `bouw`. | Feit | Hoog | n.v.t. |
| 2 | De scriptlogica klopt bij lezen: hash over naam en sha256 per bestand, gesorteerd. Mappen en `__pycache__` worden overgeslagen. Bij een afwijkende hash volgt FOUT met exit 1. | Feit (alleen gelezen, niet gedraaid) | Midden | Eén run van `bouw` op de commit die GELIJK geeft, en dezelfde run met versie 1.2.10 die FOUT geeft (de kaart zegt dat dit gezien is). |
| 3 | De kaart zegt "in een kloon op main", maar het script staat in deze commit. De kaart zelf zegt dat tak `claude/blender-419` pas ná de plak naar main gaat. Staat deze commit alleen op die tak, dan ontbreekt het script op main op het moment dat het nodig is. | Vermoeden | Midden | `git branch -r --contains 6e8c2e4`. Staat main erbij, dan klopt het. Zo niet, zet in de kaart "op tak claude/blender-419". |
| 4 | Het script kopieert de zip van het vaste pad `/tmp/click_joints_betaald.zip`, dat `e2e/maak_zip.sh` moet schrijven. Een oud bestand daar wordt door de hashcontrole alsnog gevangen. | Vermoeden | Midden | Lezen van `e2e/maak_zip.sh` (niet meegestuurd) of een schone run. |
| 5 | De kaart noemt Daan-akkoorden (#438, #450, #454, #471, #326). In het meegestuurde deel van `ontwerp.md` staat geen akkoord voor 1.2.9, 1.2.10 of 1.2.11 (bovenaan staat 1.2.8). De keuring van deze kaart (#484) is nog open. | Feit (alleen dat het hier ontbreekt) | Midden | De keuringsbestanden zelf. Plak pas na Daan ja op #484. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. Er staan alleen publieke winkelpagina-links en hashes. | Feit | Hoog | Geen persoonsgegevens |
| 2 | Er zijn geen tests aangepast en er is geen add-on-code gewijzigd. | Feit | Hoog | Tests niet aangepast om te slagen |
| 3 | Alle bestanden blijven ruim onder 400 regels (kaart 111, script 52). `architectuur.md` hoeft niet mee, want de code is niet veranderd. | Feit | Hoog | ±400 regels, architectuur.md |
| 4 | De cijfers dragen labels (GEZIEN, GOK). "Kopers komen van 1.2.9" heeft geen label. De hashes en run-uitslagen (run 46210418038, 8 van 8, 49 bestanden) kan ik uit tekst niet nagaan. | Vermoeden | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | De zip blijft buiten de repo. Alleen een hash en een bouwrecept staan erin. | Feit | Hoog | Besluit Thijs 15 nov |
| 6 | Geen "print tested" of AI-claims in de winkeltekst, en de kaart controleert dat met curl. | Feit | Hoog | Geen AI-beeld of -geluid op Steam (sluit aan) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De "What's new"-regels zijn vanuit de koper geschreven ("Before, this could say...") en in gewone woorden. Dat leest goed. | n.v.t. | n.v.t. |
| 2 | De Gumroad-tekst zegt dat losse tenen in "the body part" achterblijven. De Superhive-tekst zegt dat ze bij "the lower leg" blijven. Dat lijkt een verschil. | Eén formulering voor beide winkels, naar wat het product echt doet. | Klein |
| 3 | De curlcontroles gebruiken `grep -c`, dat regels telt en geen voorkomens. Op een pagina met één regel HTML kan "minstens 2" onterecht falen. | `grep -o ... \| wc -l` gebruiken. | Klein |
| 4 | De kaart is lang. Het eerste wat de plakker leest zijn drie alinea's uitleg, terwijl de eerste echte stap pas bij "Volgorde" staat. | "Volgorde" bovenaan zetten. | Klein |

## Deel C: is het goed genoeg?
Dit is een plakkaart met winkelregels, geen hoofdbeeld, omslag of thumbnail. De blinde test is dus niet van toepassing. Ik kan de winkelpagina's niet naast een concurrent leggen en geef daarom geen cijfers. Wat ik uit de tekst kan halen is dat de regels kort, concreet en eerlijk zijn.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste in de winkel? | Niet te beoordelen | Alleen tekst gezien, geen vergelijking met een concurrent. |
| Zou ik het kopen op basis hiervan? | Niet te beoordelen | Geen beeld of live pagina gezien. |
| Zou Thijs er trots op zijn? | Niet te beoordelen | Past bij Daan en Iris. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer of het script op main staat (A3), anders de kaart aanpassen. Dit is de belangrijkste van de kan-punten.
2. Plak niet voordat Daan ja heeft gezegd op #484 (A5).
3. Zet in de kaart "op op tak claude/blender-419" of "op main" passend bij A3, en zet een label bij "Kopers komen van 1.2.9".
4. Maak de tenen-formulering gelijk in Gumroad en Superhive (C2).
5. Gebruik voor de curlcontroles een telling van voorkomens in plaats van regels (C3).
6. Draai `pro-zip-vast.sh bouw` één keer schoon en noteer GELIJK als GEZIEN (A2, A4).

---
Automatische keurder, model `claude-sonnet-5-5`, 25645 tokens in, 5681 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
