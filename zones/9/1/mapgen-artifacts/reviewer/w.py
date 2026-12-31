import json
d=json.load(open('out/review-delta.json'))
d['summary']="The map has the 16 one-way doors the ticket asks for: each has its red bar in the gap of the wall and a small red arrow the way the remark names. With them the map shows the one way from Beaucedine through the east, south, west and north wings to the bridge and the Elevator. Walls, pit, passage and labels are right; only the very faint tone patches of F004 are left."
d['remarks']={
"decorator:one-way-stone-doors":"followed: all 16 bars and arrows in map.svg have the places, sizes and turns the remark gives (compared by script); the four first doorways have none and the walls keep their gaps",
"reviewer:one-way-stone-doors":"checked: all 16 are there, each arrow points the way named, and each bar is 3 px thick like the wall and meets both wall ends without a gap; not raised"}
d['coverage']['H-8']+="; the Elevator leader crosses the ring, a ledge and a wall point, accepted as before: the name does not fit in the hall"
d['coverage'].update({
"G-8":"all four bars and arrows of the west wing: west, north, east, east out to the ledge; (954, 1056) is open with no bar, as asked; walls clean",
"H-9":"all four bars and arrows of the south wing: south, west, north, north out to the ledge; (1056, 1094) is open with no bar, as asked; walls clean",
"J-7":"passage walls straight, first flight of stairs thin and faint, the landing after it plain; clean",
"K-7":"second flight, then floor and walls fade out at the exit; the arrow starts past the fade and points to Beaucedine Glacier; clean"})
d['coverage']['H-7']+="; the two faint tone patches of F004 are still there"
d['changes']=[{"id":"F004","status":"open","why":"Still there: at (975, 945) and (1072, 945) the floor is (240, 216, 162), against (241, 218, 164) in the rest of both rooms. Hardly visible, and low."}]
json.dump(d,open('out/review-delta.json','w'),indent=1)
