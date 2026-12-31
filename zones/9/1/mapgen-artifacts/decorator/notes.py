import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='one-way-bars']
h.append({"id":"one-way-bars","for":["reviewer","cartographer"],"text":"By the remark decorator:one-way-stone-doors, 16 doorways have a red bar in the gap of the wall and a small red arrow from it (door-*-bar and door-*-arrow, on decorations). The first doorways into each group of rooms, at (1120, 966), (1056, 1094), (954, 1056) and (992, 954), have none on purpose. The bars fill gaps of 7 px between wall ends 10 px apart; if a wall end at a doorway moves, its bar must move with it.","applies_to":{"box":[826,826,1222,1222]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 9/1, run of 2026-12-31, round r0

No findings were open for me. One remark was new:

- decorator:one-way-stone-doors, done: each of the 16 stone doors has a red bar across its gap and a small red one-way arrow, at the places, sizes and directions the remark lists. A script checked that wall ends lie on both sides of each listed place. The directions make one chain from the entrance through the east, south, west and north rooms to the walkway of the elevator. The four first doorways without a door have nothing.

In the preview at zoom 5 each bar fills its gap and is as thick as the wall, and no arrow touches a wall or the pit. The decor and label checks are clean. The stairs, labels and exit are as in the last run.

Unsure of:

- The leader of "Elevator" still crosses the ring, a ledge and a wall point, and the leaders check reports it (N-11). Unchanged from the last run; see lift-leader in the handoff.
- The one-way directions are the remark's; the map data I have does not show which side a door opens from.
- The second flight in the passage is drawn shorter than it is, since stairs do not fade with the passage.
- Whether people can cross the gap in the round hall in play. Nothing is drawn to say so.
''')
