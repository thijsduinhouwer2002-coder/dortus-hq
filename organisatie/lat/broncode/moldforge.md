# MoldForge (gratis Blender-add-on: van een model een printbare mal voor siliconen of hars)

Afkijker, za 28 nov 2026 ±22:45 NL, issue #20. Waarom deze: een gratis printhulp op extensions.blender.org die in 5 maanden 87 versies uitbracht en alleen vijfsterrenreviews heeft, gemaakt voor dezelfde makers als onze kopers (figuren, art toys, printen). Hij snijdt modellen in passende delen met sleutels, net als Click Cuts. GitHub valt buiten de toegang van deze taak (git clone 403, GEZIEN), dus code uit de zip van Extensions.

## Feiten (curl, GEZIEN 28 nov ±22:00)
- Zip 0.46.9 van https://extensions.blender.org/add-ons/moldforge/ (sha256 ef057bc8..., 2,4 MB). Maker Plesuro, site https://moldforge.plesuro.eu, issues op github.com/Plesuro/MoldForge (niet te lezen vanuit deze taak). Niets uitgevoerd, alleen gelezen. 12.533 regels Python.
- Licentie **GPL-3.0-or-later** (pagina en `LICENSE`). Click Cuts is ook GPL: ideeën en code mogen we overnemen met naamsvermelding.
- **7.843 downloads, 5 reviews, gemiddeld 5,0**, gepubliceerd 17 jun 2026, bijgewerkt 16 nov (pagina, GEZIEN). ±48 downloads per dag (GOK uit GEZIEN: 7.843 gedeeld door 164 dagen).
- **87 versies** in `CHANGELOG.md` (GEZIEN, `grep -c '^## '`), dus ±4 per week (GOK uit GEZIEN). Elke versie begint met wie wat meldde ("Reported with a curved model: the clamp wings broke").
- Site zegt "Free · GPL-3.0 · No subscription", geen betaalde versie gezien (GEZIEN).

## Wat ze slim doen (bestand en regels)
1. **Een mislukte bouw probeert zelf andere instellingen, de eerste goede wint.** `core/pipeline.py` r. 132 tot 207 (`staged_build`): faalt de bouw, dan opnieuw met de andere as, dan met een grove remesh (maakt een gebroken schil dicht), dan zonder vleugels, en als laatste een los splintertje weghalen. Pas als alles faalt komt de meest zeggende fout. Moesten ze iets weglaten dat de koper vroeg, dan zeggen ze dat (`res["wings_dropped"] = True`, r. 193).
2. **Nooit een kapotte STL.** `core/util.py` r. 603 tot 640 (`part_is_valid`): elk deel moet eindig, waterdicht en één vast stuk zijn. Is een helft in twee stukken gevallen, dan houden ze elk stuk als eigen printbaar deel en zeggen waarom, met een tip ("try the other Split axis"), `core/pipeline.py` r. 913 tot 935.
3. **Melding vóór een lange bouw.** `core/pipeline.py` r. 58 tot 88 (`prebuild_warnings`): "model isn't watertight, the build works from an auto-remeshed copy" en "heavy mesh (~400k faces), the build may take a while". Geen verrassing achteraf.
4. **Model in meters herkend.** `core/units.py` r. 70 tot 83: een model kleiner dan 1 mm bij de 1-eenheid-is-1-mm-regel is in meters gemaakt (game-asset, scan); het paneel zegt dat. De maat wordt van de kast gelezen (`bound_box`), nooit per hoekpunt, want dat kostte 0,3 s per hertekening op 160k hoekpunten (r. 86 tot 95).
5. **Regenerate in plaats van alles weggooien.** `operators.py` r. 302 tot 360: de bouw onthoudt het model; instelling aanpassen en "Regenerate from Buste" (`panel.py` r. 479) bouwt opnieuw zonder te verwijderen of het origineel terug te halen. Kwam uit een review.
6. **Eigen instellingen bewaard buiten de .blend en buiten de add-on.** `saved_settings.py` r. 1 tot 60: "Save Current Settings" schrijft JSON in `extension_path_user`, zodat een update niets wist en een nieuwe .blend niet opnieuw instellen betekent. Een instelling die in een nieuwe versie niet meer bestaat wordt overgeslagen, de rest laadt.
7. **Het getal op het onderdeel.** Een plaatje op de mal met het gewicht siliconen en hars of eigen tekst met {name} en {date} (`core/label.py`, wens uit een review). Click Cuts graveert al stuknummers; dit is dezelfde gedachte.

## Wat gebruikers zeggen (5 reviews op Extensions, GEZIEN 28 nov)
- Lof: tijd en geld: "saved me so much time", "saved me a lot of silicone (and thus money)", "An absolutely essential plugin".
- Klachten (Koyodi, v0.41): deel steekt in de voet, klemvleugels verdwijnen op sommige modellen, "quirks and bugs here and there".
- Wensen: opnieuw bouwen zonder alles te wissen, tekst op de mal, een gietkist.
- **Het antwoord van de maker is de les.** Plesuro antwoordde punt voor punt: wat gemaakt is, in welke versie, en waar hij anders koos en waarom. "Most of the work in versions 0.42 to 0.44 came out of it." Daarna nog een review van 5 sterren. Zo'n antwoord is een winkeltekst die kopers echt lezen.

## Wat dit betekent voor ons
- **Click Cuts exporteert rode stukken zonder één woord.** `producten/blender-splitser/split_joints/exporteer.py` r. 115 tot 165: Export schrijft elk stuk, ook als het `sj_status` rood heeft (niet dicht, past niet op het bed); Split to fit waarschuwt wel, Export niet (GEZIEN in de code). Wie na een tijdje exporteert, print een kapot stuk en geeft de add-on de schuld. MoldForge schrijft nooit een kapot deel. Gezet als issue bij de Productbouwer (zie reactie op #20).
- **#426 (0 stukken uit een gesloten model in 4.2) is precies de ladder van punt 1.** Split to fit kan zelf de watertight kopie maken en opnieuw proberen, en dan zeggen wat het deed. Toegevoegd als reactie op #426.
- **Model in meters**: Click Cuts heeft `schaal.py` met "Convert to mm" tussen 10 en 3000 mm; dat is breder en al goed. Niets te doen.
- **Bewaarde instellingen**: wij bewaren de printer-speling uit de passingproef in de voorkeuren (`passingproef.py` r. 22); printer en pen niet. Klein, pas als een koper erom vraagt.
- **Reviews beantwoorden zoals Plesuro**: per punt, met versienummer. Hoort bij de les van Tissue (antwoord op elke review) zodra Click Cuts op Extensions of Superhive reviews krijgt.
