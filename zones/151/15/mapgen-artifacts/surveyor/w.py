import json
C,D,R="cartographer","decorator","reviewer"
def h(i,f,b,t): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
L=[
h("trapdoor-room",[C,D,R],[292,259,300,269],"A sealed room at height -24 over the north end of the low east corridor (-40). It has no way out at the sides, so its outline needs no gap: its only door, _47d, is a trapdoor in its floor, and by the style guide a trap floor is plain floor with no sign. It is alone in the trim trapdoor-room; the trim halls shows the corridor under it, which ends about halfway under the room. The small white hole at the room's middle is a stone pillar, not a pit."),
h("removed-from-halls",[R],[292,259,300,269],"The trims remove no shape that the game map draws. The game map shows the low east corridor as a plain strip and does not draw the trapdoor room over it, so in the trim halls that room is absent on purpose."),
h("pool",[C,D,R],[250,266,262,278],"The dark round shape in the middle of the big hall is a pool (the data's own name is tr_pool) with a raised stone rim about 1 yalm high. It is not a pit, and not a hole left by the trim. The game map draws plain floor there."),
h("hall-bowls",[C,D,R],[245,261,267,283],"The two level 1 pieces in the big hall at about -13.8 (P6 and P7 in the brief, \"crosses the floor\") are the tops of stone bowls some 10 yalm up in its south-west and north-east corners. They are no bridges and nobody can reach them: draw no bar and no hidden walls for them. The small rings on the floor below them, about 1 map unit wide, are no pits either. trim.json marks them as no floor."),
h("hall-edge",[C,R],[243,259,269,285],"The walls of the big hall bulge inward in waves at floor height; the game map draws that wavy edge, and the trim halls shows it as a darker scalloped band. The wall preview gives only the straight outer square, up to about 1.7 map units too far out where a wave comes in."),
h("niche-ledges",[C,R],[228,164,268,300],"The four small square rooms (one in the north corridor, three round the big hall) have ledges about 4 yalm over their floor along the outer walls. Nothing climbs to them, so trim.json marks them as no floor. The white slivers in the corners are cut wall. Draw these rooms by the floor inside the ledges."),
h("one-way-drop",[C,D,R],[278,273,282,277],"Across the east corridor of the ring the floor falls about 6 yalm, from -18.2 on the south side to -24.2 on the north side, in one sheer step. People can drop north and not climb back. It needs its line, and by the style guide a one-way arrow pointing north. The game map does not show it."),
]
json.dump(L,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Castle Oztroja, map 151/15: survey report, r0 of the regeneration

## Trims
- `halls`: every corridor and room and the pool hall, cut 3 yalm over the floor. The trapdoor room is dropped here, so the low east corridor under it shows to its end.
- `trapdoor-room`: the one place where people's floor lies over other floor, a small sealed room at -24 over the corridor at -40. Everything else is dropped.

## What changed
- What the two trims remove is unchanged. The wall preview gives the same counts as before: 144 lines in `halls`, 1 in `trapdoor-room`.
- New `notfloor` in `halls`, by the style guide's list of what is no floor: the tops of two stone bowls high in the corners of the big hall, and the wall ledges of the four small square rooms. Seen in 3D, the bowls hang about 10 yalm up. The brief had listed them as pieces that cross the floor, which would have asked for bars across the hall.
- `handoff.json`: new notes `hall-bowls`, `hall-edge` and `one-way-drop`; the others brought up to date with the style guide.

## Cover
Passes. `halls` 99.5%, `trapdoor-room` 98.05%, all floor 99.1% (98.4% before the ornaments were marked). No patch of 20 square map units or more is missing.

## Remarks and findings
No feedback and no open finding for this role. F001 is the decorator's, from the earlier run.

## Unsure
- The game map does not draw the trapdoor room. It is real floor, so it has a trim; whether the finished map should show it is for the reviewer.
- The pool: the data names it a pool, its surface is flat and nearly black. The game map draws plain floor.
- The game map fades out the south-west corridor near u 224; the data goes on to u 192. The trim shows all of it.
- The ledges were looked at in 3D in one of the four rooms; the others use the same mesh, at the same height over their floor.
- The wall preview has gaps along straight corridors. The floor is whole there; tracing is at its defaults.
""")
