import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four new trees fill the two bare hills, touch no wall and leave every way clear, so the ticket's change is in the map. Walls, floor and the three open passages are as in the last review. One small blemish is new: the ledge in H-9 stops about 5 px before its drop does. Whether people can climb the hilltops still has to be tried in the game."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['coverage']['I-9']="The narrow way bends through without a break, its walls closed on both sides; the wood keeps clear of them. The drop listed at (1170,1120) is on the bank outside the walls and needs no line."
d['coverage']['G-9']+=" The drop listed at (887,1161) is up on the bank, 6 to 9 yalm high, outside the walls."
d['coverage']['H-9']="tree.hill-h9-north and tree.hill-h9-south fill the south-west part of the middle hill, inside its walls, and the ways round it stay clear. ledge-1 may end open, as the shelf meets the floor in the east, but it stops about 5 px early: see the new finding."
d['new']=[{"role":"cartographer","cell":"H-9/c4","box":[1032,1182,1042,1192],"ids":["ledge-1"],"severity":"low","category":"correctness",
"title":"ledge-1 stops about 5 px before its drop ends",
"text":"ledge-1 ends at (1034,1185), but the height map shows the stone face going on to about (1038,1189): the drop from the shelf to the hollow is still about 2.4 yalm at x 1036 and 1.6 yalm at x 1038. From x 1040 on it is a slope, so an open end is right there. Right would be the line led on round the shelf's corner to about (1038,1189), its end still open to the east (W-05). The south wall stays as it is."}]
d['changes']=[
{"id":"F001","status":"open","why":"Nothing new: walls and floor have not changed and nobody has tried the two slopes in the game. The ticket of 2026-12-31 also leaves the hilltops as they are until that is done."},
{"id":"F002","status":"fixed","why":"Looked at in the finished map: tree.hill-i8-west and tree.hill-i8-east stand on the hill in I-8, tree.hill-h9-north and tree.hill-h9-south on the middle hill's south-west part. None touches a wall or reaches a way, and both hills read as wooded."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 264/7, Yorcia Weald [U]

The ticket's change is in the map: four single trees stand on the hill in I-8 and on the south-west part of the middle hill in H-9, clear of walls and ways. F002 is fixed. F001 (`data`, medium) stays open until somebody tries the slopes in the game. One new low finding for the cartographer: ledge-1 in H-9 stops about 5 px early. Nothing sends the map back.

## Routes

- 264/1 (west end, H-8) to 264/8 (east end, I-8), by H-8 and I-8: one clear way, both ends open. The new trees in I-8 stand south of it.
- 264/1 to the south hollow, by H-8 and H-9: clear. Door _pee is a thicket; no wall crosses the way there.
- The junction in H-8 to the south hollow by the east loop, H-8, I-8, I-9 and H-9: narrow, no break. The new trees in H-9 stand inside the hill's walls.
- 264/0 (west end, G-8) to the south hollow, by G-8, G-9 and H-9: clear, open at its west end. At the hollow, ledge-1 was checked against the heights and raised.

## What I am unsure of

- **The hilltops (F001).** My measurement in the last run found two narrow slopes that lead up; the trees on the game map and the thickets that close the ways speak against it. I did not measure again, as the walls and floor have not changed. Only a try in the game settles it.
- **The game map** is faint and may sit off the data, so I compared the trees by area, not one by one.
- **The new low finding** is a matter of a few px. The last review took the ledge's open end as right, which it is farther east.
""")
