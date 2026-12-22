# Mailregels VS, Japan en Nederland, met oordeel per geplande mail (V1, di 22 dec 2026)
Ik ben geen jurist. Wetteksten GEZIEN met curl op 22 dec; de toepassing op onze mails is mijn lezing. Geen namen: codes staan in de priveblijsten.

**Uitslag: geen enkele eerste mail (K6, K7, R2, R3) kan nu weg. Blokkade: er staat geen postadres in, en de VS en Japan eisen dat. R3 valt ook met postadres af. W2 tot W5 zijn vervolgmails aan mensen die ons al antwoordden en kunnen weg na een kleine aanpassing.**

## Wat de wet vraagt
| Land | Eerste reclamemail zonder toestemming | Wat erin moet | Bron |
|---|---|---|---|
| VS (CAN-SPAM) | Mag. Ik zag in de definitie geen uitzondering voor zakelijke of openbare adressen: de eisen gelden dus ook daar. | Duidelijk dat het reclame is; hoe je je afmeldt, via een werkend antwoordadres (30 dagen); **geldig postadres in de mail zelf**. Na afmelding binnen 10 werkdagen stoppen. | [15 USC 7704](https://www.law.cornell.edu/uscode/text/15/7704) (a)(3) tot (5), [7702](https://www.law.cornell.edu/uscode/text/15/7702) |
| Japan (特定電子メール法) | Verboden, behalve onder meer bij een lopende zakenrelatie of een **zelf op internet gezet mailadres van een organisatie of ondernemer**, als daar geen weigering van reclame bij staat. | Naam afzender; mailadres of link om af te melden, met de zin dat dit kan; **postadres** en een contactpunt voor klachten (deze twee mogen achter een link). | [Richtlijn ministerie, 2011](https://www.soumu.go.jp/main_sosiki/joho_tsusin/d_syohi/pdf/m_mail_081114_1.pdf) p. 17 tot 19 en 25 tot 27, [uitleg Dekyo](https://www.dekyo.or.jp/soudan/contents/taisaku/1-2.html) |
| **Nederland** (wij versturen hier) | Verboden zonder toestemming. Uitzondering voor bedrijven en mensen die beroepsmatig handelen: (a) het adres is door hen voor zulke reclame bestemd en bekendgemaakt, of (b) ze zitten **buiten de EER en je volgt de regels van hun land**. | Dus: wie de regel van de VS of Japan mist, mist ook de Nederlandse. | [Telecommunicatiewet 11.7](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0009950/2025-07-01_0/xml/BWBR0009950_2025-07-01_0.xml) lid 1 tot 3 (tekst per 1 juli 2025; nieuwere versie niet nagekeken) |

**Antwoord of vervolg is iets anders.** VS: een bericht dat een al afgesproken levering afmaakt telt niet als reclame, als dat deel vooraan staat en het onderwerp niet als reclame leest ([16 CFR 316.3](https://www.law.cornell.edu/cfr/text/16/316.3)). Nederland verbiedt "ongevraagde" berichten; wie zelf om de licentie vroeg, kreeg iets gevraagds. Japan is strenger: een mail die ook naar een verkooppagina wil leiden, telt al als reclame (richtlijn p. 1).

## Per mail
| Mail | Soort | Oordeel | Waarom en wat aan te passen |
|---|---|---|---|
| K6 (di 19:00) | eerste mail, VS (land is GOK), maakt figuren in opdracht | **Mag met aanpassing; nu niet** | Postadres ontbreekt. Afmeldzin zegt niet hoe. Zie voettekst hieronder. |
| K7 | eerste bericht via formulier, bedrijf VS | **Mag met aanpassing; nu niet** | Zelfde voettekst. Onzeker of een formulier onder "mail" valt; de Nederlandse omschrijving is ruim, dus behandel het als mail. Productpagina moet ook nog in een gewone browser gezien zijn. |
| R2 (do 02:15) | eerste mail, Japan, bedrijf met openbaar adres | **Mag met aanpassing; nu niet** | Uitzondering lijkt te passen: adres staat op de eigen site, geen weigering in de HTML gezien. Nodig: postadres (of link ernaar), contactpunt en afmeldzin. |
| R3 (do 02:30) | eerste bericht via formulier, Japan, hobbygroep | **Niet** | Een formulier is geen openbaar mailadres, en een hobbygroep handelt vermoedelijk niet beroepsmatig. Dan passen de uitzonderingen niet. |
| W2 (wo 02:00) | vervolg, Japan, antwoordde en gebruikte de licentie | **Mag met aanpassing** | Schrap de productzin en de winkellink, dan blijft een hulpmail over. Met link erin is het in Japan vermoedelijk reclame, en is een gratis licentie als "zakenrelatie" onzeker. |
| W3 (wo 16:40) | vervolg, VS, vroeg zelf om de licentie | **Mag met aanpassing** | Licentie met link vooraan, zin "reads the character's rig" eruit. Onzeker: de draad heet nog "Affiliate offer". |
| W4 (di 17:20) | vervolg, VS, zei ja op ons aanbod | **Mag met aanpassing** | Zelfde aanpassing. Iets zwakker dan W3 en W5: ja op ons aanbod, niet zelf gevraagd. |
| W5 (di 17:40) | vervolg, VS, vroeg zelf en stuurde een printfoto | **Mag met aanpassing** | Zelfde aanpassing. |

Onzeker bij W3 tot W5: of een gratis licentie telt als "afgesproken transactie". Een postadres erbij haalt die twijfel weg, zodra het er is.

## Blokkade: postadres (alleen Thijs kan dit oplossen)
- Het adres komt nooit in de repo. Voor de VS moet het in de mail zelf staan, dus de ontvanger ziet het.
- De VS noemt drie soorten: huidig straatadres, postbus bij de Amerikaanse post, of een geregistreerde Amerikaanse postdienst ([16 CFR 316.2](https://www.law.cornell.edu/cfr/text/16/316.2) (p)). Een Nederlandse postbus staat daar niet bij. Een zakelijk straatadres dat post aanneemt past het best; kost waarschijnlijk geld, dus eerst een ja van Thijs.
- Concept voettekst VS: `This is a promotional email from Dortus, [ADRES]. Reply "no" and I won't write again.`
- Concept voettekst Japan: `広告メールの配信停止・お問い合わせは、このメールアドレスへのご返信で承ります。Dortus、[ADRES]` (geen moedertaalcontrole)

## Correcties en gaten
- In mijn keuring van eerder vandaag liet ik K6, K7, R2 en R3 door zonder dit te zien. Dit bestand gaat voor.
- De Nederlandse regel raakt elke koude mail binnen de EER, niet alleen Duitsland, Oostenrijk en Spanje: daar alleen schrijven na toestemming, of naar een adres dat voor zulke aanbiedingen is bedoeld.
- Niet gelezen: FTC-gids (404), wettekst van Japan zelf (alleen via de richtlijn), regels van Canada (403). W6 zit in Canada en is dus niet beoordeeld.
