import json
C=["cartographer"];R=["reviewer"];CR=C+R;D=["cartographer","decorator","reviewer"]
def h(i,f,b,t): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
L=[
h("plateaus-removed",CR,[150,155,312,280],"The cut removes the high rock between the snow fields (about 15 to 20 yalms over the floor, nobody reaches it), so it is blank in the pictures. The game map draws it as plain land, with a second, inner cliff line on some of it: round (225,235), west of (208,225) and east of (288,215). Those inner lines are not in the pictures or the wall lines; take them from the game map. They show in `mg extract view 126 --trim none`."),
h("great-wall-removed",D,[199,171,212,213],"The pale wall in front of Delkfutt's Tower, with its two buttresses, is cut away because it stands over walked floor. The game map draws it as a white landmark about x 199 to 212, y 171 to 213. It needs drawing from the game map. The scalloped floor edge along x 202 is the foot of this wall, not a natural edge."),
h("tower-kept",D,[171,181,194,203],"Delkfutt's Tower stays, seen from above as a round disc. The game map draws it from the front. It hides about 6 map units² of floor at its feet: the west end of the entrance hall (192 to 193.5, 189.4 to 194.6) and the last bit of the west cave (172, 188). The walkable data has both."),
h("tower-hall",CR,[191,188,204,196],"The way through the great wall to the exit to Lower Delkfutt's Tower, with its roof cut away. Its west end is the exit at px (792,768): leave the wall open there."),
h("west-cave",CR,[114,146,214,190],"A cave under the rock, from the snow field at (212,172) to the exit to Behemoth's Dominion at (127.5,164). The game map does not draw it, but it is walked floor. Its roof is cut away here. It is a covered way through rock."),
h("south-cave",CR,[274,256,310,358],"The cave from (285,260) down to the exit to Port Jeuno, roof cut away. The game map draws it as a pale way. It is a covered way through rock. The wall lines have gaps and doubled strokes at (277,308) to (292,340)."),
h("conduits",D,[144,180,312,340],"The long pale tubes with flared ends are conduits, not bridges. The trim keeps them whole. The game map draws those at (216 to 240, 204 to 216), (281 to 284, 276 to 300) and, as a line, (269 to 289, 236 to 253). In the south cave at (298,296) and (291,332), and in the west cave at (150,185), they close off a strip of cave floor nobody reaches; the wall lines run along the conduit there."),
h("no-water-surface",D,[150,150,290,305],"The data has no water surface for the sea, only dark sea bed tiles with square ends. The square ends are no shore: take the sea from the game map. The dark hole at (252,236) is a pit that the game map fills as water; the data flags only a small patch of water at (202,253)."),
h("bridge-like-patch",R,[232,268,241,276],"The cover names this patch at px (940,1086) as something that crosses from ground to ground. It is the edge of a high rock plateau, seen with `mg view`, not a bridge. It stays removed."),
]
json.dump(L,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 126/0 Qufim Island, r0

One trim, `island`. The map has one level of floor and no floor lies over other floor.

- **cut, 3 yalms over the floor**: removes the rock over the two caves (roof and floor are one object, so it cannot be dropped), the tower's entrance hall and the great wall, and the high rock between the snow fields.
- **keep Delkfutt's Tower, the pale conduits and the easternmost sea stack**: the game map draws the tower, the stack and several of the conduits.

The cover passes: 99.83% of the floor shows. Most of the rest lies at the foot of the tower.

I also tried cuts only over the caves and the wall. That passes too (99.4%) and keeps the high rock, but the snow fields and the narrow ways then merge with the rock tops in the picture. It gave about 600 px less wall line.

The tracing settings stay at their defaults. `waist_yalm=0.6` and `reach_yalm=4` each added 45 px of line, too little to change them for.

## Remarks and findings

None this round.

## Unsure

- The great wall is a landmark of the game map, but it stands over walked floor, so it is removed. It must be drawn from the game map.
- The game map leaves out the west cave. It is walked floor and leads to Behemoth's Dominion, so the trim shows it.
- The west cave has two dead ends in the data, at (189,147) and at the tower's foot (172,188). I did not find out whether either leads on; the brief lists no exit there.
- Small strips of cave floor behind the conduits show, though nobody reaches them.
""")
