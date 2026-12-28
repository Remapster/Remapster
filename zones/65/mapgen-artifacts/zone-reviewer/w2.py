import json
new=[dict(map="65/2",role="cartographer",cell="I-6/c2",box=[1112,724,1156,748],ids=["floor-2"],severity="low",category="design",title="The way out at the west side has solid sides, all others in the zone are dashed",
 text="floor-2 goes on past the edge with solid sides. The way is a cave tunnel like the others, and on 65/1 and 65/3 the sides of every way past the edge are now dashed, those at (864, 736) and (928, 736) on 65/1 too. E-02 has them dashed where rock lies over the way, and Z-01 wants one style. Right: `data-covered=\"yes\"` on floor-2, as on 65/1 and 65/3.")]
def c(i,s,w): return dict(id=i,status=s,why=w)
ch=[
c("F004","open","Both streams now show, along the banks and under the walkways. One point is left, the colour: `water.stream-west` and `water.stream-east` still have `rm-f-water` and look grey-brown, while all water on 65/1 has `rm-f-pond` and is green. So the same streams have two colours in one zone (S-03, Z-01). Right: replace the class `rm-f-water` by `rm-f-pond` on these two shapes; the shapes and `rm-s-water_edge` stay."),
c("F006","fixed","The four huts now stand as on 65/1: the round side in the hill, the shallow front to the court, the ring thin and pale. The fronts are a little thick from the short walls beside them, which the map's own reviewer has raised."),
c("F008","fixed","floor-1 has a hole for each stream, both show, and the walkways lie whole over the east one. It is no duplicate of F005: that one is about the two small round huts at the doors _1tj and _1tk, this one about the floor over the streams. Only their boxes overlap."),
c("F009","fixed","All four doors now have the two short built lines, with an opening of about 6 px, as on 65/2 and 65/3."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The three maps now look like one hand: passages, huts, doors and streams agree. Left are the colour of the two streams on 65/3, which is not that of 65/1, and the solid sides of the way out on 65/2.","new":new,"changes":ch},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r2, zone 65 (Mamook)

F006, F008 and F009 are fixed. F004 stays open for one point, the colour of the streams on 65/3. One new finding, low: the way out of 65/2 has solid sides, all others in the zone are dashed.

F008 is no duplicate of F005. F005 is about two small round huts, F008 about the floor over the streams; only their boxes overlap.

## What I am unsure of

- **The colour of the streams.** 65/1 has the green of ponds, 65/3 the colour of rivers. I count the beds as standing water, as they are closed at both ends. If an editor counts them as rivers, 65/1 has to change and 65/3 is right. F004 was raised as medium for streams that were missing; what is left of it is smaller.
- **Whether the streams belong on the maps.** The game map shows them on neither, and in 3D the beds look like dark, leafy mud. An editor may want them off both maps.
- **The way out of 65/2.** In r1 I called it fixed, as 65/1 had solid sides at its north ends then. 65/1 has dashed ones now, so 65/2 is the odd one.
- **How 65/1 and 65/2 join** is still a guess: a warp at the doors `_1t1` and `_1t0`. passages.json has no passage between them.
""")
