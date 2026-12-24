# Click Together insturen bij extensions.blender.org

Inloggen (Blender ID, met tweestapscode) en het vinkje bij de voorwaarden doet Thijs zelf.

1. Open https://extensions.blender.org/submit/ en kies `click_together-0.1.5.zip`.
2. Voorwaarden: https://extensions.blender.org/terms-of-service/ . Vinkje zetten, dan Upload Extension.
3. Description: de hele tekst uit `description.md`. Release notes: `First release.`
4. Support staat al in de zip: https://github.com/thijsduinhouwer2002-coder/dortus/issues
5. Icon: `1-icon-256.png`. Featured image: `2-featured-image-1920x1080.png`.
6. Previews, met onderschrift:
   - `3-handshake.png`: Handshake, after one press of the button. The inset shows the hands up close.
   - `4-high-five.png`: High five, palms together.
   - `5-holding-hands.png`: Holding hands, side by side.
   - `6-caught-punch.png`: Caught punch. The first character punches, the second catches the fist.
7. Submit for Approval. Daarna wachten op een keurder, dat duurt dagen tot weken.

## Als de keurder iets vraagt
- Why a timer: the search takes 10 to 30 seconds. The modal timer does it in small steps, so Blender stays usable, shows progress and can be stopped with Esc. The timer only exists while it works.
- Why a search of its own (`cma`): the hands must touch without cutting into each other, on characters of any size. That is a small optimisation over about 10 numbers per pose. SciPy is not part of Blender, so it is written with NumPy.
- Why a temporary object (`_simplify`): heavy meshes are reduced with Blender's own Decimate modifier to measure distances faster. The object is removed again in the same step.
- AI: yes, the code was written with AI assistance. That is also in the description.
