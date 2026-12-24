# Click Joints

![Render: the free VRoid sample avatar (CC0) as a poseable figure, made with Click Joints Pro. Free: place each joint yourself. Pro: joints from your rig in one click; results vary by model.](media/droom.jpg)

**Your character, as a poseable figure on your desk.** Click where it should bend, and Click Joints cuts a printable ball joint that fits, and shows how far it bends before you print.

![Click Joints: place a ball joint on a wooden figure, bend the arm, and see the fit ring and the exploded parts](media/click-joints.gif)

Free on the [Blender Extensions platform](https://extensions.blender.org/add-ons/click-joints/). Blender 4.2 LTS, 5.2 LTS and 5.3.

Or drag [this link](https://extensions.blender.org/download/sha256:00280f6862d0847597abbfc20efaa12147f676ff31bea774411d66e1716f6f6c/add-on-click-joints-v0.1.14.zip?repository=%2Fapi%2Fv1%2Fextensions%2F&blender_version_min=4.2.0) into Blender 4.2 or newer: it installs Click Joints in one step, and Blender tells you when there is an update.

Using the free version? [Make two moving knees on the sample character](https://dortus.com/click-joints/free/?utm_source=web-github-readme-free&utm_medium=readme), in 9 steps.

Does your character already have a rig? **Click Joints Pro** ($19 once) reads it and adds the joints in one click. In our tests in Blender it placed 9 of 9 joints on one VRoid sample avatar, 8 on another, and 7 of 9 on a test figure with a Mixamo rig. Yours may get fewer, so check every joint before you print. [See what to expect for VRoid, Mixamo and VRChat](https://dortus.com/click-joints/?utm_source=web-github-readme-yours&utm_medium=readme#yours), or read the [details below](#pro-in-addition-to-everything-above).

## Free

- Ball and socket, or pin and hole, cut into two watertight parts
- Measured bend range of every ball joint, in degrees; past the limit it turns red
- Fit ring on the cut: green good, yellow tight, red too thin
- Auto size: the largest ball with a good fit, or a clear message when none fits
- Clearance in mm (0.1 to 0.3 mm is typical)
- Exploded view, and "Make watertight" for messy meshes (on a copy)
- Export as STL or 3MF, one file per part, in millimetres

## Pro, in addition to everything above

- Figure from rig: one button reads your armature. Elbows and knees become hinges with an end stop, shoulders and neck become ball joints, and each hip gets a ball joint or, where none fits, a hinge that swings forward.
- The end stop comes from Limit Rotation in your rig (30° to 150°). A side without a limit takes the other side; no limit at all gives a preset per body part.
- A degree arc and number at every joint, and a joint list with where each range came from.
- Recognises Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, Biped and Daz bone names.
- No rig? Six body-part presets: place the 3D cursor and click Shoulder, Hip, Neck, Elbow, Knee or Ankle.
- Hinge with end stop and pose slider, red where parts hit past the stop, and spacing checks between joints.

Measured in Blender. Every printer is different: print one joint from your own model before the whole figure. Works best on figures with separate arms and legs. Slim anime figures work best at about 250 mm (10 in) tall or more. For Pro we recommend Blender 4.5 or newer. It also runs in 4.2, but there it can skip many joints. A newer Blender is free and installs next to your old one. Results vary by model: some joints may be skipped, so check every joint before you print, even if you see no warning. The free Click Joints and Pro can not be enabled at the same time: enabling Pro turns the free one off for you.

New to Blender? [Beginner guide and every setting](https://dortus.com/click-joints/docs/?utm_source=github-readme&utm_medium=docs#first-figure)

On Gumroad: personal license $19, studio license (up to 5 people) $49, all Pro 1.x updates included: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=web-github-readme

Also sold on [Superhive](https://superhivemarket.com/products/click-joints-pro?utm_source=web-github-readme), with its own price and update terms.

The free Click Joints stays free and keeps getting fixes. What changed in each version: [CHANGELOG.md](CHANGELOG.md).

## Install

Drag the link at the top into Blender, or open Edit > Preferences > Get Extensions and search "Click Joints". Or download the zip from the releases and use Install from Disk.

Using Click Joints? A short review on [Blender Extensions](https://extensions.blender.org/add-ons/click-joints/reviews/) helps other people find it.

## Report a problem

Open an issue here: https://github.com/thijsduinhouwer2002-coder/click-joints/issues

Please include your Blender version, what you clicked, and the message the panel showed. A small .blend file helps a lot.

Email: thijs@dortus.com

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
