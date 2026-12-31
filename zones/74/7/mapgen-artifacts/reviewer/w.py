import json
d={"format":"remapster-review-delta/1",
"summary":"Remark platform-stencil is followed: all five platforms are the new stencil, 20 px square, at the places it names, and the old drawing is gone. One fault: the name Alzadaal Undersea Ruins stands twice beside each side chamber, once from labels.json and once placed by mapgen. Walls, floors and doorways are as in the last review and agree with the texture and the game map.",
"remarks":{"decorator:platform-stencil":"followed"},
"coverage":{
"G-7":"west chamber closed but for its neck, platform right; the teleporter's name stands here and again just below in G-8 (new finding)",
"H-7":"north chamber, necks open and joined, stairs faint, platform-north and platform-west upright and in place; clean",
"I-7":"east chamber mirrors the west one, platform-east right; its name stands here and again just below in I-8 (new finding)",
"H-8":"both hall platforms in place and clear of the walls; ledge closed but for the ramp, no arrows, pale outlines as the remarks ask; short dark stubs under the ledge are F003; _22i is a lid in the floor and the doorway there is open; the drops listed without a line are the inside of the pit, fallen pieces and the posts of the east platform",
"H-9":"wall-1 is one even pale curve, the ring closes, no floor inside, as south-part-unreached asks; clean",
"I-9":"empty paper only; clean"},
"new":[{"role":"decorator","cell":"G-7/c3","box":[761,903,922,958],"ids":["teleport.west","teleport.east"],
"severity":"medium","category":"wrong","title":"The name of each side teleporter stands twice",
"text":"map.svg has Alzadaal Undersea Ruins four times for two teleporters. teleport.west and teleport.east in labels.json stand beside the chambers, on two lines. mapgen places the same names itself, from the list names in exits.json: teleport.teleporter:72, one line ending at about (931, 990), and teleport.teleporter:72-2, one line starting at about (1127, 990). A player sees two names on each side and looks for a second teleporter; the lower ones stand level with the great hall, whose two platforms have no name. Right is one name for each of the two teleporters (N-02). Take teleport.west and teleport.east out of labels.json, as your guide says a name teleport. is placed already; mapgen's two lie on nothing and can stay where they are. Correct the handoffs teleport-names and no-exits too: they speak of your two labels as the only ones. svgq.py labels does not show the fault, as it reads labels.json only; look at map.svg or your preview. Also in: G-8, I-7, I-8."}],
"changes":[{"id":"F003","status":"open","why":"Half of it is gone: the pale lines now share one opacity, and the corners at (962, 1088) and (1086, 1088) are even; what is darker there is only the grid line over them. The dark stubs about 2 px long below the ledge at (971, 1054) and (1077, 1054) are still there. Low, for compose."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 after remark platform-stencil, 74/7, Arrapago Remnants

The remark is followed: five platforms with the stencil teleporter-aht-urhgan, 20 px square, upright, at the places it names; the old drawing is gone. One new finding, medium, for the decorator: the name Alzadaal Undersea Ruins stands twice at each side chamber. F003 (compose, low) is half gone and stays open for the dark stubs under the ledge.

## Routes

- North chamber to the west teleporter, H-7, G-7: open through both necks. The name at the end stands twice: raised.
- North chamber to the east teleporter, H-7, I-7: the same on the east side: raised.
- North chamber to the great hall, H-7, H-8: open, stairs in the middle corridor. The two platforms in the hall have no name, as the data gives no other zone for them.
- Great hall to the machine's ring, H-8, H-9: the ramp is open and ends over the pit. The ledge beside it is closed; the pale part below reads as out of reach.

## Unsure

- **Where mapgen puts the two names (G-8, I-8), for the editors.** Once the decorator's labels are out, mapgen's names stay at y 990, below the side chambers and level with the great hall. The west one ends about as far from the hall's west platform as from the teleporter it names. The decorator's place beside the chambers was clearer, but the guide has mapgen's names stay unless they lie on something.
- **Four pillars on every platform.** The texture shows posts at three of the five. The remark asks for one stencil on all, so this was not raised.
- **The pit in the machine (H-8/c4).** Drawn as a pit (W-12), as before: the data shows no way on from its bottom.

## Checks

- Lint, labels, leaders and the decor check are clean. The labels check reads labels.json only and does not see mapgen's names.
- Reach lists the north part, which is meant: the map has no exits, people come by teleporter.
- The doors check lists only _22i, a lid in the floor.
- The drops without a line are the inside of the pit, fallen pieces and the east platform's posts.
- The map was compared with the texture, the walkable floor and the game map. The 3D view was not used to judge anything.
""")
