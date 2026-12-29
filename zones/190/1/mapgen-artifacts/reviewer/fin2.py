import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The way down to 190/2 is drawn now: a stairwell with a line on three sides and stair lines in it, like those of the northern courts. All three exits are open and every court, cave and chamber can be reached. One low blemish is left, for compose: smudges of tone on the flat south-east court."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Still there: at (1320,985) the court's ground is #dbb671, at the same place in the north-east court, (1320,729), it is #eac883. The darker patches still follow the tunnel under the court."},
{"id":"F002","status":"fixed","why":"The three stair floors end at the court wall (x 1250, x 1250, y 798). No pale strip shows at any of the three openings, and the ground has no gap."},
{"id":"F003","status":"fixed","why":"Three stair lines, stair-south-1 to stair-south-3, lie in the stairwell from x 952 to 965, across the climb. In 3D the flight of 190/2 goes down to the south under the slab, so the top step is at the open north end, as drawn."},
{"id":"F004","status":"fixed","why":"wall-33 is the three-sided line, open to the north, x 952 to 965 and y 1240 to 1253. It joins at its corners, matches the other stairwells of the map, and reach finds the way to 190/2 drawn. I did not see the drawing of 190/2 here."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 190/1

The way down to 190/2 is drawn now, and the pale strips at the northern courts are gone: F002, F003 and F004 are fixed. One low blemish is left: smudges of tone on the south-east court (F001, compose). There are no new findings.

I am unsure of these; none is a finding:

- **Stairwell to 190/2** (959,1240): in this map's data the platform is a closed slab, and the game map prints nothing there. The opening is drawn on purpose, from the stair of 190/2. I checked in 3D that this stair climbs north to the slab. I had no drawing of 190/2, so I did not compare the two maps' openings.
- **No label at that stairwell**: E-04 allows none, so a player sees stairs but not where they lead.
- **Court walls**: they are stone, and the game map draws them straight. Here they are uneven, because grass lies beside them (W-01). An editor may see it otherwise.
- **Cause of the smudges**: that they come from the tunnel's shading is a guess from their place.

The checks: `reach`, `doors`, `labels`, `leaders` and `decor-check` are clean. `lint` lists 24 loose ends: the free ends of the courts' inner walls, and the two open ends of the new stairwell line. `drops` lists 257 places with no line beside walked floor. I did not go through them one by one.
""")
