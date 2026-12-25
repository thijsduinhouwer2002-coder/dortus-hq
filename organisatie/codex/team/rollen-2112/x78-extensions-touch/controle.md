# X78 · Controle Click Together voor Blender Extensions · vr 25 dec 2026
**Uitslag: 0.1.4 niet indienen. Neem 0.1.5 van tak `pt/oo8zqi` plus `0.1.6.patch`. Daarna eerst in echte Blender testen; dat is hier niet gedaan.**
Bekeken: zip 0.1.4 van dortus.com (sha256 `34d29058...`), zip 0.1.5 van de tak (`232207d0...`), regels en eerdere keuringen uit onze repo. blender.org zelf niet opgevraagd: wijzigde er iets na 10 aug 2026, dan weten wij dat niet.

| Punt | 0.1.4 (dortus.com) | 0.1.6 (tak + patch) |
|---|---|---|
| Manifest: id, versie, licentie, tags, tagline, Blender 4.2.0 | goed | goed, met Blenders eigen controlescript van GitHub gedraaid: geslaagd |
| Permissions | geen, klopt: geen bestanden, netwerk of klembord | zelfde |
| Netwerk, `open`, `exec`, `eval`, `sys.path`, losse processen | niets gevonden | niets gevonden |
| **Reclame (6.1, 6.3)** | **FOUT:** knop "Tell Us What You Miss" opent /touch/, en daar staat de betaalde volledige versie; regel "Free early version" | knoppen en regel weg, geen enkele link in de code |
| **Website** | **FOUT:** /touch/ noemt de betaalde versie | /touch/help/, zonder betaalde versie |
| **Support** | **ontbreekt**; moderatoren vragen een openbare meldplek | GitHub-meldingen, 200 |
| **Slechte houdingen** | **RISICO:** knuffel en arm staan als "(test)", "goes wrong about half of the time" | eruit, vier goede over |
| Aan- en afmelden | netjes, eigenschap wordt weer verwijderd | zelfde |
| Inhoud zip | manifest en vier .py, geen rommel | zelfde |
| Icoon, omslag | geen | 256 x 256 en 1920 x 1080 |

**Wat de patch doet (geen nieuwe functie):** 1. knop "Help and Problems" alleen nog in de dortus.com-zip: moderatoren lieten twee keer links naar een eigen site uit het paneel halen (`wachtrij.md`, 9 nov); Website en Support staan al bij de add-on. 2. Tagline met "hands really meet", zoals X65 koos. 3. Versie 0.1.6, zodat er geen twee zips 0.1.5 zijn.
**Mag blijven:** de klasse heet kaal `Settings`; netter is `CLICKTOGETHER_PG_settings`. Geen fout aangetoond, dus niet gewijzigd.

**Lessen uit eerdere keuringen**
- Click Joints: ingediend 8 nov, goedgekeurd 10 nov. Mediaan 1,7 dagen zonder en 5,5 dagen met een ronde wijzigingen (48 add-ons, nov).
- Click Cuts Lite: afgewezen 1 dec: "does not have enough features to be worth hosting on the platform, includes advertisment and intrusive pop-up asking for rating". Hier geen reclame of venster. Vier houdingen kan een moderator nog steeds weinig vinden: dat risico blijft.
- 6.2: beelden en tekst tonen alleen wat in deze zip zit. Dus het beeld met zes houdingen niet gebruiken.

**Beelden:** uit de renders van X55, opnieuw opgebouwd op 1920 x 1080 (bron 1280 tot 1800 breed, dus iets zachter). Zelf bekeken: leesbaar, geen knuffel of arm. De houdingen kwamen uit 0.1.4; de zoekcode is in 0.1.5 opgeschoond, dus kijk in stap 2 of high five, handdruk, handen vast en vuist nog hetzelfde uitpakken. De omslag heeft een andere onderregel dan die van Gumroad: blinde test en keuring nog doen.

**Volgorde voor de hoofdchat**
1. Afstemmen met de projectthread van `pt/oo8zqi`: die heeft een eigen inzendkaart. Eén van beide dient in.
2. Patch op de tak, `maak_zips.py` en de Windows-test (4.2 en 5.3) draaien. Op 0.1.5 was die test groen (run 51683684843, GEZIEN); op 0.1.6 nog niet gedraaid. `proefzip/` is zonder Blender gebouwd, alleen ter vergelijking.
3. Keurder op kaart en beelden, blinde test omslag, ja van Thijs, indienen.
