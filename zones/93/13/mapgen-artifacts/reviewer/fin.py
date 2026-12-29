import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the tunnels, hall and west chamber true to the data and the game map; all seven passages are open and no wall crosses a way. The only faults are at the rock shelf in the north of the hall: its ledge stops halfway along the rock face, and the step below it has no line."
d['coverage']['H-7']="hall rim, pillar and south opening fit; ledge-1 stops before the shelf's rock face does, and the step below it has no line (both raised). The loose boulders at (1054, 887) and (1010, 897) that drops lists are clutter and rightly left out"
d['new']=[
{"role":"cartographer","cell":"H-7/d1","box":[1054,856,1074,868],"ids":["ledge-1"],"severity":"medium","category":"missing",
"title":"ledge-1 stops halfway along the shelf's rock face",
"text":"ledge-1 ends in the open at (1056, 864), as if people could walk up to the shelf there. The handoff shelf-ledge gives a walkable slope as the reason, but the height map and the 3D view show none: the rock face runs on east without a break until it meets the hall's north wall. Heights: at x 1056 from 2.8 (y 862) to 1.4 yalm (y 864); at x 1060 from 2.8 (y 860) to 0.4 (y 862); at x 1064 from 3.1 (y 859) to 0.4 (y 861). That is a drop of 1.4 to 2.7 yalms (W-05). `./mg view 93/13 --at 1066,872 --yaw 320 --pitch -15 --height 5` shows it. Right: carry ledge-1 on along the edge, through about (1059, 862) and (1062, 860), and end it on the north wall wall-t7684d near (1069, 860), so that it closes the shelf and has no loose end. The shelf narrows to about 2 px at the east, so the line may join the wall a little earlier if the two would run into one thick stroke. lint lists the same loose end."},
{"role":"cartographer","cell":"H-7/c2","box":[1040,866,1060,876],"ids":[],"severity":"low","category":"missing",
"title":"the step below the shelf has no line at its front",
"text":"Below ledge-1 lies a second, lower step at about 1.4 yalm. Its front is a rock face down to the hall's floor at -1.0: 2.4 yalms at (1050, 872) to (1050, 874) and 2.1 at (1044, 870) to (1044, 872), about 1 yalm along its east side at x 1056. The handoff boulders-left-out calls it the 3 px tip of a slope; the face is about 12 px long, from (1042, 871) to (1054, 873), as `./mg view 93/13 --at 1050,890 --yaw 0 --pitch -10 --height 4` shows. To the west the step runs out as a slope, so a line there may end in the open. Right: one short ledge along that front (W-05). It passes about 3 px north of the pillar wall-1; if the two lines cannot be kept apart at that size, say so and leave it out."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 93/13

The map is clean but for one spot, the rock shelf in the north of the hall. All seven passages are open, both doors are open, and the walls fit the data and the game map. That it has no labels, water or landmarks is right: the game map has none but the title.

## Findings

- medium, cartographer: ledge-1 stops at (1056, 864), but the rock face goes on to the north wall.
- low, cartographer: the lower step in front of the shelf has a face of about 2.4 yalms and no line.

## Unsure

- Whether players can get up on the shelf at all. The data counts it as floor; I saw no way up in the heights or in 3D, but did not test it in the game.
- Whether the line for the lower step can be read so close to the pillar. The cartographer may leave it out for that reason.
- The game map draws neither the shelf nor the pillar. I judged both by the rule for drops (W-05) and by the data.
""")
