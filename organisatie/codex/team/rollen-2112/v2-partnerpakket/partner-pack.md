# Click Joints Pro: your partner page

> Concept V2, 24 Dec 2026. Internal line, remove before sending. Not reviewed yet.

**In five minutes:** copy your link, pick a picture or the film, add the partner line. Trying it on a character takes longer: plan about half an hour the first time.

## What it is
Your viewers' own character on a desk, one knee up, an elbow bent. Click Joints Pro is a Blender add-on that reads a character's rig, cuts the character into parts with up to nine joints (neck, shoulders, elbows, hips, knees) and saves each part as an STL file for a 3D printer.

**Who it's for:** people with a character of their own. VRoid and VTuber fans, Blender users, people who print figures.
**What they need:** Blender (free; 4.5 or newer for Pro), a character with a rig, and a 3D printer or a print service.

## What it can't do
- **It doesn't work on every character.** A VRoid sample avatar in a short skirt got all 9 joints. Six other VRoid characters got 8, 6, 3, 3, 2 and 0.
- **Long coats, and trousers whose legs touch:** Pro usually skips the knees and hips. The neck and shoulders are often skipped too.
- **No rig, no one-click.** Without a rig you place each joint by hand.
- **No promise about the fit.** That depends on the printer and the material. Print one joint first.
- **Our pictures are 3D renders,** not photos of a print. Please don't call them prints.

Check a VRoid character first, free and in the browser: https://dortus.com/click-joints/joint-check/

## Price and your share
| Version | Regular price | You get, about |
|---|---|---|
| Personal, for your own figures | $19 | $6.30 |
| Studio, to sell figures, prints or STL files | $49 | $16.75 |

That is 40% after Gumroad's fees, for a card payment at the full price. Prices exclude tax. A discount or a lower local price makes your share smaller, and a refund takes it back. Someone who clicks your link and buys within 30 days counts, unless they click another partner's link later. Gumroad pays you, once your balance reaches $100. Buyers have 14 days to ask for their money back.

## How you get your link
1. Make a free Gumroad account and confirm your email address.
2. Fill in this short form: https://duinhouwer8.gumroad.com/affiliates
3. We approve it, and Gumroad emails you your link. It looks like `gumroad.com/a/1234567`.
4. Some browsers block cookies. This version of your link works there too: `https://gumroad.com/l/click-joints-pro?affiliate_id=1234567`, with your own number.

Already a Superhive affiliate? You can use your own Superhive link instead. Superhive's rate and rules apply there, not the 40%.

## Please tell your viewers
You got Pro for free and you earn a share, so please say so in the video and right next to the link. For example:

> I got Click Joints Pro for free, and this is a partner link: if you buy through it, I get a share.

On YouTube, also tick the paid promotion box. In Japan, write 「PR」 with 「無料提供・アフィリエイトリンク」. Apart from that, say what you think, also what didn't work. We don't need to see your video first.

## Pictures and film, free to use in videos and posts about Click Joints
1. **The dream:** three characters, taken apart. https://dortus.com/click-joints/creators/click-joints-en-16x9.jpg
2. **The fun:** one figure, three poses. https://dortus.com/click-joints/press/click-joints-pro-three-poses-1920.jpg
3. **The click:** one button, ten parts. https://dortus.com/click-joints/press/click-joints-pro-one-button-1920.jpg

**Film, 30 seconds, no sound:** avatar in, one click, a knee that bends, STL files out. It's a real Blender recording with the waiting time cut.
Tall: https://dortus.com/click-joints/media/demo-pro-9x16.mp4 · Wide: https://dortus.com/click-joints/media/demo-pro.mp4

## Your first try: a character that worked in our tests
This is the character from the film. At about 30 cm it got 9 of 9 joints in our tests, in Blender 4.5.18 and 5.3, with Pro 1.2.30.

1. **Get the character.** Open https://opengameart.org/content/vroid-studio-cc0-models and download `avatarsample_d.zip` (13.6 MB, free, CC0). Take D, not "D_Darkness", and not the newer sample from VRoid Studio itself. Unzip it and rename `AvatarSample_D.vrm` to `AvatarSample_D.glb`.
2. **Install Pro.** In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk. Pick the Pro zip.
3. **Import.** Start a new file and delete the cube. File > Import > glTF 2.0, set **Bone Dir** to **Temperance**, and pick the `.glb` file.
4. **Make it 30 cm.** Click the armature (the bones), keep the mouse over the 3D view, press S, type `0.1857`, press Enter. Click the body, press N, open the Item tab: Dimensions Z should say about 0.297 m. Skip "Convert to mm".
5. **Close the mesh.** Open the Click Joints tab. With the body selected, click **Check mesh**, then **Make watertight**.
6. **Click Figure from rig.** On our PC this took four and a half minutes. Blender can look frozen; let it work.
7. **You should see 9 joints:** neck, two shoulders, two elbows, two hips, two knees. Turn off **Exploded view**, click a shin and drag **Bend** in step 3 of the panel. The knee bends.
8. **Export.** Save your file, pick STL and click **Export**. You get 10 files.

Printing? Start with one joint, for example a knee, and check the fit before you print the rest.
Fewer than 9 joints? Send me your Blender version and a screenshot of the panel, and I'll look at it.

**Then your own character.** Start with one in a short skirt or shorts with a clear gap between the legs.

Questions: thijs@dortus.com
