import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is simple, closed and true to the data and the game map. The line on the 12 yalm drop in the spiral room is back, so the low way and the top of the ramp read as two heights again. Only the hard end of the way to The Celestial Nexus is left, a blemish for compose."
d['changes']=[
{"id":"F002","status":"open","why":"The end of the low way is as before: a hard seam at x 1024 and both walls cut off square."},
{"id":"F004","status":"fixed","why":"ledge-tec311 runs from the outer wall at (1024, 1031) down to the round ledge again and joins at both ends. floor-5 reaches it whole, and floor-8 is gone."}]
d['new']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r2 of 178/15, The Shrine of Ru'Avitau

All 11 cells of this review are looked at. F004 is fixed and there is no new finding. Only F002 (compose, low) is open.

## Question for the editors

**May a line stand across the passage to 178/1, at (1024, 1051)?** The passage leaves the top of the spiral ramp and runs on right over the low floor, 12 yalms below.

- With the line, as now and on the game map, the drop is clear, but the passage looks closed, against the letter of E-01.
- Without it, as in r1, the passage was open, but the low way seemed to lead level onto the top of the ramp.

I find the line better. If you want the passage open, that has to come as feedback.

## For the editors, from compose

- F002: the way to The Celestial Nexus stops at x 1024 with a hard seam and walls cut off square, instead of fading out (E-02). Only about 10 px are free before the north round room.

## Unsure

- The four alcoves are filled as water: the game map and the data's flag speak for it, the 3D view shows only a dark floor.
""")
