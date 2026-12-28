import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave map is clean, and nothing is left for the cartographer or the decorator. The way past the open tunnel end now has dashed sides that fade out. Still open are the red one-way arrows, too large for the narrow tunnels, the single tone of the high north, and the marker map_d off the floor; these are for compose and the data."
d['changes']=[
{"id":"F001","status":"open","why":"Nothing has changed here: the glow still greys the walls and both ledges, and shafts and heads cover the wall corners at about (999, 916), (1000, 950) and (1126, 945). It needs a smaller arrow for narrow ways and a halo that leaves lines alone; that is for the editors."},
{"id":"F005","status":"open","why":"The marker is still at (1127, 678), off the floor, and nobody has answered. It is for the editors."},
{"id":"F008","status":"open","why":"Not a duplicate of F004: that one was a darker band across the tunnel mouth at x = 1152, and it is still fixed. This one is about the height tone of the whole climb; only the boxes overlap. The floor still has one tone (#eac883) in the north, the middle and the west."},
{"id":"F009","status":"fixed","why":"Both sides of floor-2 are dashed now, join the walls at x = 1152 and fade out to the west. The floor goes on without a seam."}]
d['new']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Third review (r0 of this loop) of map 65/2 (Mamook)

All 19 cells were looked at again. The only change in the drawing is the way past the tunnel end at (1152, 736): its sides are dashed now, so F009 is fixed. No new finding. Nothing is left for the cartographer or the decorator.

## For the editors

- **F001, arrows (medium, compose).** The one size of the arrow is too large for tunnels about 12 px wide, and its glow greys the walls.
- **F008, tone (low, compose).** The north lies 24 yalm higher and has the same tone, although the tone points are set. It is not the same point as F004, which was a dark band at the tunnel mouth.
- **F005, marker map_d (low, data).** It stands 13 px outside the dead end at (1140, 672).

## Unsure

- Where the tunnel at (1152, 736) leads is not known, so it has no name.
- That the sides past the edge are dashed on 65/1 and 65/3 too is the zone review's word; this folder shows 65/2 only.
- The one-way drops were judged from the heights (about 3 yalm, about 70 degrees), not tried in the game.
""")
