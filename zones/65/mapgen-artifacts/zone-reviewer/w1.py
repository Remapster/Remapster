import json
new=[
dict(map="65/3",role="cartographer",cell="G-7/b4",box=[770,930,1175,1110],ids=["floor-1"],severity="medium",category="missing",title="floor-1 lies over both streams, so none shows",
 text="The decorator has drawn `water.stream-west` and `water.stream-east` along the banks (F004), but floor-1 is one whole piece over them and compose puts water under the floor. The finished map still shows plain floor in both courts. On 65/1 floor-1 has a hole for each stream, and there they show. Nobody walks in the beds: the walkable floor has a gap there. Right: cut the outlines of the two streams out of floor-1 (`fill-rule=\"evenodd\"`, as on 65/1). The walkways floor-2 and floor-3 stay whole over them. If this is already raised on the map itself, it is the same fault."),
dict(map="65/1",role="cartographer",cell="G-6/c3",box=[884,760,908,776],ids=[],severity="low",category="design",title="The four big doors do not show as on the other two maps",
 text="65/2 and 65/3 draw the narrow opening of each big door across the way: two short built lines from the sides, about 6 px apart, as at (736, 992) and (1280, 1088) on 65/3 and at (1184, 704) on 65/2. The doors on 65/1 are the same, 4.0 yalms wide, which is about 6 px, but their ways run through at 10 to 12 px with no such lines: `_1t1` at (896, 768), `_1t3` at (544, 1184), `_1t4` at (1216, 1344) and `_1t5` at (1216, 1472). A doorway has its true width (R-06, Dungeon), and one kind of thing has one style (Z-01). Right: the same two short `rm-s-wall_built` lines at each, with the opening as wide as the door. Also in: D-9, J-11, J-12."),
]
def c(i,s,w): return dict(id=i,status=s,why=w)
ch=[
c("F001","fixed","The way goes on west from (1152, 736) and fades out, as wide as before and with no seam, like the open ends of 65/1."),
c("F002","fixed","Both ways now go on straight, one due west and one due north, in line with 65/1. Their faded ends just touch near (704, 800), which is where the ways of 65/1 lie."),
c("F003","fixed","The sides of all four are dashed past the edge, as on 65/1."),
c("F004","open","The finished map still shows no stream, as floor-1 covers both; the cut is a new finding for the cartographer. One thing is left for the decorator: the streams here have `rm-f-water`, and those of 65/1 `rm-f-pond`, so once they show they would have another colour. Both beds are closed at each end, standing water like the pools beside them. Right: `rm-f-pond` for the fill here too; the shapes and the edge stay."),
c("F005","fixed","The two small round rooms stand at the doors and look like the pairs on 65/1, in size and in line."),
c("F006","open","The huts now have the size and the ring, but they stand the other way round. My text did not say this clearly. On 65/1 the round side points away from the court, into the hill, and the side to the court is a shallow front that bulges about 7 px. Here the round side points into the court and a straight line with square corners stands out in the land. Right, for house-north, after `house.f8`: M877,912 L883,912 L888,916 L896,919 L906,916 L913,912 L916,912 C916,900 908,893 896,893 C885,893 877,900 877,912 Z. The other three are the same shape, turned: the round side south for house-south and house-east, west for house-west. The ring is thinner and paler on 65/1: `rm-s-decoration`, radius 6, in the middle of the half circle, at (896, 905) for house-north. Where the court's wall then no longer reaches a hut, tell the cartographer."),
c("F007","fixed","The rock has the same colour as on 65/1, and creases of the same kind. They are not the same lines, but it reads as the same thing."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The ways between the maps now fit: straight, open, and dashed alike. On 65/3 the streams still do not show, as the floor covers them, and the big huts stand the other way round than on 65/1. The big doors of 65/1 lack the narrow openings that 65/2 and 65/3 have.","new":new,"changes":ch},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 65 (Mamook)

Five of the seven findings are fixed. F004 (streams) and F006 (big huts) stay open. Two are new: floor-1 of 65/3 covers the streams (medium), and the big doors of 65/1 have no narrow openings (low).

## What I am unsure of

- **The streams.** The game map shows them on neither map, and the decorator of 65/3 sees dark, leafy mud in the beds. I keep to what 65/1 does. An editor may want them off both maps.
- **Their colour.** 65/1 has the greener colour of ponds. S-03 gives rivers the other one. As the beds are closed at both ends I count them as standing water and asked 65/3 to follow 65/1. If an editor counts them as rivers, 65/1 has to change.
- **The huts, F006.** My first text did not say which way the round side points, and the decorator could not see 65/1. In the game the front to the court is a little round, so both drawings have a reason. I ask for that of 65/1, so that only one map changes.
- **The doors of 65/1.** I missed this in r0; 65/1 has not changed since.
- **The cut in floor-1** is raised on 65/3 by its own reviewer too, by its words on F004. I raised it here so that it is not lost.
- **How 65/1 and 65/2 join** is still a guess: a warp at the doors `_1t1` and `_1t0`. passages.json has no passage between them.
""")
