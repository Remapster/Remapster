import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is right and readable. The two banks beside the shrine now have their ledges, the pond has a thin edge toward the floor, and the pillars are round and light. Only the light border of the red arrows is left, which is for compose and the editors."
d['changes']=[
{"id":"F003","status":"open","why":"Unchanged: the light border of one-way.crossing still fades ledge-1 and the walls beside it. The other three arrows are in cells that have not changed. It waits for compose and the editors."},
{"id":"F004","status":"fixed","why":"ledge-5 and ledge-6 run along the foot of the two banks and join the chamber's wall. Measured across them at nine places, the ground falls 1.4 to 2.5 yalms within 1 to 2 yalms, more than the climb. At the open ends, about (936,1227) and (906,1302), it rises gently, so the gaps are right and no red arrow is needed. The inner step has no line, which is fine: the finding asked for one line."},
{"id":"F005","status":"fixed","why":"ledge-t504f0 is now rm-s-water_edge, thin and lighter than the cave wall, which still stands behind the pond."},
{"id":"F006","status":"fixed","why":"wall-3 to wall-7 are now rm-s-wall: round, with a thin line and an open middle, at the same places."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 68/3 (Aydeewa Subterrane), after the zone review

The 10 cells of this review were looked at. F004, F005 and F006 are fixed. F003, the light border of the red arrows, stays open for compose and the editors. Nothing new was found.

## What I am unsure of

- **The inner step of the two banks beside the shrine.** The cartographer reports a second step of about 2 yalms on each bank and leaves it without a line. F004 asked for one line, and a second would crowd the chamber. Taken strictly, W-05 would ask for it.
- **The same bank on 68/4, and the pillars and ponds of the other maps.** I see this map only, so I compared with what the findings say of them, not with the maps themselves.
- **The one-way drops.** They are judged from the heights and the 3D view, not tested in the game. If people can get up one, its red arrow has to go.
- **The size of the red arrow.** Its head is wider than the tunnels here. The editors have to decide whether narrow ways get a smaller one.
- **The middle way to Wajaom Woodlands.** It bends east, to the shared name. The game map's arrow there points west, and the data has nothing past the cut, so the bend is a choice.
- **Shallow water in the great chamber.** In 3D the dark hollows beside the shrine look like shallow water. They are left out, as the game map shows plain ground there. An editor may want them.
""")
