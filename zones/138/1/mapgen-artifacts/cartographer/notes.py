import json
p='out/handoff.json'
d=[e for e in json.load(open(p)) if e['id']!='low-floor-stairs']
for e in d:
    if e['id']=='west-side-ways-closed':
        e['text']="The two low side ways beside the west gate are not on this map: the low floor they belong to is left out (see low-floor-out). Of them only the short walls at x 732 stay (wall-t26cf2 and wall-1), which join the castle's outer wall to the gate, with bare paper on both sides. The game map still draws the side ways. The gate in the middle stays open to 138/2. Put no name or arrow at the side ways."
        e['applies_to']={'box':[672,964,776,1020]}
d.insert(0,{"id":"low-floor-out","for":["decorator","reviewer"],"applies_to":{"box":[720,835,920,1150]},
"text":"The low floor (height 20) round the raised halls is left out on purpose, with its outer walls, as low-floor-left-out asks: people stop halfway down both stairs. The game map and the original 161/1 still show it. The former ledges round the cross-shaped hall and the two landings are now their walls, with bare paper outside. For the decorator: nothing belongs on the bare paper there, no stairs, landmark, label or arrow."})
d.insert(1,{"id":"stairs-cut","for":["decorator","reviewer"],"applies_to":{"box":[785,849,815,1135]},
"text":"Both stairs end at a wall across them at x 794 (wall-6, y 858 to 870, and wall-7, y 1114 to 1126). Only their upper piece is floor, from x 794 to about 799: stair lines go there and no further west. The short lines from x 787 to 794 at y 858, 870, 1114 and 1126 are kept on purpose: they were side lines of the stairs, but are also the edge of the raised landing beside them, which stays."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Cartographer, map 138/1, r0

A run for a regeneration ticket. No findings; one new remark, now drawn.

## The remarks
- low-floor-left-out: done.
  - Both stairs are closed by a built wall at x 794: wall-6 (y 858 to 870) and wall-7 (y 1114 to 1126).
  - The low floor is out: floor-9 is now the raised cross with its two ways, floor-1 and floor-5 are the raised landings with the upper piece of the stairs.
  - wall-t9c911, wall-t80f91, wall-ta8a5d and wall-t8afd5 are out. wall-t26cf2 and wall-1 stay at the west gate.
  - The ledge lines round the halls and landings are unchanged and are now their walls.
- west-gate-way-open: still so. No line crosses the middle way (y 985 to 999), its floor runs on to x 672, and the check finds the way to 138/2 open.

## One place where the remark can be read in two ways
- The remark takes out the side lines of the stairs west of x 794, and keeps the ledge lines of the landings. From x 787 to 794, at y 858, 870, 1114 and 1126, these are the same lines. They are kept: without them the landings would be open on that side.

## Left as it was
- The rest of the map. Place 1: the tunnel's new piece to x 1491 is not drawn, as the way past the exit already runs beyond where the game map ends it.
- Places 4 to 17: small things in the halls, no wall or floor. The four drops the check still lists are at crate stacks.
- The loose ends, islands and narrow doors the checks report are in the approved original too.

## Unsure
- The short lines from x 787 to 794, as above.
- The 3D view shows a grille in the west gate. That it opens rests on the remark and on the door in the data.
- Whether the way to Xarcabard [S] should show its full length to x 1491.
- The markers map_a and map_b lie west of the gate, off this map's floor.
""")
