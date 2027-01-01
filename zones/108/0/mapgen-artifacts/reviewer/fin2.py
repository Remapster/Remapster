import json,pathlib
p=pathlib.Path('out/review-delta.json');d=json.loads(p.read_text())
d['summary']="The map is right and easy to read: every way is open, all four exits can be reached, and the three windmills of F003 now stand clear of the road. The one new point is for the editors: the teleport at the Crag of Dem has no name for the zone it leads to."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[{"role":"compose","cell":"I-7/b2","box":[1120,868,1148,892],"ids":["marker.hand.promyvion.12"],"severity":"low","category":"missing",
"title":"The teleport to the Hall of Transference has no name",
"text":"N-02 gives a teleport to another zone that zone's name beside it, small and pale, with its place from the brief's table of exits. The table has two such places here, both set by hand: Abyssea - Konschtat (15), which has its name, and Hall of Transference (14) at 1135, 880, the west stair tower of the Crag of Dem, which has none. exits.json lists only the maw under names, so the decorator was never given this one; the marker there (kind promyvion, zone 14) seems to be left out of the names. Right would be Hall of Transference in the type door beside 1135, 880, on the open plain west of the Crag, clear of the Crag and of the road; or an editor's word that this marker needs no name."}]
d['changes']=[{"id":"F003","status":"fixed","why":"Seen at zoom 14: mill-8 is 8 px, mill-9 6 px and mill-11 5 px farther south, each with its sails, and no sail lies over the road any more. mill-8 is the closest, its left sail just beside the road's soft edge, and the road reads unbroken past all three."}]
p.write_text(json.dumps(d,indent=1))
r=pathlib.Path('out/report.md');t=r.read_text()
routes=t[t.index('## Routes'):t.index('## What I am unsure of')]
routes=routes.replace("Walked on the whole map and on four pictures at zoom 2.","Walked again on the whole map and on four pictures at zoom 2.").replace(" Raised: mill-8."," mill-8 is now clear of it (F003).").replace(" Raised: mill-9 and mill-11."," mill-9 and mill-11 are now clear of the road (F003).").replace("the chain closes the way beside it.","the chain closes the way beside it. Raised: the teleport at its west tower has no name.").replace("the exit fades out and has its arrow.","the exit fades out and has its arrow; the name Abyssea - Konschtat stands beside the gorge.")
r.write_text("""# Review r0, Konschtat Highlands (108/0)

All 72 cells looked at. The map is sound, and the ticket is done: F003 is fixed. One new finding, low, for the editors (role compose): the teleport to the Hall of Transference has no name.

## The ticket

- mill-8 (F-6) stands 8 px farther south, mill-9 and mill-11 (F-8) 6 and 5 px, each with its sails. No sail lies over the road. mill-8 is the closest: its left sail ends just beside the road's soft edge.
- The earlier remarks still hold: bare trees, rock-7 beside the road, the Crag from the front, its leader, both crystal chains, and the height tone that shows the road to its end.
- Abyssea - Konschtat (I-12) is on the map for the first time in my reviews. mg placed it, and it is right under N-02.

"""+routes+"""## What I am unsure of

- **Hall of Transference** (I-7, 1135, 880). N-02 asks for the name and the brief lists the place, but exits.json has no name for it. I cannot tell whether that is meant, so an editor should say.
- **Abyssea - Konschtat** begins 46 px from its maw, with the gorge wall between, a little over the 40 px at which N-10 wants a leader. No other place is near, so I raised nothing.
- **The tops of the gorge banks** (south and east gorges). The data counts parts of them as reached, and the map leaves them out, as the game map does. The review of 2026-12-27 measured five places, all too steep to climb; I did not measure again. Nobody has tried it in the game.
- **tree-5 and tree-6** (K-7) touch. Their places are those of the remark trees-bare, so I raised nothing.

## The checks

- Reach, doors, labels and decor-check: OK.
- Lint names four loose ends, both ends of wall-921 and wall-922. They are meant, and the chains hide them.
- Drops lists 32 places with no line. The tallest are the stair towers of the Crag and the raised parts of the crystal ridge. I looked at the head of the list, not at each place close up.
- Leaders flags Crag of Dem for crossing the road and one wall, and for running along the road. It only crosses the road at a slant, as on the game map.
- M-13: the game map has its compass there. Nothing is missing.
""")
