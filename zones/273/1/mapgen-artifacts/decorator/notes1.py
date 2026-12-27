import json
H=[h for h in json.load(open('out/handoff.json')) if h['id'] not in('pool-cave-wall','pool-on-landmarks','shaft-not-green','one-way-along-tunnels')]
H+=[{"id":"pool-on-landmarks","for":["reviewer"],"text":"The pool is on the drawing layer landmarks, not water. The cartographer has cut it out of the floor, but on water compose's ground tone (ground.edge) still covers the small hole and the pool does not show at all.","applies_to":{"box":[1000,580,1032,602]}},
{"id":"one-way-along-tunnels","for":["reviewer"],"text":"The eight red arrows run along the tunnels, not square to the slanted ledges: square to them, the heads would lie on rock. They are 10 % smaller than the stencil, as a group; the wings are as wide as the tunnels and touch the walls in places. one-way-w1 is mirrored, so that its bow follows the bend of its tunnel.","applies_to":{"box":[530,640,1200,1080]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
R=[{"id":"F006","reply":"fixed","text":"The pit mark is off wall-92, so the inside of that line is now filled as a pond, up to the line all the way round. No name. The view from inside the shaft shows the waterline as you say; the handoff shaft-not-green is taken out.","changed":["water.shaft"]},
{"id":"F002","reply":"fixed","text":"The middle line of all four now stays on floor from tail to tip, measured at least 2.9 px from every wall line. w3, w4 and w5 slid back along their tunnels, with a slight turn. w1: turned flatter alone, it still crossed a wall, as its bow ran against the bend of the tunnel, so it is also mirrored; its tail is at about (668,925). Each still crosses its own ledge in the same direction. The wings still touch the walls in places.","changed":["one-way-w1","one-way-w3","one-way-w4","one-way-w5"]}]
json.dump(R,open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 273/1 (Woh Gates), round r1

## Findings
- F006, fixed: the shaft in J-11 is filled with pond water up to its line.
- F002, fixed: four red arrows of the west maze moved, so that tail, tip and middle line lie on floor. One is mirrored to follow the bend of its tunnel.

## Also changed
- The pool of the north shaft (H-5) now has its whole shape, with a thin edge all round, as the cartographer moved the cave wall and cut the floor.

## Unchanged
- The other four red arrows and the five exit labels.

## Unsure
- The pool is on the drawing layer `landmarks`: on `water`, compose's ground tone covers it.
- Middle hall and end chamber: no arrows, as the data does not show whether people can drop there.
- The wings of the red arrows are as wide as the tunnels and touch the walls.
""")
