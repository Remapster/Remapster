import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The six channels are ponds now, as the remark asks, and the hatches and wells beside them are still holes. The two halves follow the data and the game map, all doors are open, and all floor in each half is reached. The two east corridors end open though nothing lies beyond them; a wall line should close each."
d["remarks"]={"cartographer:hollows-with-water":"followed: ledge-tf20e4, ledge-1, ledge-2, ledge-ta1a7f, ledge-3 and ledge-4 have no data-pit any more, keep their lines as edges with no floor inside, and are filled with rm-f-pond right up to them"}
d["coverage"]["K-6"]="corridor beyond door _0rc ends open at x 1472 with nothing beyond: new finding"
d["coverage"]["K-10"]="corridor beyond door _0rd ends open at x 1344 with nothing beyond: same finding as K-6"
d["new"]=[{"role":"cartographer","cell":"K-6/d2","box":[1466,752,1475,784],"ids":["wall-t269bd","wall-tc3260","wall-t0e145","wall-tbb6c7"],"severity":"medium","category":"wrong",
"title":"The two east corridors end open though nothing lies beyond",
"text":"The corridor beyond door _0rc runs to x 1472 and stops with its mouth open, so a player takes it for a way on or an exit without a name. The brief has no exit or passage there, the 3D view of the whole zone shows the paving break off at the open air, and stops.geojson has a drop of 25 yalms across the whole width. For this case E-01 asks for a wall line at the end of the floor (Spalose, 2026-12-29), and its sheet marks the open end as wrong. Right would be one straight built wall line across each end: from (1472, 755) to (1472, 781), joining the ends of wall-t269bd and wall-tc3260, and from (1344, 1267) to (1344, 1293), joining the ends of wall-t0e145 and wall-tbb6c7. The corridors, their floor and the openings at doors _0rc and _0rd stay as they are. Also in: L-6, J-10, K-10."}]
d["changes"]=[
{"id":"F002","status":"open","why":"The four wall ends are still cut square at full width, at x 1472 in K-6 and L-6 and at x 1344 in J-10 and K-10. If the cartographer closes the two corridor ends, as the new finding asks, no open end is left and this one is settled with it."},
{"id":"F003","status":"fixed","why":"The floor is even now: #f1daa4 at (1536, 1000), (1520, 1024) and (1536, 1050) in L-8, and at (519, 1000), (519, 1024) and (519, 1050) in D-8."}]
json.dump(d,open(p,"w"),indent=1)
open('out/report.md','w').write("""# Review r0 of map 27/3 (regeneration ticket #1390)

All 26 cells were looked at. The remark hollows-with-water is followed. There is one new finding, medium, for the cartographer: the two east corridors end open though nothing lies beyond. F003 is fixed. F002, low and for compose, is still open.

## Routes

- West well (C-8) to the north-west hall and the channel chamber: D-8, D-7, E-7, F-7, G-7. Clear; the steps, both hall doors and the green channel read well.
- West well to the south-west hall: D-8, D-9, E-9, F-9. Clear.
- North-west hall to the south-west hall, with the slab chamber: F-7, F-8, E-8, F-9. Clear.
- East well (M-8) to the north-east hall: L-8, L-7, K-7, J-7. Clear.
- East well to the south-east hall and the channel chamber: L-8, L-9, K-9, J-9, I-9. Clear.
- North-east hall to the south-east hall, with the slab chamber: J-7, J-8, K-8, J-9. Clear.
- Door _0rc to the end of its corridor: K-7, K-6. It looks like a way on; raised.
- Door _0rd to the end of its corridor: K-9, K-10. The same; raised in the same finding.
- West half to east half: no way on this map. The four ways out in the brief are the wells and hatches, which lead to map 27/2.

## What I am unsure of

- **The ends of the east corridors, K-6 and K-10.** The cartographer asks the editor whether to close them. E-01 also says that the wall is open where the floor ends at the data's edge, and the sheet for F-04 shows such an open end as right. I followed the later sentence of E-01, dated 2026-12-29, because it names this very case: no exit and no passage. The last review called the open ends right. An editor who wants them open can settle it.
- **Doors _0rc and _0rd.** Nobody could tell whether they ever open. If they never do, F-03 asks for paler lines on the corridors behind them. I did not raise this.
- **Water in the channels.** I did not see it myself: the 3D view does not show it. I go by the remark and by the brief's table of hollows with water.

## Tool lines that are no fault

- lint: the 20 gaps are doorways or corridor walls that end beside one, and the 4 stubs are the jambs of doors _0rc and _0rd. The 4 loose ends are the corridor ends of the new finding.
- doors: _0r0, _0ra and _0rb have their openings in the chamber wall, about 4 px from the door. _ir6 is the lid of the stone slab.
- drops: the lines listed are furniture along the hall walls, not ledges.
- stops: the drops at the hatches are the holes, which get no arrow. The two at the corridor ends belong to the new finding.
- reach: the two islands are the two halves of the map.
""")
