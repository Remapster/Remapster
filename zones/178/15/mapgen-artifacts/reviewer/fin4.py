import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The steps are drawn now: thin lines on the spiral stairway and on the ways up to both warp platforms, where the 3D view shows steps. They read as stairs, not as walls. Only two low blemishes for compose are left."
d['changes']=[
{"id":"F002","status":"open","why":"The end of the low way is as before: a hard seam at x 1024 and both walls cut off square."},
{"id":"F008","status":"open","why":"The shadow round the north platform is as before: nearly gone at the south side, clear at the north and west."},
{"id":"F009","status":"fixed","why":"Four stair lines, 4 px apart, cross each way up between the two sides of the ledge, and the foot stays open. The 3D view of the north platform shows the steps."},
{"id":"F010","status":"fixed","why":"35 stair lines turn with the way from ramp-foot at the west round to ledge-tec311, from the middle ring to the outer wall, about 5 px apart at the middle. The 3D view from (1062, 1095) shows the steps. Whether they match stairs-spiral on 178/1 I cannot see from this folder."}]
d['new']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 after the second zone review, 178/15, The Shrine of Ru'Avitau

All 15 cells of this review are looked at. F009 and F010 are fixed, and there is no new finding. F002 and F008 (both compose, low) are as they were. Nothing sends the map back.

## For the editors, from compose

- F002: the way to The Celestial Nexus stops at x 1024 with a hard seam and walls cut off square, instead of fading out (E-02).
- F008: the shadow round the north warp platform is nearly gone at its south side, though the drop is the same all round (H-06).

## Question for the editors, still open

**May a line stand across the passage to 178/1, at (1024, 1051)?** The line shows a 12 yalm drop and is on the game map, but it makes the passage look closed, against the letter of E-01. With the stair lines running up to it, the stairway now seems to end at a wall even more. Without the line, in an earlier round, the low way seemed to lead level onto the top of the stairs. I still find the line better.

## Unsure

- Whether the stair lines match those on the other maps of the zone: this folder shows only this map.
- The spiral's lines are evenly spaced; the real steps were not counted.
""")
