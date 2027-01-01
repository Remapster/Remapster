import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Three caves, their tunnels and the seven passages are open where people walk and follow the data. The two drops now have the two-way arrow, well placed; both have the same stump with a vine down the rock face. Still to be confirmed: the comparison with the climbs of 270/1, which this sandbox cannot show. One blemish stays: two ways past flare out."
d['coverage']['I-7']+="; the unseen wall at (1164, 934) is a clump of mushrooms about 6 px wide, too small to draw"
d['remarks']={"decorator:ticket-2026-12-31":"followed: both drops have the two-way arrow, across ledge-101 and ledge-102, one head on each level. In 3D both have the same stump and vine, which E-09 names as a climb. Not checked: the comparison with the five climbs of 270/1, as this sandbox holds 271/12 only; F002 stays open for it."}
d['changes']=[
{"id":"F001","status":"open","why":"Looked again: floor-102 and floor-103 are unchanged. The outer wall still fades at the bend while the inner one runs on west, and the floor ends on a slant. The cartographer did not run. Still only a blemish."},
{"id":"F002","status":"open","why":"The arrows are changed: drop.west-pocket and drop.south are now two-way, which fits E-09 (a rock face with a vine), and nothing is left for a role to do. What stays open is for the editors: compare the stump and vine at (892, 1024) and (957, 1088) with the five climbs of 270/1, or try them in the game. This sandbox holds 271/12 only, so neither the decorator nor I could compare. If the same thing hangs there, close this; if not, the one-way arrows come back."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 271/12 (Cirdas Caverns [U]), regeneration ticket

All 20 cells looked at. No new finding. The change the ticket wanted is on the map: both drops have the two-way arrow. F001 (low) and F002 (for the editors) stay open.

## The ticket (ticket-2026-12-31, F002)

- Seen: in 3D the same stump with a long vine stands at both edges, (892, 1024) and (957, 1088), and hangs down the rock face nearly to the lower floor. E-09 names a rock face with a vine as a climb.
- Seen: each arrow crosses its ledge, has one head on each level and keeps clear of the walls. The ledges and their shadows are still there.
- **Not checked: the comparison with the five climbs of 270/1**, which the remark makes the condition. `mg view 270/1` refuses here, as the sandbox holds 271/12 only. The decorator could not do it either.

## Routes

- 271/0 (H-6) to the north-west cave, and on to 271/7 (G-7) and 271/11 (F-7): open. The last two flare out past the passage, F001.
- North-west cave by H-7 to the east cave, 271/8 (I-7) and 271/13 (J-8): open, no line across at _pig.
- East cave by H-8 to the south cave, 271/11 (H-10) and 271/16 (I-10): open. What `doors` says of _pio and _pip is no fault: both are small things at _pih, and no wall crosses the way.
- North-west cave south by G-8 over ledge-102 to the south cave: reads as a climb both ways.
- The same way west over ledge-101 into the pocket (F-8): reads as a climb both ways, so the dead end has a way out.

## Cleared up

- The unseen wall of `stops` at (1164, 934) is a clump of mushrooms about 6 px wide. It needs no line.
- The game map shows the same caves and ways, and no name or landmark. It draws neither ledge.
- `reach` still lists the west pocket as an island, and the handoffs two-drops, two-drops-drawn and west-pocket-island still say people can only go down. They are older than this change.

## Unsure

- Whether people can really climb at the two drops. The data does not say: `stops` finds no way back up from the west pocket, but it is not known to count vines. Somebody can compare with 270/1 or try it in the game.
- `drops` lists 28 spots without a line: 24 have a drawn line just off them, and 4 have none near. I did not look at each one in 3D.
""")
