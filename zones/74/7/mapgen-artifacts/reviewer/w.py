import json
d={"format":"remapster-review-delta/1",
"summary":"Remark south-part-unreached is followed: the south part of the great hall has no floor and pale outlines, and the edge, the ramp and the ring stay dark. The rest of the map agrees with the texture and the game map, and every doorway is open. One blemish for compose: dark spots where the pale lines join.",
"remarks":{"cartographer:south-part-unreached":"followed"},
"coverage":{
"G-7":"west chamber and corridor closed, neck open, platform with four posts; clean",
"H-7":"north chamber, necks open and joined, stairs faint, platforms right; the drops listed here are posts and door frames; clean",
"I-7":"east chamber and corridor mirror the west side, neck open, platform with four posts; clean",
"H-8":"south part without floor, wall-tc656e and wall-t0442f pale, both ledges, ring and ramp dark, as the remark asks; dark spots at the pale lines' ends (compose); _22i is a lid in the floor, the doorway there is open; the 4 yalm drop is inside the pit, the others are posts and fallen pieces",
"H-9":"wall-1 is one pale curve on the arcade, no floor inside, as the remark asks; the ring closes; the dark spots at its two ends are in the compose finding",
"I-9":"only the empty paper beside the east end of wall-1; clean"},
"new":[{"role":"compose","cell":"H-8/a4","box":[960,1050,1088,1091],"ids":["wall-tc656e","wall-t0442f","wall-1"],
"severity":"low","category":"design","title":"Dark spots where the pale lines of the south part join",
"text":"The pale outlines (F-03, half opacity) have dark spots at their ends. At (962, 1088) and (1086, 1088) wall-1 meets wall-tc656e and wall-t0442f: map.svg draws each line and its square corner piece as two paths of opacity 0.5, so they add up where they overlap. At (971, 1054) and (1077, 1054) a dark stub about 2 px long hangs below the ledge: the corner pieces of wall-t556e2 and wall-tf4819 turn down along the pale line in full ink. The spots show as small dots on the whole map too. Right is one even pale tone up to the dark ledge and through both corners, for instance by setting the opacity once on a group round the joined pale lines, and by giving a dark wall no corner piece along a pale one. The lines in drawing.svg are right and need no change. Also in: H-9."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 after remark south-part-unreached, 74/7, Arrapago Remnants

The remark is followed: floor-8 is gone, wall-tc656e, wall-t0442f and wall-1 are pale, and the ledges, the ring and the ramp stay dark. The cartographer's handoffs hall-drop, south-part and machine are corrected. One new finding, low, for compose.

## Unsure

- **Dark spots on the pale lines (H-8, H-9), for the editors.** Where the pale lines join, map.svg lays see-through pieces over each other, and two dark stubs hang below the ledge. The cause was read from map.svg, not from the code of compose. Other maps with pale lines may have the same; they were not looked at.
- **The pit in the machine (H-8/c4).** Drawn as a pit (W-12). The walkable data covers its bottom at -6 yalms, but shows no way on.
- **The niches of the chambers.** Left out, as before: the data has no exit there. They were not looked at in 3D this time.

## Checks

- Lint, labels, leaders and the decor check are clean. Reach lists one place, the north part, and it is meant: the map has no exits, people come by teleporter.
- The doors check lists only _22i, a lid in the floor.
- The drops without a line are posts, door frames, fallen pieces and the inside of the pit.
- The map was compared with the texture, the walkable floor and the game map. The 3D view was not used.
""")
