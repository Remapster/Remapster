import json
t=json.load(open('out/trim.json')); o=t['trims'][0]['ops']
o[1]['why']="a cap at 143.5 yalm, over the ceiling (143.0) of the southwest chamber, above the middle of its stairs: it hides them and belongs to nothing on this map"
o[3]['why']="tops of the door jambs and wall ribs, 132 to 137 yalm; the floor lies at 128, the warp pad at 130"
json.dump(t,open('out/trim.json','w'),indent=1)
A=["cartographer","reviewer"]; D=["cartographer","decorator","reviewer"]
h=[
("basin",D,"The dark shape southeast of the hall is a sunken basin at 124.2, 3.5 yalm under the hall, behind a rim at 129 that people cannot climb (F-03). Two pairs of pillars stand in it, and a honeycomb door closes its far end. The data flags it as water. The brief says the game map shows plain ground there, but the game map fills it grey-green, like water. I think it is a pool; the trim shows its bottom, and no water surface is in the data.",[278,277,297,297]),
("basin-not-a-way",A,"The basin does not lead to the southeast chamber: the honeycomb door stands between them. Do not join their floors.",[288,288,298,298]),
("warp-pad",D,"The bright flower in the northwest chamber is a warp pad: a round platform at 129.9, 2 yalm over the floor, with a short way up from the southeast. The game map draws it as a circle with a small shape at its southeast. It stays in the trim. The 11 square map units of floor counted as hidden lie under it; nobody walks there.",[195,195,210,210]),
("stairs-down",D,"The northeast, southeast and southwest chambers are spiral stairs down to the eighth floor (157/8). The data of this map stops at straight edges: the missing quarter of each is on 157/8 and not a hole. The straight wall lines at those cuts (northeast at y 208, southeast at y 304, southwest at x 208) are where the data ends, not walls. The game map draws each chamber as a full circle with an S-shaped edge round the middle.",None),
("chamber-wall-crumbs",A,"The short separate strips on the open quarter of the three stair chambers are the ledge at the foot of the chamber wall, at 129.5. They are no floor of their own, but they show the full circle of the wall. The dark bulge outside the circle on the stair side is the outer wall of the lower stairs.",None),
("hall-centre",A,"The square in the middle of the hall is solid: the data has no floor there. The game map draws it as a square.",[240,240,272,272]),
("removed-cap",["reviewer"],"Removed: object 0:230, a cap at 143.5 over the ceiling of the southwest chamber. The data counts it as floor (34 square map units), and the cover lists it under 'Floor no picture shows'. Nothing leads up to it, and it hid the middle of the stairs. The game map does not draw it.",[208,298,214,304]),
("removed-tops",["reviewer"],"Not counted as floor: the tops of door jambs and wall ribs from 132 to 137 yalm, 4 yalm and more over the floor. No shape the game map draws is removed.",None)]
json.dump([dict(id=i,**{"for":f},text=x,**({"applies_to":{"box":b}} if b else {})) for i,f,x,b in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 157/9, Middle Delkfutt's Tower, ninth floor (r0)

One trim, `floor`: no walkable floor of this map lies over another, except the warp pad. The cover passes: 99.65 % of the trim's target and of all floor (the gate is 98 %).

## Operations

1. `cut` above 2 yalm: takes away the vaults. At 3 yalm the corridor walls, which bulge inward 2.4 yalm up, still hid the corridor edges.
2. `drop` of 0:230: a cap over the ceiling of the southwest chamber, which hid the middle of its stairs.
3. `notfloor` for the same cap.
4. `notfloor` from 132 to 137 yalm: tops of door jambs and wall ribs. This takes 321 square map units out of the count.

The wall lines were previewed with the default settings: 17 lines, following the hall, chambers and corridors.

## Remarks and findings

None in this round.

## Unsure

- The basin southeast of the hall: the data flags water and the game map fills it grey-green, but the brief reads it as plain ground. I take it for a pool nobody can reach.
- The cap 0:230: the data says players reach it. It lies over the ceiling and no way leads to it, so I took it for no floor.
- The missing quarters of the three stair chambers are on 157/8. The wall lines show straight strokes at those cuts, which the cartographer must not draw as walls.
""")
