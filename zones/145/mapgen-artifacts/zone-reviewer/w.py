import json
d={"format":"remapster-review-delta/1",
"summary":"The two maps fit together: all three passages between 145/1 and 145/15 lie at the same px on both and are open on both sides, and no floor is drawn on the wrong map. One small difference is left: the drop at the edge of the tunnel hollows has a line on 145/15 and none on 145/1.",
"new":[{"map":"145/1","role":"cartographer","cell":"H-7","box":[1088,912,1112,930],"ids":["floor-2","floor-3"],
"severity":"low","category":"missing","title":"The drop at the tunnel hollows has a line on 145/15 and none here",
"text":"The east tunnel (floor-3) widens round a sunk hollow. On its north-east side the floor drops about 2.9 yalms within 1.6 yalms, roughly from (1092,916) to (1108,927) (heightmap, and the step shows in 3D from (1078,915) at yaw 120). The west tunnel (floor-2) has the same hollow, with the same drop roughly from (978,989) to (964,1001). 145/15 has two hollows of the same shape and height, and draws this drop on each as a short ledge (its ledge-1 and ledge-2). Right looks like: one short ledge at each of the two places here, drawn as on 145/15, along the steep part only. The way round the hollow stays open, so the lines must not reach the tunnel's walls. Also in: H-8, G-8."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 145 (Giddeus)

Looked at: 145/1 and 145/15, whole and beside the game map, and the tunnels closer with heights, texture and 3D.

**Passages.** (768,1056), (992,1024) and (1216,992) lie at the same px on both maps and are open on both. No names are on both maps, so none can differ.

**One finding, low.** The tunnel hollows have a drop of about 2.9 yalms on both maps. 145/15 draws it as a short ledge, 145/1 does not.

## Unsure

- **Severity of the finding.** The guide asks for a line at every such drop, but people walk round these, so it is low and starts no round by itself.
- **Two looks for the tunnels.** 145/1 draws them as covered ways (thin sides, colour of the land), 145/15 as cave floor with thick natural walls. The guide allows each, so it is no finding. An editor may want to say whether a map that is all tunnels should look like this.
- **Middle passage on 145/1.** The way fades from (992,1056) to (992,1024), on its own floor, and does not run on past the passage. The game map ends it there too, and the west tunnel's floor begins about 13 px further north. Not raised.
- **Central cave on 145/15** (973 to 1008, 905 to 1024). The walkable floor in the data leaves it out, though the passage at (992,1024) leads into it. It is drawn, as on the game map, which I take to be right.
- **North of the north-west chamber on 145/15.** The texture map shows a short way at (864,768 to 784), outside the walkable floor and not on the game map. passages.json also names a narrow passage at (877,800) to floor with no map. The wall is closed there, which I take to be right.
""")
