# Nakeuring proefpagina `/click-joints/try/` (D73), D85, do 24 dec 2026, 05:40 NL
**Akkoord: NEE, cijfer 7. Met moet 1 tot 5 letterlijk overgenomen en moet 6 gezien: JA, 8, zonder nieuwe keuring.** Gelezen: pagina, code, patch, logs; robotfoto, deelbeeld en avatarbeeld bekeken. Niet in een browser gezien (mocht niet). De 12 toetsen niet zelf gedraaid: het testprogramma ontbreekt in die map.
## 1. De zes punten van D69: vijf verwerkt, het zesde half
- Teksten 1 tot 4: ja. Code A tot D: in de gebouwde bestanden teruggevonden. Meterpatch past nog op de huidige repo. Punt 6: gebouwd, maar **echt bekijken is nog niet gebeurd**.
- **Afwijkingen, alle drie goed:** (a) de zes cijfers lager op de pagina: ja, ze staan er en de link wijst ernaar. (b) Geen "earlier version" bij de avatar: klopt, `vroid-g.log` noemt Pro 1.2.30, 8 gewrichten, nek overgeslagen; beeld op 22 dec vervangen. (c) Geen versienummer bij de robot: eerlijk, want niet te bewijzen.
## 2. Waar?
Cijfers 9, 8, 6, 3, 3, 2, 0 en Mixamo 7 kloppen met D70. Geen koper, geen gratis proefbelofte, geen printclaim, geen "in seconds". Fout: kerstkorting staat er wel (moet 2), "with clothes" klopt niet (de 9 droeg een rok) en de Mixamo-waarschuwing van D70 ontbreekt.
## 3. In vijf seconden? Bijna
De kop en de gouden stippen zijn duidelijk. Maar "posed like this" staat naast een robot die stijf rechtop staat, en dat hij een voorbeeld is lees je pas in de derde zin.
## 4. Engels en links
Engels is natuurlijk. Geld terug staat er twee keer. Pro- en Studio-link: juiste optie, eigen bron `dortus-cj-try`, uit elkaar te houden met campagne `pro` en `studio`. Ankers bestaan.
## Moet (in `d73-proefpagina/try/index.html` en in de bron van het project)
1. **`p.lead`:** `This is our sample robot. Now picture your own character on your desk, one knee up, an elbow bent. Click Joints Pro cuts it into moving parts for 3D printing. The robot got all 9 joints. VRoid avatars often get fewer, and clothes matter a lot. <a href="#eerlijk">What about mine?</a>`
2. **Kerst eruit:** de hele regel `<p class="note sale-xmas">` en `<script src="/sale-2212.js" defer></script>` (dat script maakt van $19 vanzelf $13.30). **Let op:** daarna stopt `d73-site.py` vanaf 27 dec met "kerstregels niet gevonden"; maak van `assert n == 2` daar `assert n in (0, 2)`.
3. **"Your character may differ", beide alinea's:**
   `<p>Look between the legs. A short skirt or a dress above the knee, with a clear gap between the legs, works best. With a long coat, or trousers whose legs touch, Pro usually skips the knees and hips.</p>`
   `<p>In our tests at 30 cm, one VRoid sample avatar in a skirt got all 9 joints. Six other VRoid characters got 8, 6, 3, 3, 2 and 0, and the neck and shoulders were often skipped too. With an earlier Pro version, our own test figure with a Mixamo rig got 7, without the hips. Other Mixamo models can get far fewer. Check every joint before you print.</p>`
4. **Knop en voorwaarden:** `Try it free` wordt `Get the free version` (proberen doe je hier al). `14-day money back on Gumroad, tax not included.` wordt `14-day money-back guarantee on Gumroad. Prices exclude tax.` Onderaan de zin `And if Pro doesn't work for you, ... on Gumroad.` weg: staat er dan dubbel.
5. **`meta description`:** `Tap a knee or elbow, drag, and see how our sample robot bends on the joints Click Joints Pro made. A free 3D preview in your browser.` ("no Blender needed" klinkt hier alsof Pro zonder Blender werkt.)
6. **Hoofdchat, voor live:** `d73-plaats.sh kijk` opnieuw draaien (de oude map heeft de oude tekst) en kijken op 1280, 390x667 en liggend: robot in beeld onder de tekst, buigen, scrollen, Tab en Enter, "Start over" meteen na "Add all".
## Kan
- Kop `Same joints` wordt `Made by Pro`: "same" klinkt als een belofte voor jouw figuur.
- Live `/click-joints/` zegt bij hetzelfde avatarbeeld nog "an earlier Pro version placed 8"; hoort `On the posed one above Pro placed 8 and skipped the neck.` Anders spreken de twee pagina's elkaar tegen.
- De gratis knop komt uit bij `#install`, waar nog "Send us your character" staat. Weghalen vraagt een ja van Thijs (D70).
