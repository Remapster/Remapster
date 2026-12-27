import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pit':
        e['text']="The ring at (1008, 944) is the edge of a water hole, not an open shaft: the data has water in it at 17.3 yalm, over a bottom at about 5, and the game map fills it with the colour of the sea. So it is water by W-11 and carries no data-pit, on purpose: the pit fill of W-12 is not for it. The floor has a hole there with the same points as ledge-t20ba0, so that the decorator's water shows (F005). White ice floes lie on the water in its east half, from about (1006, 938) to (1018, 948). The walkable data joins them to the east bank; the drawing leaves them out and the ring runs closed past them."
    if e['id']=='coast-from-game-map':
        e['text']+=" The line fades out there on the game map too, so it is not drawn on to the edge of the map. If the sea now goes on to the edge, it has no shore line past the two north ends, between about y 64 and 304 east of the land and y 64 and 346 west of it: the decorator chooses how the water ends beside the land there. If a line is wanted, tell the cartographer where it should run; neither the data nor the game map shows one."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report: Qufim Island (126/0), round r0

A run for a regeneration ticket. There was no feedback and no open finding, so there are no replies. **The drawing did not change.**

## The two reasons of the ticket
- Pit fill (W-12): no place on this map gets it. The only hole in the floor where the ground drops away is the one at (1008, 944) in H-7. The data has water in it and the game map colours it like the sea, so it stays water (W-11, F005). The other closed lines are plateaus, sea stacks, the feet of the great wall's buttresses and a ledge on a plateau.
- Sea and its name: the decorator's. The coast lines stay as they are. They end where the line fades out on the game map. The handoff tells the decorator that there is no shore line past the two north ends.

## Kept from earlier runs
- F001: the way at (976, 904) is open. F003: the coast is one unbroken line through (817, 1004). F005: the floor has its hole at the water in H-7.

## Moved or left out on purpose, as before
- The great wall's scalloped foot is one straight line at x 806. The feet of its buttresses are two diamonds.
- The traced lines along conduits and round small rocks in the caves are left out.
- The game map's lobe west of Delkfutt's Tower is left out: the west cave runs there.

## Unsure
- If the sea goes on to the north edge of the map, the land between (296, 346) and (586, 304) has no shore line north of these points. Neither the data nor the game map shows where one would run.
- By the walkable data people can step from the east bank onto the ice floes in the water hole at H-7. Nobody tried it in the game. The drawing shows water there.
- The north-west cave is not on the game map. It has solid walls; the style guide could also be read as asking for a covered way with dashed sides.
- Two arms of that cave end without an exit in the brief. They are closed.
- The far coast in the west and east rests on the game map alone, read by eye.
- `svgq.py finish` lists 431 drops beside walked floor with no line. I looked only at the tallest: most lie at the tower, the great wall with its buttresses, and the plateaus. The rest are not checked.
''')
