import json
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
d['sealed-gates']['text']="Gates on the outer walls are sealed: on the west half at (640,646), (514,772), (563,735), (563,809), (603,695), (603,848), (677,1207) and (717,1247), and mirrored on the east half. The data has no door or exit at any of them, so the wall is closed. At the six side gates it steps back about 11 px to the gate, 33 px wide (F002, ticket-2026-12-31). The two end gates lie in the line of the wall already. None of these recesses is a way on."
c=d['chambers']; c['for']=['decorator','reviewer']; c['applies_to']['box']=[670,905,763,1151]
c['text']="The four small chambers at F-7, F-9, J-7 and J-9 stand at 166 yalms, and each has three bays, drawn to their back (F001, ticket-2026-12-31). The last 7 to 9 px of each bay are a sill 1 yalm high; it is a narrow shelf at the foot of a wall, so it has no line of its own (W-05). The bay towards the balcony hall (160 yalms) is an open window over its sill, not a door: the chamber and the hall share one wall line there, x 670 (east half x 1378), closed on purpose. The sill itself is at x 675-682. The other two bays of each chamber are blind niches. East half: mirrored about x 1024."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
 {"id":"F001","reply":"fixed","text":"Floor and wall of all four chambers now step out to the back of their bays, with square corners: at F-7 (704-730, 905-922), (746-763, 938-964) and (670-688, 938-964), and mirrored at F-9, J-7 and J-9. They stay closed. The bay towards the hall ends on the hall's own wall at x 670, one line for both, as a second line at the real sill (x 675-682) would run too close to it. For the record: the height map has the last 7 to 9 px of each bay as a sill 1 yalm high, so the level floor in a bay is only about 8 px deep. I followed the remark and drew the bay to its back; the sill has no line of its own (W-05).","changed":["floor-7","floor-8","wall-tc63cd","wall-tc7e80","wall-t4074e","wall-t132e8","wall-13","wall-14","wall-15","wall-16"]},
 {"id":"F002","reply":"fixed","text":"The wall and the floor step back to the gate at all the places listed, on both halves: 11 px deep, to the face of the gate, and 33 px wide. Two differences from the finding: (602-614, 681-709) and (703-731, 1246-1258) are drawn 33 px wide like the others, at y 679-712 and x 701-734, as the floor data has the same width there. The one at (549-577, 798-807) is stepped back too: its gate stands at y 808-810, as deep as the one opposite, so the pair stays alike.","changed":["floor-1","floor-2","floor-9","floor-10","wall-ta5d2a","wall-tf9826","wall-t47df3","wall-tec8e1"]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, map 37/124 (Temenos), round r0 of the regeneration ticket

I went on from the finished drawing and changed only what ticket-2026-12-31 and the findings F001 and F002 ask for. There is no game map; shapes and positions come from the floor data, the height and texture maps and the 3D view.

## What I did with each remark
- **ticket-2026-12-31, F001**: the four chambers at F-7, F-9, J-7 and J-9 are now cross-shaped. Floor and wall step out to the back of each bay and stay closed there.
- **ticket-2026-12-31, F002**: at the six sealed side gates on each half, the wall steps back 11 px to the gate, 33 px wide. That includes the gate at D-6 (549-577, 798-807), which the finding said may stay out: it is as deep as the one opposite.

## Moved or left out on purpose
- The bay towards the balcony hall ends on the hall's wall, one line for both. The real sill stands 5 to 12 px further in.
- The bays have plain square corners; the small shoulders beside them, about 5 px, are left out.
- As before: small jogs beside the open gates, the crystals, and the bottoms of the warp shafts.

## Checks
- The preview composes, and I compared it with the texture map on both halves. 3D views of two chambers and four gates show windows over a sill and shut gates; the rest I judged by the floor data, which is the same there.
- `svgq finish` still lists 12 free ledge ends at the ramps, door _11o as narrow, drops inside the warp shafts, and the whole map as one island, as the map has no exit to walk out of. None of these is at a line I changed, but for the island, which every outer wall bounds.

## Unsure of
- The back 7 to 9 px of each chamber bay is a sill 1 yalm high, which people cannot walk up. Without it a bay is about 8 px (1.25 yalms) deep, which W-07 would let go. I followed the remark.
- From the last run, still open: whether anyone can walk at the bottom of a warp shaft (then it is a hole and not a pit); door _11o, drawn as wide as its arch (18 px) and not as its box in the data (37 px); and whether the low step round the central square should have a line.
""")
