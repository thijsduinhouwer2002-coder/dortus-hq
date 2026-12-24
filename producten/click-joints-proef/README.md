# Proefpagina Click Joints

Voor `dortus.com/click-joints/try/`: tik op een knie of elleboog, het gewricht verschijnt, en sleep het lid. Alles draait in de browser van de bezoeker.

- **Robot:** onze eigen robot. De negen gewrichten, hun vorm en hun stops komen uit het Blender-bestand dat Click Joints Pro 1.2.30 maakte. Goud is wat Pro maakte. Bij de ellebogen is dat veel: Pro haalt daar de binnenkant van de onderarm weg, zodat de arm tot 140 graden kan vouwen.
- **Licht:** eerst staat er alleen een foto. Het 3D-deel en `robot.bin` komen pas binnen als iemand de robot aanraakt (of het 3D-deel al als de muis eroverheen gaat).
- **Eigen keuze van de pagina, niet van Pro:** de benen stoppen als de voeten elkaar raken.

## Bouwen
```
npm install
npm test
npm run build
```
Zet daarna de inhoud van `dist/` in `click-joints/try/` van de site-repo. Die pagina gebruikt daar `/dortus.css`, `/utm-door.js`, `/sale-2212.js` en een plaatje uit `/click-joints/media/`.

## De robot opnieuw maken
Nodig: een `.blend` met de robot na "Figure from rig" (staat bij Thijs) en Python met `bpy`.
```
python robot/1-uit-blender.py robot.blend werk
node robot/2-inpakken.mjs werk pagina/robot.bin
```
Verandert de robot, maak dan ook `robot.webp`, `og.jpg` en de plek van de stippen in `index.html` opnieuw.
