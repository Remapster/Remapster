import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The walls are drawn again with the real bends of the rock, all joined, and the six clefts at cave edges are pits now. Every spot can be reached and all nine passages are open. Two things are left, neither for a role that draws: the one-way arrow in H-9 is too large for its tunnel (compose), and the editors have to decide on the two clefts in tunnels."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Unchanged: the head still lies over the north wall, and the light border still fades both walls and the ledge. The decorator cannot place it better; it is with compose."},
{"id":"F002","status":"open","why":"Neither tunnel cleft is drawn. The cartographer tried both at true size: the outline merges with the walls and the tunnel reads as closed. The choice stays with the editors, and it now also covers the two tunnel clefts of F004."},
{"id":"F003","status":"accepted","why":"All six are there as filled pits, wall-2 to wall-7, at the openings and clear of the ways. The question is a fair one. At 1012,564 I measured it: the long sides fall 3 to 4 yalms within 1 to 2 px, but at the south-west end the ground rises from -24.4 to -20.4 without a step over 1 yalm per px, so people can probably walk out there. I did not measure the other five. Keep the pits all the same: the steep sides need a line in any case (W-05), a ledge open at one end would be unreadable at this size, and F004 says 198/15 draws the same clefts as pits (Z-01). If the editors hold that a cleft with a way out is no pit, both maps change together."},
{"id":"F004","status":"accepted","why":"Six of the eight are drawn as asked. The other two, at 729,931 and 1305,995, are left out for a good reason: the rim is 1 to 3 px wide, so an outline at true size closes the tunnel to the eye, which this finding asks to avoid. They are carried on in F002, for the editors."},
{"id":"F005","status":"fixed","why":"The walls follow the bends of the rock now, in F-7 and on the whole map, and all still join. Judged by the measured edge and the game map; I have no picture of 198/15 here, so whether the two maps look alike side by side is for the zone review."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review after the zone review, map 198/16 (Maze of Shakhrami)

All 30 cells were looked at again, as all walls were redrawn. No new findings. Lint and reach find nothing.

## Findings

- F001 (compose, medium): open. The one-way arrow in H-9 is too large for its tunnel.
- F002 (data, medium): open. The editors decide how to show the two clefts in tunnels, at 729,931 and 1305,995.
- F003 and F004: accepted. Six clefts are pits now; the two in tunnels go on in F002.
- F005: fixed. The walls keep the bends of the rock.

## Unsure

- Whether a cleft with a way out counts as a pit (W-12). At 1012,564 people can probably walk out at the south-west end. The other five have the same shape, but I did not measure them. If the editors say no, 198/15 has to change too.
- Whether players get past the two tunnel clefts. The data does not settle it.
- Whether the walls match those of 198/15: I cannot see that map here.
- The tool lists 189 drops with no line beside walked floor. I did not go through them one by one.
""")
