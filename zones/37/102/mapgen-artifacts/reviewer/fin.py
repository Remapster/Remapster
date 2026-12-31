import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, wings, ramps and doorways follow the data and read well. In both teleporter chambers two solid piers that cut the sloping walkway are missing, so it looks like a full way round. Small things remain: square ledge ends, and the shaft's fill, which depends on what happens to people who fall in."
d['coverage'].update({
"G-11":"railings beside the way out and the north edge of the shaft are right; the shaft's fill is questioned in a finding",
"F-12":"west side of the chamber: the pier at 811,1514 that cuts the walkway is missing",
"G-12":"ring, shaft and south wall in place; the pier at 917,1514 that cuts the walkway is missing",
"I-11":"mirrors G-11; railings and shaft edge right",
"I-12":"ring and shaft right; the pier at 1131,1514 is missing. Door _11r is a point in the ring and needs no wall",
"J-12":"east side of the chamber: the pier at 1237,1514 is missing"})
d['new']=[
{"role":"cartographer","cell":"G-12/c2","box":[797,1501,931,1528],"ids":["floor-4","floor-5","wall-1","wall-2","wall-3","wall-te77f3"],"severity":"medium","category":"missing",
"title":"Two solid piers across the walkway of each teleporter chamber are missing",
"text":"The map shows the sloping walkway round each shaft as one open ring. In the data a solid pier, about 14 px thick, stands on it at the lower left and lower right and runs from the outer wall to the edge of the shaft, so the way is shut there. The walkable floor has a gap from wall to shaft at each, the height map has nothing there, and mg view at 938,1478, yaw 215, height 80.8 shows the pier from floor to ceiling. West chamber: corners about 797,1516; 819,1503; 825,1512; 803,1526, and 931,1516; 909,1503; 903,1512; 925,1526. East chamber: the same 320 px further east. Right would be: the outer wall runs in round each pier to the shaft's edge and back, with no floor in the pier. A sliver of floor of about 2 px at the tip in the west chamber is no way. The three shallow piers at the upper left, upper right and bottom leave the walkway free on their inner side and can stay out (W-07). Also in: F-12, I-12, J-12."},
{"role":"cartographer","cell":"G-12/c1","box":[805,1422,923,1540],"ids":["wall-6","wall-7"],"severity":"low","category":"correctness",
"title":"The shafts may be holes, not pits",
"text":"Both shafts are marked as a pit (data-pit). W-12 asks for no walked floor below on any map of the zone, or something that keeps people out. Neither is shown: stops.geojson has no unseen wall at the edge, walkable.geojson has a plane at 60 yalms under the west shaft and at 76 under the east one, and mg view --of zone from 864,1440 at height 78 shows a ring chamber of the storey below. By W-11 that speaks for data-hole. I cannot tell whether people who fall in walk on there or are carried away. Your handoff shaft-pit already asks the editor. Please weigh the storey below, and either change the mark on both or keep it and give the reason in the handoff."},
{"role":"compose","cell":"G-6/b3","box":[880,790,890,800],"ids":["ledge-1","ledge-2","ledge-3","ledge-4","ledge-5","ledge-6","ledge-7","ledge-8","ledge-9","ledge-10","ledge-11","ledge-12","ledge-t87888","ledge-t39053","ledge-taff22","ledge-tebff5"],"severity":"low","category":"design",
"title":"Free ends of the ledges are cut off square",
"text":"W-10 wants a line that ends in the open to narrow to a point over its last 28 px. On the finished map all sixteen ledges and railings keep full width and end square, for example at 884,795, 840,844, 834,1100, 928,588 and 846,1370. If compose takes the ramps beside them for openings, where ends stay wide, that is a question for the editors. Also in: H-4, G-5, I-5, I-6, G-7, I-7, G-9, I-9, G-11, I-11."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 37/102 (Temenos)

## Routes

- West ring to the main hall: G-12, G-11, G-10, G-9, G-8, G-7, G-6, H-5. Reads clearly; both doorways are open and the ramps show as gaps beside the ledges.
- East ring to the main hall: I-12, I-11, I-10, I-9, I-8, I-7, I-6, H-5. The same.
- West wing to east wing: G-9, H-9, I-9. The line at x=1024 says no way through. That fits the pair of closed door leaves in the 3D data.
- West wing's and east wing's side floors: F-8, F-9, G-8, H-9 and I-8, J-8, J-9. Reached from the crossing at the ramp's foot; the arms end at walls, where the data has only blind doors.
- Round the shaft in each chamber: F-11, F-12, G-12 and I-11, I-12, J-12. The picture promises a full way round; two piers shut it. Raised.
- Main hall's middle floor: H-4, G-5, H-6, I-5. The corner gaps are ramps in the height map. Cleared up.

There is no game map, so landmarks and names could not be compared with one.

## Checks

- lint's four loose ends are the free ends of ledge-1 to ledge-4, where the ramp meets the floor.
- doors: _111 has the free width between its piers; _11r is a point in the ring.
- decor-check: the eight pillars do stand on the ledges.
- West ring without a red arrow: I agree, as it is a place of arrival with no ledge, gate or mouth.
- No labels: I agree, nothing in the data names a place.

## Unsure

- Whether the shafts are pits or holes. The data has planes below, but not what happens to people who fall.
- Whether the door between the wings ever opens in the game.
- Whether the walkway behind the piers can be reached at all. The data says so, but its only link in the west chamber is a sliver of about 2 px.
- Whether compose leaves the ledge ends square on purpose, as ends at an opening.
""")
