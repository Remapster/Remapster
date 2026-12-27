import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The three findings from the zone review are put right: the floor name has the size of a place, the corridors run straight into the rooms and the hall, and the tower outline is centred on the tower. Nothing else changed for the worse: every way is open, the walls join and the south stairs fill the wider passage. No new fault found."
d['changes']=[
{"id":"F001","status":"fixed","why":"Sixth Floor has the type place and is centred at x 1024, clear of the grid lines and 56 px from the tower outline"},
{"id":"F002","status":"fixed","why":"the jogs are gone at every doorway named and at the south passage; the corridor walls run straight and share their corners with the round walls, 28 px wide, 34 at the south passage, and all ways are open"},
{"id":"F003","status":"fixed","why":"the outline runs from 492 to 1556 both ways, so its centre is (1024, 1024), that of the core and the hall"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 157/6

F001, F002 and F003 are fixed. No new findings. All 27 cells were looked at.

What the tools listed, and why it is no fault (as in the last review):
- 6 loose ends: the open foot of the steps at the three warp platforms.
- 4 drops with no line: the feet of the thin pipes in the hall. 6 more with a line just off: the crystals round the platforms.
- 1 place that cannot be reached: the northeast room. Neither the data nor the game map has a way in.

Correction: my last review called the 20 px doorways right. The zone review showed that the other maps of the zone draw the same doorways straight and wider; F002 is right.

Unsure:
- South passage: the pillars at its arch, near y 1172, stand about 6 px (2 yalm) into each side, not the 1.25 yalm the cartographer gives for all doorways. They are thin, so leaving them out still fits W-07.
- That people reach the northeast room by warp is inferred from its platform. If nobody can, its lines should be at half opacity (F-03).
- I see this map only, so I take the likeness to the other maps of the zone from the findings.
""")
