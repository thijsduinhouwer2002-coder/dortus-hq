# Keuring startkaarten en oefenrobot, do 24 dec 2026, D79
Gekeurd: deel 16 van de plaklijst (pt/7qxi4a), het naklikscript van het project (87d680bb06, tak pt/y8q6ji), de robotcode, Pro 1.2.30 (zip) en de live docs (curl).
**De pdf's en de robot zelf zijn niet gezien.** Ze staan alleen in `/mnt/project-files/nachtwerk/`, op geen enkele tak en niet op de HP. Blender niet gedraaid.
**Idee 8, klaar om te uploaden 5. Akkoord: nee**, wel na moet 1 tot 5. Nu uploaden kan juist een teleurstelling geven: tien minuten wachten, of een bestand dat niet opent.
## 1. Wat ziet een koper?
- **Nu:** de zip. In ons logboek staat bij Pro geen uitleg op de ontvangstpagina; de pagina zelf kon ik niet zien. Hij moet zelf naar de docs, en die beginnen met zijn eigen figuur. De mails na aankoop staan uit (Gumroad vraagt eerst $100 omzet en een uitbetaling; stand 13 en 16 dec).
- **Straks:** kaart, hulpblad voor VRoid, robot en een STL om te printen. Beter, want zijn eerste poging hangt dan niet van zijn eigen model af.
- **Na vijf minuten een geslaagd figuur? Nee.** Figure from rig rekende op onze robot 600 s (GEZIEN 22 dec, HP, 220 mm; m18-hondshort). **Een knie die buigt: waarschijnlijk wel**, als Blender er al op staat. Een kogel kostte 54 en 59 s op dezelfde robot met de gratis versie; de knie in Pro is niet geklokt. Begin dus met een knie, daarna pas de hele robot.
## 2. Klopt het met Pro 1.2.30?
- Knopnamen bestaan (GEZIEN in de zip): Figure from rig, Knee (paneel Figure joints), Fit test: ball, Exploded view, Bend, Export STL. Make watertight staat er pas na Check mesh.
- Het project klikte alleen Fit test, Knee, Click Cuts en Click Bind na, in 5.3. **Niet: Figure from rig op de robot, en niets in 4.2.** De uitslag ken ik niet.
- **Blender 4.2:** een bestand uit 5.3 gaat daar niet open. Onze eigen robot begint met `BLENDER17-01v0503`; de leescode van 4.2.0 kent dat begin niet (GEZIEN op GitHub). En de robot haalde in 4.2 maar 6 van 9 (`meet_drempel.json`, nov, oudere Pro).
- **Exploded view:** Pro 1.2.30 weigert het tweede gewricht met de hand als dit aan staat (E18: gemeten in de gratis versie, in Pro uit de code gelezen). Moet op de kaart, net als schaal, broek of lange jas, en een gewricht dat ontbreekt.
## 3. De robot
- **Rechten:** eigen werk, geen download (`robot-dortus-LICENTIE.md`). Wie hem mag gebruiken beslist Thijs; vraag dat samen met keuze 6.
- **Gewrichten:** 9 van 9 met 1.2.30 in 5.3.0 (GEZIEN 22 dec, 220 mm). De kopersversie is waarschijnlijk 300 mm: niet gemeten.
- **Grootte onbekend.** Ons bestand van 220 mm is 16,8 MB ingepakt, met 273.112 vlakken en een kopie van de huid erin. Op 300 mm ongeveer 1,9 keer zoveel vlakken (GOK), dus ook langer rekenen. Er staat ook een pad met de naam van Thijs in: ons eigen bestand niet uitdelen.
- **Script:** `python organisatie/codex/team/rollen-2112/d79-robot.py <practice-robot.blend> <werkmap>`. Toetst in 5.3 en 4.2: opent hij, maat, dicht, in beeld, pad met naam, een knie, negen gewrichten, tijd en STL's. Eerst `--blender 5.3 --alleen bestand`. **Alleen het startdeel is geprobeerd, het Blender-deel nog niet.**
## 4. Waar, en mag het?
1. **Gumroad Pro, tab Content, eerst:** drie regels boven de zip, dan de bestanden. Geen mail aan oude kopers. 2. **itch:** zelfde bestanden.
3. **Superhive:** bij de download, en de kaart als tekst bovenaan Documentation. Dat is niemand aanschrijven, dus mag. Geen link naar Gumroad.
4. **BOOTH, als laatste:** Japanse kaart eerst door een taalkeurder; geen prijs of kooplink naar buiten (artikel 7, D43). Een beoordeling vragen mag overal, zonder iets terug te geven en ook aan wie ontevreden is.
## 5. Moet voor uploaden
1. Bestanden naar de HP (niet in de openbare repo) en de pdf's echt bekijken. 2. Robot opslaan vanuit 4.2, met Compress, zonder extra kopieen, gekozen en van opzij in beeld. 3. Script GOED in 5.3; de uitslag van 4.2 op de kaart. 4. Kaart begint met de knie, tekst hieronder. 5. `practice-robot-print.stl`: nakijken wat erin zit en met welke Pro gemaakt; nergens zeggen dat wij hem printten.
## 6. Vervangtekst kaart (Engels, een A4; getallen na het script nalopen)
> **Start here: bend your first knee**
> **1. Install.** Use Blender 4.5 or newer; we tested in 5.3. Edit > Preferences > Get Extensions, arrow at the top right, Install from Disk. Pick the Click Joints Pro zip and keep it zipped.
> **2. Open the robot.** File > Open, practice-robot.blend. Click the robot. Press N and open the Click Joints tab.
> **3. Cut one knee.** Choose View > Viewpoint > Right. Shift + right click on the knee. In Figure joints, click Knee. Blender can look frozen for a minute or two. Then click the shin and drag Bend.
> **4. Now the whole robot.** File > Revert, click the robot, then Figure from rig. This took ten minutes on our PC. In Blender 5.3 you get 9 joints. Export STL puts 10 files in a click_joints folder next to your file.
> **5. Your own character.** Make it about 30 cm tall: Dimensions Z should say 0.3 m or 300 mm. If it does, skip Convert to mm. Click the body, then Check mesh, then Make watertight if it appears. Save a copy. Click Figure from rig.
> **A joint is missing?** Pro skips a joint when it can't make a clean cut. Look between the legs: a long coat, or trousers whose legs touch, usually costs you the knees and hips. Try an outfit with a clear gap. For other joints: turn off Exploded view, set Bend to 0, click the part, set the 3D cursor again and click Shoulder, Elbow or Neck.
> **Going to print?** Do this before you cut your own figure: click Fit test: ball, Export STL, print it, and set Clearance to the one that turns without wobble. Hide the Fit test collection. Every printer is different, so print one joint of your figure before the rest.
> **Questions?** Every button and message: dortus.com/click-joints/docs. Found a bug? Click Report a problem in the panel. Anything else: message us through the store where you bought it. Please tell us your Blender version and the message you saw.
> **Did it work, or not?** An honest rating in the store helps the next person.
> Practice robot by Dortus. Use it to practise and print it for yourself. Please don't share or sell the file.

**Boven de zip (Gumroad, itch):** `New here? Open START-HERE first. You practise on our robot, so you can see a knee bend before you try your own character.`
