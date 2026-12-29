import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in ('corridor-width','carving-over-passage')]
h.insert(0,{"id":"corridor-width","for":["decorator","reviewer"],"text":"All corridors are 18 px wide, on the edge of the walkable floor, as on the other maps of the zone (F003). The walls people see stand about 2 px further in on each side; that is left out on purpose."})
h.insert(1,{"id":"doorways","for":["decorator","reviewer"],"text":"Each corridor narrows to 12 px where it meets a hall or a chamber, and at the six passages with a door. The small dark blocks at the chambers are the two sides of such a doorway, not posts. Chamber mouths without a door have the same stone frame, so they are drawn alike. The two passages to map 0 at (832, 875) and (907, 800) have no door in the data and stay 18 px wide."})
json.dump(h,open('out/handoff.json','w'),indent=1)
ids="wall-te6298 wall-tf5002 wall-tbf996 wall-3 wall-t6615b wall-t70967 wall-t8b8be wall-t522de wall-tce412 wall-1 wall-t9b074 wall-tb9dc0 wall-tfb7de wall-t1b035 wall-t154da wall-t96a90 wall-tbc104 wall-td2a0c wall-2 wall-t3606e wall-t42d70 wall-te78e8 wall-t0cf94 wall-t2388c wall-taad7e wall-t499a6 wall-t59e5a wall-t85e8c wall-tbe69e".split()
json.dump([{"id":"F003","reply":"fixed","text":"All corridors are now 18 px wide, with their walls on the edge of the walkable floor. They narrow to 12 px at each doorway: at the halls, at the chambers and at the six passages with a door. The chamber mouths without a door have the same stone frame, about 12.5 px clear, so they are drawn as doorways too. The two passages to map 0 at (832, 875) and (907, 800) have no door in the data and keep 18 px. The 14 px of r0 followed the walls people see, which stand about 2 px inside the floor's edge on each side.","changed":ids}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Outer Ra'Kaznar [U1], 275/9: cartographer, r1

## Finding
- F003, fixed: all corridors are 18 px wide, on the edge of the walkable floor, and 12 px at each doorway. The halls changed only at their doorways; the chambers keep their shape.

## On purpose
- Chamber mouths without a door are drawn as doorways too: they have the same stone frame as those with one.
- The passages to map 0 at (832, 875) and (907, 800) have no door in the data and stay 18 px wide.
- Square hall: a pointed pedestal in the middle of each wall. The tracer missed these.
- Long hall: slanting walls at the low end, cut corners at the high end, and the drops on both sides of the ramp. The game map has a plain rectangle.
- Left out: the plinth arms behind the walls, the level 1 pieces, the wall brackets, and the sealed corners behind the slanting walls.

## Left in the checks
- lint: two loose ends at (905, 1126) and (951, 1126), where the drops beside the ramp run out. Their square ends are F002, for compose.
- drops: the steep faces at the north end of the side strips, and two pedestals too small for a line.

## Unsure
- The walls people see stand about 2 px inside the floor's edge, so the corridors are drawn a little wider than they look in the game. The zone's other maps do the same, by F003.
- Whether the other maps also narrow the chamber mouths that have no door. Those maps are not in this folder.
- Past the six doors the way is drawn 12 px wide, as the doorway is.
''')
