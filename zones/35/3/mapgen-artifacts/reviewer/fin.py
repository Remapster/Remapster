import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"J-13":"Arrow drop-10 from the balcony over its rim into the south hall, head about 4 px clear of the wall.","K-13":"Only the bottom of a corner room, unchanged and closed."})
d['summary']="The six shafts are brown pits, the bridge to the machine in the middle building is drawn, the ten balconies have their arrows, and the north corridor fades out. Every doorway is open and nothing new is wrong. Three low findings stay open: two on how lines end in the finished map, and one on the machines, whose likeness to 35/2 nobody has checked yet."
d['new']=[]
d['changes']=[
{"id":"F001","status":"open","why":"Not changed: the slanted walls still run past the corridor walls as small points at (935, 569) and (935, 583), and at the like places in all five wings."},
{"id":"F002","status":"open","why":"Not changed: the lower ends of the ramp sides, as ledge-23 and ledge-24 at x 966, are still cut off square in the open, at both ramps of every wing."},
{"id":"F003","status":"fixed","why":"All six lines have data-pit in place of data-hole, and the shafts are brown right up to their lines."},
{"id":"F004","status":"fixed","why":"The bridge from the south rim, x 1020 to 1028, and the platform round (1024, 1088) are floor, and the pit's line runs along both. This agrees with the walkable floor in the data."},
{"id":"F005","status":"fixed","why":"All ten arrows are there. Each starts on the balcony, crosses its front edge and ends in the lower hall, with the head clear of the wall. The small size is right here, as the floor below the edge is only 17 px deep."},
{"id":"F006","status":"open","why":"Mostly done: each of the eleven machines is one ring with three legs, open towards its arm, and the one at (1024, 1088) opens to the south. What is left is to compare it with the drawing on 35/2, which neither the decorator nor this review has. In doing so, look at two things: the ring's ends run about 2 px past the two front legs and show as small hooks, and at (1024, 1088) the ring lies on the platform's line, so that both read as one thick band."},
{"id":"F007","status":"fixed","why":"The twelve dots are gone and the hall's floor is plain."},
{"id":"F008","status":"fixed","why":"The corridor goes on past y 800 without a seam, and its floor and both walls fade out."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 35/3, The Garden of Ru'Hmet, after the zone review

All 44 cells looked at again. F003, F004, F005, F007 and F008 are fixed. F001, F002 and F006 stay open, all low. No new findings.

## Corrections to my last report

- **South bridge.** I wrote that no floor there was right, as the 3D view shows only two rails. The walkable floor in the data has the bridge and the platform, and F004 is right.
- **Shafts.** I left open whether they are holes or pits. F003 settles it as pits, by the walkable floor of all four maps. The 3D view does show ring rooms further down the shafts, but I have only this map's walkable floor and could not repeat that check.

## Unsure

- **Machines (F006).** Nobody has compared them with 35/2: its drawing is not in this folder or in the decorator's. The legs are nearly as strong as walls, so at the wing tips they look a little like walls that divide the hexagon. In the texture they do run nearly to the wall.
- **Arrow size (F005).** The arrows are at 28 % of the stencil's size. They read well here, but I cannot tell whether 35/2 has the same size.
- **North corridor.** Where it leads is still not known. The brief lists no passage there.

## Checks

- Doors: all 13 open. Reach: only the six buildings that stand alone, as meant. Decor-check: OK.
- Lint: 40 loose ends, two fewer than before, as the north corridor now goes on. The others are door sides and the ramp sides (F002).
- Drops without a line: the tool counts 90 beside walked floor, 92 before. I did not go through the list again.
""")
