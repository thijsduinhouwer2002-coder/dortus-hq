"""Reeks B (week 18 dec 2026): Blender-tips voor wie een figuur wil printen. Per Short de zinnen (stem), de kop
(grote tekst vanaf beeld 1) en per zin de toetsen in beeld. Beeld volgt stem: elke zin is een stuk in neem_b.py.

Eerste zin hooguit 6 woorden en meteen de fout in beeld (hook, Thijs 17 dec). Laatste zin: de add-on.
"""

PRO = {"tekst": "Or let Click Joints Pro cut a rigged figure into jointed parts with one button.",
       "uitspraak": "Or let Click Joints Pro cut a rigged figure into jointed parts, with one button."}

SHORTS = {
    "B1": {
        "kop": "5.6 MM KNIGHT?",
        "zinnen": [
            {"tekst": "Don't export your knight like this."},
            {"tekst": "Blender counts in meters. Your slicer reads millimeters."},
            {"tekst": "So this 5.6 meter knight prints 5.6 millimeters tall.",
             "uitspraak": "So this five point six meter knight prints five point six millimeters tall.", "toets": "5.6 m  =  5.6 mm"},
            {"tekst": "Open Scene properties, then Units.", "toets": "Properties > Scene > Units"},
            {"tekst": "Unit Scale: 0.001.", "uitspraak": "Unit scale: zero point zero zero one.", "toets": "Unit Scale  0.001"},
            {"tekst": "Length: Millimeters.", "toets": "Length  Millimeters"},
            {"tekst": "Now Blender shows what your slicer will see.", "toets": "Z  5.6 mm"},
            PRO,
        ],
    },
    "B2": {
        "kop": "300 MM, NOT 5.6",
        "zinnen": [
            {"tekst": "My knight prints 5.6 millimeters tall.", "uitspraak": "My knight prints five point six millimeters tall."},
            {"tekst": "I want 30 centimeters. That's 300 millimeters.", "uitspraak": "I want thirty centimeters. That's three hundred millimeters.", "toets": "30 cm = 300 mm"},
            {"tekst": "300 divided by 5.6 is about 53.6.", "uitspraak": "Three hundred divided by five point six is about fifty three point six.", "toets": "300 / 5.6 = 53.6"},
            {"tekst": "Select it, press S, type 53.6, Enter.", "uitspraak": "Select it, press S, type fifty three point six, Enter.", "toets": "S  53.6  Enter"},
            {"tekst": "The side panel now says 300 millimeters.", "uitspraak": "The side panel now says three hundred millimeters.", "toets": "N  >  Dimensions"},
            {"tekst": "Then Ctrl A, Scale, so the scale is back to one.", "uitspraak": "Then control A, scale, so the scale is back to one.", "toets": "Ctrl A  >  Scale"},
            PRO,
        ],
    },
    "B3": {
        "kop": "10 PARTS, 1 OBJECT?",
        "zinnen": [
            {"tekst": "One STL. Ten parts. All stuck."},
            {"tekst": "Click the head, and the whole figure lights up."},
            {"tekst": "Press Tab for Edit Mode, then A.", "toets": "Tab   A"},
            {"tekst": "Now P, By Loose Parts.", "toets": "P  >  By Loose Parts"},
            {"tekst": "Tab back. Every part is its own object.", "toets": "Tab"},
            {"tekst": "Click the head, and only the head moves.", "toets": "G  Z"},
            PRO,
        ],
    },
    "B4": {
        "kop": "WRONG PIVOT",
        "zinnen": [
            {"tekst": "Why does her arm swing away?", "toets": "R"},
            {"tekst": "Every part still has its origin on the floor."},
            {"tekst": "Press A to select all.", "toets": "A"},
            {"tekst": "Right click, Set Origin, Origin to Geometry.", "toets": "Set Origin > Origin to Geometry"},
            {"tekst": "Now every part turns around its own middle.", "toets": "R"},
            PRO,
        ],
    },
    "B5": {
        "kop": "10 PARTS = 10 EXPORTS?",
        "zinnen": [
            {"tekst": "Stop exporting parts one by one."},
            {"tekst": "This figure has ten parts. Press A.", "toets": "A"},
            {"tekst": "File, Export, STL.", "toets": "File > Export > STL"},
            {"tekst": "Tick Batch Export and Export Selected Objects.", "uitspraak": "Tick batch export, and export selected objects.", "toets": "Batch Export + Export Selected Objects"},
            {"tekst": "You get one STL file per part, in one go.", "toets": "10 STL files"},
            PRO,
        ],
    },
    "B6": {
        "kop": "TOO THIN TO PRINT",
        "zinnen": [
            {"tekst": "These faces are too thin to print."},
            {"tekst": "My barbarian is 30 centimeters tall.", "uitspraak": "My barbarian is thirty centimeters tall.", "toets": "Z  300 mm"},
            {"tekst": "Turn on the free 3D Print Toolbox.", "toets": "Get Extensions > 3D Print Toolbox"},
            {"tekst": "In Edit Mode, open the 3D Print tab.", "toets": "Tab   N  >  3D Print"},
            {"tekst": "Set Thickness to 1 millimeter and click it.", "uitspraak": "Set thickness to one millimeter, and click it.", "toets": "Thickness  1 mm"},
            {"tekst": "Every selected face is thinner than that."},
            PRO,
        ],
    },
    "B7": {
        "kop": "POSE FIRST, CUT LATER",
        "zinnen": [
            {"tekst": "Don't cut your barbarian like this."},
            {"tekst": "Click the rig, Ctrl Tab for Pose Mode.", "uitspraak": "Click the rig, control tab for pose mode.", "toets": "Ctrl Tab"},
            {"tekst": "Click a bone, R to rotate.", "toets": "R"},
            {"tekst": "Now the other arm.", "toets": "R"},
            {"tekst": "Back to Object Mode, click the barbarian.", "uitspraak": "Back to object mode, click the barbarian.", "toets": "Ctrl Tab"},
            {"tekst": "Ctrl A, Visual Geometry to Mesh.", "uitspraak": "Control A, visual geometry to mesh.", "toets": "Ctrl A > Visual Geometry to Mesh"},
            {"tekst": "The pose is now in the mesh. Ready to cut."},
            PRO,
        ],
    },
}
