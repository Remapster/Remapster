import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Rooms, corridors, hall, pit and lifts are right, and every wall joins. One thing is missing, and it is what the ticket asks for: the stair corridor in the southwest is the exit to Promyvion - Vahzl, but it breaks off at (704, 960) with no name, no arrow and no way past it. The tone seam of the upper west corridor is gone."
c=d['coverage']
c['F-8']="crossing dashed and right, flights right, tone even across x 819 now (F002); the exit to Promyvion - Vahzl that the brief lists here has no name: raised"
c['E-8']="the stair corridor goes down to an open end at (704, 960) with no name, no arrow and no way past it: raised twice, F003 goes into it"
c['G-8']="upper west corridor fades out towards map 9/12 in one tone; side stairs, walk and pit corner joined; clean"
c['H-8']="stage stairs, pit and parapet right; the south wall opens at both passages; clean"
c['H-9']="the two short ways to map 9/14 fade out; passages have no name (E-04); clean"
d['new']=[
{"role":"decorator","cell":"E-8/d1","box":[688,900,722,1037],"ids":[],"severity":"medium","category":"missing",
 "title":"The exit to Promyvion - Vahzl has no name and no arrow",
 "text":"The brief's table of exits has Promyvion - Vahzl (22) at (770, 1048), set by hand and not exact: 11 px south of the stair corridor's wall at y 1037. The map names it nowhere, and labels.json has only the two lifts. That corridor leads from door _i99 down to -64 and ends at (704, 960). The view of the whole zone shows an open arch there, 8 yalms wide, with no wall across and nothing of this zone beyond, and the brief lists no passage to another map for it. So people walk out there: it is an exit, not a teleport, and N-02 does not apply. The spot in the table is solid wall in the same view, so the arrow does not belong there. What right looks like: a label of type exit with the text Promyvion - Vahzl, link 22 and the brief as its source (E-04), and its dark brown arrow pointing north from the end of the way past (704, 960) (E-05). That way is asked of the cartographer in this review: start the arrow where it has faded out. The corridor wall at x 723 runs close on the east side, so the name fits on the empty paper to the west or northwest, in E-7, between two grid lines and clear of the arrow's head. Also in: F-8, E-7."},
{"role":"cartographer","cell":"E-8/d1","box":[688,912,722,990],"ids":["floor-1","wall-t063f7","wall-t09d01"],"severity":"medium","category":"missing",
 "title":"The stair corridor breaks off at its exit, with no way past it",
 "text":"The corridor's open end at (704, 960) is the exit to Promyvion - Vahzl, which the brief lists in F-8 (set by hand, not exact); the decorator is asked for its name. Floor and both side walls are cut off square at y 960, so it looks like an unfinished drawing. By E-02 the way past an exit goes on for at least 32 px and fades out, as at the ends of the west and east corridors on this map. What right looks like: a piece of floor in context, x 691 to 717, from y 960 north to about y 912, which joins floor-1 without a seam. compose then carries the two side walls on and fades them. Leave floor-1, wall-t063f7 and wall-t09d01 as they are, and draw no line across. The handoff stair-corridor says nothing was found beyond: that is so because another zone begins there, so please bring it up to date. Also in: F-8, E-7, F-7."}]
d['changes']=[
{"id":"F002","status":"fixed","why":"Measured on the finished map: #f5e5bf on both sides of x 819, from x 736 to 860, and the same tone in the east corridor at the same height. No seam is left."},
{"id":"F003","status":"withdrawn","why":"The end is an exit, not a wall that ends in the open, so its walls should go on and fade (E-02) and not taper (W-10). Carried into this review's new finding for the cartographer, The stair corridor breaks off at its exit, with no way past it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 9/15

The ticket is right: the exit to Promyvion - Vahzl has no name on the map. Two medium findings: the decorator adds the name and arrow, the cartographer the short way past the exit. The rest of the map is clean. F002 is fixed. F003 is withdrawn, as its spot is this exit.

## Why an exit and not a teleport

The stair corridor goes down to -64 and ends at (704, 960) in an open arch as wide as the corridor. The whole-zone view shows nothing beyond, and no passage to another map is listed there. The brief's spot (770, 1048) is set by hand and lies 11 px outside the corridor's south wall, which is solid.

## Routes

- Hall to the exit in the southwest, G-7, F-7, F-8, E-8: clear down to (704, 960), where the map does not say why the way ends. Raised.
- Hall to the west and east lifts, G-7, H-7, I-7: clear, both named.
- Hall to map 9/14 by the side stairs and the south walk, G-8, H-8, I-8, H-9: clear, both openings fade out.
- Hall to the two rooms north of it, G-6, H-6, I-6: clear.
- Hall by the east corridor to the row of rooms in the north, I-7, I-6, H-6, G-6: clear, doorways narrow as in the data.
- Northwest room to map 9/12 by the west corridor, F-6, F-7, F-8, G-8: clear; it crosses over the stair corridor, whose walls are dashed there.
- Northeast rooms to map 9/12 by the east corridor, J-6, J-7, J-8, I-8: clear.

## Unsure of

- That the zone line lies at the open end is read from the shape of the corridor. The data has no zone line there, and nobody tried it in the game for this review.
- The corridor's east wall runs 6 px beside the upper west corridor. Whether the faded way past the exit looks clean there shows only once it is composed.
- The walk along the hall's south wall lies past this map's data. I kept it, as settled in F001.
- The pit at -64 counts as walkable in the data, but no way down was found, so it stays a pit (W-12).

## Checks

- lint: its gap and loose end are the open end at (704, 960).
- reach: the two ways to map 9/13 it names are meant; the cartographer's handoffs say there is solid wall.
- drops: those with no line are at most 2 yalms high and short: two spots in the pit, and the posts beside the stage stairs.
- labels: the west lift's leader is in decor.svg, so the check does not see it.
""")
