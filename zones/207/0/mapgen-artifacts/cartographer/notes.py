import json
h=[
{"id":"rim-by-hand","for":["decorator","reviewer"],"text":"The rim and the tunnel walls are drawn by hand along the edge of the walkable floor, as natural rock. The texture picture reaches up to 2 yalms further out: that is the sloping foot of the rock. Thin notches in the floor data are left out, and three corners of the arena are rounded by under 1 yalm.","applies_to":{"box":[600,388,1410,1680]}},
{"id":"three-rocks","for":["decorator","reviewer"],"text":"The three closed outlines are free-standing pointed rocks about 1.9 yalms high with glowing cracks, which people walk round. They are no pits: bare paper inside, no mark. There is none in the south-east.","applies_to":{"box":[732,520,1036,824]}},
{"id":"middle-passage","for":["decorator","reviewer","editor"],"text":"The passage to 207/101 is set by hand at 844,632, in the open middle of the arena. The ground there is flat and the 3D view shows nothing on it, so it is plain floor with no opening. How people get from here to 207/101 is not in the data I have.","applies_to":{"box":[808,608,868,656]}},
{"id":"way-past-exit","for":["decorator","reviewer"],"text":"No game map, so only a short way (64 px) is drawn past exit z5r0. In the game the cave widens to the west from about y 1720. The west side is drawn a little narrower there on purpose: with the true width compose took the open end for a side and drew a wall across the exit. The preview has a gap of about 40 px between the faded end and the exit arrow.","applies_to":{"box":[1230,1676,1410,1770]}},
{"id":"rock-spur","for":["decorator","reviewer"],"text":"The bite in the west wall beside the exit is a real spur of rock, 4 to 6 yalms over the floor, which nobody gets onto. The wall runs round it.","applies_to":{"box":[1168,1588,1272,1724]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Cartographer's report, 207/0 Cloister of Flames, r0

There were no remarks and no findings, and there is no game map to compare with.

## Drawn
- One natural floor, the arena and its tunnel, with one rock wall round it. It is open at exit z5r0 to Ifrit's Cauldron.
- Three free-standing rocks in the arena, closed outlines with bare paper inside.
- A short way past the exit, 64 px, in `context`.

## Moved or left out on purpose
- The wall follows the edge of the walkable floor. Its thin notches are left out, three corners of the arena are rounded by under 1 yalm, and the step in the east wall near y 1152 is a slant.
- The hole in the floor data in the middle of the arena is flat ground: plain floor.
- The two traced lines (wall-t1d1da, wall-t35e58) lie past the end of the drawn way and are not used.
- Past the exit the cave widens to the west. The way is drawn narrower there, as compose drew a wall across the exit at the true width.

## Unsure
- The passage to 207/101 is set by hand in the middle of the arena. I saw nothing there in the 3D view and drew no opening.
- The wall could also run up to 2 yalms further out, where the rock stands about 3 yalms high. I took the line where people stop.

`svgq.py finish` found nothing in lint, reach, doors and drops.
''')
